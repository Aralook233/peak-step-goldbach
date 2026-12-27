# -*- coding: utf-8 -*-
"""Verify the cleanest admissible U-bad -> non-L-bad counterexamples in detail."""
from fractions import Fraction


def step(g):
    L = len(g)
    peaks = [j for j in range(1, L - 1) if g[j - 1] < g[j] > g[j + 1]]
    new_gaps = [sum(g[peaks[i]:peaks[i + 1]]) for i in range(len(peaks) - 1)]
    return peaks, new_gaps


def offsets(g):
    L = len(g); t = [0] * L; s = 0
    for i in range(L):
        t[i] = s; s += g[i]
    return t


def refl_union_size(g, N, q):
    T = set(t % q for t in offsets(g))
    TN = set((t - N) % q for t in offsets(g))
    return len(T | TN)


def is_pal(g):
    return list(g) == list(reversed(g))


examples = [
    [6, 8, 6, 10, 6, 8, 6, 10, 6, 8, 6],
    [2, 10, 2, 10, 8, 10, 2, 10, 8, 10, 2, 10, 2],
    [4, 12, 2, 12, 6, 10, 2, 10, 6, 12, 2, 12, 4],
]

for g in examples:
    pk, img = step(g)
    n = len(g) + 1; m = len(pk)
    n1 = m; m1 = len(step(img)[0])
    print(f"g={g}")
    print(f"  palindrome={is_pal(g)}, even={all(x%2==0 for x in g)}")
    print(f"  n={n}, m={m}, peaks at {pk}, U-bad(5m>2n)={5*m > 2*n}")
    print(f"  span={max(offsets(g))}")
    print(f"  image={img}, n'={n1}, m'={m1}, m'/n'={Fraction(m1,n1)}")
    print(f"  image L-bad(5m'<n')={5*m1 < n1}")
    # admissibility for a range of even N
    for N in range(max(offsets(g)) + 2, max(offsets(g)) + 2 + 40, 2):
        adm = all(refl_union_size(g, N, q) < q for q in (3, 5, 7, 11))
        if adm:
            print(f"  reflected-admissible mod {{3,5,7,11}} at N={N}: True")
            break
    print()
