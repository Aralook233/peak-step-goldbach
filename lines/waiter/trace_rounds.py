"""Trace full peak-iteration for powers of 2 and find per-step largest failures."""
import math
from core import sieve
from census import peaks_of

def full_set(N, ip):
    half = N//2
    small = [p for p in range(3, half, 2) if ip[p] and ip[N-p]]
    full = small + [N-p for p in small]
    full.sort()
    return full

def trace_rounds(N, ip):
    S = full_set(N, ip)
    T = (1+math.log2(N))/5
    max_t = math.ceil(T)-1
    rows = []
    for t in range(max_t+1):
        n = len(S); step = peaks_of(S); m = len(step)
        ok = (n>0 and n<=5*m and 5*m<=2*n)
        rows.append((t, n, m, ok))
        if not ok:
            break
        S = step
    return rows, max_t

# trace powers of 2
for k in [16, 18, 20, 22, 24]:
    N = 1<<k
    ip = sieve(N)
    rows, max_t = trace_rounds(N, ip)
    print(f"2^{k}: max_t={max_t}")
    for (t,n,m,ok) in rows:
        print(f"   t={t}: n={n}, m={m}, ratio n/m={n/m if m else 'inf':.2f}, ok={ok}")
    print()

# per-step largest failure under full-set convention up to 60000
print("=== per-step largest failure (full set, N<=60000) ===")
MAXN=60000
ip2 = sieve(MAXN)
largest_by_step = {}
for N in range(34, MAXN+1, 2):
    S = full_set(N, ip2)
    T = (1+math.log2(N))/5
    max_t = math.ceil(T)-1
    for t in range(max_t+1):
        n=len(S); m=len(peaks_of(S))
        if not (n>0 and n<=5*m and 5*m<=2*n):
            if t not in largest_by_step or N > largest_by_step[t]:
                largest_by_step[t] = N
            break
        S = peaks_of(S)
for t in sorted(largest_by_step):
    print(f"largest N failing at t={t}: {largest_by_step[t]}")
