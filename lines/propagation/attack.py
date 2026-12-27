# -*- coding: utf-8 -*-
"""
attack.py -- step-stability (propagation) attack for L-goldbach-hpe18v-peaks.

Step operator = left-endpoint convention (matches HpeGlue.step_eq_image and
PeakReductions): strict peaks at 0-based gap indices, kept = left endpoints,
new gaps = sums of g[p_i : p_{i+1}] between consecutive peak gaps.

Definitions (from PeakReductions.lean / propagation_probe.py):
  n = #elements, m = #peaks, b = #pairs of peaks at distance 2,
  E = sum (len-3)+ over maximal non-peak runs of interior gaps.
Round-0 conditions: n>0, U: 15b<=n, L: 5E+30<=n, Sup: 5m<=2n, Slo: n<=5m.
(U4: U => Sup, L3: L => Slo -- kernel-checked; we verify empirically too.)

Local admissibility: template/core.py engine (per-prime free residues, pins,
IMPOSSIBLE certificates) with Q = max(47, n+2) so that IMPOSSIBLE is rigorous
(any pin is at a covering prime q <= n <= Q).
"""
import sys, os, itertools, json, time
sys.path.insert(0, r'F:\GoldBach\hpe_work\template')
import core
from core import local_analysis, primes_upto, sieve_upto, is_prime_mr, offsets_from_gaps

# --- fast pin check: pin values r = q - s_i satisfy r <= Q, elements <= Q + span
_pin_sieve = sieve_upto(500000)
def fast_is_prime(n):
    if n < len(_pin_sieve):
        return bool(_pin_sieve[n])
    return is_prime_mr(n)
core.is_prime_mr = fast_is_prime  # local_analysis looks up module global


def step_analysis(g):
    """Exact invariants of a gap list g (length n-1), left-endpoint convention."""
    L = len(g)
    n = L + 1
    peaks = [p + 1 for p in range(L - 2) if g[p] < g[p + 1] and g[p + 2] < g[p + 1]]
    m = len(peaks)
    b = sum(1 for i in range(m - 1) if peaks[i + 1] == peaks[i] + 2)
    is_peak = [False] * L
    for p in peaks:
        is_peak[p] = True
    E = 0; R = 0; lam = 0; run = 0
    for i in range(1, L - 1):
        if is_peak[i]:
            if run > 0:
                R += 1
                if run >= 3:
                    E += run - 3
                else:
                    lam += 3 - run
                run = 0
        else:
            run += 1
    if run > 0:
        R += 1
        if run >= 3:
            E += run - 3
        else:
            lam += 3 - run
    new_gaps = [sum(g[peaks[i]:peaks[i + 1]]) for i in range(m - 1)]
    return dict(n=n, m=m, b=b, E=E, R=R, lam=lam, new_gaps=new_gaps)


def conds(st):
    n, m, b, E = st['n'], st['m'], st['b'], st['E']
    return dict(npos=(n > 0), U=(15 * b <= n), L=(5 * E + 30 <= n),
                Sup=(5 * m <= 2 * n), Slo=(n <= 5 * m))


def all_conds(st):
    return all(conds(st).values())


def admissible_offsets(offsets, Q=None):
    """Engine verdict on the offset set (offset 0 = first element)."""
    if Q is None:
        Q = max(47, len(offsets) + 2)
    return local_analysis(list(offsets), Q)


def analyse(g, Q=None):
    """Full round-0/round-1 analysis + local verdict of one gap list."""
    st = step_analysis(g)
    st1 = step_analysis(st['new_gaps'])
    offs = offsets_from_gaps(list(g))
    an = admissible_offsets(offs, Q)
    return dict(g=list(g), st=st, st1=st1, c0=conds(st), c1=conds(st1),
                verdict=an['verdict'], cert=an['cert'],
                pins=an['pins'] if an['pins'] else None)


# ---------------------------------------------------------------- generators

def gen_pal_mod3(alphabet, L):
    """Yield palindromic gap lists (len L) whose offset set spans <= 2 classes
    mod 3, or spans 3 classes with class 0 = {offset 0} (r=3 pin candidate).
    Conservative mod-3 pruning only (everything else decided by the engine)."""
    half = (L + 1) // 2
    combo = [0] * half
    am3 = [(v, v % 3) for v in alphabet]

    def rec(pos, cur, visited, zero_late):
        if pos == half:
            g = combo[:] + list(reversed(combo[:L - half]))
            s = 0
            classes = {0}
            za = False
            for x in g:
                s += x
                c = s % 3
                classes.add(c)
                if c == 0 and s > 0:
                    za = True
            if len(classes) <= 2 or not za:
                yield tuple(g)
            return
        for v, c in am3:
            nc = (cur + c) % 3
            nzl = zero_late or (nc == 0)
            nv = visited | (1 << nc)
            if nv.bit_count() == 3 and nzl:
                continue
            combo[pos] = v
            yield from rec(pos + 1, nc, nv, nzl)

    yield from rec(0, 0, 1, False)


def gen_pal_full(alphabet, L):
    """Unfiltered palindromic gap lists of length L."""
    half = (L + 1) // 2
    for combo in itertools.product(alphabet, repeat=half):
        yield tuple(combo) + tuple(reversed(combo[:L - half]))


# ---------------------------------------------------------------- witnesses

WITNESS = [2, 4, 2, 2, 12, 2, 2, 4, 2, 2, 12, 2, 2, 4, 2, 2, 12, 2,
           2, 4, 2, 2, 4, 2, 2, 4, 2, 2, 4, 2]


def witness_block(h1, h2, reps, tail=None):
    """[2,h1,2,2,h2,2] * reps (+ optional tail)  -- the witness family."""
    g = []
    for _ in range(reps):
        g += [2, h1, 2, 2, h2, 2]
    if tail:
        g += tail
    return g


def block_list(hs):
    """Generalized block list: [[2,h,2] for h in hs] flattened."""
    g = []
    for h in hs:
        g += [2, h, 2]
    return g


def self_test():
    w = analyse(WITNESS)
    assert w['st']['n'] == 31 and w['st']['m'] == 10 and w['st']['b'] == 0 and w['st']['E'] == 0
    assert w['st']['new_gaps'] == [8, 16, 8, 16, 8, 16, 8, 8, 8]
    assert w['st1']['n'] == 10 and w['st1']['m'] == 3 and w['st1']['b'] == 2 and w['st1']['E'] == 0
    assert w['c0']['U'] and w['c0']['L'] and w['c0']['Sup'] and w['c0']['Slo'] and w['c0']['npos']
    assert not w['c1']['U'] and not w['c1']['L']
    assert w['verdict'] == 'IMPOSSIBLE', w['verdict']
    # G(24) = [2,4,2,4,2] -> PINNED r=5, realized; round-1 S-lower fails
    g24 = analyse([2, 4, 2, 4, 2])
    assert g24['verdict'] == 'PINNED' and any(p['r'] == 5 for p in (g24['pins'] or [])), g24
    assert g24['c0']['Sup'] and g24['c0']['Slo'] and (not g24['c1']['Slo'])
    # flat h=210, n=31 -> IMPOSSIBLE q=11
    fl = analyse([210] * 30)
    assert fl['verdict'] == 'IMPOSSIBLE' and fl['cert'][0] == 11, fl
    # [2,6,4]*10 (n=31) -> mod-3 confined but mod-5 full cover: IMPOSSIBLE q=5
    b3 = analyse([2, 6, 4] * 10)
    assert b3['verdict'] == 'IMPOSSIBLE' and b3['cert'][0] == 5, (b3['verdict'], b3['cert'])
    print("self-test OK")


if __name__ == '__main__':
    self_test()
