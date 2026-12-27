"""Cross-check peaks_of vs analyze_sorted, and test small-half census convention."""
import math
from core import sieve, analyze_sorted
from census import peaks_of

# 1) verify peaks_of matches analyze_sorted m on anchor
N = 1 << 20
ip = sieve(N)
half = N//2
small = [p for p in range(3, half, 2) if ip[p] and ip[N-p]]
full = small + [N-p for p in small]
full.sort()
r = analyze_sorted(full)
peaks = peaks_of(full)
print("anchor full set: analyze m =", r['m'], " peaks_of len =", len(peaks))

# 2) small-half census
def check_small_half(N, ip):
    half = N//2
    S = sorted(p for p in range(3, half, 2) if ip[p] and ip[N-p])
    T = (1+math.log2(N))/5
    max_t = math.ceil(T)-1
    for t in range(max_t+1):
        n = len(S); m = len(peaks_of(S))
        if not (n>0 and n<=5*m and 5*m<=2*n):
            return (False, t)
        S = peaks_of(S)
    return (True, None)

MAXN = 60000
ip2 = sieve(MAXN)
sf = []
for N in range(34, MAXN+1, 2):
    ok, t = check_small_half(N, ip2)
    if not ok:
        sf.append((N,t))
print(f"\nsmall-half convention: failures in [34,{MAXN}] = {len(sf)}")
if sf:
    print("largest small-half failure:", max(f[0] for f in sf))
    above = [f for f in sf if f[0] > 31624]
    print("small-half failures > 31624:", len(above))
