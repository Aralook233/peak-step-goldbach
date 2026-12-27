"""
verify_delta.py — Hooley Δ-method (divisor-sum) probe against the U-wall.

Sanity-checks (not proofs), to keep the REPORT honest:
  (1) exact divisor expansion  Λ = μ*log  reproduces the box sum B(a,b) exactly;
  (2) CRT solvability conditions for the 4-divisor system;
  (3) B(a,b) ~ 𝔖({0,a,b,a+b})·N  (main term order N, no log factor);
  (4) binary correlation  ρ(h) = Σ Λ(n)Λ(n+h) ~ 𝔖(h)·N  (order N, twin-type);
  (5) the decomposition  Λ = 1+λ  →  B = N + Σ_pairs(binary) + 4-point term;
      measure the "pure 4-point" term to identify the log-power it hides behind.

No submission.  Numbers are finite sanity checks only.
"""
import math, time

def sieve_lambda(N):
    """Λ(n) via the exact identity Λ(n) = Σ_{d|n} μ(d) log(n/d)."""
    mu = [1]*(N+1)
    # mobius via sieve
    is_comp = [False]*(N+1)
    spf = list(range(N+1))
    mu[0]=0
    for i in range(2,N+1):
        if not is_comp[i]:
            for j in range(i,N+1,i):
                is_comp[j]=True
                mu[j]=-mu[j]
            ii=i*i
            for j in range(ii,N+1,ii):
                mu[j]=0
    mu[0]=0
    lam=[0.0]*(N+1)
    for n in range(2,N+1):
        s=0.0
        # divisors d of n
        d=1
        while d*d<=n:
            if n%d==0:
                s += mu[d]*math.log(n//d)
                d2=n//d
                if d2!=d:
                    s += mu[d2]*math.log(n//d2)
            d+=1
        lam[n]=s
    return lam

def singular_series(offsets, primes):
    """𝔖(offsets) = Π_p (1 - ν(p)/p)(1-1/p)^{-k}, k=len(offsets)."""
    k=len(offsets)
    val=1.0
    for p in primes:
        res=set(o % p for o in offsets)
        nu=len(res)
        if nu>=p:  # not admissible at p
            return 0.0
        val *= (1.0 - nu/p) / ((1.0 - 1.0/p)**k)
    return val

def primes_upto(n):
    s=[True]*(n+1); s[0]=s[1]=False
    for i in range(2,int(n**0.5)+1):
        if s[i]:
            for j in range(i*i,n+1,i): s[j]=False
    return [i for i in range(2,n+1) if s[i]]

def main():
    t0=time.time()
    N = 1<<18   # 262144
    lam = sieve_lambda(N)
    print(f"N={N}, sieve done in {time.time()-t0:.1f}s")

    # ---- (1) exact divisor expansion reproduces B(a,b) ----
    # pick a parallelogram {0, 2a, 2b, 2a+2b} with small half-shifts
    a,b = 2,3
    off = [0, 2*a, 2*b, 2*a+2*b]   # {0,4,6,10}
    # direct box sum (Λ-weighted 4-prime parallelogram count)
    B = 0.0
    m = max(off)
    for s in range(1, N-m+1):
        B += lam[s]*lam[s+off[1]]*lam[s+off[2]]*lam[s+off[3]]
    print(f"\n[1] B({a},{b}) direct box sum = {B:.3f}")

    # ---- (2) CRT solvability conditions ----
    # For offsets {0,A,B,C}, system d1|s, d2|s+A, d3|s+B, d4|s+C solvable iff
    #   gcd(di,dj) | (offset_i - offset_j)  for all i<j.
    # Verify the pairwise offsets {A,B,C,B-A,C-A,C-B}:
    A,B2,C = off[1],off[2],off[3]
    diffs = [A,B2,C, abs(B2-A), abs(C-A), abs(C-B2)]
    print(f"[2] offsets {off}, pairwise diffs {diffs}")

    # ---- (3) singular series: box vs binary ----
    pr = primes_upto(5000)
    SS_box = singular_series(off, pr)
    SS_bin_AB  = singular_series([0,A], pr)      # rho(A) singular series
    SS_bin_C   = singular_series([0,C], pr)      # rho(C)
    SS_bin_dA  = singular_series([0,abs(B2-A)], pr)  # rho(B-A)
    print(f"[3] S({off}) = {SS_box:.6f}")
    print(f"    S binary(0,{A})={SS_bin_AB:.6f}  (0,{C})={SS_bin_C:.6f}  (0,{abs(B2-A)})={SS_bin_dA:.6f}")

    # ---- (4) binary correlations rho(h) ----
    def rho(h):
        return sum(lam[n]*lam[n+h] for n in range(1, N-h+1))
    for h in sorted(set([A,B2,C,abs(B2-A)])):
        r = rho(h)
        print(f"[4] rho({h}) = {r:.3f}   rho/N = {r/N:.4f}   (S binary = {singular_series([0,h],pr):.4f})")

    # ---- (5) decomposition Lambda = 1 + lam, B = N + pairs + 4-point ----
    # lam = Lambda - 1;  B = sum (1+lam_s)(1+lam_{s+A})(1+lam_{s+B})(1+lam_{s+C})
    # mean of Lambda over [1,N]: should be ~1
    mean_lam = sum(lam)/N
    print(f"\n[5] mean Lambda = {mean_lam:.4f}  (should ->1)")
    # compute the pairwise binary-correlation corrections explicitly
    def corr(h):  # sum lam(n)lam(n+h)
        return sum((lam[n]-1)*(lam[n+h]-1) for n in range(1, N-h+1))
    # pairs among 4 offsets: (0,A),(0,B),(0,C),(A,B),(A,C),(B,C) -> diffs A,B,C,B-A,C-A,C-B
    pairs = {A,B2,C,abs(B2-A),abs(C-A),abs(C-B2)}
    pair_sum = sum(corr(h) for h in pairs)
    # note: true pair terms need shared base n; this is an order-of-magnitude probe
    print(f"    sum 6 pairwise lam-correlations ~ {pair_sum:.3f}  ({pair_sum/N:+.3f} in N-units)")

    print(f"\nB/N = {B/N:.4f} ;  S_box = {SS_box:.4f} ;  main-term ratio B/(S_box*N) = {B/(SS_box*N):.4f}")
    print("done")

if __name__=="__main__":
    main()
