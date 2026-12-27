// realize.cs -- adversarial realization search for L-goldbach-hpe18v-peaks.
//
// For each dangerous wall-crossing template (palindrome gap sequence), enumerate
// ALL reflected window realizations (t, N) with N <= maxN:
//     t + h_j  prime  and  N - t - h_j  prime   for every offset h_j.
// Equivalently: t in T = {t : t+h_j prime for all j}, u = N-t in U = {u : u-h_j
// prime for all j}, N = t+u.
//
// For each realization, build the full G(N), verify the template's elements are a
// contiguous sorted window, and run the full peak chain to check the walls
// (0<|S|, |S|<=5|S'|, 5|S'|<=2|S|) at every generation.  Report any failure with
// a full certificate, else report coverage.
//
// Usage:
//   realize.exe realize <maxN> <templates.txt> <buildCap> <outPrefix>
//     maxN     : even bound (e.g. 2147483646)
//     buildCap : only build full G(N) for realizations with N <= buildCap
//                (above that a single K-element window cannot move the full m/n
//                 ratio, since |G(N)| ~ N/ln^2 N >> K); counted only.
//
// Single process, low CPU: sieve single-threaded, tuple scans single-threaded,
// G(N) builds <=2 threads.  A 25 ms sleep per template keeps CPU gentle.

using System;
using System.IO;
using System.Collections.Generic;
using System.Diagnostics;
using System.Threading;

class RealizeScan
{
    static uint[] P;              // bit i <-> number i is prime
    static Stopwatch sw;

    static bool IsPrime(long x)
    {
        if (x < 2) return false;
        if (x == 2) return true;
        if ((x & 1) == 0) return false;
        return (P[x >> 6] & (1u << (int)((x >> 1) & 31))) != 0;
    }

    static void BuildSieve(long n)
    {
        P = new uint[(n >> 6) + 2];
        for (int i = 0; i < P.Length; i++) P[i] = 0xFFFFFFFFu;
        if (P.Length > 0) P[0] &= ~1u;          // 1 is not prime
        long lim = (long)Math.Sqrt((double)n) + 1;
        for (long d = 3; d <= lim; d += 2)
        {
            if (IsPrime(d))
            {
                for (long j = d * d; j <= n; j += 2 * d)
                    P[j >> 6] &= ~(1u << (int)((j >> 1) & 31));
            }
        }
    }

    // Build sorted G(N) = {p in [3,N-3] : p, N-p prime}.  Returns |G|.
    static int BuildG(long N, int[] S)
    {
        int h = 0;
        for (long p = 3; p <= N / 2; p += 2)
            if (IsPrime(p) && IsPrime(N - p)) S[h++] = (int)p;
        int mid = (h > 0 && S[h - 1] * 2L == N) ? 1 : 0;
        int lowCount = h - mid;
        for (int i = 0; i < lowCount; i++) S[h + i] = (int)(N - S[lowCount - 1 - i]);
        return 2 * lowCount + mid;
    }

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

    static int BitLength(long x) { int k = 0; while (x > 0) { k++; x >>= 1; } return k; }

    // Find t in S[0..n-1] (sorted); returns index or -1.
    static int IndexOf(int[] S, int n, long t)
    {
        int lo = 0, hi = n - 1;
        while (lo <= hi)
        {
            int mid = (lo + hi) >> 1;
            if (S[mid] == t) return mid;
            if (S[mid] < t) lo = mid + 1; else hi = mid - 1;
        }
        return -1;
    }

    static void Main(string[] args)
    {
        if (args.Length < 5) { Console.WriteLine("usage: realize.exe realize <maxN> <templates.txt> <buildCap> <outPrefix>"); return; }
        long mN = long.Parse(args[1]);
        string tplFile = args[2];
        long buildCap = long.Parse(args[3]);
        string outPrefix = args[4];
        sw = Stopwatch.StartNew();

        Console.WriteLine("realize: maxN={0} buildCap={1}", mN, buildCap);
        long t0 = sw.ElapsedMilliseconds;
        BuildSieve(mN);
        Console.WriteLine("sieve done in {0:F1}s", (sw.ElapsedMilliseconds - t0) / 1000.0);

        var lines = File.ReadAllLines(tplFile);
        using (StreamWriter w = new StreamWriter(outPrefix + ".out.txt"))
        {
          try {
            w.WriteLine("# realize scan for L-goldbach-hpe18v-peaks");
            w.WriteLine("# maxN={0} buildCap={1}", mN, buildCap);
            foreach (string line in lines)
            {
                string s = line.Trim();
                if (s.Length == 0 || s[0] == '#') continue;
                string[] toks = s.Split(new char[] { ' ', '\t' }, StringSplitOptions.RemoveEmptyEntries);
                string name = toks[0];
                int L = toks.Length - 1;
                int[] gaps = new int[L];
                for (int i = 0; i < L; i++) gaps[i] = int.Parse(toks[i + 1]);

                int K = L + 1;
                long[] h = new long[K];
                long acc = 0;
                for (int i = 0; i < K; i++) { h[i] = acc; if (i < L) acc += gaps[i]; }
                long span = acc;

                long t0t = sw.ElapsedMilliseconds;

                // T = {t : t+h_j prime for all j}
                List<long> T = new List<long>();
                for (long t = 3; t + span + 3 <= mN; t += 2)
                {
                    bool ok = true;
                    for (int j = 0; j < K; j++) if (!IsPrime(t + h[j])) { ok = false; break; }
                    if (ok) T.Add(t);
                }
                // U = {u : u-h_j prime for all j}
                List<long> U = new List<long>();
                for (long u = span + 3; u <= mN - 3; u += 2)
                {
                    bool ok = true;
                    for (int j = 0; j < K; j++) if (!IsPrime(u - h[j])) { ok = false; break; }
                    if (ok) U.Add(u);
                }
                long[] Uarr = U.ToArray();

                // total realization count (t+u<=mN)
                long total = 0;
                {
                    int j = Uarr.Length - 1;
                    for (int i = 0; i < T.Count; i++)
                    {
                        while (j >= 0 && T[i] + Uarr[j] > mN) j--;
                        total += (j + 1);
                    }
                }

                // build full G(N) + chain check for realizations with N <= buildCap
                long nBuilt = 0, nContiguous = 0, nFail = 0;
                long failN = -1, failT = -1;
                List<long> failNs = new List<long>();
                int[] S = null, next = null;
                for (int i = 0; i < T.Count; i++)
                {
                    long t = T[i];
                    for (int j = 0; j < Uarr.Length; j++)
                    {
                        long N = t + Uarr[j];
                        if (N > buildCap) break;
                        nBuilt++;
                        int need = (int)(N / Math.Log(N / 2.0)) * 2 + 64;
                        if (S == null || S.Length < need) { S = new int[need]; next = new int[need]; }
                        int n = BuildG(N, S);
                        // contiguity: t+h_j are consecutive in S
                        int idx = IndexOf(S, n, t);
                        bool contig = idx >= 0;
                        if (contig)
                        {
                            for (int q = 1; q < K && contig; q++)
                                contig = (idx + q < n) && (S[idx + q] == t + h[q]);
                        }
                        if (contig) nContiguous++;
                        // full chain
                        int Tdepth = BitLength(N) / 5;
                        int nn = n;
                        int[] cur = S, nx = next;
                        int failGen = -1;
                        for (int g = 0; g < Tdepth; g++)
                        {
                            int m = Step(cur, nn, nx);
                            if (nn > 0 && nn <= 5 * m && 5 * m <= 2 * nn)
                            {
                                int[] tmp = cur; cur = nx; nx = tmp; nn = m;
                            }
                            else { failGen = g; break; }
                        }
                        if (failGen >= 0)
                        {
                            nFail++;
                            if (failN < 0) { failN = N; failT = failGen; }
                            if (failNs.Count < 200 && !failNs.Contains(N)) failNs.Add(N);
                        }
                    }
                }

                string lineOut = string.Format("{0,-28} K={1,3} span={2,8} |T|={3,7} |U|={4,7} realizations={5,9} built={6,7} contiguous={7,7} fails={8}",
                    name, K, span, T.Count, U.Count, total, nBuilt, nContiguous, nFail);
                Console.WriteLine(lineOut);
                w.WriteLine(lineOut);
                if (nFail > 0)
                {
                    failNs.Sort();
                    w.WriteLine("  >>> FAILURES ({0} pairs, distinct N <= {1}):", nFail, failNs.Count);
                    foreach (long fN in failNs) w.WriteLine("      N={0}", fN);
                }
                w.Flush();
                Thread.Sleep(25);
            }
          } catch (Exception e) {
            string msg = "EXCEPTION " + e.GetType().Name + ": " + e.Message + "\n" + e.StackTrace;
            Console.WriteLine(msg);
            w.WriteLine(msg);
            w.Flush();
          }
        }
        sw.Stop();
        Console.WriteLine("TOTAL elapsed {0:F1}s", sw.Elapsed.TotalSeconds);
        File.AppendAllText(outPrefix + ".out.txt", string.Format("TOTAL elapsed {0:F1}s\n", sw.Elapsed.TotalSeconds));
    }
}
