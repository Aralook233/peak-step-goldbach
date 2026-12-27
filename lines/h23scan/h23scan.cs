// h23scan.cs -- H2.3 / H2.4 numerical evidence sweep for L-goldbach-hpe18v-peaks.
// Work dir: F:\GoldBach\hpe_work\h23scan. Compile:
//   C:\Windows\Microsoft.NET\Framework64\v4.0.30319\csc.exe /nologo /optimize+ /platform:x64 /out:h23scan.exe h23scan.cs
//
// Desk convention (verified against newtool/hpe-epsilon/hpe_epsilon.py
// desk_stats / g_full_big, dfpeak.py gap_stats, and t5scan.cs G construction):
//   G(N) = sorted {p in [3,N-3] : p prime and N-p prime}  (full antipodal set)
//   n = |G|; g_i = s_{i+1}-s_i (i=1..n-1); d_i = g_i - g_{i-1} (i=2..n-1);
//   A = sign(d);  m = #(A_i=+1,A_{i+1}=-1) peaks; mv = # valleys; C = m+mv;
//   S = sum_i A_i*A_{i+1};  B = A_first - A_last;  D0 = #(A_i=0 or A_{i+1}=0);
//   T1 = #(A_i=+1,A_{i+1}=0) + #(A_i=0,A_{i+1}=-1);  T0 = #(0,0);
//   ties = #(A=0);  W = 3 - B + 2*T1 + T0;  D = max|d|;  maxgap = max g;
//   E_N = S + (n-3)/3.
//
// H2.3 walls (exact integer form, no floating point):
//   U: E_N >= -(4n/15 + 1 + W)  <=>  5S + 3n + 5W >= 0
//   L: E_N <=  8n/15 - 1 - W    <=>  5S -  n + 5W <= 0  <=>  n - 5S - 5W >= 0
// Thm 4 (per-N equivalence check):  5m <= 2n <=> 5S+3n+5W >= 0 ;
//                                   5m >=  n <=> n-5S-5W  >= 0
// H2.4 check: D/(lnN * lnlnN)^2  vs  D/ln^2 N   (drift of the loglog^2 law)
//
// modes:
//   check    maxN lo count [seed]     fast G vs byte-sieve reference
//   checkbig maxN count seed          IsPrimeBit vs Miller-Rabin + pi() anchors
//   deskcsv  maxN lo hi threads out   row-exact desk stats (compare small_desk.jsonl)
//   anchors  maxN prefix              fixed anchor Ns (compare hpe_epsilon.py)
//   exhaust  maxN lo hi threads prefix
//   stride   maxN lo hi step threads prefix
//   lcg      maxN lo hi count seed threads prefix
//   special  maxN threads prefix
//   big      maxN threads prefix      stride(2^17) + 2x lcg + special in one process
using System;
using System.IO;
using System.Threading;
using System.Collections.Generic;
using System.Diagnostics;

class H23Scan
{
    static uint[] P;            // bit i <-> 2i+1 prime
    static int[] primes;        // odd primes >= 3 ascending
    static int maxN;
    static object lockIO = new object();
    static object lockVio = new object();
    static string outPrefix = "";
    static Stopwatch sw;
    static long doneCount;
    static List<ViolRec> viols = new List<ViolRec>();

    struct Desk
    {
        public int n, m, mv, C, Ssum, B, D0, T1, T0, ties, W, D, maxgap;
        public long gapSum;
    }

    struct ViolRec
    {
        public int N, kind, n, m, mv, C, Ssum, B, D0, T1, T0, ties, W, D, maxgap;
        public long gapSum, du, dl, slackU, slackL;
        public bool eqA, eqB;
    }

    class ChunkAcc
    {
        public int nbins;
        public long[] count, sumN, minSlackU, minSlackL;
        public double[] sumEN, minEN, maxEN, maxDll2, maxDl2;
        public int[] argMinEN, argMaxEN, argMinSlackU, argMinSlackL;
        public int[] argMaxD, argMaxDll2, argMaxDl2, argMaxMaxgap;
        public int[] maxD, maxMaxgap;
        public ChunkAcc(int nb)
        {
            nbins = nb;
            count = new long[nb]; sumN = new long[nb];
            sumEN = new double[nb]; minEN = new double[nb]; maxEN = new double[nb];
            minSlackU = new long[nb]; minSlackL = new long[nb];
            maxDll2 = new double[nb]; maxDl2 = new double[nb];
            argMinEN = new int[nb]; argMaxEN = new int[nb];
            argMinSlackU = new int[nb]; argMinSlackL = new int[nb];
            argMaxD = new int[nb]; argMaxDll2 = new int[nb];
            argMaxDl2 = new int[nb]; argMaxMaxgap = new int[nb];
            maxD = new int[nb]; maxMaxgap = new int[nb];
            for (int i = 0; i < nb; i++)
            {
                minEN[i] = double.MaxValue; maxEN[i] = double.MinValue;
                minSlackU[i] = long.MaxValue; minSlackL[i] = long.MaxValue;
            }
        }
        public void Record(int b, int N, Desk d, double ENn, double Dll2, double Dl2,
                           long slackU, long slackL)
        {
            if (b < 0 || b >= nbins) return;
            count[b]++; sumN[b] += d.n; sumEN[b] += ENn;
            if (ENn < minEN[b]) { minEN[b] = ENn; argMinEN[b] = N; }
            if (ENn > maxEN[b]) { maxEN[b] = ENn; argMaxEN[b] = N; }
            if (slackU < minSlackU[b]) { minSlackU[b] = slackU; argMinSlackU[b] = N; }
            if (slackL < minSlackL[b]) { minSlackL[b] = slackL; argMinSlackL[b] = N; }
            if (d.D > maxD[b]) { maxD[b] = d.D; argMaxD[b] = N; }
            if (Dll2 > maxDll2[b]) { maxDll2[b] = Dll2; argMaxDll2[b] = N; }
            if (Dl2 > maxDl2[b]) { maxDl2[b] = Dl2; argMaxDl2[b] = N; }
            if (d.maxgap > maxMaxgap[b]) { maxMaxgap[b] = d.maxgap; argMaxMaxgap[b] = N; }
        }
        public void Merge(ChunkAcc a)
        {
            for (int i = 0; i < nbins; i++)
            {
                if (a.count[i] == 0) continue;
                count[i] += a.count[i]; sumN[i] += a.sumN[i]; sumEN[i] += a.sumEN[i];
                if (a.minEN[i] < minEN[i]) { minEN[i] = a.minEN[i]; argMinEN[i] = a.argMinEN[i]; }
                if (a.maxEN[i] > maxEN[i]) { maxEN[i] = a.maxEN[i]; argMaxEN[i] = a.argMaxEN[i]; }
                if (a.minSlackU[i] < minSlackU[i]) { minSlackU[i] = a.minSlackU[i]; argMinSlackU[i] = a.argMinSlackU[i]; }
                if (a.minSlackL[i] < minSlackL[i]) { minSlackL[i] = a.minSlackL[i]; argMinSlackL[i] = a.argMinSlackL[i]; }
                if (a.maxD[i] > maxD[i]) { maxD[i] = a.maxD[i]; argMaxD[i] = a.argMaxD[i]; }
                if (a.maxDll2[i] > maxDll2[i]) { maxDll2[i] = a.maxDll2[i]; argMaxDll2[i] = a.argMaxDll2[i]; }
                if (a.maxDl2[i] > maxDl2[i]) { maxDl2[i] = a.maxDl2[i]; argMaxDl2[i] = a.argMaxDl2[i]; }
                if (a.maxMaxgap[i] > maxMaxgap[i]) { maxMaxgap[i] = a.maxMaxgap[i]; argMaxMaxgap[i] = a.argMaxMaxgap[i]; }
            }
        }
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

    // Fixed-buffer G build (small maxN): needs S.Length >= 2*pi(N/2)+2.
    static int BuildGBuf(int N, int[] S)
    {
        int endIdx = LowerBound(primes, N / 2 + 1);
        int h = 0;
        for (int i = 0; i < endIdx; i++)
        {
            int p = primes[i];
            int q = N - p;
            int qi = q >> 1;
            if ((P[qi >> 5] & (1u << (qi & 31))) != 0) S[h++] = p;
        }
        int mid = (h > 0 && S[h - 1] * 2 == N) ? 1 : 0;
        int lowCount = h - mid;
        for (int i = 0; i < lowCount; i++) S[h + i] = N - S[lowCount - 1 - i];
        return 2 * lowCount + mid;
    }

    // Growing-buffer G build (big N): S grows on demand, reused across Ns.
    // Must fit the mirrored half too: total = 2h - mid <= 2h - 1 slots.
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

    // Desk stats over the full sorted set S[0..n-1]. Requires n >= 5.
    static void DeskStats(int[] S, int n, ref Desk d)
    {
        int nd = n - 2;                      // # d-values = # A-values
        long gapSum = 0;
        int maxgap = 0;
        int prev = S[1] - S[0];
        maxgap = prev; gapSum = prev;
        int Aprev = 0, Afirst = 0, Alast = 0;
        int m = 0, mv = 0, D0 = 0, T1 = 0, T0 = 0, ties = 0, D = 0;
        long Ssum = 0;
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
            }
            Aprev = a;
            Alast = a;
        }
        int B = Afirst - Alast;
        d.n = n; d.m = m; d.mv = mv; d.C = m + mv;
        d.Ssum = (int)Ssum; d.B = B; d.D0 = D0; d.T1 = T1; d.T0 = T0;
        d.ties = ties; d.W = 3 - B + 2 * T1 + T0; d.D = D;
        d.maxgap = maxgap; d.gapSum = gapSum;
    }

    static void RecordViolation(int N, int kind, Desk d, long du, long dl,
                                long slackU, long slackL, bool eqA, bool eqB)
    {
        ViolRec v = new ViolRec();
        v.N = N; v.kind = kind;
        v.n = d.n; v.m = d.m; v.mv = d.mv; v.C = d.C; v.Ssum = d.Ssum;
        v.B = d.B; v.D0 = d.D0; v.T1 = d.T1; v.T0 = d.T0; v.ties = d.ties;
        v.W = d.W; v.D = d.D; v.maxgap = d.maxgap; v.gapSum = d.gapSum;
        v.du = du; v.dl = dl; v.slackU = slackU; v.slackL = slackL;
        v.eqA = eqA; v.eqB = eqB;
        lock (lockVio) viols.Add(v);
    }

    // Evaluate N (S = built set, n = |S|); records chunk stats + row; returns violations.
    static void EvalDesk(int N, int[] S, int n, ChunkAcc acc, int bin,
                         StreamWriter rows, bool writeRows)
    {
        Desk d = new Desk();
        DeskStats(S, n, ref d);
        long du = 2L * n - 5L * d.m;
        long dl = 5L * d.m - n;
        long slackU = 5L * d.Ssum + 3L * n + 5L * d.W;
        long slackL = (long)n - 5L * d.Ssum - 5L * d.W;
        bool eqA = (du >= 0) == (slackU >= 0);
        bool eqB = (dl >= 0) == (slackL >= 0);
        if (!eqA || !eqB) RecordViolation(N, 5, d, du, dl, slackU, slackL, eqA, eqB);
        if (du < 0) RecordViolation(N, 1, d, du, dl, slackU, slackL, eqA, eqB);
        if (dl < 0) RecordViolation(N, 2, d, du, dl, slackU, slackL, eqA, eqB);
        if (slackU < 0) RecordViolation(N, 3, d, du, dl, slackU, slackL, eqA, eqB);
        if (slackL < 0) RecordViolation(N, 4, d, du, dl, slackU, slackL, eqA, eqB);
        double ln = Math.Log(N), ll = Math.Log(ln);
        double meangap = d.gapSum / (double)(n - 1);
        double ENn = (3.0 * d.Ssum + n - 3) / (3.0 * n);
        double Dll2 = d.D / (ln * ll * ln * ll);
        double Dl2 = d.D / (ln * ln);
        if (acc != null) acc.Record(bin, N, d, ENn, Dll2, Dl2, slackU, slackL);
        if (rows != null && writeRows)
            lock (rows)
                rows.WriteLine("{0} {1} {2} {3} {4} {5} {6} {7} {8} {9} {10} {11} {12} {13} {14} {15} {16} {17} {18} {19}",
                    N, n, d.m, d.mv, d.C, d.Ssum, d.B, d.T1, d.T0, d.D0, d.ties,
                    d.W, d.D, d.maxgap, meangap.ToString("R"), ENn.ToString("R"),
                    Dll2.ToString("R"), Dl2.ToString("R"), slackU, slackL);
    }

    static void Progress(long every)
    {
        long d = Interlocked.Increment(ref doneCount);
        if ((d % every) == 0)
            lock (lockIO)
                Console.WriteLine("[{0}] done={1} elapsed={2:F1}s",
                    DateTime.Now.ToString("HH:mm:ss"), d, sw.Elapsed.TotalSeconds);
    }

    static string RowHeader()
    {
        return "# N n m mv C S B T1 T0 D0 ties W D maxgap meangap ENn Dll2 Dl2 slackU slackL";
    }

    static void WriteChunks(ChunkAcc g, string prefix, string binName)
    {
        using (StreamWriter w = new StreamWriter(prefix + ".chunks.txt"))
        {
            w.WriteLine("# bin count sumN meanEN minEN argMinEN maxEN argMaxEN minSlackU argMinSlackU minSlackL argMinSlackL maxD argMaxD maxDll2 argMaxDll2 maxDl2 argMaxDl2 maxMaxgap argMaxMaxgap");
            for (int b = 0; b < g.nbins; b++)
            {
                if (g.count[b] == 0) continue;
                w.WriteLine("{0} {1} {2} {3} {4} {5} {6} {7} {8} {9} {10} {11} {12} {13} {14} {15} {16} {17} {18} {19}",
                    b, g.count[b], g.sumN[b], (g.sumEN[b] / g.count[b]).ToString("R"),
                    g.minEN[b].ToString("R"), g.argMinEN[b],
                    g.maxEN[b].ToString("R"), g.argMaxEN[b],
                    g.minSlackU[b], g.argMinSlackU[b],
                    g.minSlackL[b], g.argMinSlackL[b],
                    g.maxD[b], g.argMaxD[b],
                    g.maxDll2[b].ToString("R"), g.argMaxDll2[b],
                    g.maxDl2[b].ToString("R"), g.argMaxDl2[b],
                    g.maxMaxgap[b], g.argMaxMaxgap[b]);
            }
        }
        Console.WriteLine("chunk summary written: {0}.chunks.txt ({1} bins: {2})",
            prefix, g.nbins, binName);
    }

    static void FlushViols(string prefix)
    {
        lock (lockVio)
        {
            using (StreamWriter w = new StreamWriter(prefix + ".viols.txt"))
            {
                w.WriteLine("# h23scan violations: kind 1=5m>2n 2=5m<n 3=H2.3U(5S+3n+5W<0) 4=H2.3L(n-5S-5W<0) 5=Thm4-mismatch");
                w.WriteLine("# kind N n m mv C S B T1 T0 D0 ties W D maxgap du dl slackU slackL eqA eqB");
                foreach (ViolRec v in viols)
                    w.WriteLine("{0} {1} {2} {3} {4} {5} {6} {7} {8} {9} {10} {11} {12} {13} {14} {15} {16} {17} {18} {19} {20}",
                        v.kind, v.N, v.n, v.m, v.mv, v.C, v.Ssum, v.B, v.T1, v.T0,
                        v.D0, v.ties, v.W, v.D, v.maxgap, v.du, v.dl, v.slackU,
                        v.slackL, v.eqA, v.eqB);
            }
            int certs = 0;
            foreach (ViolRec v in viols)
            {
                if (certs >= 20) break;
                DumpCert(v, prefix);
                certs++;
            }
            Console.WriteLine("violations: {0} (kinds: {1}) -> {2}.viols.txt",
                viols.Count, DescribeViols(), prefix);
        }
    }

    static string DescribeViols()
    {
        int k1 = 0, k2 = 0, k3 = 0, k4 = 0, k5 = 0;
        foreach (ViolRec v in viols)
        {
            if (v.kind == 1) k1++; else if (v.kind == 2) k2++;
            else if (v.kind == 3) k3++; else if (v.kind == 4) k4++; else k5++;
        }
        return string.Format("deskU={0} deskL={1} H23U={2} H23L={3} Thm4={4}", k1, k2, k3, k4, k5);
    }

    static void DumpCert(ViolRec v, string prefix)
    {
        try
        {
            string path = prefix + ".viol." + v.N + ".cert.txt";
            int need = 2 * LowerBound(primes, v.N / 2 + 1) + 8;
            int[] S = new int[need];
            int n = BuildGBuf(v.N, S);
            using (StreamWriter w = new StreamWriter(path))
            {
                w.WriteLine("# h23scan violation certificate for L-goldbach-hpe18v-peaks (H2.3/H2.4 sweep)");
                w.WriteLine("N {0}", v.N);
                w.WriteLine("kind {0}", v.kind);
                w.WriteLine("n {0} m {1} mv {2} C {3} S {4}", v.n, v.m, v.mv, v.C, v.Ssum);
                w.WriteLine("B {0} T1 {1} T0 {2} D0 {3} ties {4} W {5}", v.B, v.T1, v.T0, v.D0, v.ties, v.W);
                w.WriteLine("D {0} maxgap {1} gapsum {2}", v.D, v.maxgap, v.gapSum);
                w.WriteLine("du 2n-5m {0}  dl 5m-n {1}", v.du, v.dl);
                w.WriteLine("slackU 5S+3n+5W {0}  slackL n-5S-5W {1}", v.slackU, v.slackL);
                w.WriteLine("Thm4eqA {0} Thm4eqB {1}", v.eqA, v.eqB);
                w.WriteLine("EN {0}  EN/n {1}", (v.Ssum + (v.n - 3) / 3.0).ToString("R"),
                    ((3.0 * v.Ssum + v.n - 3) / (3.0 * v.n)).ToString("R"));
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
            lock (lockIO) Console.WriteLine("CERT {0} (N={1} kind={2})", path, v.N, v.kind);
        }
        catch (Exception e)
        {
            lock (lockIO) Console.WriteLine("cert dump failed: " + e.GetType().Name + ": " + e.Message);
        }
    }

    static bool setupDone = false;

    static void Setup(int mN, string prefix)
    {
        outPrefix = prefix;
        if (setupDone) { Console.WriteLine("setup: reused (maxN={0})", maxN); return; }
        maxN = mN;
        sw = Stopwatch.StartNew();
        long tS = sw.ElapsedMilliseconds;
        BuildSieve(maxN);
        long tP = sw.ElapsedMilliseconds;
        BuildPrimes(maxN / 2 + 1);
        setupDone = true;
        Console.WriteLine("setup: maxN={0} sieve={1:F2}s primes={2} list={3:F2}s",
            maxN, (tP - tS) / 1000.0, primes.Length, (sw.ElapsedMilliseconds - tP) / 1000.0);
    }

    static void RunSplit(int count, int threads, Func<int, int, int, object[]> worker)
    {
        if (count <= 0) { Console.WriteLine("empty range"); return; }
        if (threads > count) threads = count;
        if (threads < 1) threads = 1;
        ChunkAcc[] accs = new ChunkAcc[threads];
        Exception[] errs = new Exception[threads];
        Thread[] ths = new Thread[threads];
        for (int th = 0; th < threads; th++)
        {
            int id = th;
            ths[th] = new Thread(delegate()
            {
                try
                {
                    int i0 = (int)((long)count * id / threads);
                    int i1 = (int)((long)count * (id + 1) / threads);
                    object[] res = worker(id, i0, i1);
                    accs[id] = (ChunkAcc)res[0];
                }
                catch (Exception e) { errs[id] = e; }
            });
            ths[th].Start();
        }
        foreach (Thread tt in ths) tt.Join();
        for (int th = 0; th < threads; th++) if (errs[th] != null) throw errs[th];
        ChunkAcc g = accs[0];
        for (int th = 1; th < threads; th++) if (accs[th] != null) g.Merge(accs[th]);
        WriteChunks(g, outPrefix, "see mode");
    }

    // ---------------- modes ----------------

    static void RunCheck(int mN, int lo, int count, int seed)
    {
        // Reference: byte sieve + full loop (exactly as t5scan.cs check mode).
        byte[] isp = new byte[mN + 1];
        for (int i = 0; i <= mN; i++) isp[i] = 1;
        isp[0] = 0; if (mN >= 1) isp[1] = 0;
        for (int i = 2; (long)i * i <= mN; i++)
            if (isp[i] != 0)
                for (long j = (long)i * i; j <= mN; j += i) isp[(int)j] = 0;
        List<int> pl = new List<int>();
        for (int i = 3; i <= mN; i += 2) if (isp[i] != 0) pl.Add(i);
        int[] refPrimes = pl.ToArray();

        maxN = mN;
        BuildSieve(mN);
        BuildPrimes(mN);

        int mismatches = 0, total = 0;
        int bufCap = 2 * LowerBound(primes, mN / 2 + 1) + 8;
        int[] S = new int[bufCap];
        int[] Sref = new int[bufCap];

        ulong rs = (ulong)seed * 2862933555777941757UL + 88172645463325252UL;
        if (rs == 0) rs = 88172645463325252UL;
        for (int it = 0; it < count; it++)
        {
            int N;
            if (it < count / 2) N = lo + 2 * it;
            else N = lo + 2 * (int)(Rand(ref rs) % (ulong)(mN / 2 - lo / 2));
            int h = 0;
            for (int i = 0; i < refPrimes.Length; i++)
            {
                int p = refPrimes[i];
                if (p * 2 > N) break;
                if (isp[N - p] != 0) Sref[h++] = p;
            }
            int mid = (h > 0 && Sref[h - 1] * 2 == N) ? 1 : 0;
            int lc = h - mid;
            for (int i = 0; i < lc; i++) Sref[h + i] = N - Sref[lc - 1 - i];
            int nref = 2 * lc + mid;

            int n = BuildGBuf(N, S);
            total++;
            bool ok = n == nref;
            if (ok)
                for (int i = 0; i < n; i++) if (S[i] != Sref[i]) { ok = false; break; }
            if (!ok)
            {
                mismatches++;
                Console.WriteLine("CHECK MISMATCH N={0} fast={1} ref={2}", N, n, nref);
                if (mismatches > 5) break;
            }
        }
        Console.WriteLine("check: {0} Ns compared, mismatches={1} -> {2}",
            total, mismatches, mismatches == 0 ? "OK" : "FAIL");
    }

    static bool MillerRabin(uint n)
    {
        if (n < 2) return false;
        if (n == 2 || n == 3 || n == 5 || n == 7) return true;
        if ((n & 1) == 0) return false;
        uint d = n - 1; int s = 0;
        while ((d & 1) == 0) { d >>= 1; s++; }
        uint[] bases = new uint[] { 2, 7, 61 };
        for (int bi = 0; bi < bases.Length; bi++)
        {
            uint a = bases[bi];
            if (a % n == 0) continue;
            ulong x = 1, b = a % n, dd = d;
            while (dd > 0)
            {
                if ((dd & 1) == 1) x = (x * b) % n;
                b = (b * b) % n;
                dd >>= 1;
            }
            if (x == 1 || x == n - 1) continue;
            bool composite = true;
            for (int r = 1; r < s; r++)
            {
                x = (x * x) % n;
                if (x == n - 1) { composite = false; break; }
            }
            if (composite) return false;
        }
        return true;
    }

    static void RunCheckBig(int mN, int count, int seed)
    {
        maxN = mN;
        sw = Stopwatch.StartNew();
        long tS = sw.ElapsedMilliseconds;
        BuildSieve(mN);
        long tP = sw.ElapsedMilliseconds;
        BuildPrimes(mN / 2 + 1);
        Console.WriteLine("checkbig setup: sieve={0:F2}s primes={1} list={2:F2}s",
            (tP - tS) / 1000.0, primes.Length, (sw.ElapsedMilliseconds - tP) / 1000.0);
        // pi anchors (primes[] holds odd primes only, i.e. excludes 2)
        long expectedPiHalf = 54400027L;    // pi(2^30) - 1 (odd primes <= 2^30)
        long expectedPiFull = 105097565L;   // pi(2^31 - 1) = pi(2147483647)
        bool ok1 = primes.Length == expectedPiHalf;
        long cntFull = 0;
        for (long i = 0; i < ((long)mN >> 1) + 1; i++)
            if ((P[i >> 5] & (1u << (int)(i & 31))) != 0) cntFull++;
        cntFull += 1; // the prime 2
        bool ok2 = cntFull == expectedPiFull;
        Console.WriteLine("checkbig: pi({0})={1} expected {2} -> {3} ; pi({4}/2)={5} expected {6} -> {7}",
            mN, cntFull, expectedPiFull, ok2 ? "OK" : "FAIL",
            mN, primes.Length, expectedPiHalf, ok1 ? "OK" : "FAIL");
        // Miller-Rabin spot check
        ulong rs = (ulong)seed * 2862933555777941757UL + 88172645463325252UL;
        if (rs == 0) rs = 88172645463325252UL;
        int mism = 0;
        for (int it = 0; it < count; it++)
        {
            uint x = (uint)(3 + 2 * (Rand(ref rs) % ((ulong)((uint)mN - 2) / 2)));
            if (IsPrimeBit((int)x) != MillerRabin(x)) mism++;
        }
        Console.WriteLine("checkbig: {0} random odd x vs Miller-Rabin, mismatches={1} -> {2}",
            count, mism, mism == 0 ? "OK" : "FAIL");
    }

    static void RunDeskCsv(int mN, int lo, int hi, int threads, string outFile)
    {
        Setup(mN, outFile);
        int count = (hi - lo) / 2 + 1;
        Console.WriteLine("deskcsv: N in [{0},{1}] even, count={2} threads={3} -> {4}",
            lo, hi, count, threads, outFile);
        long t0 = sw.ElapsedMilliseconds;
        using (StreamWriter rows = new StreamWriter(outFile))
        {
            rows.WriteLine("# N n m mv C S B T1 T0 D0 ties W D maxgap meangap");
            RunSplit(count, threads, delegate(int id, int i0, int i1)
            {
                ChunkAcc acc = new ChunkAcc(1);
                int[] S = null;
                for (int idx = i0; idx < i1; idx++)
                {
                    int N = lo + 2 * idx;
                    int need = 2 * LowerBound(primes, N / 2 + 1) + 8;
                    if (S == null || S.Length < need) S = new int[need];
                    int n = BuildGBuf(N, S);
                    if (n < 5) continue;
                    Desk d = new Desk();
                    DeskStats(S, n, ref d);
                    double meangap = d.gapSum / (double)(n - 1);
                    lock (rows)
                        rows.WriteLine("{0} {1} {2} {3} {4} {5} {6} {7} {8} {9} {10} {11} {12} {13} {14}",
                            N, n, d.m, d.mv, d.C, d.Ssum, d.B, d.T1, d.T0, d.D0,
                            d.ties, d.W, d.D, d.maxgap, meangap.ToString("R"));
                    acc.Record(0, N, d, (3.0 * d.Ssum + n - 3) / (3.0 * n), 0.0, 0.0, 0, 0);
                    Progress(262144L);
                }
                return new object[] { acc };
            });
        }
        Console.WriteLine("deskcsv done, elapsed={0:F2}s", (sw.ElapsedMilliseconds - t0) / 1000.0);
    }

    static int[] AnchorNs()
    {
        int[] a = new int[]
        {
            65536, 131072, 262144, 524288, 1048576, 2097152, 4194304, 8388608,
            100000, 200000, 30030, 510510, 1000000, 3603600, 5045040, 5542680,
            7207200, 8648640, 9699690, 9979200, 10000000
        };
        Array.Sort(a);
        return a;
    }

    static void RunAnchors(int mN, string prefix)
    {
        Setup(mN, prefix);
        lock (lockVio) viols.Clear();
        int[] ns = AnchorNs();
        using (StreamWriter rows = new StreamWriter(prefix + ".rows.txt"))
        {
            rows.WriteLine(RowHeader());
            foreach (int N in ns)
            {
                int need = 2 * LowerBound(primes, N / 2 + 1) + 8;
                int[] S = new int[need];
                int n = BuildGBuf(N, S);
                if (n < 5) { Console.WriteLine("anchor N={0}: n={1} skipped", N, n); continue; }
                EvalDesk(N, S, n, null, 0, rows, true);
                Console.WriteLine("anchor N={0} done (n={1})", N, n);
            }
        }
        FlushViols(prefix);
    }

    static void RunExhaust(int mN, int lo, int hi, int threads, string prefix)
    {
        Setup(mN, prefix);
        lock (lockVio) viols.Clear();
        int count = (hi - lo) / 2 + 1;
        int nbins = ((hi - lo) >> 17) + 1;
        int binShift = 17;
        Console.WriteLine("exhaust: N in [{0},{1}] even, count={2} threads={3} nbins={4}",
            lo, hi, count, threads, nbins);
        long t0 = sw.ElapsedMilliseconds;
        using (StreamWriter rows = new StreamWriter(prefix + ".rows.txt"))
        {
            rows.WriteLine(RowHeader());
            RunSplit(count, threads, delegate(int id, int i0, int i1)
            {
                ChunkAcc acc = new ChunkAcc(nbins);
                int[] S = null;
                for (int idx = i0; idx < i1; idx++)
                {
                    int N = lo + 2 * idx;
                    int need = 2 * LowerBound(primes, N / 2 + 1) + 8;
                    if (S == null || S.Length < need) S = new int[need];
                    int n = BuildGBuf(N, S);
                    if (n < 5) continue;
                    EvalDesk(N, S, n, acc, (N - lo) >> binShift, rows, true);
                    Progress(131072L);
                }
                return new object[] { acc };
            });
        }
        Console.WriteLine("exhaust done, elapsed={0:F2}s", (sw.ElapsedMilliseconds - t0) / 1000.0);
        FlushViols(prefix);
    }

    static void RunStride(int mN, int lo, int hi, int step, int threads, string prefix)
    {
        Setup(mN, prefix);
        lock (lockVio) viols.Clear();
        int count = ((hi - lo) / (2 * step)) + 1;
        Console.WriteLine("stride: N in [{0},{1}] step={2} (even Ns), count={3} threads={4}",
            lo, hi, step, count, threads);
        long t0 = sw.ElapsedMilliseconds;
        using (StreamWriter rows = new StreamWriter(prefix + ".rows.txt"))
        {
            rows.WriteLine(RowHeader());
            RunSplit(count, threads, delegate(int id, int i0, int i1)
            {
                ChunkAcc acc = new ChunkAcc(8);
                int[] S = null;
                for (int j = i0; j < i1; j++)
                {
                    int N = lo + 2 * step * j;
                    int n = BuildGGrow(N, ref S);
                    if (n < 5) continue;
                    EvalDesk(N, S, n, acc, BitLength(N) - 24, rows, true);
                    Progress(512L);
                }
                return new object[] { acc };
            });
        }
        Console.WriteLine("stride done, elapsed={0:F2}s", (sw.ElapsedMilliseconds - t0) / 1000.0);
        FlushViols(prefix);
    }

    static long Gcd(long a, long b) { while (b != 0) { long t = a % b; a = b; b = t; } return a; }

    static void RunLcg(int mN, int lo, int hi, int count, int seed, int threads, string prefix)
    {
        Setup(mN, prefix);
        lock (lockVio) viols.Clear();
        int M = (hi - lo) / 2 + 1;
        const long A = 2654435761L;
        long C = (long)seed * 2L + 1L;
        long Am = A % M;
        long g = Gcd(Am, M);
        Console.WriteLine("lcg: N in [{0},{1}], count={2} seed={3} M={4} A%M={5} gcd(A%M,M)={6} threads={7}",
            lo, hi, count, seed, M, Am, g, threads);
        if (g != 1) Console.WriteLine("WARNING: LCG not a bijection (gcd={0}); samples may collide", g);
        long t0 = sw.ElapsedMilliseconds;
        using (StreamWriter rows = new StreamWriter(prefix + ".rows.txt"))
        {
            rows.WriteLine(RowHeader());
            RunSplit(count, threads, delegate(int id, int i0, int i1)
            {
                ChunkAcc acc = new ChunkAcc(8);
                int[] S = null;
                for (int j = i0; j < i1; j++)
                {
                    long pos = ((Am * (long)j + C) % M + M) % M;
                    int N = lo + 2 * (int)pos;
                    int n = BuildGGrow(N, ref S);
                    if (n < 5) continue;
                    EvalDesk(N, S, n, acc, BitLength(N) - 24, rows, true);
                    Progress(512L);
                }
                return new object[] { acc };
            });
        }
        Console.WriteLine("lcg done, elapsed={0:F2}s", (sw.ElapsedMilliseconds - t0) / 1000.0);
        FlushViols(prefix);
    }

    static void RunSpecial(int mN, int threads, string prefix)
    {
        Setup(mN, prefix);
        lock (lockVio) viols.Clear();
        List<int> ns = new List<int>();
        for (int k = 24; k <= 30; k++)
        {
            long v = 1L << k;
            ns.Add((int)v);
            if (v - 2 > 0) ns.Add((int)(v - 2));
            if (v + 2 < mN) ns.Add((int)(v + 2));
        }
        ns.Add(int.MaxValue - 1);
        ns.Add(int.MaxValue - 3);
        ns.Sort();
        int count = ns.Count;
        Console.WriteLine("special: {0} N values, threads={1}", count, threads);
        long t0 = sw.ElapsedMilliseconds;
        using (StreamWriter rows = new StreamWriter(prefix + ".rows.txt"))
        {
            rows.WriteLine(RowHeader());
            RunSplit(count, threads, delegate(int id, int i0, int i1)
            {
                ChunkAcc acc = new ChunkAcc(8);
                for (int i = i0; i < i1; i++)
                {
                    int N = ns[i];
                    int[] S = null;
                    int n = BuildGGrow(N, ref S);
                    if (n < 5) continue;
                    EvalDesk(N, S, n, acc, BitLength(N) - 24, rows, true);
                }
                return new object[] { acc };
            });
        }
        Console.WriteLine("special done, elapsed={0:F2}s", (sw.ElapsedMilliseconds - t0) / 1000.0);
        FlushViols(prefix);
    }

    static ulong Rand(ref ulong s) { s ^= s << 13; s ^= s >> 7; s ^= s << 17; return s; }

    static void Main(string[] args)
    {
        if (args.Length < 2) { Console.WriteLine("usage: h23scan.exe <mode> ..."); return; }
        string mode = args[0];
        try
        {
            if (mode == "check")
            {
                int mN = int.Parse(args[1]); int lo = int.Parse(args[2]); int count = int.Parse(args[3]);
                int seed = args.Length > 4 ? int.Parse(args[4]) : 12345;
                RunCheck(mN, lo, count, seed);
            }
            else if (mode == "checkbig")
            {
                int mN = int.Parse(args[1]); int count = int.Parse(args[2]);
                int seed = args.Length > 3 ? int.Parse(args[3]) : 12345;
                RunCheckBig(mN, count, seed);
            }
            else if (mode == "deskcsv")
            {
                int mN = int.Parse(args[1]); int lo = int.Parse(args[2]); int hi = int.Parse(args[3]);
                int th = int.Parse(args[4]); string outFile = args[5];
                RunDeskCsv(mN, lo, hi, th, outFile);
            }
            else if (mode == "anchors")
            {
                int mN = int.Parse(args[1]); string pf = args[2];
                RunAnchors(mN, pf);
            }
            else if (mode == "exhaust")
            {
                int mN = int.Parse(args[1]); int lo = int.Parse(args[2]); int hi = int.Parse(args[3]);
                int th = int.Parse(args[4]); string pf = args[5];
                RunExhaust(mN, lo, hi, th, pf);
            }
            else if (mode == "stride")
            {
                int mN = int.Parse(args[1]); int lo = int.Parse(args[2]); int hi = int.Parse(args[3]);
                int step = int.Parse(args[4]); int th = int.Parse(args[5]); string pf = args[6];
                RunStride(mN, lo, hi, step, th, pf);
            }
            else if (mode == "lcg")
            {
                int mN = int.Parse(args[1]); int lo = int.Parse(args[2]); int hi = int.Parse(args[3]);
                int count = int.Parse(args[4]); int seed = int.Parse(args[5]);
                int th = int.Parse(args[6]); string pf = args[7];
                RunLcg(mN, lo, hi, count, seed, th, pf);
            }
            else if (mode == "special")
            {
                int mN = int.Parse(args[1]); int th = int.Parse(args[2]); string pf = args[3];
                RunSpecial(mN, th, pf);
            }
            else if (mode == "big")
            {
                int mN = int.Parse(args[1]); int th = int.Parse(args[2]); string pf = args[3];
                maxN = mN;
                sw = Stopwatch.StartNew();
                long tS = sw.ElapsedMilliseconds;
                BuildSieve(mN);
                long tP = sw.ElapsedMilliseconds;
                BuildPrimes(mN / 2 + 1);
                setupDone = true;
                Console.WriteLine("big setup: maxN={0} sieve={1:F2}s primes={2} list={3:F2}s",
                    mN, (tP - tS) / 1000.0, primes.Length, (sw.ElapsedMilliseconds - tP) / 1000.0);
                RunStride(mN, 10000000, int.MaxValue - 1, 131072, th, pf + "_stride");
                RunLcg(mN, 10000000, int.MaxValue - 1, 2000, 12345, th, pf + "_lcg1");
                RunLcg(mN, 10000001, int.MaxValue - 1, 2000, 54321, th, pf + "_lcg2");
                RunSpecial(mN, th, pf + "_special");
                Console.WriteLine("big TOTAL elapsed {0:F2}s", sw.Elapsed.TotalSeconds);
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
