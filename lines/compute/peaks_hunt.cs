// peaks_hunt.cs -- parallel high-N random sampler / near-boundary hunter.
// Not exhaustive. Same G/step definition and same per-N routine as peaks.cs.
//
// Usage:
//   peaks_hunt.exe maxN samples seed mode lo hi [threads]
// mode 0: uniform random even N in [lo,hi]
// mode 1: N=2p, p prime in [lo/2,hi/2]
// mode 2: uniform even N with N = 2 (mod 6), i.e. N = 2 (mod 3)  (high-risk residue)
// mode 3: N=2p with p prime and p = 1 (mod 3)  (so N = 2 mod 6)
//
// Tracks, per t: absolute margins up=5m-n, lo=2n-5m, normalized margins
// up/n and lo/n (distance from the 1/5 resp. 2/5 retention boundary),
// and records the N attaining each worst value. Reports any failure.
using System;
using System.IO;
using System.Threading;
using System.Collections.Generic;
using System.Diagnostics;

class PeaksHunt
{
    static byte[] isp;
    static int[] primes;
    static int[] choices;
    static int mode;
    static int loAdj, hiAdj, countVals;
    static int maxT = 12;

    struct R { public long v; public int N, n, m; }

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

    static byte[] Sieve(int n)
    {
        byte[] b = new byte[n + 1];
        for (int i = 0; i <= n; i++) b[i] = 1;
        b[0] = 0; if (n >= 1) b[1] = 0;
        for (int i = 2; (long)i * i <= n; i++)
            if (b[i] != 0) for (long j = (long)i * i; j <= n; j += i) b[(int)j] = 0;
        return b;
    }

    static int LowerBound(int[] a, int x)
    {
        int l = 0, r = a.Length;
        while (l < r) { int m = (l + r) >> 1; if (a[m] < x) l = m + 1; else r = m; }
        return l;
    }

    static ulong Rand(ref ulong s)
    {
        s ^= s << 13; s ^= s >> 7; s ^= s << 17;
        return s;
    }

    static void Main(string[] args)
    {
        int maxN = int.Parse(args[0]);
        long samples = long.Parse(args[1]);
        long seed = long.Parse(args[2]);
        mode = int.Parse(args[3]);
        int lo = int.Parse(args[4]);
        int hi = int.Parse(args[5]);
        int nthreads = args.Length > 6 ? int.Parse(args[6]) : Environment.ProcessorCount;
        if ((lo & 1) != 0) lo++;
        if ((hi & 1) != 0) hi--;
        loAdj = lo; hiAdj = hi;

        Stopwatch sw = Stopwatch.StartNew();
        isp = Sieve(maxN);
        List<int> pl = new List<int>();
        for (int i = 3; i <= maxN; i += 2) if (isp[i] != 0) pl.Add(i);
        primes = pl.ToArray();
        int halfMax = LowerBound(primes, (maxN / 2) + 1);
        // largest half-count needed by any N<=maxN: primes p with 2p<=maxN
        List<int> ch = new List<int>();
        if (mode == 1 || mode == 3)
        {
            int pa = LowerBound(primes, (lo + 1) / 2);
            int pb = UpperBound(primes, hi / 2);
            for (int i = pa; i < pb; i++)
                if (mode == 1 || primes[i] % 3 == 1) ch.Add(primes[i]);
            choices = ch.ToArray();
            countVals = choices.Length;
            if (countVals == 0) { Console.WriteLine("no eligible primes"); return; }
            Console.WriteLine("maxN={0} sieve {1:F2}s primes={2} mode={3} prime-choices={4}",
                maxN, sw.Elapsed.TotalSeconds, primes.Length, mode, countVals);
        }
        else if (mode == 2)
        {
            int first = lo;
            while (first % 6 != 2) first += 2;
            countVals = first > hi ? 0 : (hi - first) / 6 + 1;
            loAdj = first;
            if (countVals == 0) { Console.WriteLine("no eligible N"); return; }
            Console.WriteLine("maxN={0} sieve {1:F2}s primes={2} mode={3} N-choices={4} range=[{5},{6}]",
                maxN, sw.Elapsed.TotalSeconds, primes.Length, mode, countVals, lo, hi);
        }
        else
        {
            Console.WriteLine("maxN={0} sieve {1:F2}s primes={2} mode={3} even-N-choices={4} range=[{5},{6}]",
                maxN, sw.Elapsed.TotalSeconds, primes.Length, mode, (hi - lo) / 2 + 1, lo, hi);
        }

        R[][] minUp = new R[nthreads][], minLo = new R[nthreads][];
        R[][] minUpRel = new R[nthreads][], minLoRel = new R[nthreads][];
        R[][] maxRat = new R[nthreads][];
        long[][] tests = new long[nthreads][];
        long[] fails = new long[nthreads];
        Exception[] err = new Exception[nthreads];
        Thread[] ths = new Thread[nthreads];
        int[] failFirst = new int[nthreads];

        for (int th = 0; th < nthreads; th++)
        {
            int id = th;
            minUp[id] = new R[maxT]; minLo[id] = new R[maxT];
            minUpRel[id] = new R[maxT]; minLoRel[id] = new R[maxT];
            maxRat[id] = new R[maxT]; tests[id] = new long[maxT];
            failFirst[id] = 0;
            for (int t = 0; t < maxT; t++)
            {
                minUp[id][t].v = long.MaxValue; minLo[id][t].v = long.MaxValue;
                minUpRel[id][t].v = long.MaxValue; minLoRel[id][t].v = long.MaxValue;
                maxRat[id][t].v = long.MinValue;
            }
            ths[th] = new Thread(delegate()
            {
                try
                {
                    int[] S = new int[2 * halfMax + 8];
                    int[] next = new int[2 * halfMax + 8];
                    ulong rs = (ulong)seed * 2862933555777941757UL + (ulong)(id + 1) * 3037000493UL;
                    if (rs == 0) rs = 88172645463325252UL;
                    long my = samples / nthreads + (id < (samples % nthreads) ? 1 : 0);
                    for (long it = 0; it < my; it++)
                    {
                        int N;
                        if (mode == 0)
                            N = lo + 2 * (int)(Rand(ref rs) % (ulong)((hi - lo) / 2 + 1));
                        else if (mode == 1 || mode == 3)
                            N = 2 * choices[Rand(ref rs) % (ulong)countVals];
                        else if (mode == 2)
                            N = loAdj + 6 * (int)(Rand(ref rs) % (ulong)countVals);
                        else
                        {
                            do { N = lo + 2 * (int)(Rand(ref rs) % (ulong)((hi - lo) / 2 + 1)); }
                            while (N % 3 == 0 && N != 3);
                        }
                        int h = 0;
                        for (int i = 0; i < primes.Length; i++)
                        {
                            int p = primes[i];
                            if (p * 2 > N) break;
                            if (isp[N - p] != 0) S[h++] = p;
                        }
                        int mid = (h > 0 && S[h - 1] * 2 == N) ? 1 : 0;
                        int lowCount = h - mid;
                        for (int i = 0; i < lowCount; i++) S[h + i] = N - S[lowCount - 1 - i];
                        int n = 2 * lowCount + mid;
                        int T = BitLength(N) / 5;
                        for (int t = 0; t < T; t++)
                        {
                            int m = Step(S, n, next);
                            tests[id][t]++;
                            long up = 5L * m - n, lomg = 2L * n - 5L * m;
                            if (up < minUp[id][t].v) { minUp[id][t].v = up; minUp[id][t].N = N; minUp[id][t].n = n; minUp[id][t].m = m; }
                            if (lomg < minLo[id][t].v) { minLo[id][t].v = lomg; minLo[id][t].N = N; minLo[id][t].n = n; minLo[id][t].m = m; }
                            if (n > 0)
                            {
                                // normalized margins in units of n: (5m-n)/n and (2n-5m)/n
                                long ru = up * 1000000000L / n;
                                long rl = lomg * 1000000000L / n;
                                if (ru < minUpRel[id][t].v) { minUpRel[id][t].v = ru; minUpRel[id][t].N = N; minUpRel[id][t].n = n; minUpRel[id][t].m = m; }
                                if (rl < minLoRel[id][t].v) { minLoRel[id][t].v = rl; minLoRel[id][t].N = N; minLoRel[id][t].n = n; minLoRel[id][t].m = m; }
                                long rat = (long)m * 1000000000L / n;
                                if (rat > maxRat[id][t].v) { maxRat[id][t].v = rat; maxRat[id][t].N = N; maxRat[id][t].n = n; maxRat[id][t].m = m; }
                            }
                            if (n > 0 && n <= 5 * m && 5 * m <= 2 * n)
                            { int[] tmp = S; S = next; next = tmp; n = m; }
                            else
                            {
                                fails[id]++;
                                if (failFirst[id] == 0)
                                {
                                    failFirst[id] = N;
                                    Console.WriteLine("FAIL N={0} T={1} t={2} |S|={3} |stepS|={4}", N, T, t, n, m);
                                }
                                break;
                            }
                        }
                    }
                }
                catch (Exception e) { err[id] = e; }
            });
            ths[th].Start();
        }
        foreach (Thread tt in ths) tt.Join();
        for (int th = 0; th < nthreads; th++) if (err[th] != null) throw err[th];
        sw.Stop();
        long totFails = 0, totSamples = 0;
        for (int th = 0; th < nthreads; th++) { totFails += fails[th]; totSamples += tests[th][0]; }
        Console.WriteLine("mode={0} range=[{1},{2}] samples={3} failures={4} elapsed={5:F2}s", mode, lo, hi, totSamples, totFails, sw.Elapsed.TotalSeconds);
        for (int t = 0; t < maxT; t++)
        {
            long tot = 0; R a = new R(), b = new R(), c = new R(), d = new R(), e = new R();
            a.v = long.MaxValue; b.v = long.MaxValue; c.v = long.MaxValue; d.v = long.MaxValue; e.v = long.MinValue;
            for (int th = 0; th < nthreads; th++)
            {
                tot += tests[th][t];
                if (minUp[th][t].v < a.v) a = minUp[th][t];
                if (minLo[th][t].v < b.v) b = minLo[th][t];
                if (minUpRel[th][t].v < c.v) c = minUpRel[th][t];
                if (minLoRel[th][t].v < d.v) d = minLoRel[th][t];
                if (maxRat[th][t].v > e.v) e = maxRat[th][t];
            }
            if (tot == 0) continue;
            Console.WriteLine("t={0} tests={1}", t, tot);
            Console.WriteLine("  min(5m-n)={0} at N={1} n={2} m={3}", a.v, a.N, a.n, a.m);
            Console.WriteLine("  min(2n-5m)={0} at N={1} n={2} m={3}", b.v, b.N, b.n, b.m);
            Console.WriteLine("  min (5m-n)/n = {0}/1e9 at N={1} n={2} m={3}", c.v, c.N, c.n, c.m);
            Console.WriteLine("  min (2n-5m)/n = {0}/1e9 at N={1} n={2} m={3}", d.v, d.N, d.n, d.m);
            Console.WriteLine("  max m/n = {0}/1e9 at N={1} n={2} m={3}", e.v, e.N, e.n, e.m);
        }
    }

    static int UpperBound(int[] a, int x)
    {
        int l = 0, r = a.Length;
        while (l < r) { int m = (l + r) >> 1; if (a[m] <= x) l = m + 1; else r = m; }
        return l;
    }
}
