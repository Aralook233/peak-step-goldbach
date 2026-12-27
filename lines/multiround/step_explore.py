# -*- coding: utf-8 -*-
"""
step_explore.py — understand the exact step operator and reproduce lead's claims.

Conventions to test:
  A) attack.py left-endpoint: interior strict peaks of gap word (1-based gap
     index j in 1..L-2 with g[j-1]<g[j]>g[j+1]); kept = left endpoints s_j;
     new gaps = sums of g between consecutive kept.  (No boundary keeping.)
  B) boundary-inclusive: also keep s_0 and s_{L} (both endpoints) as anchors.
  C) offgrid: keep s_i iff g_i > max(g_{i-1}, g_{i+1}) with cyclic-ish handling.
"""
from fractions import Fraction

def sign(x):
    return (x > 0) - (x < 0)

def mean_of_gapword(word):
    L = len(word)
    if L < 3:
        return Fraction(0)
    tot = Fraction(0)
    for i in range(L):
        a = word[(i - 1) % L]
        b = word[i]
        c = word[(i + 1) % L]
        P = sign(b - a) * sign(c - b)
        tot += Fraction(3 * P + 1, 3)
    return tot / L

def step_A(g):
    """attack.py convention: interior strict peaks, left endpoints."""
    L = len(g)
    peaks = [p + 1 for p in range(L - 2) if g[p] < g[p + 1] and g[p + 2] < g[p + 1]]
    new_gaps = [sum(g[peaks[i]:peaks[i + 1]]) for i in range(len(peaks) - 1)]
    return peaks, new_gaps

def step_B(g):
    """boundary-inclusive: keep s_0 and s_L plus interior strict peaks."""
    L = len(g)
    peaks = [p + 1 for p in range(L - 2) if g[p] < g[p + 1] and g[p + 2] < g[p + 1]]
    # kept gap indices (1-based) = peaks, plus left endpoint 0 and right endpoint L
    kept = [0] + sorted(peaks) + [L]
    new_gaps = [sum(g[kept[i]:kept[i + 1]]) for i in range(len(kept) - 1)]
    return peaks, new_gaps

def peaks_of_cyclic(g):
    """peaks in the infinite periodic extension of g (strict local maxima of the
    gap sequence, treating period); returns sorted distinct peak positions mod L."""
    L = len(g)
    pos = set()
    for i in range(L):
        a = g[(i - 1) % L]; b = g[i]; c = g[(i + 1) % L]
        if a < b > c:
            pos.add(i)
    return sorted(pos)

def step_cyclic(g):
    """step on the infinite periodic word, returning the new fundamental period
    (gap values between consecutive peaks in the cyclic order)."""
    L = len(g)
    pk = peaks_of_cyclic(g)
    if len(pk) == 0:
        return []
    # consecutive peak positions in cyclic order
    ng = []
    for i in range(len(pk)):
        a = pk[i]; b = pk[(i + 1) % len(pk)]
        # gap from s_a to s_b = sum of g[a..b-1] (cyclic)
        if b > a:
            s = sum(g[a:b])
        else:
            s = sum(g[a:]) + sum(g[:b])
        ng.append(s)
    return ng

if __name__ == '__main__':
    wstar = (2, 4, 8, 6, 10)
    print("w* =", wstar, " mean =", mean_of_gapword(wstar))
    print("cyclic peaks:", peaks_of_cyclic(wstar), " peak values:", [wstar[p] for p in peaks_of_cyclic(wstar)])
    print("step_A:", step_A(list(wstar)))
    print("step_B:", step_B(list(wstar)))
    print("step_cyclic:", step_cyclic(list(wstar)))
    print()
    # constant alternation (2,4,2,4,2,4,2,4)
    for k in (2, 3, 4):
        w = (2, 4) * k
        print(f"const-alt (2,4)*{k} = {w}: cyclic peaks={peaks_of_cyclic(list(w))}, step_A={step_A(list(w))}, step_cyclic={step_cyclic(list(w))}, mean={mean_of_gapword(w)}")
    print()
    # varying alternation example
    for w in [(2,4,8,6,10), (4,8,2,10,6), (2,6,4,8,6,10)]:
        print(f"w={w}: step_A={step_A(list(w))}, step_cyclic={step_cyclic(list(w))}")
