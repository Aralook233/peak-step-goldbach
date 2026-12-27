// t5scan.cs -- T=5 range scanner for frozen statement L-goldbach-hpe18v-peaks.
// Work dir: F:\GoldBach\hpe_work\t5scan.
// Frozen statement: F:\GoldBach\goldbach-hpe-work\prepare_hpe.json
//
// G(N) = sorted {p in [3,N-3] : p prime and N-p prime}
// step(S) = { b in S : exists consecutive a<b<c<d in S with b-a<c-b and d-c<c-b }
// k = 1+floor(log2 N) (bit length); T = floor(k/5); for t<T, S_t = step^t(G):
//   good iff 0<|S_t| and |S_t|<=5|S_{t+1}| and 5|S_{t+1}|<=2|S_t|.
// Failure = first bad t.
//
// The T=5 domain is N in [2^24, 2^29) (bit length 25..29). The exhaustive
// C# scan (peaks.cs) covered N<=1e7 (T<=4); this program covers T=5.
//
// usage:
//   t5scan.exe exhaust maxN lo hi threads outPrefix   (all even N in [lo,hi])
//   t5scan.exe twop    maxN plo phi threads outPrefix (N=2p for prime p in [plo,phi])
//   t5scan.exe powers  maxN kmin kmax outPrefix       (N=2^k, 2^k-2, 2^k+2)
//   t5scan.exe lcg     maxN lo hi count seed threads outPrefix
//   t5scan.exe stride  maxN lo hi step threads outPrefix
//   t5scan.exe check   maxN lo count [seed]           (validate fast G vs reference)
//
// Statistics per t: tests, fails, sum|S|, min(5m-n), min(2n-5m), max m/n,
// and the normalized minima min(5m-n)/n, min(2n-5m)/n, each with the
// attaining N (and n,m). Bin table at t=4 (and t=5 when reached):
// exhaust mode bins N by (N-lo)>>17 (131072 even Ns per bin); other modes
// bin by bit length (bin = bitlen-24). Written to <outPrefix>.bins.txt.
// Failures: <outPrefix>.fails.txt plus a full certificate
// <outPrefix>.fail.<N>.cert.txt with all generation sets for the first
// few failing N.
using System;
using System.IO;
using System.Threading;
using System.Collections.Generic;
using System.Diagnostics;

class T5Scan
{
    static uint[] P;          // bit i <-> 2i+1 prime
    static int[] primes;      // odd primes >= 3 ascending
    static int maxN;
    static int maxT = 12;
    static object lockIO = new object();
    static string outPrefix = "";
    static Stopwatch sw;
    static long doneCount;

    static int BitLength(int x) { int k = 0; while (x > 0) { k++; x >>= 1; } return k; }

    static int Step(int[] S, int n, int[] dst)
    {
        int m = 0;
        for (int i = 1; i + 2 < n; i++)
        {
            int g1 = S[i] - S[i - 1], g2 = S[i + 1] - S[i], g3 = S[i + 2] - S[i + 1];
            if (g1 < g2 && g3 < g2) dst[m++] = S[i];
        }
        return m;
    }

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
        {
            if (IsPrimeBit(d))
            {
                for (long j = (long)d * d; j <= n; j += 2L * d)
                {
                    int idx = (int)(j >> 1);
                    P[idx >> 5] &= ~(1u << (idx & 31));
                }
            }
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

    static int UpperBound(int[] a, int x)
    {
        int l = 0, r = a.Length;
        while (l < r) { int m = (l + r) >> 1; if (a[m] <= x) l = m + 1; else r = m; }
        return l;
    }

    // Build G(N) into S (strictly increasing), returns |G|.
    // Needs S.Length >= 2*pi(N/2)+2. Mirrors peaks.cs construction.
    static int BuildG(int N, int[] S)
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

    // Ensure S and next are large enough for N: |G| <= 2*pi(N/2)+1.
    static void EnsureCap(ref int[] S, ref int[] next, int N)
    {
        int need = 2 * LowerBound(primes, N / 2 + 1) + 8;
        if (S == null || S.Length < need) { S = new int[need]; next = new int[need]; }
    }

    struct Fail { public int N, T, t, n, m; }

    class Acc
    {
        public long[] tests, fails, sumS;
        public long[] minUp, minLo, minUpN, minLoN, maxRat;
        public int[] aUpN, aUpn, aUpm, aLoN, aLon, aLom;
        public int[] aUpNN, aUpNn, aUpNm, aLoNN, aLoNn, aLoNm, aRatN, aRatn, aRatm;
        public Acc()
        {
            tests = new long[maxT]; fails = new long[maxT]; sumS = new long[maxT];
            minUp = new long[maxT]; minLo = new long[maxT];
            minUpN = new long[maxT]; minLoN = new long[maxT]; maxRat = new long[maxT];
            aUpN = new int[maxT]; aUpn = new int[maxT]; aUpm = new int[maxT];
            aLoN = new int[maxT]; aLon = new int[maxT]; aLom = new int[maxT];
            aUpNN = new int[maxT]; aUpNn = new int[maxT]; aUpNm = new int[maxT];
            aLoNN = new int[maxT]; aLoNn = new int[maxT]; aLoNm = new int[maxT];
            aRatN = new int[maxT]; aRatn = new int[maxT]; aRatm = new int[maxT];
            for (int t = 0; t < maxT; t++)
            {
                minUp[t] = long.MaxValue; minLo[t] = long.MaxValue;
                minUpN[t] = long.MaxValue; minLoN[t] = long.MaxValue;
            }
        }
        public void Record(int t, int N, int n, int m)
        {
            tests[t]++; sumS[t] += n;
            long up = 5L * m - n, lo = 2L * n - 5L * m;
            if (up < minUp[t]) { minUp[t] = up; aUpN[t] = N; aUpn[t] = n; aUpm[t] = m; }
            if (lo < minLo[t]) { minLo[t] = lo; aLoN[t] = N; aLon[t] = n; aLom[t] = m; }
            if (n > 0)
            {
                long un = up * 1000000000L / n, ln = lo * 1000000000L / n;
                if (un < minUpN[t]) { minUpN[t] = un; aUpNN[t] = N; aUpNn[t] = n; aUpNm[t] = m; }
                if (ln < minLoN[t]) { minLoN[t] = ln; aLoNN[t] = N; aLoNn[t] = n; aLoNm[t] = m; }
                long rat = (long)m * 1000000000L / n;
                if (rat > maxRat[t]) { maxRat[t] = rat; aRatN[t] = N; aRatn[t] = n; aRatm[t] = m; }
            }
        }
    }

    class Bins
    {
        public int nbins;
        public long[] count, sumS, minUp, minLo, minUpN, minLoN, maxRat;
        public int[] aUpN, aUpn, aUpm, aLoN, aLon, aLom;
        public int[] aUpNN, aUpNn, aUpNm, aLoNN, aLoNn, aLoNm, aRatN, aRatn, aRatm;
        public Bins(int nb)
        {
            nbins = nb;
            count = new long[nb]; sumS = new long[nb];
            minUp = new long[nb]; minLo = new long[nb];
            minUpN = new long[nb]; minLoN = new long[nb]; maxRat = new long[nb];
            aUpN = new int[nb]; aUpn = new int[nb]; aUpm = new int[nb];
            aLoN = new int[nb]; aLon = new int[nb]; aLom = new int[nb];
            aUpNN = new int[nb]; aUpNn = new int[nb]; aUpNm = new int[nb];
            aLoNN = new int[nb]; aLoNn = new int[nb]; aLoNm = new int[nb];
            aRatN = new int[nb]; aRatn = new int[nb]; aRatm = new int[nb];
            for (int b = 0; b < nb; b++)
            {
                minUp[b] = long.MaxValue; minLo[b] = long.MaxValue;
                minUpN[b] = long.MaxValue; minLoN[b] = long.MaxValue;
            }
        }
        public void Record(int b, int N, int n, int m)
        {
            if (b < 0 || b >= nbins) return;
            count[b]++; sumS[b] += n;
            long up = 5L * m - n, lo = 2L * n - 5L * m;
            if (up < minUp[b]) { minUp[b] = up; aUpN[b] = N; aUpn[b] = n; aUpm[b] = m; }
            if (lo < minLo[b]) { minLo[b] = lo; aLoN[b] = N; aLon[b] = n; aLom[b] = m; }
            if (n > 0)
            {
                long un = up * 1000000000L / n, ln = lo * 1000000000L / n;
                if (un < minUpN[b]) { minUpN[b] = un; aUpNN[b] = N; aUpNn[b] = n; aUpNm[b] = m; }
                if (ln < minLoN[b]) { minLoN[b] = ln; aLoNN[b] = N; aLoNn[b] = n; aLoNm[b] = m; }
                long rat = (long)m * 1000000000L / n;
                if (rat > maxRat[b]) { maxRat[b] = rat; aRatN[b] = N; aRatn[b] = n; aRatm[b] = m; }
            }
        }
    }

    // Evaluate N; records stats; on failure appends to fails (locked) and returns false.
    // binFunc(t, N) gives the bin (used for t=4 only).
    static bool EvaluateN(int N, int[] S, int[] next, Acc acc, Bins bins, Func<int, int, int> binFunc, List<Fail> fails)
    {
        int n = BuildG(N, S);
        int T = BitLength(N) / 5;
        int tMax = T < maxT ? T : maxT;
        for (int t = 0; t < tMax; t++)
        {
            int m = Step(S, n, next);
            acc.Record(t, N, n, m);
            if (t == 4 && bins != null) bins.Record(binFunc(t, N), N, n, m);
            if (n > 0 && n <= 5 * m && 5 * m <= 2 * n)
            {
                int[] tmp = S; S = next; next = tmp; n = m;
            }
            else
            {
                Fail f; f.N = N; f.T = T; f.t = t; f.n = n; f.m = m;
                lock (fails) fails.Add(f);
                acc.fails[t]++;
                return false;
            }
        }
        return true;
    }

    static void Progress()
    {
        long d = Interlocked.Increment(ref doneCount);
        if ((d & 0x3FFFF) == 0)
            lock (lockIO) Console.WriteLine("[{0}] done={1} elapsed={2:F1}s", DateTime.Now.ToString("HH:mm:ss"), d, sw.Elapsed.TotalSeconds);
    }

    static int[] Copy(int[] S, int n)
    {
        int[] r = new int[n];
        Array.Copy(S, r, n);
        return r;
    }

    static void DumpCert(Fail f, List<int[]> gens)
    {
        try
        {
            string path = outPrefix + ".fail." + f.N + ".cert.txt";
            using (StreamWriter w = new StreamWriter(path))
            {
                w.WriteLine("# t5scan failure certificate for L-goldbach-hpe18v-peaks");
                w.WriteLine("# frozen statement: F:\\GoldBach\\goldbach-hpe-work\\prepare_hpe.json");
                w.WriteLine("N {0}", f.N);
                w.WriteLine("T {0} t {1}", f.T, f.t);
                w.WriteLine("bitlen {0}", BitLength(f.N));
                w.Write("sizes");
                for (int t = 0; t < gens.Count; t++) w.Write(" {0}", gens[t].Length);
                w.WriteLine();
                w.WriteLine("# failing condition at t={0}: |S_t|={1} |S_(t+1)|={2}", f.t, f.n, f.m);
                w.WriteLine("# violated: 0<|S| ({0}) or |S|<=5|step S| ({1}) or 5|step S|<=2|S| ({2})",
                    f.n > 0, f.n <= 5 * f.m, 5 * f.m <= 2 * f.n);
                w.WriteLine("# margins 5m-n={0} 2n-5m={1}", 5L * f.m - f.n, 2L * f.n - 5L * f.m);
                for (int t = 0; t < gens.Count; t++)
                {
                    w.WriteLine("gen {0}", t);
                    int[] g = gens[t];
                    for (int i = 0; i < g.Length; i++)
                    {
                        w.Write("{0} ", g[i]);
                        if ((i & 31) == 31) w.WriteLine();
                    }
                    if ((g.Length & 31) != 0) w.WriteLine();
                }
            }
            lock (lockIO) Console.WriteLine("CERT {0} (N={1} t={2} n={3} m={4})", path, f.N, f.t, f.n, f.m);
        }
        catch (Exception e) { lock (lockIO) Console.WriteLine("cert dump failed: " + e.GetType().Name + ": " + e.Message + " @ " + e.StackTrace); }
    }

    // Rebuild generations for a failing N for the certificate.
    static List<int[]> RebuildGens(Fail f)
    {
        int need = 2 * LowerBound(primes, f.N / 2 + 1) + 8;
        int[] S = new int[need];
        int[] nx = new int[need];
        int n = BuildG(f.N, S);
        List<int[]> gens = new List<int[]>();
        gens.Add(Copy(S, n));
        for (int t = 0; t <= f.t && t < maxT; t++)
        {
            int m = Step(S, n, nx);
            gens.Add(Copy(nx, m));
            int[] tmp = S; S = nx; nx = tmp; n = m;
        }
        return gens;
    }

    // ---------------- runners ----------------

    static void RunExhaust(int maxN, int lo, int hi, int threads, string prefix)
    {
        Setup(maxN, prefix);
        int count = (hi - lo) / 2 + 1;
        int nbins = ((hi - lo) >> 17) + 2;
        int binShift = 17;
        Console.WriteLine("exhaust: N in [{0},{1}] even, count={2} threads={3}", lo, hi, count, threads);
        long t0 = sw.ElapsedMilliseconds;
        RunSplit(count, threads, delegate(int id, int i0, int i1)
        {
            int[] S = null;
            int[] next = null;
            Acc acc = new Acc();
            Bins bins = new Bins(nbins);
            List<Fail> fails = new List<Fail>();
            for (int idx = i0; idx < i1; idx++)
            {
                int N = lo + 2 * idx;
                EnsureCap(ref S, ref next, N);
                EvaluateN(N, S, next, acc, bins, delegate(int t, int NN) { return (NN - lo) >> binShift; }, fails);
                Progress();
            }
            return new object[] { acc, bins, fails };
        });
    }

    static void RunTwop(int maxN, int plo, int phi, int threads, string prefix)
    {
        Setup(maxN, prefix);
        int pa = LowerBound(primes, plo);
        int pb = UpperBound(primes, phi);
        int count = pb - pa;
        int nbins = 12;
        Console.WriteLine("twop: primes p in [{0},{1}] -> N=2p, count={2} threads={3}", plo, phi, count, threads);
        long t0 = sw.ElapsedMilliseconds;
        RunSplit(count, threads, delegate(int id, int i0, int i1)
        {
            int[] S = null;
            int[] next = null;
            Acc acc = new Acc();
            Bins bins = new Bins(nbins);
            List<Fail> fails = new List<Fail>();
            for (int i = i0; i < i1; i++)
            {
                int N = 2 * primes[pa + i];
                EnsureCap(ref S, ref next, N);
                EvaluateN(N, S, next, acc, bins, delegate(int t, int NN) { return BitLength(NN) - 24; }, fails);
                Progress();
            }
            return new object[] { acc, bins, fails };
        });
    }

    static void RunTwopStride(int maxN, int plo, int phi, int step, int threads, string prefix)
    {
        Setup(maxN, prefix);
        int pa = LowerBound(primes, plo);
        int pb = UpperBound(primes, phi);
        int total = pb - pa;
        int count = (total + step - 1) / step;
        int nbins = 12;
        Console.WriteLine("twops: primes p in [{0},{1}] every {2}-th (by index) -> N=2p, count={3} threads={4}", plo, phi, step, count, threads);
        long t0 = sw.ElapsedMilliseconds;
        RunSplit(count, threads, delegate(int id, int i0, int i1)
        {
            int[] S = null;
            int[] next = null;
            Acc acc = new Acc();
            Bins bins = new Bins(nbins);
            List<Fail> fails = new List<Fail>();
            for (int i = i0; i < i1; i++)
            {
                int N = 2 * primes[pa + step * i];
                EnsureCap(ref S, ref next, N);
                EvaluateN(N, S, next, acc, bins, delegate(int t, int NN) { return BitLength(NN) - 24; }, fails);
                Progress();
            }
            return new object[] { acc, bins, fails };
        });
    }

    static void RunPowers(int maxN, int kmin, int kmax, string prefix)
    {
        List<int> Ns = new List<int>();
        for (int k = kmin; k <= kmax; k++)
        {
            long v = 1L << k;
            if (v <= int.MaxValue) Ns.Add((int)v);
            if (v - 2 > 0) Ns.Add((int)(v - 2));
            if (v + 2 <= int.MaxValue) Ns.Add((int)(v + 2));
        }
        int count = Ns.Count;
        int threads = count < 4 ? count : 4;
        if (threads < 1) threads = 1;
        Setup(maxN, prefix);
        Console.WriteLine("powers: {0} N values, threads={1}", count, threads);
        int nbins = 12;
        long t0 = sw.ElapsedMilliseconds;
        RunSplit(count, threads, delegate(int id, int i0, int i1)
        {
            Acc acc = new Acc();
            Bins bins = new Bins(nbins);
            List<Fail> fails = new List<Fail>();
            for (int i = i0; i < i1; i++)
            {
                int N = Ns[i];
                int[] S = null;
                int[] next = null;
                EnsureCap(ref S, ref next, N);
                EvaluateN(N, S, next, acc, bins, delegate(int t, int NN) { return BitLength(NN) - 24; }, fails);
                Progress();
            }
            return new object[] { acc, bins, fails };
        });
    }

    static void RunLcg(int maxN, int lo, int hi, int count, int seed, int threads, string prefix)
    {
        Setup(maxN, prefix);
        int M = (hi - lo) / 2 + 1;
        Console.WriteLine("lcg: N in [{0},{1}], count={2} seed={3} M={4} threads={5}", lo, hi, count, seed, M, threads);
        int nbins = 12;
        long t0 = sw.ElapsedMilliseconds;
        RunSplit(count, threads, delegate(int id, int i0, int i1)
        {
            int[] S = null;
            int[] next = null;
            Acc acc = new Acc();
            Bins bins = new Bins(nbins);
            List<Fail> fails = new List<Fail>();
            const long A = 2654435761L;
            long C = (long)seed * 2L + 1L;
            for (int j = i0; j < i1; j++)
            {
                long pos = (long)(((ulong)((A % M) * (long)j + C)) % (ulong)M);
                int N = lo + 2 * (int)pos;
                EnsureCap(ref S, ref next, N);
                EvaluateN(N, S, next, acc, bins, delegate(int t, int NN) { return BitLength(NN) - 24; }, fails);
                Progress();
            }
            return new object[] { acc, bins, fails };
        });
    }

    static void RunStride(int maxN, int lo, int hi, int step, int threads, string prefix)
    {
        Setup(maxN, prefix);
        int count = ((hi - lo) / (2 * step)) + 1;
        Console.WriteLine("stride: N in [{0},{1}] step={2} (even Ns), count={3} threads={4}", lo, hi, step, count, threads);
        int nbins = 12;
        long t0 = sw.ElapsedMilliseconds;
        RunSplit(count, threads, delegate(int id, int i0, int i1)
        {
            int[] S = null;
            int[] next = null;
            Acc acc = new Acc();
            Bins bins = new Bins(nbins);
            List<Fail> fails = new List<Fail>();
            for (int j = i0; j < i1; j++)
            {
                int N = lo + 2 * step * j;
                EnsureCap(ref S, ref next, N);
                EvaluateN(N, S, next, acc, bins, delegate(int t, int NN) { return BitLength(NN) - 24; }, fails);
                Progress();
            }
            return new object[] { acc, bins, fails };
        });
    }

    static void RunCheck(int maxN, int lo, int count, int seed)
    {
        // Reference: byte sieve + full loop exactly as peaks.cs.
        byte[] isp = new byte[maxN + 1];
        for (int i = 0; i <= maxN; i++) isp[i] = 1;
        isp[0] = 0; if (maxN >= 1) isp[1] = 0;
        for (int i = 2; (long)i * i <= maxN; i++)
            if (isp[i] != 0) for (long j = (long)i * i; j <= maxN; j += i) isp[(int)j] = 0;
        List<int> pl = new List<int>();
        for (int i = 3; i <= maxN; i += 2) if (isp[i] != 0) pl.Add(i);
        int[] refPrimes = pl.ToArray();

        // fast path
        BuildSieve(maxN);
        BuildPrimes(maxN);

        int mismatches = 0;
        int total = 0;
        int bufCap = 2 * LowerBound(primes, maxN / 2 + 1) + 8;
        int[] S = new int[bufCap];
        int[] Sref = new int[bufCap];

        ulong rs = (ulong)seed * 2862933555777941757UL + 88172645463325252UL;
        if (rs == 0) rs = 88172645463325252UL;
        for (int it = 0; it < count; it++)
        {
            int N;
            if (it < count / 2) N = lo + 2 * it; else N = lo + 2 * (int)(Rand(ref rs) % (ulong)(maxN / 2 - lo / 2));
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

            int n = BuildG(N, S);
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
        Console.WriteLine("check: {0} Ns compared, mismatches={1} -> {2}", total, mismatches, mismatches == 0 ? "OK" : "FAIL");
    }

    static ulong Rand(ref ulong s) { s ^= s << 13; s ^= s >> 7; s ^= s << 17; return s; }

    // Generic split runner: worker gets (id, i0, i1) over [0,count), returns object[]{Acc,Bins,fails}.
    static void RunSplit(int count, int threads, Func<int, int, int, object[]> worker)
    {
        if (count <= 0) { Console.WriteLine("empty range"); return; }
        if (threads > count) threads = count;
        if (threads < 1) threads = 1;
        Acc[] accs = new Acc[threads];
        Bins[] binsArr = new Bins[threads];
        List<Fail>[] failLists = new List<Fail>[threads];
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
                    accs[id] = (Acc)res[0];
                    binsArr[id] = (Bins)res[1];
                    failLists[id] = (List<Fail>)res[2];
                }
                catch (Exception e) { errs[id] = e; }
            });
            ths[th].Start();
        }
        foreach (Thread tt in ths) tt.Join();
        for (int th = 0; th < threads; th++) if (errs[th] != null) throw errs[th];

        List<Fail> all = new List<Fail>();
        for (int th = 0; th < threads; th++) if (failLists[th] != null) all.AddRange(failLists[th]);
        all.Sort(delegate(Fail a, Fail b) { return a.N.CompareTo(b.N); });

        // merge global stats
        Acc g = new Acc();
        for (int th = 0; th < threads; th++)
        {
            Acc a = accs[th];
            if (a == null) continue;
            for (int t = 0; t < maxT; t++)
            {
                g.tests[t] += a.tests[t]; g.fails[t] += a.fails[t]; g.sumS[t] += a.sumS[t];
                if (a.minUp[t] < g.minUp[t]) { g.minUp[t] = a.minUp[t]; g.aUpN[t] = a.aUpN[t]; g.aUpn[t] = a.aUpn[t]; g.aUpm[t] = a.aUpm[t]; }
                if (a.minLo[t] < g.minLo[t]) { g.minLo[t] = a.minLo[t]; g.aLoN[t] = a.aLoN[t]; g.aLon[t] = a.aLon[t]; g.aLom[t] = a.aLom[t]; }
                if (a.minUpN[t] < g.minUpN[t]) { g.minUpN[t] = a.minUpN[t]; g.aUpNN[t] = a.aUpNN[t]; g.aUpNn[t] = a.aUpNn[t]; g.aUpNm[t] = a.aUpNm[t]; }
                if (a.minLoN[t] < g.minLoN[t]) { g.minLoN[t] = a.minLoN[t]; g.aLoNN[t] = a.aLoNN[t]; g.aLoNn[t] = a.aLoNn[t]; g.aLoNm[t] = a.aLoNm[t]; }
                if (a.maxRat[t] > g.maxRat[t]) { g.maxRat[t] = a.maxRat[t]; g.aRatN[t] = a.aRatN[t]; g.aRatn[t] = a.aRatn[t]; g.aRatm[t] = a.aRatm[t]; }
            }
        }
        // merge bins
        Bins gb = null;
        for (int th = 0; th < threads; th++)
        {
            Bins b = binsArr[th];
            if (b == null) continue;
            if (gb == null) gb = new Bins(b.nbins);
            for (int i = 0; i < b.nbins; i++)
            {
                gb.count[i] += b.count[i]; gb.sumS[i] += b.sumS[i];
                if (b.minUp[i] < gb.minUp[i]) { gb.minUp[i] = b.minUp[i]; gb.aUpN[i] = b.aUpN[i]; gb.aUpn[i] = b.aUpn[i]; gb.aUpm[i] = b.aUpm[i]; }
                if (b.minLo[i] < gb.minLo[i]) { gb.minLo[i] = b.minLo[i]; gb.aLoN[i] = b.aLoN[i]; gb.aLon[i] = b.aLon[i]; gb.aLom[i] = b.aLom[i]; }
                if (b.minUpN[i] < gb.minUpN[i]) { gb.minUpN[i] = b.minUpN[i]; gb.aUpNN[i] = b.aUpNN[i]; gb.aUpNn[i] = b.aUpNn[i]; gb.aUpNm[i] = b.aUpNm[i]; }
                if (b.minLoN[i] < gb.minLoN[i]) { gb.minLoN[i] = b.minLoN[i]; gb.aLoNN[i] = b.aLoNN[i]; gb.aLoNn[i] = b.aLoNn[i]; gb.aLoNm[i] = b.aLoNm[i]; }
                if (b.maxRat[i] > gb.maxRat[i]) { gb.maxRat[i] = b.maxRat[i]; gb.aRatN[i] = b.aRatN[i]; gb.aRatn[i] = b.aRatn[i]; gb.aRatm[i] = b.aRatm[i]; }
            }
        }

        PrintStats(g, all, gb);
    }

    static void PrintStats(Acc g, List<Fail> all, Bins gb)
    {
        System.Text.StringBuilder sb = new System.Text.StringBuilder();
        for (int t = 0; t < maxT; t++)
        {
            if (g.tests[t] == 0) continue;
            string l1 = string.Format("t={0} tests={1} fails={2} sum|S|={3}", t, g.tests[t], g.fails[t], g.sumS[t]);
            string l2 = string.Format("  min(5m-n)={0} at N={1} n={2} m={3}", g.minUp[t], g.aUpN[t], g.aUpn[t], g.aUpm[t]);
            string l3 = string.Format("  min(2n-5m)={0} at N={1} n={2} m={3}", g.minLo[t], g.aLoN[t], g.aLon[t], g.aLom[t]);
            sb.AppendLine(l1); sb.AppendLine(l2); sb.AppendLine(l3);
            Console.WriteLine(l1); Console.WriteLine(l2); Console.WriteLine(l3);
            if (g.minUpN[t] != long.MaxValue)
            {
                string l4 = string.Format("  min (5m-n)/n = {0}/1e9 at N={1} n={2} m={3}", g.minUpN[t], g.aUpNN[t], g.aUpNn[t], g.aUpNm[t]);
                string l5 = string.Format("  min (2n-5m)/n = {0}/1e9 at N={1} n={2} m={3}", g.minLoN[t], g.aLoNN[t], g.aLoNn[t], g.aLoNm[t]);
                string l6 = string.Format("  max m/n = {0}/1e9 at N={1} n={2} m={3}", g.maxRat[t], g.aRatN[t], g.aRatn[t], g.aRatm[t]);
                sb.AppendLine(l4); sb.AppendLine(l5); sb.AppendLine(l6);
                Console.WriteLine(l4); Console.WriteLine(l5); Console.WriteLine(l6);
            }
        }
        if (all.Count > 0)
        {
            sb.AppendLine(string.Format("FAILURES: {0}", all.Count));
            Console.WriteLine("FAILURES: {0}", all.Count);
            using (StreamWriter w = new StreamWriter(outPrefix + ".fails.txt"))
            {
                w.WriteLine("# t5scan failures: F N T t n m");
                foreach (Fail f in all) w.WriteLine("F {0} {1} {2} {3} {4}", f.N, f.T, f.t, f.n, f.m);
            }
            int certs = 0;
            foreach (Fail f in all)
            {
                if (certs < 20)
                {
                    List<int[]> gens = RebuildGens(f);
                    DumpCert(f, gens);
                    certs++;
                }
                string lf = string.Format("FAIL N={0} T={1} t={2} n={3} m={4} 5m-n={5} 2n-5m={6}",
                    f.N, f.T, f.t, f.n, f.m, 5L * f.m - f.n, 2L * f.n - 5L * f.m);
                sb.AppendLine(lf);
                Console.WriteLine(lf);
            }
        }
        else
        {
            sb.AppendLine("FAILURES: 0");
            Console.WriteLine("FAILURES: 0");
        }
        if (gb != null)
        {
            using (StreamWriter w = new StreamWriter(outPrefix + ".bins.txt"))
            {
                w.WriteLine("# bin count sumS4 minUp argUpN argUpn argUpm minLo argLoN argLon argLom minUpN argUpNN argUpNn argUpNm minLoN argLoNN argLoNn argLoNm maxRat argRatN argRatn argRatm");
                for (int b = 0; b < gb.nbins; b++)
                {
                    if (gb.count[b] == 0) continue;
                    w.WriteLine("{0} {1} {2} {3} {4} {5} {6} {7} {8} {9} {10} {11} {12} {13} {14} {15} {16} {17} {18} {19} {20} {21} {22}",
                        b, gb.count[b], gb.sumS[b],
                        gb.minUp[b], gb.aUpN[b], gb.aUpn[b], gb.aUpm[b],
                        gb.minLo[b], gb.aLoN[b], gb.aLon[b], gb.aLom[b],
                        gb.minUpN[b], gb.aUpNN[b], gb.aUpNn[b], gb.aUpNm[b],
                        gb.minLoN[b], gb.aLoNN[b], gb.aLoNn[b], gb.aLoNm[b],
                        gb.maxRat[b], gb.aRatN[b], gb.aRatn[b], gb.aRatm[b]);
                }
            }
        }
        sb.AppendLine(string.Format("TOTAL elapsed {0:F2}s", sw.Elapsed.TotalSeconds));
        File.WriteAllText(outPrefix + ".stats.txt", sb.ToString());
    }

    static void Setup(int mN, string prefix)
    {
        maxN = mN;
        outPrefix = prefix;
        sw = Stopwatch.StartNew();
        long tS = sw.ElapsedMilliseconds;
        BuildSieve(maxN);
        long tP = sw.ElapsedMilliseconds;
        BuildPrimes(maxN / 2 + 1);
        Console.WriteLine("setup: maxN={0} sieve={1:F2}s primes={2} list={3:F2}s",
            maxN, (tP - tS) / 1000.0, primes.Length, (sw.ElapsedMilliseconds - tP) / 1000.0);
    }

    static void Main(string[] args)
    {
        if (args.Length < 2) { Console.WriteLine("usage: t5scan.exe <mode> ..."); return; }
        string mode = args[0];
        if (mode == "check")
        {
            int mN = int.Parse(args[1]);
            int lo = int.Parse(args[2]);
            int count = int.Parse(args[3]);
            int seed = args.Length > 4 ? int.Parse(args[4]) : 12345;
            RunCheck(mN, lo, count, seed);
        }
        else if (mode == "exhaust")
        {
            int mN = int.Parse(args[1]); int lo = int.Parse(args[2]); int hi = int.Parse(args[3]);
            int th = int.Parse(args[4]); string pf = args[5];
            RunExhaust(mN, lo, hi, th, pf);
        }
        else if (mode == "twop")
        {
            int mN = int.Parse(args[1]); int plo = int.Parse(args[2]); int phi = int.Parse(args[3]);
            int th = int.Parse(args[4]); string pf = args[5];
            RunTwop(mN, plo, phi, th, pf);
        }
        else if (mode == "twops")
        {
            int mN = int.Parse(args[1]); int plo = int.Parse(args[2]); int phi = int.Parse(args[3]);
            int step = int.Parse(args[4]); int th = int.Parse(args[5]); string pf = args[6];
            RunTwopStride(mN, plo, phi, step, th, pf);
        }
        else if (mode == "powers")
        {
            int mN = int.Parse(args[1]); int kmin = int.Parse(args[2]); int kmax = int.Parse(args[3]);
            string pf = args[4];
            RunPowers(mN, kmin, kmax, pf);
        }
        else if (mode == "lcg")
        {
            int mN = int.Parse(args[1]); int lo = int.Parse(args[2]); int hi = int.Parse(args[3]);
            int count = int.Parse(args[4]); int seed = int.Parse(args[5]);
            int th = int.Parse(args[6]); string pf = args[7];
            RunLcg(mN, lo, hi, count, seed, th, pf);
        }
        else if (mode == "stride")
        {
            int mN = int.Parse(args[1]); int lo = int.Parse(args[2]); int hi = int.Parse(args[3]);
            int step = int.Parse(args[4]); int th = int.Parse(args[5]); string pf = args[6];
            RunStride(mN, lo, hi, step, th, pf);
        }
        else
        {
            Console.WriteLine("unknown mode " + mode);
        }
        if (sw != null)
        {
            sw.Stop();
            Console.WriteLine("TOTAL elapsed {0:F2}s", sw.Elapsed.TotalSeconds);
        }
    }
}
