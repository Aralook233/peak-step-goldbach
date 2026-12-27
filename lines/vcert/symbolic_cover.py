# -*- coding: utf-8 -*-
"""
symbolic_cover.py -- symbolic analysis of the middle tie-free V offset set mod q.
Offsets s_k(a) are quadratic polynomials; reduce mod q and, for each residue
a mod q, find the set of classes covered (using k over a full period).
"""
import sympy as sp

a = sp.symbols('a', integer=True)

def middle_offsets_symbolic(n_offsets):
    """Return the list of offsets s_0..s_{4a+1} as polynomials in a.
    gap sequence: [2,4,...,2a, 2a+2, 2a,...,4, 2] ++ [4,...,2a, 2a+2, 2a,...,2]."""
    # left half gaps
    left = []
    left += [2*k for k in range(1, a+1)]            # 2,4,...,2a  (a gaps)
    left += [2*a+2]                                   # peak
    left += [2*a - 2*k for k in range(a-1)]          # 2a,2a-2,...,4  (a-1 gaps)
    left += [2]                                       # min
    mirror = left[:-1][::-1]
    gaps = left + mirror
    offs = [0]
    s = 0
    for g in gaps:
        s = s + g
        offs.append(sp.simplify(s))
    return offs

def covers_mod_q(a_res, q, offs, a_bound=80):
    """Check whether the offset set (evaluated at a = a_res + t*q for t large)
    covers Z/qZ.  We evaluate at a = a_res + q * T for a few T and take union."""
    # Because offsets are quadratic, values mod q depend on a mod q only
    # once k spans a full period.  We sample a = a_res + q*T for T in range.
    covered = set()
    for T in range(0, 40):
        av = a_res + q * T
        if av < 2:
            continue
        # offset count 4a+2
        n = 4*av + 2
        # build offsets numerically (reuse integer formula)
        left = list(range(2, 2*av+1, 2)) + [2*av+2] + list(range(2*av, 2, -2)) + [2]
        mirror = left[:-1][::-1]
        gaps = left + mirror
        s = 0
        vals = [0]
        for g in gaps:
            s += g
            vals.append(s % q)
        covered |= set(vals)
        if len(covered) == q:
            return True
    return False

if __name__ == '__main__':
    offs = middle_offsets_symbolic(a)
    print("offset count:", len(offs))
    print("first few offsets (symbolic):")
    for i in range(min(8, len(offs))):
        print(f"  s_{i} = {offs[i]}")
    print("last few offsets (symbolic):")
    for i in range(len(offs)-4, len(offs)):
        print(f"  s_{i} = {sp.simplify(offs[i])}")
    print()
    for q in (3, 5, 7, 11, 13):
        resid = [r for r in range(q) if covers_mod_q(r, q, offs)]
        print(f"q={q}: covers for a ≡ {resid} (mod {q})")
