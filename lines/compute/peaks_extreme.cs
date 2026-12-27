// peaks_extreme.cs -- same exhaustive sweep as peaks.cs, but records the
// N that attains the worst margin at each generation t.
// Usage: peaks_extreme.exe limit [threads]
using System;
using System.Threading;
using System.Collections.Generic;
using System.Diagnostics;

class PeaksExtreme
{
    static byte[] isp;
    static int[] primes;
    static int limit;
    static int maxT = 12;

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

    static void Main(string[] args)
    {
        limit = int.Parse(args[0]);
        int nthreads = args.Length >= 2 ? int.Parse(args[1]) : Environment.ProcessorCount;
        Stopwatch sw = Stopwatch.StartNew();
        isp = Sieve(limit);
        List<int> pl = new List<int>();
        for (int i = 3; i <= limit; i += 2) if (isp[i] != 0) pl.Add(i);
        primes = pl.ToArray();
        int countIdx = (limit - 32) / 2 + 1;

        long[][] minUp = new long[nthreads][], minLo = new long[nthreads][];
        int[][] upN = new int[nthreads][], upn = new int[nthreads][], upm = new int[nthreads][];
        int[][] loN = new int[nthreads][], lon = new int[nthreads][], lom = new int[nthreads][];
        long[][] maxNum = new long[nthreads][], maxDen = new long[nthreads][];
        int[][] maxN = new int[nthreads][], maxn = new int[nthreads][], maxm = new int[nthreads][];
        long[][] tests = new long[nthreads][];
        Exception[] err = new Exception[nthreads];
        Thread[] ths = new Thread[nthreads];

        for (int th = 0; th < nthreads; th++)
        {
            int id = th;
            minUp[id] = new long[maxT]; minLo[id] = new long[maxT];
            upN[id] = new int[maxT]; upn[id] = new int[maxT]; upm[id] = new int[maxT];
            loN[id] = new int[maxT]; lon[id] = new int[maxT]; lom[id] = new int[maxT];
            maxNum[id] = new long[maxT]; maxDen[id] = new long[maxT];
            maxN[id] = new int[maxT]; maxn[id] = new int[maxT]; maxm[id] = new int[maxT];
            tests[id] = new long[maxT];
            for (int t = 0; t < maxT; t++)
            {
                minUp[id][t] = long.MaxValue; minLo[id][t] = long.MaxValue;
                maxDen[id][t] = 1;
            }
            ths[th] = new Thread(delegate()
            {
                try
                {
                    int idx0 = (int)((long)countIdx * id / nthreads);
                    int idx1 = (int)((long)countIdx * (id + 1) / nthreads);
                    int[] S = new int[2 * primes.Length + 8];
                    int[] next = new int[2 * primes.Length + 8];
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
                        int mid = (h > 0 && S[h - 1] * 2 == N) ? 1 : 0;
                        int lowCount = h - mid;
                        for (int i = 0; i < lowCount; i++) S[h + i] = N - S[lowCount - 1 - i];
                        int n = 2 * lowCount + mid;
                        int T = BitLength(N) / 5;
                        for (int t = 0; t < T; t++)
                        {
                            int m = Step(S, n, next);
                            tests[id][t]++;
                            long up = 5L * m - n, lo = 2L * n - 5L * m;
                            if (up < minUp[id][t]) { minUp[id][t] = up; upN[id][t] = N; upn[id][t] = n; upm[id][t] = m; }
                            if (lo < minLo[id][t]) { minLo[id][t] = lo; loN[id][t] = N; lon[id][t] = n; lom[id][t] = m; }
                            if (n > 0 && (long)m * maxDen[id][t] > maxNum[id][t] * (long)n)
                            { maxNum[id][t] = m; maxDen[id][t] = n; maxN[id][t] = N; maxn[id][t] = n; maxm[id][t] = m; }
                            if (n > 0 && n <= 5 * m && 5 * m <= 2 * n) { int[] tmp = S; S = next; next = tmp; n = m; }
                            else break;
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
        Console.WriteLine("limit {0} elapsed {1:F2}s", limit, sw.Elapsed.TotalSeconds);
        for (int t = 0; t < maxT; t++)
        {
            long bestUp = long.MaxValue, bestLo = long.MaxValue, bn = 0, bd = 1;
            int uN = 0, un = 0, um = 0, lN = 0, ln = 0, lm = 0, rN = 0, rn = 0, rm = 0;
            long tot = 0;
            for (int th = 0; th < nthreads; th++)
            {
                tot += tests[th][t];
                if (minUp[th][t] < bestUp) { bestUp = minUp[th][t]; uN = upN[th][t]; un = upn[th][t]; um = upm[th][t]; }
                if (minLo[th][t] < bestLo) { bestLo = minLo[th][t]; lN = loN[th][t]; ln = lon[th][t]; lm = lom[th][t]; }
                if (maxNum[th][t] * bd > bn * maxDen[th][t])
                { bn = maxNum[th][t]; bd = maxDen[th][t]; rN = maxN[th][t]; rn = maxn[th][t]; rm = maxm[th][t]; }
            }
            if (tot == 0) continue;
            Console.WriteLine("t={0} tests={1}", t, tot);
            Console.WriteLine("   min(5m-n)={0} at N={1} |S|={2} |stepS|={3}", bestUp, uN, un, um);
            Console.WriteLine("   min(2n-5m)={0} at N={1} |S|={2} |stepS|={3}", bestLo, lN, ln, lm);
            Console.WriteLine("   max m/n={0}/{1}={2:F6} at N={3} |S|={4} |stepS|={5}", bn, bd, (double)bn / bd, rN, rn, rm);
        }
    }
}
