"""C8 census: find even N where the per-round claim fails, using full set G(N).
Claim: for all t < (1+log2 N)/5, 0<|S|, |S|<=5|step S|, 5|step S|<=2|S|.
Failure = some t in range violates.
"""
import math
from core import sieve

def peaks_of(s):
    """Return list of peak points (left endpoints of strict local maxima of gaps)."""
    if len(s) < 3:
        return []
    out = []
    g_prev = s[1] - s[0]
    for i in range(1, len(s)-1):
        g_cur = s[i+1] - s[i]
        # d_i = g_cur - g_prev (sign at index i, i.e., comparing gap(i) vs gap(i-1))
        # we need d_i>0 and d_{i+1}<0  =>  g_cur>g_prev and g_next<g_cur
        if i+2 <= len(s)-1:
            g_next = s[i+2] - s[i+1]
        else:
            g_next = None
        # peak at s[i]: g_cur > g_prev (d_i>0) and g_next < g_cur (d_{i+1}<0)
        if g_next is not None and g_cur > g_prev and g_next < g_cur:
            out.append(s[i])
        g_prev = g_cur
    return out

def check_N(N, isprime, primes_list):
    """Return (ok, fail_step) where fail_step is the first t that fails, or None."""
    # build full set: all odd primes p < N with N-p prime
    half = N // 2
    small = [p for p in primes_list if p < half and isprime[N - p]]
    full = small + [N - p for p in small]
    full.sort()
    S = full
    T = (1 + math.log2(N)) / 5.0
    max_t = math.ceil(T) - 1
    for t in range(max_t + 1):
        n = len(S)
        step = peaks_of(S)
        m = len(step)
        if not (n > 0 and n <= 5*m and 5*m <= 2*n):
            return (False, t)
        S = step
    return (True, None)

if __name__ == "__main__":
    MAXN = 50000
    ip = sieve(MAXN)
    primes_list = [p for p in range(3, MAXN, 2) if ip[p]]
    fails = []
    for N in range(34, MAXN + 1, 2):
        ok, t = check_N(N, ip, primes_list)
        if not ok:
            fails.append((N, t))
    print(f"scanned even N in [34, {MAXN}]")
    print(f"total failures = {len(fails)}")
    if fails:
        largest = max(f[0] for f in fails)
        print(f"largest failure N = {largest}")
        print(f"31624 in failures? {any(f[0]==31624 for f in fails)}")
        # count failures > 31624
        above = [f for f in fails if f[0] > 31624]
        print(f"failures > 31624: {len(above)}", above[:20])
        print("first 30 failures (N, step):", fails[:30])
