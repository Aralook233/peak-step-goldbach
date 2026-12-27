"""Final checks: distinct d values, q semantics, W semantics, C10 sqrt2 constant."""
import math
from core import sieve, analyze_sorted
from collections import Counter

N = 1 << 20
ip = sieve(N)
half = N//2
small = [p for p in range(3, half, 2) if ip[p] and ip[N-p]]
full = small + [N-p for p in small]
full.sort()
r = analyze_sorted(full)
d = r['d']; g = r['g']; A = r['A']

print("distinct d values =", len(set(d)))
print("max d =", max(d), " min d =", min(d), " max-min+1 =", max(d)-min(d)+1)
print("distinct gap values =", len(set(g)))

# is 1861 = number of distinct d values? or range+1?
print("q=1861 candidates: range+1 =", max(d)-min(d)+1, " | 2D+1 =", 2*max(abs(x) for x in d)+1)

# W: try more tie conventions
# (a) tie-run = run of equal gaps
zeros = []  # lengths of zero-runs in A
i=0
while i < len(A):
    if A[i]==0:
        j=i
        while j<len(A) and A[j]==0: j+=1
        zeros.append(j-i); i=j
    else: i+=1
B = len(zeros)
T1 = sum(1 for z in zeros if z==1)  # singleton (1 tie)
T0 = sum(1 for z in zeros if z>=2)  # long (>=2 ties)
total_ties = sum(zeros)
long_ties_count = sum(z for z in zeros if z>=2)
print("\ntie zero-run lengths histogram:", Counter(zeros))
print(f"B(runs)={B}, T1(singleton runs)={T1}, T0(long runs)={T0}")
print(f"total ties={total_ties}, ties-in-long-runs={long_ties_count}")
print(f"W=3-B+2T1+T0 (runs) = {3-B+2*T1+T0}")
print(f"W=3-B+2T1+long_ties = {3-B+2*T1+long_ties_count}")

# C10 sqrt2: max E for given span. For monotone ramp E=(4/3)(n-3), span=n(n-1)/2
# E/sqrt(span) -> (4/3)*sqrt(2) = 4*sqrt(2)/3 = 1.8856
print("\nC10: E/sqrt(span) for ramp ->", (4/3)*math.sqrt(2))
print("     sqrt(4*span)/sqrt(span) =", 2.0, "  so E <= sqrt(4 span) has slack 2/(4sqrt2/3)=", 2/(4*math.sqrt(2)/3))
