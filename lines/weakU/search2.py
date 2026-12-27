# -*- coding: utf-8 -*-
"""Search for reflected-admissible (mod {3,5,7}) U-bad palindromic even-gap words
whose image is NOT L-bad.  This tests whether admissibility rescues the (false)
combinatorial cascade."""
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
    Q = (3, 5, 7)
    found = 0
    scanned = 0
    admit_total = 0
    # alphabet even 2..12; gap-list length L -> n = L+1
    for L in range(3, 18):
        half = (L + 1) // 2
        for head in product((2, 4, 6, 8, 10, 12), repeat=half):
            g = list(head) + list(reversed(head[:L - half]))
            if not is_pal(g):
                continue
            m = m_of(g); n = n_of(g)
            if not (5 * m > 2 * n):   # U-bad
                continue
            scanned += 1
            span = max(offsets(g))
            adm = False
            for N in range(span + 2, span + 2 + 100, 2):
                if is_refl_admissible(g, N, Q):
                    adm = True
                    break
            if not adm:
                continue
            admit_total += 1
            m1 = m_of(step(g)[1]); n1 = m
            if not (5 * m1 < n1):     # image NOT L-bad
                found += 1
                print(f"  ADMISSIBLE U-bad, image NOT L-bad: g={g}, n={n}, m={m}, "
                      f"image n'={n1} m'={m1} m'/n'={Fraction(m1,n1)}")
    print(f"scanned U-bad={scanned}, admissible U-bad={admit_total}, "
          f"admissible U-bad with non-L-bad image={found}")
