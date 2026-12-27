# -*- coding: utf-8 -*-
"""Find the exact admissible N (and mod pattern) for the clean counterexample."""
def offsets(g):
    L = len(g); t = [0] * L; s = 0
    for i in range(L):
        t[i] = s; s += g[i]
    return t

def refl_union_size(g, N, q):
    T = set(t % q for t in offsets(g))
    TN = set((t - N) % q for t in offsets(g))
    return len(T | TN)

def step(g):
    L = len(g)
    peaks = [j for j in range(1, L - 1) if g[j - 1] < g[j] > g[j + 1]]
    return peaks, [sum(g[peaks[i]:peaks[i+1]]) for i in range(len(peaks)-1)]

g = [2, 10, 2, 10, 8, 10, 2, 10, 8, 10, 2, 10, 2]
print("offsets mod 3:", sorted(set(t % 3 for t in offsets(g))))
print("offsets mod 5:", sorted(set(t % 5 for t in offsets(g))))
print("offsets mod 7:", sorted(set(t % 7 for t in offsets(g))))
print("offsets mod 11:", sorted(set(t % 11 for t in offsets(g))))
print()
# find N (mod lcm) where admissible for Q=(3,5,7)
import math
lcm = 3*5*7
for N in range(2, 2*lcm+2, 2):
    ok3 = refl_union_size(g, N, 3) < 3
    ok5 = refl_union_size(g, N, 5) < 5
    ok7 = refl_union_size(g, N, 7) < 7
    if ok3 and ok5 and ok7:
        print(f"N={N} (mod {lcm}={N%lcm}): mod3={refl_union_size(g,N,3)}, "
              f"mod5={refl_union_size(g,N,5)}, mod7={refl_union_size(g,N,7)}")
print()
print("N mod 3,5,7 that work (N even):")
works = [N for N in range(2, 2*lcm+2, 2)
         if refl_union_size(g,N,3)<3 and refl_union_size(g,N,5)<5 and refl_union_size(g,N,7)<7]
print("  count:", len(works), "first few:", works[:12])
# also check mod 11 admissibility for those N
any11 = [N for N in works if refl_union_size(g,N,11)<11]
print("  also admissible mod 11 for N in:", any11[:12], "count", len(any11))
