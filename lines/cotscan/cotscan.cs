// cotscan.cs -- compute 4*SDD (the cot-weighted real level-3 value) for the
// S-wall of L-goldbach-hpe18v-peaks, for sampled even N in [2^16, 2^31).
//
// 4*SDD = 4 * sum_j D_q(d_j) D_q(d_{j+1}),  D_q(x) = sign(x)/2 - x/q,  q = 2D+1,
// d_j = g_j - g_{j-1} the second differences of the Goldbach chain gaps.
// Exact integer form (Thm 5, positive/REPORT.md):
//   4*SDD = S - X,  X = (2/q)*Amix - (4/q^2)*Bprod,
//   Amix = sum_j (sgn d_j * d_{j+1} + d_j * sgn d_{j+1}),  Bprod = sum_j d_j d_{j+1},
//   S = sum_j sgn d_j * sgn d_{j+1}.
//   ==> 4*SDD = [ S*q^2 - 2*Amix*q + 4*Bprod ] / q^2   (exact rational)
//
// Wall: 4*SDD >= -0.348 n.  Margin ratio r = |4*SDD|/(0.348 n); headroom = 1/r.
//
// Desk convention identical to h23scan.cs (verified row-exact):
//   G(N) = sorted {p in [3,N-3] : p and N-p prime} (full antipodal set,
//   N/2 counted once when prime); n=|G|; g_i = s_{i+1}-s_i (i=1..n-1);
//   d_i = g_i - g_{i-1} (i=2..n-1); A=sign(d); m=#peaks; mv=#valleys; C=m+mv;
//   S = sum_i A_i*A_{i+1}; B=A_first-A_last; D0=#(0 or 0); T1,T0,ties;
//   W = 3 - B + 2*T1 + T0; D = max|d|; maxgap = max g; E_N = S + (n-3)/3.
//
// Compile:
//   C:\Windows\Microsoft.NET\Framework64\v4.0.30319\csc.exe /nologo /optimize+ /platform:x64 /out:cotscan.exe cotscan.cs
//
// modes:
//   verify   -> reproduce 2^20 anchor (n,S,D,q,X,4*SDD,ratio) + direct D_q cross-check
//   cot      -> full scan, 2 threads, one combined rows file + tightest/trend + certs
using System;
using System.IO;
using System.Threading;
using System.Collections.Generic;
using System.Diagnostics;

class CotScan
{
    static uint[] P;            // bit i <-> 2i+1 prime
    static int[] primes;        // odd primes >= 3 ascending
    static int maxN;
    static object lockIO = new object();
    static StreamWriter rows;
    static long doneCount;
    static Stopwatch sw;
    static string outPrefix = "";

    // global accumulators
    static object lockG = new object();
    static long gCount = 0, gViol = 0;
    static double gMinFourSDDn = 0.0;   // most negative 4*SDD/n
    static int gArgMinFourSDDn = 0;
    static double gMaxRatio = 0.0;      // tightest (largest) margin ratio
    static int gArgMaxRatio = 0;
    static List<int> gViolN = new List<int>();

    struct Desk
    {
        public int n, m, mv, C, Ssum, B, D0, T1, T0, ties, W, D, maxgap;
        public long gapSum, Amix, Bprod;
    }

    static int BitLength(int x) { int k = 0; while (x > 0) { k++; x >>= 1; } return k; }

    static bool IsPrimeBit(int x)
    {
        if (x <= 1) return false;
        if (x == 2) return true;
        if ((x & 1) == 0) return false;
        int i = x >> 1;
        return (P[i >> 5] & (1u << (i & 31))) != 0;
    }

    static void BuildSieve(int n)
    {
        P = new uint[(n >> 6) + 2];
        for (int i = 0; i < P.Length; i++) P[i] = 0xFFFFFFFFu;
        if (P.Length > 0) P[0] &= ~1u; // 1 is not prime
        int lim = (int)Math.Sqrt((double)n) + 1;
        for (int d = 3; d <= lim; d += 2)
            if (IsPrimeBit(d))
                for (long j = (long)d * d; j <= n; j += 2L * d)
                {
                    int idx = (int)(j >> 1);
                    P[idx >> 5] &= ~(1u << (idx & 31));
                }
    }

    static void BuildPrimes(int listMax)
    {
        List<int> pl = new List<int>(100000);
        for (int x = 3; x <= listMax; x += 2)
            if (IsPrimeBit(x)) pl.Add(x);
        primes = pl.ToArray();
    }

    static int LowerBound(int[] a, int x)
    {
        int l = 0, r = a.Length;
        while (l < r) { int m = (l + r) >> 1; if (a[m] < x) l = m + 1; else r = m; }
        return l;
    }

    // Growing-buffer G build (identical to h23scan BuildGGrow).
    static int BuildGGrow(int N, ref int[] S)
    {
        int endIdx = LowerBound(primes, N / 2 + 1);
        int need = endIdx / 5 + 16;
        if (S == null || S.Length < need) S = new int[need];
        int cap = S.Length;
        int h = 0;
        for (int i = 0; i < endIdx; i++)
        {
            int p = primes[i];
            int q = N - p;
            int qi = q >> 1;
            if ((P[qi >> 5] & (1u << (qi & 31))) != 0)
            {
                if (2 * h + 4 > cap)
                {
                    cap *= 2;
                    int[] t = new int[cap];
                    Array.Copy(S, t, h);
                    S = t;
                }
                S[h++] = p;
            }
        }
        int mid = (h > 0 && S[h - 1] * 2 == N) ? 1 : 0;
        int lowCount = h - mid;
        for (int i = 0; i < lowCount; i++) S[h + i] = N - S[lowCount - 1 - i];
        return 2 * lowCount + mid;
    }

    // Desk stats over full sorted set S[0..n-1], n >= 5. Adds Amix/Bprod.
    static void DeskStats(int[] S, int n, ref Desk d)
    {
        int nd = n - 2;
        long gapSum = 0;
        int maxgap = 0;
        int prev = S[1] - S[0];
        maxgap = prev; gapSum = prev;
        int Aprev = 0, Afirst = 0, Alast = 0;
        int dprev = 0;
        int m = 0, mv = 0, D0 = 0, T1 = 0, T0 = 0, ties = 0, D = 0;
        long Ssum = 0;
        long Amix = 0, Bprod = 0;
        for (int j = 0; j < nd; j++)
        {
            int gcur = S[j + 2] - S[j + 1];
            gapSum += gcur;
            if (gcur > maxgap) maxgap = gcur;
            int dj = gcur - prev;
            prev = gcur;
            int ad = Math.Abs(dj);
            if (ad > D) D = ad;
            int a = (dj > 0) ? 1 : ((dj < 0) ? -1 : 0);
            if (j == 0) Afirst = a;
            if (a == 0) ties++;
            if (j >= 1)
            {
                if (Aprev == 1 && a == -1) m++;
                if (Aprev == -1 && a == 1) mv++;
                Ssum += (long)Aprev * a;
                if (Aprev == 0 || a == 0) D0++;
                if ((Aprev == 1 && a == 0) || (Aprev == 0 && a == -1)) T1++;
                if (Aprev == 0 && a == 0) T0++;
                Amix += (long)Aprev * dj + (long)dprev * a;
                Bprod += (long)dprev * dj;
            }
            Aprev = a;
            dprev = dj;
            Alast = a;
        }
        int Bbound = Afirst - Alast;
        d.n = n; d.m = m; d.mv = mv; d.C = m + mv;
        d.Ssum = (int)Ssum; d.B = Bbound; d.D0 = D0; d.T1 = T1; d.T0 = T0;
        d.ties = ties; d.W = 3 - Bbound + 2 * T1 + T0; d.D = D;
        d.maxgap = maxgap; d.gapSum = gapSum;
        d.Amix = Amix; d.Bprod = Bprod;
    }

    // Returns exact numerator of 4*SDD (denominator q^2) as long, plus q.
    static long FourSDDNum(Desk d, out int q)
    {
        q = 2 * d.D + 1;
        long qq = (long)q * q;
        return d.Ssum * qq - 2L * d.Amix * q + 4L * d.Bprod;
    }

    static void Evaluate(int N, int[] S, int n, bool writeRow)
    {
        if (n < 5) return;
        Desk d = new Desk();
        DeskStats(S, n, ref d);
        int q; long num = FourSDDNum(d, out q);
        long qq = (long)q * q;
        double fourSDD = num / (double)qq;
        double fourSDDn = fourSDD / n;
        double ratio = Math.Abs(fourSDD) / (0.348 * n);
        double X = 2.0 * d.Amix / q - 4.0 * d.Bprod / qq;
        double wall = -0.348 * n;
        bool wallOK = fourSDD >= wall;

        lock (lockG)
        {
            gCount++;
            if (!wallOK) { gViol++; gViolN.Add(N); }
            if (fourSDDn < gMinFourSDDn || gCount == 1) { gMinFourSDDn = fourSDDn; gArgMinFourSDDn = N; }
            if (ratio > gMaxRatio || gCount == 1) { gMaxRatio = ratio; gArgMaxRatio = N; }
        }

        if (writeRow)
            lock (rows)
                rows.WriteLine("{0} {1} {2} {3} {4} {5} {6} {7} {8} {9} {10} {11} {12} {13} {14} {15} {16} {17} {18} {19} {20}",
                    N, n, d.m, d.C, d.Ssum, d.D, q, d.Amix, d.Bprod,
                    X.ToString("R"), fourSDD.ToString("R"), fourSDDn.ToString("R"),
                    ratio.ToString("R"), wallOK ? 1 : 0,
                    d.B, d.T1, d.T0, d.D0, d.ties, d.W, d.maxgap);
    }

    static string RowHeader()
    {
        return "# N n m C S D q Amix Bprod X fourSDD fourSDDn ratio wallOK B T1 T0 D0 ties W maxgap";
    }

    static void Progress(long every)
    {
        long d = Interlocked.Increment(ref doneCount);
        if ((d % every) == 0)
            lock (lockIO)
                Console.WriteLine("[{0}] done={1} elapsed={2:F1}s",
                    DateTime.Now.ToString("HH:mm:ss"), d, sw.Elapsed.TotalSeconds);
    }

    static void Process(int[] Ns, int threads)
    {
        int count = Ns.Length;
        if (count <= 0) return;
        if (threads > count) threads = count;
        if (threads < 1) threads = 1;
        Thread[] ths = new Thread[threads];
        Exception[] errs = new Exception[threads];
        for (int th = 0; th < threads; th++)
        {
            int id = th;
            ths[th] = new Thread(delegate()
            {
                try
                {
                    int i0 = (int)((long)count * id / threads);
                    int i1 = (int)((long)count * (id + 1) / threads);
                    int[] S = null;
                    for (int i = i0; i < i1; i++)
                    {
                        int N = Ns[i];
                        int n = BuildGGrow(N, ref S);
                        Evaluate(N, S, n, true);
                        Progress(65536L);
                    }
                }
                catch (Exception e) { errs[id] = e; }
            });
            ths[th].Start();
        }
        foreach (Thread t in ths) t.Join();
        for (int th = 0; th < threads; th++) if (errs[th] != null) throw errs[th];
    }

    static long Gcd(long a, long b) { while (b != 0) { long t = a % b; a = b; b = t; } return a; }

    static List<int> BuildSamples()
    {
        var set = new HashSet<int>();
        var list = new List<int>();
        Action<int> add = delegate(int N)
        {
            if ((N & 1) == 0 && N >= 4 && N <= maxN - 2 && set.Add(N)) list.Add(N);
        };

        // 1. exhaustive even N in [2^16, 2^20)
        for (int N = 65536; N < 1048576; N += 2) add(N);

        // 2. dense stride [2^20, 2^24), step 1024 even (value step 2048)
        for (int N = 1048576; N < 16777216; N += 2048) add(N);

        // 3. log-stride octaves k=24..30, 256 per octave (step value 2^(k-8))
        for (int k = 24; k <= 30; k++)
        {
            int lo = 1 << k;
            int step = 1 << (k - 8);
            for (int j = 0; j < 256; j++) add(lo + j * step);
        }

        // 4. LCG 800 samples over [2^16, 2^31-2], even lo, seed 12345
        {
            int lo = 65536, hi = maxN - 1;
            int M = (hi - lo) / 2 + 1;
            const long A = 2654435761L;
            long C = 12345L * 2L + 1L;
            long Am = A % M;
            Console.WriteLine("lcg: lo={0} hi={1} M={2} A%M={3} gcd={4}",
                lo, hi, M, Am, Gcd(Am, M));
            for (int j = 0; j < 800; j++)
            {
                long pos = ((Am * (long)j + C) % M + M) % M;
                add(lo + 2 * (int)pos);
            }
        }

        // 5. tight Ns (even only) from h23scan
        int[] tight = new int[]
        {
            10166020, 10210108, 10908124, 10956156, 10790050,
            11572864, 13407872, 17077888, 33378502, 34379392, 66608798,
            94148224, 99653248, 172791424, 404002432, 585668224,
            1455462016, 1698469504, 10000000
        };
        foreach (int N in tight) add(N);

        // 6. special: 2^k, 2^k+-2 (k=16..30), 2^31-2, 2^31-4
        for (int k = 16; k <= 30; k++)
        {
            int v = 1 << k;
            add(v);
            if (v - 2 > 0) add(v - 2);
            if (v + 2 <= maxN - 2) add(v + 2);
        }
        add(maxN - 1);        // 2^31-2
        add(maxN - 3);        // 2^31-4

        list.Sort();
        Console.WriteLine("sample list: {0} Ns (deduped), range [{1},{2}]",
            list.Count, list[0], list[list.Count - 1]);
        return list;
    }

    static void DumpCert(int N)
    {
        try
        {
            string path = outPrefix + ".viol." + N + ".cert.txt";
            int[] S = null;
            int n = BuildGGrow(N, ref S);
            Desk d = new Desk();
            DeskStats(S, n, ref d);
            int q; long num = FourSDDNum(d, out q);
            long qq = (long)q * q;
            double fourSDD = num / (double)qq;
            double X = 2.0 * d.Amix / q - 4.0 * d.Bprod / qq;
            using (StreamWriter w = new StreamWriter(path))
            {
                w.WriteLine("# cotscan VIOLATION certificate for L-goldbach-hpe18v-peaks (4*SDD wall)");
                w.WriteLine("N {0}", N);
                w.WriteLine("n {0} m {1} mv {2} C {3} S {4}", d.n, d.m, d.mv, d.C, d.Ssum);
                w.WriteLine("B {0} T1 {1} T0 {2} D0 {3} ties {4} W {5}", d.B, d.T1, d.T0, d.D0, d.ties, d.W);
                w.WriteLine("D {0} q {1} maxgap {2}", d.D, q, d.maxgap);
                w.WriteLine("Amix {0} Bprod {1}", d.Amix, d.Bprod);
                w.WriteLine("X {0}", X.ToString("R"));
                w.WriteLine("4SDD_num {0} q2 {1} 4SDD {2} 4SDD_n {3}", num, qq, fourSDD.ToString("R"), (fourSDD / d.n).ToString("R"));
                w.WriteLine("ratio |4SDD|/(0.348n) {0}", (Math.Abs(fourSDD) / (0.348 * d.n)).ToString("R"));
                w.WriteLine("wall -0.348n = {0}", (-0.348 * d.n).ToString("R"));
                w.WriteLine("# d_i = g_i - g_{i-1} (i=2..n-1), then G set");
                w.WriteLine("d");
                int prev = S[1] - S[0];
                for (int j = 0; j < n - 2; j++)
                {
                    int gcur = S[j + 2] - S[j + 1];
                    w.Write("{0} ", gcur - prev);
                    prev = gcur;
                    if ((j & 31) == 31) w.WriteLine();
                }
                if ((n - 2 & 31) != 0) w.WriteLine();
                w.WriteLine("G");
                for (int i = 0; i < n; i++)
                {
                    w.Write("{0} ", S[i]);
                    if ((i & 31) == 31) w.WriteLine();
                }
                if ((n & 31) != 0) w.WriteLine();
            }
            lock (lockIO) Console.WriteLine("CERT {0}", path);
        }
        catch (Exception e)
        {
            lock (lockIO) Console.WriteLine("cert dump failed: " + e.GetType().Name + ": " + e.Message);
        }
    }

    static void VerifyAnchor()
    {
        int N = 1048576; // 2^20
        int[] S = null;
        int n = BuildGGrow(N, ref S);
        Desk d = new Desk();
        DeskStats(S, n, ref d);
        int q; long num = FourSDDNum(d, out q);
        long qq = (long)q * q;
        double fourSDD = num / (double)qq;
        double X = 2.0 * d.Amix / q - 4.0 * d.Bprod / qq;
        Console.WriteLine("verify N=2^20:");
        Console.WriteLine("  n={0} (expect 8478) m={1} C={2}", n, d.m, d.C);
        Console.WriteLine("  S={0} (expect -2931) B={1} T1={2} T0={3} ties={4} W={5} (expect 245)",
            d.Ssum, d.B, d.T1, d.T0, d.ties, d.W);
        Console.WriteLine("  D={0} (expect 930) q={1} (expect 1861) maxgap={2}", d.D, q, d.maxgap);
        Console.WriteLine("  Amix={0} Bprod={1}", d.Amix, d.Bprod);
        Console.WriteLine("  X={0} (expect -940.07)", X.ToString("R"));
        Console.WriteLine("  4SDD_num={0} q2={1} 4SDD={2} (expect -1990.93)", num, qq, fourSDD.ToString("R"));
        Console.WriteLine("  4SDD_n={0} (expect -0.23483)", (fourSDD / n).ToString("R"));
        Console.WriteLine("  ratio={0} (expect 0.6748) margin={1} (expect 1.482)",
            (Math.Abs(fourSDD) / (0.348 * n)).ToString("R"),
            (0.348 * n / Math.Abs(fourSDD)).ToString("R"));

        // direct D_q double cross-check
        double direct = 0.0;
        int nd = n - 2;
        int pv = S[1] - S[0];
        int dprev2 = 0;
        for (int j = 0; j < nd; j++)
        {
            int gcur = S[j + 2] - S[j + 1];
            int dj = gcur - pv;
            pv = gcur;
            double Dqdj = (dj > 0 ? 0.5 : (dj < 0 ? -0.5 : 0.0)) - dj / (double)q;
            if (j >= 1)
            {
                double Dqdp = (dprev2 > 0 ? 0.5 : (dprev2 < 0 ? -0.5 : 0.0)) - dprev2 / (double)q;
                direct += 4.0 * Dqdj * Dqdp;
            }
            dprev2 = dj;
        }
        Console.WriteLine("  direct 4*SDD (D_q double) = {0}  diff vs exact = {1}",
            direct.ToString("R"), (direct - fourSDD).ToString("R"));
        Console.WriteLine("  S - 4*SDD - X = {0} (expect 0)", (d.Ssum - fourSDD - X).ToString("R"));
    }

    static void Main(string[] args)
    {
        if (args.Length < 1) { Console.WriteLine("usage: cotscan.exe <verify|cot>"); return; }
        string mode = args[0];
        try
        {
            if (mode == "verify")
            {
                maxN = 1048576;
                sw = Stopwatch.StartNew();
                BuildSieve(maxN);
                BuildPrimes(maxN / 2 + 1);
                Console.WriteLine("setup sieve+primes elapsed={0:F2}s primes={1}",
                    sw.Elapsed.TotalSeconds, primes.Length);
                VerifyAnchor();
            }
            else if (mode == "cot")
            {
                int threads = args.Length > 1 ? int.Parse(args[1]) : 2;
                if (threads > 2) threads = 2;   // protect the GUI
                outPrefix = args.Length > 2 ? args[2] : "cotscan";
                maxN = int.MaxValue;            // 2^31 - 1
                sw = Stopwatch.StartNew();
                long tS = sw.ElapsedMilliseconds;
                BuildSieve(maxN);
                long tP = sw.ElapsedMilliseconds;
                BuildPrimes(maxN / 2 + 1);
                Console.WriteLine("setup: maxN={0} sieve={1:F2}s primes={2} list={3:F2}s",
                    maxN, (tP - tS) / 1000.0, primes.Length, (sw.ElapsedMilliseconds - tP) / 1000.0);

                // quick anchor sanity at 2^20 before the big run
                int[] aS = null;
                int aN = BuildGGrow(1048576, ref aS);
                Desk ad = new Desk();
                DeskStats(aS, aN, ref ad);
                int aq; long anum = FourSDDNum(ad, out aq);
                double a4 = anum / (double)((long)aq * aq);
                Console.WriteLine("anchor 2^20 sanity: n={0} S={1} D={2} q={3} 4SDD={4}",
                    aN, ad.Ssum, ad.D, aq, a4.ToString("R"));

                List<int> ns = BuildSamples();
                int[] Ns = ns.ToArray();
                long t0 = sw.ElapsedMilliseconds;
                using (StreamWriter r = new StreamWriter(outPrefix + ".rows.txt"))
                {
                    rows = r;
                    r.WriteLine(RowHeader());
                    Process(Ns, threads);
                }
                Console.WriteLine("scan done, {0} Ns, elapsed={1:F2}s",
                    Ns.Length, (sw.ElapsedMilliseconds - t0) / 1000.0);

                lock (lockG)
                {
                    Console.WriteLine("===== SUMMARY =====");
                    Console.WriteLine("count={0} violations={1}", gCount, gViol);
                    Console.WriteLine("min 4SDD_n = {0} @ N={1}", gMinFourSDDn.ToString("R"), gArgMinFourSDDn);
                    Console.WriteLine("max ratio (tightest) = {0} @ N={1}  (margin/headroom = {2})",
                        gMaxRatio.ToString("R"), gArgMaxRatio, (1.0 / gMaxRatio).ToString("R"));
                }
                foreach (int vN in gViolN) DumpCert(vN);
                Console.WriteLine("TOTAL elapsed {0:F2}s", sw.Elapsed.TotalSeconds);
            }
            else
            {
                Console.WriteLine("unknown mode " + mode);
            }
        }
        catch (Exception e)
        {
            Console.WriteLine("ERROR: " + e.GetType().Name + ": " + e.Message);
            Console.WriteLine(e.StackTrace);
        }
    }
}
