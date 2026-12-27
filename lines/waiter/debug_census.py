"""Debug: examine specific N to verify census failures are real."""
import math
from core import sieve
from census import peaks_of, check_N

def full_set(N, ip):
    half = N // 2
    small = [p for p in range(3, half, 2) if ip[p] and ip[N-p]]
    full = small + [N-p for p in small]
    full.sort()
    return full

def trace(N):
    ip = sieve(N)
    S = full_set(N, ip)
    T = (1 + math.log2(N))/5
    max_t = math.ceil(T)-1
    print(f"N={N}: T=(1+log2 N)/5 = {T:.4f}, max_t = {max_t}")
    for t in range(max_t+1):
        n = len(S)
        step = peaks_of(S)
        m = len(step)
        ok = (n > 0 and n <= 5*m and 5*m <= 2*n)
        print(f"  t={t}: |S|={n}, |step S|={m}, n<=5m? {n<=5*m}, 5m<=2n? {5*m<=2*n}, OK={ok}")
        if not ok:
            print(f"    FAIL at t={t}. S = {S}")
            break
        S = step

for N in [31624, 31642, 31648, 49976, 50000]:
    trace(N)
    print()
