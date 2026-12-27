# -*- coding: utf-8 -*-
"""
verify_core.py — verify the cascade theorem + admissibility monotonicity
for L-goldbach-hpe18v-peaks multi-round analysis.

Key claims to verify:
 (A) constant alternation (a,b)^k -> flat (a+b)^(k-1) under step.
 (B) reflected admissibility is MONOTONE under step: |T1 U (T1-N)| <= |T0 U (T0-N)|.
 (C) w*=(2,4,8,6,10) image is a constant alternation (14,16) [lead wrote 14,24].
 (D) cascade: turn-dominated -> (eventually) flat -> L-wall death.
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
        a = word[(i - 1) % L]; b = word[i]; c = word[(i + 1) % L]
        P = sign(b - a) * sign(c - b)
        tot += Fraction(3 * P + 1, 3)
    return tot / L

def peaks_cyclic(g):
    """strict local maxima positions (0-based) in the infinite periodic extension."""
    L = len(g)
    pos = []
    for i in range(L):
        if g[(i - 1) % L] < g[i] > g[(i + 1) % L]:
            pos.append(i)
    return pos

def step_cyclic(g):
    """step on infinite periodic word -> new period (gap values between consecutive peaks)."""
    pk = peaks_cyclic(g)
    if not pk:
        return []
    ng = []
    for i in range(len(pk)):
        a = pk[i]; b = pk[(i + 1) % len(pk)]
        if b > a:
            ng.append(sum(g[a:b]))
        else:
            ng.append(sum(g[a:]) + sum(g[:b]))
    return ng

def offsets(g):
    """cumulative offsets t_0..t_{L-1} (L offsets for L gaps)."""
    L = len(g)
    t = [0] * L
    s = 0
    for i in range(L):
        t[i] = s
        s += g[i]
    return t

def refl_union_size(g, N, q):
    """|T U (T-N)| mod q for the periodic word (T = offset set mod q)."""
    T = set(t % q for t in offsets(g))
    TN = set((t - N) % q for t in offsets(g))
    return len(T | TN)

def peak_offsets(g):
    """offset values (t_{p_i}) of kept elements (peaks), cyclic."""
    pk = peaks_cyclic(g)
    t = offsets(g)
    return [t[p] for p in pk]

def refl_union_size_image(g, N, q):
    """|T1 U (T1-N)| mod q for the image word."""
    po = peak_offsets(g)
    if not po:
        return 0
    T1 = set((x - po[0]) % q for x in po)
    T1N = set((x - po[0] - N) % q for x in po)
    return len(T1 | T1N)

if __name__ == '__main__':
    # (A) constant alternation -> flat
    print("=== (A) constant alternation -> flat ===")
    for (a, b, k) in [(2, 4, 3), (2, 4, 4), (6, 8, 3), (4, 10, 4)]:
        w = (a, b) * k
        img = step_cyclic(list(w))
        print(f"  (a,b)^k = ({a},{b})^{k} = {w}: image = {img}, flat? {len(set(img))<=1}")
        assert len(set(img)) == 1 and img[0] == a + b, (w, img)

    # (C) w* image
    print("\n=== (C) w*=(2,4,8,6,10) image ===")
    wstar = (2, 4, 8, 6, 10)
    img = step_cyclic(list(wstar))
    print(f"  w* mean = {mean_of_gapword(wstar)}")
    print(f"  image = {img}  (period-2 constant alternation with values {sorted(set(img))})")
    print(f"  mean(image) = {mean_of_gapword(tuple(img))}")
    img2 = step_cyclic(img)
    print(f"  image^2 = {img2}  (flat? {len(set(img2))<=1})")

    # (B) monotonicity of reflected admissibility
    print("\n=== (B) reflected-admissibility monotonicity ===")
    # test over a range of N and q and words
    tests = [(2, 4, 8, 6, 10), (2, 4, 2, 4, 2, 4), (2, 6, 4, 8, 6, 10),
             (4, 8, 2, 10, 6), (2, 4, 6, 8, 10, 12), (6, 6, 6, 6, 6, 6)]
    viol = 0
    for w in tests:
        g = list(w)
        for N in range(4, 200, 2):
            for q in (3, 5, 7, 11):
                s0 = refl_union_size(g, N, q)
                s1 = refl_union_size_image(g, N, q)
                if s1 > s0:
                    viol += 1
                    print(f"  VIOLATION: w={w} N={N} q={q}: |T0∪(T0-N)|={s0} < |T1∪(T1-N)|={s1}")
    print(f"  monotonicity violations found: {viol}")
    assert viol == 0

    print("\n=== (D) cascade: box-word (extremal) dynamics for small Q ===")
    # extremal miss-1 word (from srate_core): offsets = all even ints in [0,2P) avoiding 1 mod q
    def extremal_word(Q):
        P = 1
        for q in Q:
            P *= q
        allowed = []
        for t in range(0, 2 * P, 2):
            if all(t % q != 1 for q in Q):
                allowed.append(t)
        allowed.sort()
        gaps = []
        for i in range(len(allowed)):
            a = allowed[i]; b = allowed[(i + 1) % len(allowed)]
            gaps.append((b - a) % (2 * P))
        gaps[-1] = 2 * P - allowed[-1]
        return gaps

    for Q in [{3}, {3, 5}, {3, 5, 7}]:
        w = extremal_word(Q)
        P = 1
        for q in Q:
            P *= q
        print(f"  Q={Q}: |w|={len(w)}, period sum={sum(w)} (=2P={2*P}), span-rate={Fraction(sum(w), len(w))}")
        print(f"     mean(w)={mean_of_gapword(tuple(w))}")
        cur = w
        for r in range(1, 6):
            cur = step_cyclic(cur)
            if not cur:
                print(f"     round {r}: DEAD (flat, m=0)")
                break
            print(f"     round {r}: len={len(cur)}, mean={mean_of_gapword(tuple(cur))}, gaps={cur[:8]}...")
