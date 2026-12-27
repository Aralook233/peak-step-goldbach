# -*- coding: utf-8 -*-
"""fast focused verification + admissible search."""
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
    # (1) exact bound sharpness: max m' per m over small palindromes
    print("=== (1) sharpness of m' <= floor((m-2)/2) ===")
    worst = {}
    achiever = {}
    for L in range(3, 12):
        half = (L + 1) // 2
        for head in product((2, 4, 6, 8), repeat=half):
            g = list(head) + list(reversed(head[:L - half]))
            if not is_pal(g) or not all(x % 2 == 0 for x in g):
                continue
            m = m_of(g)
            if m < 1:
                continue
            m1 = m_of(step(g)[1])
            bound = (m - 2) // 2
            if m1 > worst.get(m, -1):
                worst[m] = m1
                achiever[m] = g
    for m in sorted(worst):
        bound = (m - 2) // 2
        flag = "SHARP" if worst[m] == bound else "NOT sharp"
        print(f"  m={m}: max m'={worst[m]}, bound={bound}, {flag}")
        if worst[m] == bound:
            print(f"      achiever g={achiever[m]}, image={step(achiever[m])[1]}")
    print()

    # (2) MISSION violator
    print("=== (2) MISSION upper-wall violator ===")
    v = [2, 10, 2, 10, 2, 4, 2, 10, 2, 10, 2]
    pv, iv = step(v)
    print(f"  n={n_of(v)}, m={len(pv)}, U-bad={5*len(pv) > 2*n_of(v)}, "
          f"image={iv}, m'={m_of(iv)}, n'={n_of(iv)}, "
          f"image L-bad={5*m_of(iv) < n_of(iv)}")
    # admissibility of v for small N
    Q = (3, 5, 7, 11)
    for N in (62, 64, 128, 256):
        print(f"    N={N}: refl-admissible {Q}: {is_refl_admissible(v, N, Q)}")
    print()

    # (3) primorial-scaled varying alternation: CRT-admissible, breaks cascade
    print("=== (3) primorial-scaled varying alternation ===")
    def primorial(k):
        p = 1
        for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
            if q <= k:
                p *= q
        return p
    base = [2, 10, 4, 10, 2, 10, 4, 10, 2, 10, 4, 10, 2, 10, 4, 10, 2, 10, 4, 10, 2]
    P = primorial(7)  # 2*3*5*7 = 210
    g = [x * P for x in base]
    n, m = n_of(g), m_of(g)
    pk, img = step(g)
    n1, m1 = n_of(img), m_of(img)
    print(f"  P={P}, scaled word: n={n}, m={m}, U-bad={5*m > 2*n}")
    print(f"  image n'={n1}, m'={m1}, m'/n'={Fraction(m1,n1)}, image L-bad={5*m1 < n1}")
    # admissibility mod q | P
    for q in (3, 5, 7):
        print(f"    refl-admissible mod {q} (N=1000): "
              f"{refl_union_size(g, 1000, q) < q}  (union size={refl_union_size(g, 1000, q)})")
    print()

    # (4) small exhaustive: any admissible U-bad word (alphabet {2,4,6,8}, L<=9)
    print("=== (4) small search: reflected-admissible U-bad words ===")
    Q = (3, 5, 7)
    found = 0; scanned = 0
    for L in range(3, 10):
        half = (L + 1) // 2
        for head in product((2, 4, 6, 8), repeat=half):
            g = list(head) + list(reversed(head[:L - half]))
            m = m_of(g); n = n_of(g)
            if not (5 * m > 2 * n):
                continue
            scanned += 1
            adm = any(is_refl_admissible(g, N, Q)
                      for N in range(max(offsets(g)) + 1, max(offsets(g)) + 1 + 200, 2))
            if adm:
                found += 1
                pk, img = step(g)
                m1 = m_of(img); n1 = m
                print(f"  admissible U-bad: g={g}, n={n}, m={m}, "
                      f"image m'={m1} n'={n1}, image L-bad={5*m1 < n1}")
    print(f"  scanned U-bad={scanned}, admissible U-bad found={found}")
