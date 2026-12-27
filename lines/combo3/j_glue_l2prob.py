"""
(J) glue x l2prob — exchangeable peak-statistic constants (exact enumeration).
Verify the exchangeable (uniform-permutation) values used by the conditional theorem:
  m = #peaks = #(+-) adjacent sign pairs,  E[m] = (n-3)/3, Var[m] = 2n/45,
  b = #(+-+-) distance-2 peak pairs, E[b] = 2(n-5)/15,
  c = #components = m - b,  E[c] = (3n-5)/15,
  S = sign autocorr,  E[S] = -(n-3)/3,  E_N = 0.
by exact enumeration over all permutations of M = n-1 gap-ranks.
"""
import itertools, math

def sign_pairs_and_stats(perm):
    """perm is a tuple of M distinct values; return (m, b, S) over its descent word.
    gaps are perm[0..M-1]; A_i = sign(perm[i+1]-perm[i]) for i=0..M-2 (length M-1 = n-2).
    m = #(A_i=+1, A_{i+1}=-1) for i=0..M-3.
    b = #(A_i,A_{i+1},A_{i+2},A_{i+3})=(+,-,+,-) for i=0..M-4.
    S = sum A_i A_{i+1} for i=0..M-3.
    """
    M = len(perm)
    A = [1 if perm[i+1] > perm[i] else -1 for i in range(M-1)]
    m = sum(1 for i in range(len(A)-1) if A[i] == 1 and A[i+1] == -1)
    b = sum(1 for i in range(len(A)-3) if A[i:i+4] == [1,-1,1,-1])
    S = sum(A[i]*A[i+1] for i in range(len(A)-1))
    return m, b, S

def enumerate_stats(M):
    tot = 0
    ms = []; bs = []; Ss = []
    for perm in itertools.permutations(range(M)):
        m, b, S = sign_pairs_and_stats(perm)
        ms.append(m); bs.append(b); Ss.append(S)
        tot += 1
    n = M + 1  # n = number of gaps + 1 = M + 1? gaps = n-1 = M, so n = M+1
    Em = sum(ms)/tot
    Vm = sum(x*x for x in ms)/tot - Em*Em
    Eb = sum(bs)/tot
    ES = sum(Ss)/tot
    return n, Em, Vm, Eb, ES

def main():
    print("Exact exchangeable constants (uniform permutation of M = n-1 gap-ranks):")
    print(f"{'M':>3} {'n=M+1':>6} {'E[m]':>9} {'(n-3)/3':>9} {'Var[m]':>9} {'2n/45':>8} "
          f"{'E[b]':>9} {'2(n-5)/15':>11} {'E[S]':>9} {'-(n-3)/3':>10}")
    for M in range(4, 10):
        n, Em, Vm, Eb, ES = enumerate_stats(M)
        print(f"{M:>3} {n:>6} {Em:>9.4f} {(n-3)/3:>9.4f} {Vm:>9.5f} {2*n/45:>8.5f} "
              f"{Eb:>9.5f} {2*(n-5)/15:>11.5f} {ES:>9.4f} {-(n-3)/3:>10.4f}")
    print()
    # round-0 margins
    print("Round-0 margins (exchangeable point m = (n-3)/3):")
    for n in (30, 100, 1000, 8478):
        m = (n-3)/3
        U = 2*n/5 - m      # 5m <= 2n  => m <= 2n/5
        L = m - n/5        # n <= 5m   => m >= n/5
        print(f"  n={n}: m/n={m/n:.4f}, U-margin={U:.2f} (={U/n:.4f}n), "
              f"L-margin={L:.2f} (={L/n:.4f}n)")
    print()
    # the glue's sufficient conditions vs exchangeability
    print("Glue sufficient condition b <= n/15  vs  exchangeable b = 2(n-5)/15:")
    for n in (30, 100, 1000, 8478):
        b = 2*(n-5)/15
        print(f"  n={n}: b_exch={b:.2f} ({b/n:.4f}n),  n/15={n/15:.2f} ({1/15:.4f}n), "
              f"b<=n/15 ? {b <= n/15}")
    print("  => exchangeability gives b = 2n/15 > n/15: the glue's U-condition is FALSE")
    print("     under exchangeability. The desk claim still holds (m = n/3 <= 2n/5),")
    print("     but NOT via b <= n/15. Exchangeability bypasses the glue's sufficient conditions.")

if __name__ == '__main__':
    main()
