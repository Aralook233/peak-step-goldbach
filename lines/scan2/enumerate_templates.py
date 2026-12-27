# -*- coding: utf-8 -*-
"""
enumerate_templates.py -- adversarial realization search, step 1.
Enumerate the dangerous wall-crossing templates for L-goldbach-hpe18v-peaks and
compute their EXACT reflected-admissible N residue classes (mod CRT modulus),
with the smallest admissible N in each class.

Conventions (frozen statement prepare_hpe.json):
  G(N) = {p in [3,N-3] : p, N-p prime} (full symmetric set)
  step(S) keeps left endpoints of strict gap peaks (consecutive a<b<c<d,
  b-a<c-b and d-c<c-b).  Good at generation t iff 0<|S_t| and
  |S_t|<=5|S_{t+1}| and 5|S_{t+1}|<=2|S_t|, i.e. m/n in [1/5,2/5].
Reflected local admissibility (u24/refadm): window offsets s_0=0<...<s_{k-1};
admissible at prime q iff some shift t has <=1 element ==0 mod q (pin = q).

Dangerous templates:
  UPPER wall (5m>2n): strict alternation (m/n -> 1/2); minimal n=12 violator.
  LOWER wall round-0 (5m<n): flat-h (m=0).
  ROUND-1 lower: [2,4,2]^k and F4 block (merged flat -> m'=0).
"""
import json
from functools import reduce

def primes_upto(n):
    if n < 2:
        return []
    s = bytearray(b"\x01") * (n + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, int(n**0.5) + 1):
        if s[i]:
            s[i*i::i] = b"\x00" * (((n - i*i)//i) + 1)
    return [i for i in range(n + 1) if s[i]]

def primorial(n):
    r = 1
    for p in primes_upto(n):
        r *= p
    return r

def prefix_offsets(gaps):
    offs = [0]; s = 0
    for g in gaps:
        s += g
        offs.append(s)
    return offs

def admissible_Nmod_q(gaps, q):
    """N residues mod q for which the reflected tuple is locally admissible at q."""
    offs = prefix_offsets(gaps)
    good = []
    for Nmod in range(q):
        ok = False
        bad = {(-x) % q for x in offs} | {(Nmod - x) % q for x in offs}
        if len(bad) < q:
            ok = True
        else:
            for x in offs:
                t = q - x
                if t < 0:
                    continue
                if sum(1 for y in offs if (t + y) % q == 0) == 1:
                    mx = [y for y in offs if (Nmod - t - y) % q == 0]
                    if len(mx) == 0 or (len(mx) == 1 and Nmod - t - mx[0] == q):
                        ok = True
                        break
        if ok:
            good.append(Nmod)
    return good

def residue_classes(gaps):
    """CRT-combine per-prime admissible N residues over primes q <= n.
    Returns (classes sorted, M).  Stops early if any prime fully obstructs."""
    n = len(prefix_offsets(gaps))
    ps = primes_upto(n)
    classes = [0]
    M = 1
    for q in ps:
        Aq = admissible_Nmod_q(gaps, q)
        if not Aq:
            return [], M  # fully obstructed at q (nothing admissible)
        inv = pow(M % q, -1, q)
        new = []
        for x in classes:
            for y in Aq:
                t = ((y - x) * inv) % q
                new.append(x + t * M)
        classes = new
        M *= q
    return sorted(classes), M

def stats_from_gaps(g):
    L = len(g); n = L + 1
    m = 0
    for i in range(1, L - 1):
        if g[i-1] < g[i] and g[i+1] < g[i]:
            m += 1
    return n, m

def pure_alternation(k, a, b):
    return [a if i % 2 == 0 else b for i in range(2*k+1)]

def smallest_N(classes, M):
    return {r: (r if r >= 2 else r + M) for r in classes}

def main():
    res = {"templates": []}

    # ---------- 1. minimal upper violator (n=12, span 56, 5m-2n = +1)
    g_min = [2,10,2,10,2,4,2,10,2,10,2]
    n, m = stats_from_gaps(g_min)
    classes, M = residue_classes(g_min)
    assert n == 12 and m == 5 and 5*m - 2*n == 1, (n, m)
    print(f"[min-violator] n={n} m={m} 5m-2n={5*m-2*n} span={sum(g_min)} M={M} #classes={len(classes)}")
    print(f"   classes = {classes}")
    res["templates"].append(dict(name="minimal_violator_n12_span56", gaps=g_min,
        n=n, m=m, up_margin=5*m-2*n, M=M, classes=classes, smallest=smallest_N(classes, M)))

    # ---------- 2. pure alternation k=5..12: minimal-span admissible (a,b)
    print("\n=== pure alternation ===")
    for k in range(5, 13):
        n = 2*k+2
        best = None
        for a in range(2, 400, 2):
            if best and (k+1)*a >= best[0]:
                break
            for b in range(a+2, 800, 2):
                span = (k+1)*a + k*b
                if best and span >= best[0]:
                    break
                gaps = pure_alternation(k, a, b)
                cls, M = residue_classes(gaps)
                if cls:
                    best = (span, a, b, cls, M)
                    break
        if best is None:
            print(f"k={k}: no admissible (a,b) in range")
            continue
        span, a, b, cls, M = best
        sm = smallest_N(cls, M)
        smin = min(sm.values())
        print(f"k={k} n={n}: (a,b)=({a},{b}) span={span} M={M} #classes={len(cls)} smallestN={smin}")
        print(f"    classes={cls[:40]}{'...' if len(cls)>40 else ''}")
        res["templates"].append(dict(name=f"alternation_k{k}_n{n}", gaps=pure_alternation(k,a,b),
            n=n, m=k, up_margin=5*k-2*n, M=M, classes=cls, a=a, b=b, span=span, smallest=sm))

    # ---------- 3. big-span alternation+separator palindromes (u24 g9/g10)
    print("\n=== big-span palindromes ===")
    for kk, (run, sep) in [(9, ([30,2280]*10, [2286,2478,6,2478,2286])),
                           (10, ([880,1430]*11, [1474,1680,6,1680,1474]))]:
        g = run + sep + list(reversed(run))
        n, m = stats_from_gaps(g)
        classes, M = residue_classes(g)
        sm = smallest_N(classes, M)
        smin = min(sm.values()) if sm else None
        print(f"big-span k={kk}: n={n} m={m} 5m-2n={5*m-2*n} span={sum(g)} M={M} #classes={len(classes)} smallestN={smin}")
        print(f"    classes={classes[:40]}{'...' if len(classes)>40 else ''}")
        res["templates"].append(dict(name=f"bigspan_k{kk}", gaps=g, n=n, m=m,
            up_margin=5*m-2*n, M=M, classes=classes, smallest=sm))

    # ---------- 4. flat-h AP lower templates (m=0)
    print("\n=== flat-h (AP) lower templates ===")
    for h in (6, 30, 210, 2310):
        gaps = [h]*8
        n, m = stats_from_gaps(gaps)
        assert m == 0
        classes, M = residue_classes(gaps)
        sm = smallest_N(classes, M)
        smin = min(sm.values()) if sm else None
        print(f"flat h={h} n=9: m={m} 5m-n={5*m-n} M={M} #classes={len(classes)} smallestN={smin}")
        res["templates"].append(dict(name=f"flat_h{h}_n9", gaps=gaps, n=n, m=m,
            lo_margin=n-5*m, M=M, classes=classes, smallest=sm))

    # ---------- 5. [2,4,2]^k round-1 lower (expected IMPOSSIBLE, cover q=3)
    print("\n=== [2,4,2]^k round-1 lower ===")
    for k in (3, 6, 10, 26):
        gaps = [2,4,2]*k
        n, m = stats_from_gaps(gaps)
        classes, M = residue_classes(gaps)
        print(f"[2,4,2]^{k}: n={n} m={m} ratio={m/n:.4f} M={M} #admissible-classes={len(classes)}")

    # ---------- 6. F4 block (round-1 lower via merged flat)
    print("\n=== F4 block [h+2,h,h-2,h] ===")
    for h in (6, 12, 30, 210, 2310):
        gaps = [h+2, h, h-2, h]
        n, m = stats_from_gaps(gaps)
        classes, M = residue_classes(gaps)
        sm = smallest_N(classes, M)
        smin = min(sm.values()) if sm else None
        print(f"F4 h={h}: n={n} m={m} span={sum(gaps)} M={M} #classes={len(classes)} smallestN={smin}")

    with open("templates.json", "w") as f:
        json.dump(res, f, indent=1)
    print("\nwrote templates.json")

if __name__ == "__main__":
    main()
