// peaks.cs -- exhaustive finite verifier for frozen statement L-goldbach-hpe18v-peaks.
// C# 5 (compiled by the .NET Framework 4.x csc.exe).
//
// G(N) = sorted {p in [3,N-3] : p prime and N-p prime}
// step(S) = { b in S : exists consecutive a<b<c<d in S with b-a<g<c-b and d-c<c-b, g=c-b }
// k = 1 + floor(log2 N) = bit length of N, T = floor(k/5)
// For t<T with S = step^t(G): good iff 0<|S|, |S|<=5|step S|, 5|step S|<=2|S|.
// A failure is reported at the FIRST bad t (if any).
//
// Usage: peaks.exe <limit> <outfile> [numThreads]
using System;
using System.IO;
using System.Threading;
using System.Collections.Generic;
using System.Diagnostics;

class Peaks
{
    static byte[] isp;
    static int[] primes;
    static int limit;

    struct Fail
    {
        public int N, T, t, n, m;
    }

    static int BitLength(int x)
    {
        int k = 0;
        while (x > 0) { k++; x >>= 1; }
        return k;
    }

    // S[0..n-1] strictly increasing. Returns number of peaks written to dst.
    static int Step(int[] S, int n, int[] dst)
    {
        int m = 0;
        for (int i = 1; i + 2 < n; i++)
        {
            int g1 = S[i] - S[i - 1];
            int g2 = S[i + 1] - S[i];
            int g3 = S[i + 2] - S[i + 1];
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
        {
            if (b[i] != 0)
            {
                for (long j = (long)i * i; j <= n; j += i) b[(int)j] = 0;
            }
        }
        return b;
    }

    static void Main(string[] args)
    {
        if (args.Length < 2)
        {
            Console.WriteLine("usage: peaks.exe limit outfile [threads]");
            return;
        }
        limit = int.Parse(args[0]);
        string outfile = args[1];
        int nthreads = args.Length >= 3 ? int.Parse(args[2]) : Environment.ProcessorCount;
        if (nthreads < 1) nthreads = 1;

        Stopwatch sw = Stopwatch.StartNew();
        isp = Sieve(limit);
        List<int> pl = new List<int>();
        for (int i = 3; i <= limit; i += 2) if (isp[i] != 0) pl.Add(i);
        primes = pl.ToArray();
        Console.WriteLine("limit={0} primes(odd)={1} threads={2} sieve+list {3:F2}s",
            limit, primes.Length, nthreads, sw.Elapsed.TotalSeconds);

        int firstIdx = 0;
        int countIdx = (limit - 32) / 2 + 1; // even N = 32 + 2*i, i=0..countIdx-1
        if (countIdx < 0) countIdx = 0;

        Fail[][] failArr = new Fail[nthreads][];
        int[][] cntByT = new int[nthreads][];
        long[][] testByT = new long[nthreads][];
        long[][] sumS = new long[nthreads][];
        // worst margins (positive = passing): min over tests at each t
        long[][] minUpper = new long[nthreads][]; // n<=5m  <=> 5m-n>=0
        long[][] minLower = new long[nthreads][]; // 5m<=2n <=> 2n-5m>=0
        long[][] maxRatioNum = new long[nthreads][]; // max m/n as rational compare via cross-mult? just store max floor(1e6*m/n)
        int maxT = 12;
        Thread[] threads = new Thread[nthreads];
        Exception[] errors = new Exception[nthreads];

        for (int th = 0; th < nthreads; th++)
        {
            int id = th;
            cntByT[id] = new int[maxT];
            testByT[id] = new long[maxT];
            sumS[id] = new long[maxT];
            minUpper[id] = new long[maxT];
            minLower[id] = new long[maxT];
            maxRatioNum[id] = new long[maxT];
            for (int t = 0; t < maxT; t++) { minUpper[id][t] = long.MaxValue; minLower[id][t] = long.MaxValue; }
            threads[th] = new Thread(delegate()
            {
                try
                {
                    int idx0 = firstIdx + (int)((long)countIdx * id / nthreads);
                    int idx1 = firstIdx + (int)((long)countIdx * (id + 1) / nthreads);
                    int[] S = new int[2 * primes.Length + 8];
                    int[] next = new int[2 * primes.Length + 8];
                    List<Fail> fails = new List<Fail>();
                    for (int idx = idx0; idx < idx1; idx++)
                    {
                        int N = 32 + 2 * idx;
                        int h = 0;
                        for (int i = 0; i < primes.Length; i++)
                        {
                            int p = primes[i];
                            if (p * 2 > N) break;
                            if (isp[N - p] != 0) S[h++] = p;
                        }
                        // p = N/2 (only possible when N=2p, N/2 prime) is the unique
                        // self-complementary element and must be kept once.
                        int mid = (h > 0 && S[h - 1] * 2 == N) ? 1 : 0;
                        int lowCount = h - mid;
                        for (int i = 0; i < lowCount; i++) S[h + i] = N - S[lowCount - 1 - i];
                        int n = 2 * lowCount + mid;
                        int T = BitLength(N) / 5;
                        for (int t = 0; t < T; t++)
                        {
                            int m = Step(S, n, next);
                            // stats at this t (only reached while no earlier failure)
                            testByT[id][t]++;
                            sumS[id][t] += n;
                            long up = 5L * m - n;
                            long lo = 2L * n - 5L * m;
                            if (up < minUpper[id][t]) minUpper[id][t] = up;
                            if (lo < minLower[id][t]) minLower[id][t] = lo;
                            if (n > 0)
                            {
                                long rr = (long)m * 1000000L / n;
                                if (rr > maxRatioNum[id][t]) maxRatioNum[id][t] = rr;
                            }
                            if (n > 0 && n <= 5 * m && 5 * m <= 2 * n)
                            {
                                int[] tmp = S; S = next; next = tmp; n = m;
                            }
                            else
                            {
                                Fail f; f.N = N; f.T = T; f.t = t; f.n = n; f.m = m;
                                fails.Add(f);
                                cntByT[id][t]++;
                                break;
                            }
                        }
                    }
                    failArr[id] = fails.ToArray();
                }
                catch (Exception e) { errors[id] = e; }
            });
            threads[th].Start();
        }
        foreach (Thread tt in threads) tt.Join();
        for (int th = 0; th < nthreads; th++) if (errors[th] != null) throw errors[th];

        List<Fail> all = new List<Fail>();
        int[] counts = new int[maxT];
        long[] tests = new long[maxT];
        long[] sums = new long[maxT];
        long[] mu = new long[maxT];
        long[] ml = new long[maxT];
        long[] mr = new long[maxT];
        for (int t = 0; t < maxT; t++) { mu[t] = long.MaxValue; ml[t] = long.MaxValue; }
        for (int th = 0; th < nthreads; th++)
        {
            all.AddRange(failArr[th]);
            for (int t = 0; t < maxT; t++)
            {
                counts[t] += cntByT[th][t];
                tests[t] += testByT[th][t];
                sums[t] += sumS[th][t];
                if (minUpper[th][t] < mu[t]) mu[t] = minUpper[th][t];
                if (minLower[th][t] < ml[t]) ml[t] = minLower[th][t];
                if (maxRatioNum[th][t] > mr[t]) mr[t] = maxRatioNum[th][t];
            }
        }
        all.Sort(delegate(Fail a, Fail b) { return a.N.CompareTo(b.N); });
        sw.Stop();
        Console.WriteLine("checked even N in [32,{0}]: {1}   elapsed {2:F2}s", limit, countIdx, sw.Elapsed.TotalSeconds);
        Console.WriteLine("total failures: {0}", all.Count);
        for (int t = 0; t < maxT; t++)
        {
            if (tests[t] == 0) continue;
            Console.WriteLine("t={0}: tests={1} fails={2} sum|S|={3} min(5m-n)={4} min(2n-5m)={5} max 1e6*m/n={6}",
                t, tests[t], counts[t], sums[t],
                mu[t] == long.MaxValue ? 0 : mu[t], ml[t] == long.MaxValue ? 0 : ml[t], mr[t]);
        }
        if (all.Count > 0)
        {
            Fail last = all[all.Count - 1];
            Console.WriteLine("LAST failing N={0} T={1} t={2} |S|={3} |step S|={4}", last.N, last.T, last.t, last.n, last.m);
            Console.WriteLine("last 30 failing N: " + JoinLast(all, 30));
            int[] maxByT = new int[maxT]; for (int t = 0; t < maxT; t++) maxByT[t] = -1;
            foreach (Fail f in all) if (f.N > maxByT[f.t]) maxByT[f.t] = f.N;
            for (int t = 0; t < maxT; t++) if (counts[t] > 0) Console.WriteLine("  t={0}: max failing N={1}", t, maxByT[t]);
        }
        using (StreamWriter w = new StreamWriter(outfile))
        {
            w.WriteLine("# peaks.cs exhaustive verification");
            w.WriteLine("limit {0}", limit);
            w.WriteLine("checked {0}", countIdx);
            w.WriteLine("failures {0}", all.Count);
            for (int t = 0; t < maxT; t++) if (tests[t] > 0)
                w.WriteLine("stat {0} {1} {2} {3} {4} {5} {6}", t, tests[t], counts[t], sums[t], mu[t], ml[t], mr[t]);
            foreach (Fail f in all)
                w.WriteLine("F {0} {1} {2} {3} {4}", f.N, f.T, f.t, f.n, f.m);
        }
        Console.WriteLine("wrote " + outfile);
    }

    static string JoinLast(List<Fail> all, int k)
    {
        int st = all.Count - k; if (st < 0) st = 0;
        System.Text.StringBuilder sb = new System.Text.StringBuilder();
        for (int i = st; i < all.Count; i++)
        {
            if (i > st) sb.Append(',');
            sb.Append(all[i].N);
        }
        return sb.ToString();
    }
}
