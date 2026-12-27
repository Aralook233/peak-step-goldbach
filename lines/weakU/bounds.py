# -*- coding: utf-8 -*-
"""
bounds.py — nail the exact combinatorial truth about the cascade, and search
for reflected-admissible U-bad chains whose image is not L-bad.

Finds:
  (1) exact combinatorial bound  m' <= ceil((m-3)/2)  and its sharpness,
  (2) the MISSION upper-wall violator [2,10,2,10,2,4,2,10,2,10,2] and its image,
  (3) whether reflected-admissibility rescues the (false) cascade.
"""
from itertools import product
from fractions import Fraction


def step(g):
    L = len(g)
    peaks = [j for j in range(1, L - 1) if g[j - 1] < g[j] > g[j + 1]]
    new_gaps = [sum(g[peaks[i]:peaks[i + 1]]) for i in range(len(peaks) - 1)]
    return peaks, new_gaps


def m_of(g):
    return len(step(g)[0])


def n_of(g):
    return len(g) + 1


def offsets(g):
    L = len(g); t = [0] * L; s = 0
    for i in range(L):
        t[i] = s; s += g[i]
    return t


def refl_union_size(g, N, q):
    T = set(t % q for t in offsets(g))
    TN = set((t - N) % q for t in offsets(g))
    return len(T | TN)


def is_refl_admissible(g, N, Q):
    return all(refl_union_size(g, N, q) < q for q in Q)


def is_pal(g):
    return list(g) == list(reversed(g))


if __name__ == '__main__':
    # (1) exact bound m' <= ceil((m-3)/2): exhaustive check over all even-gap
    # palindromes with small alphabet & length
    print("=== (1) exact combinatorial bound m' <= ceil((m-3)/2) ===")
    worst = {}
    for L in range(3, 12):  # gap list length
        for g in product((2, 4, 6, 8, 10), repeat=L):
            if not is_pal(g):
                continue
            m = m_of(g)
            if m == 0:
                continue
            m1 = m_of(step(g)[1])
            bound = (m - 2 + 1) // 2  # ceil((m-3)/2)? use exact
            # exact: max peaks in length-(m-1) list = floor((m-2)/2)
            exact_bound = (m - 2) // 2
            if m1 > exact_bound:
                print(f"  VIOLATION: g={g} m={m} m'={m1} > floor((m-2)/2)={exact_bound}")
                break
            worst.setdefault(m, 0)
            worst[m] = max(worst[m], m1)
    print("  max m' per m (exhaustive, alphabet 2..10, palindromic):")
    for m in sorted(worst):
        exact_bound = (m - 2) // 2
        print(f"    m={m}: max m'={worst[m]}, floor((m-2)/2)={exact_bound}, "
              f"ratio={Fraction(worst[m], m)}")
    print()

    # (2) MISSION upper-wall violator
    print("=== (2) MISSION upper-wall violator [2,10,2,10,2,4,2,10,2,10,2] ===")
    v = [2, 10, 2, 10, 2, 4, 2, 10, 2, 10, 2]
    pv, iv = step(v)
    print(f"  v: n={n_of(v)}, m={len(pv)}, peaks={pv}, U-bad={5*len(pv) > 2*n_of(v)}")
    print(f"  image={iv}, m'={m_of(iv)}, n'={n_of(iv)}, L-bad={5*m_of(iv) < n_of(iv)}")
    print()

    # (3) reflected-admissible search: U-bad -> image not L-bad
    print("=== (3) reflected-admissible U-bad chains whose image is NOT L-bad ===")
    Q = (3, 5, 7, 11)
    found = 0
    scanned = 0
    for L in range(3, 16):
        for g in product((2, 4, 6, 8, 10, 12), repeat=L):
            if not is_pal(g) or not all(x % 2 == 0 for x in g):
                continue
            m = m_of(g)
            n = n_of(g)
            if not (5 * m > 2 * n):   # U-bad
                continue
            scanned += 1
            # check reflected admissibility for SOME N (N even >= span; try N in 2..300)
            adm = False
            for N in range(2, 400, 2):
                if N <= max(offsets(g)):
                    continue
                if is_refl_admissible(g, N, Q):
                    adm = True
                    break
            if not adm:
                continue
            m1 = m_of(step(g)[1]); n1 = m
            if not (5 * m1 < n1):     # image NOT L-bad
                found += 1
                if found <= 20:
                    print(f"  U-bad admissible, image NOT L-bad: g={g}, n={n}, m={m}, "
                          f"image m'={m1} n'={n1} m'/n'={Fraction(m1,n1)}")
    print(f"  total U-bad scanned={scanned}, admissible U-bad with non-L-bad image found={found}")
