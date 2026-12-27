// peaks_sample.cs -- random spot checks at larger N (not exhaustive).
// Usage: peaks_sample.exe <maxN> <samples> <seed> [lo] [hi]
// Sieves up to maxN, draws `samples` even N uniformly from [lo,hi] (default [2^24,maxN]).
using System;
using System.Collections.Generic;
using System.Diagnostics;

class PeaksSample
{
    static byte[] isp;
    static int[] primes;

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
        int maxN = int.Parse(args[0]);
        int samples = int.Parse(args[1]);
        long seed = long.Parse(args[2]);
        int defLo = 1 << 24;
        int lo = args.Length > 3 ? int.Parse(args[3]) : defLo;
        int hi = args.Length > 4 ? int.Parse(args[4]) : maxN - 1;
        if ((lo & 1) != 0) lo++;
        if ((hi & 1) != 0) hi--;
        Stopwatch sw = Stopwatch.StartNew();
        isp = Sieve(maxN);
        List<int> pl = new List<int>();
        for (int i = 3; i <= maxN; i += 2) if (isp[i] != 0) pl.Add(i);
        primes = pl.ToArray();
        Console.WriteLine("maxN={0} sieve {1:F2}s odd-primes={2} sample-range=[{3},{4}] samples={5}",
            maxN, sw.Elapsed.TotalSeconds, primes.Length, lo, hi, samples);

        int[] S = new int[2 * primes.Length + 8];
        int[] next = new int[2 * primes.Length + 8];
        int maxT = BitLength(maxN) / 5 + 1;
        long[] tests = new long[maxT + 1];
        long[] minUp = new long[maxT + 1], minLo = new long[maxT + 1];
        long[] maxNum = new long[maxT + 1], maxDen = new long[maxT + 1];
        for (int t = 0; t <= maxT; t++) { minUp[t] = long.MaxValue; minLo[t] = long.MaxValue; maxDen[t] = 1; }
        int fails = 0;
        long state = seed & 0x7fffffff;
        if (state == 0) state = 1;
        int count = 0;
        int distinctSampleCount = 0;
        for (int si = 0; si < samples; si++)
        {
            state = (state * 1103515245L + 12345L) & 0x7fffffffL;
            long range = ((long)hi - lo) / 2 + 1;
            int N = lo + 2 * (int)(state % range);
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
            count++;
            bool bad = false;
            for (int t = 0; t < T; t++)
            {
                int m = Step(S, n, next);
                tests[t]++;
                long up = 5L * m - n, lomg = 2L * n - 5L * m;
                if (up < minUp[t]) minUp[t] = up;
                if (lomg < minLo[t]) minLo[t] = lomg;
                if (n > 0 && (long)m * maxDen[t] > maxNum[t] * (long)n) { maxNum[t] = m; maxDen[t] = n; }
                if (n > 0 && n <= 5 * m && 5 * m <= 2 * n) { int[] tmp = S; S = next; next = tmp; n = m; }
                else
                {
                    bad = true; fails++;
                    Console.WriteLine("FAIL N={0} T={1} t={2} |S|={3} |stepS|={4}", N, T, t, n, m);
                    break;
                }
            }
            if (si < 3 || si == samples - 1)
                Console.WriteLine("  sample N={0} T={1} ok={2}", N, T, !bad);
        }
        sw.Stop();
        Console.WriteLine("checked {0} random even N in [{1},{2}]; failures={3}; elapsed {4:F2}s", count, lo, hi, fails, sw.Elapsed.TotalSeconds);
        for (int t = 0; t <= maxT; t++)
        {
            if (tests[t] == 0) continue;
            Console.WriteLine("t={0} tests={1} min(5m-n)={2} min(2n-5m)={3} max m/n={4}/{5}={6:F6}",
                t, tests[t], minUp[t], minLo[t], maxNum[t], maxDen[t], (double)maxNum[t] / maxDen[t]);
        }
    }
}
