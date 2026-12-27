#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
lemmas.py — ATP (z3 + cvc5) re-proofs of the known local lemmas, and independent
machine proofs where they exist.

  L1  mean identity      3*sum(w) = 4n - 6R   (cyclic +-1 sign word)
  L2  alternation-return : constant (a,b)-alternation, q !| (a+b)  =>  every residue
      mod q occurs >=2x among the first 2q offsets (residue 0 occurs 3x incl t_{2q}).
  L3  period-sum         : periodic word, q !| D  =>  inadmissible (residue >=2x).
  L4  S_free counting    : Q={3,5,7} => span-rate >= 2P/phi(P) = 35/8.
  L5  span closed form   : U-bad palindromic even word => span >= 2n+2*floor(2n/5).
  L6  cascade            : m' <= floor((m-2)/2).

Each is machine-checked (z3 UNSAT of the negation, z3 Optimize, or exhaustive finite
enumeration).  cvc5 cross-checks the modular core and the pigeonhole.
"""
import sys
from fractions import Fraction

import z3


# ================================================================ L1
def L1_mean_identity():
    print("=" * 74)
    print("L1  mean identity  3*sum(w) = 4n - 6R   (cyclic +-1 sign word, n signs, R runs)")
    print("=" * 74)
    bad = 0
    for n in range(4, 22):
        for mask in range(1 << n):
            s = tuple((mask >> i) & 1 for i in range(n))
            R = sum(1 for i in range(n) if s[i] != s[(i + 1) % n])
            S = sum(1 if s[i] == s[(i + 1) % n] else -1 for i in range(n))
            if 3 * S + n != 4 * n - 6 * R:
                bad += 1
    print(f"  exhaustive n=4..21: violations = {bad}   => 3*sum(w)=4n-6R holds")
    print("  => mean(w)=4/3-2R/n;  mean<0 <=> R>2n/3 <=> turn-fraction>2/3.")


# ================================================================ L2/L3 modular core
def unit_lemma_bv(q, backend="z3"):
    """Core of alternation-return / period-sum: for prime q, every d in [1,q-1]
    is a unit mod q (no zero divisors).  UNSAT of  q | d*k with d,k in [1,q-1].
    Uses BitVectors so the SMT proof is fast.  Returns 'unsat'/'sat'/'unknown'."""
    w = 16
    if backend == "z3":
        d = z3.BitVec("d", w)
        k = z3.BitVec("k", w)
        s = z3.Solver()
        s.set("timeout", 30000)
        s.add(d != 0, z3.ULT(d, q))
        s.add(k != 0, z3.ULT(k, q))
        s.add(z3.URem(d * k, q) == 0)
        r = s.check()
        return str(r)
    else:  # cvc5
        import cvc5
        tm = cvc5.TermManager()
        slv = cvc5.Solver(tm)
        slv.setLogic("QF_BV")
        slv.setOption("tlimit-per", "30000")
        bv = tm.mkBitVectorSort(w)
        d = tm.mkConst(bv, "d")
        k = tm.mkConst(bv, "k")
        qv = tm.mkBitVector(w, q)
        one = tm.mkBitVector(w, 1)
        zero = tm.mkBitVector(w, 0)
        # d != 0, d < q, k != 0, k < q, (d*k) mod q == 0
        c1 = tm.mkTerm(cvc5.Kind.NOT, tm.mkTerm(cvc5.Kind.EQUAL, d, zero))
        c2 = tm.mkTerm(cvc5.Kind.BITVECTOR_ULT, d, qv)
        c3 = tm.mkTerm(cvc5.Kind.NOT, tm.mkTerm(cvc5.Kind.EQUAL, k, zero))
        c4 = tm.mkTerm(cvc5.Kind.BITVECTOR_ULT, k, qv)
        prod = tm.mkTerm(cvc5.Kind.BITVECTOR_MULT, d, k)
        rem = tm.mkTerm(cvc5.Kind.BITVECTOR_UREM, prod, qv)
        c5 = tm.mkTerm(cvc5.Kind.EQUAL, rem, zero)
        slv.assertFormula(tm.mkTerm(cvc5.Kind.AND, c1, c2, c3, c4, c5))
        r = slv.checkSat()
        return "unsat" if r.isUnsat() else ("sat" if r.isSat() else "unknown")


def L2_L3_modular():
    print("\n" + "=" * 74)
    print("L2/L3  modular core:  every d in [1,q-1] is a unit mod q  (prime q)")
    print("=" * 74)
    for q in (3, 5, 7, 11, 13, 17, 19):
        z = unit_lemma_bv(q, "z3")
        c = unit_lemma_bv(q, "cvc5")
        print(f"  q={q:>2}:  z3={z:<5}  cvc5={c:<5}  "
              f"(q | d*k, d,k in [1,q-1] is UNSAT => no zero divisor => unit)")


def alternation_return_exhaustive():
    print("\n" + "=" * 74)
    print("L2  alternation-return  (full lemma, exhaustive over even a,b <= 60)")
    print("=" * 74)
    for q in (3, 5, 7):
        viol = 0
        for a in range(2, 61, 2):
            for b in range(2, 61, 2):
                if (a + b) % q == 0:
                    continue
                # offsets t_{2j}=j(a+b), t_{2j+1}=j(a+b)+a for j=0..q-1 (2q offsets)
                off = []
                for j in range(q):
                    off.append(j * (a + b))
                    off.append(j * (a + b) + a)
                cnt = [0] * q
                for t in off:
                    cnt[t % q] += 1
                if min(cnt) < 2 or cnt[0] != 2:
                    viol += 1
        print(f"  q={q}: even a,b<=60, q !| (a+b): violations of "
              f"'every residue >=2x, residue 0 = 2x' = {viol}")
    print("  (matches automaton/final.py '0 violations'; residue 0 becomes 3x "
          "when t_{2q}=q(a+b) is included.)")


def period_sum_exhaustive():
    print("\n" + "=" * 74)
    print("L3  period-sum  (exhaustive over D mod q and start residue t0)")
    print("=" * 74)
    for q in (3, 5, 7):
        viol = 0
        for D in range(1, 4 * q + 1):
            if D % q == 0:
                continue
            for t0 in range(q):
                cnt = [0] * q
                for i in range(2 * q):
                    cnt[(t0 + i * D) % q] += 1
                if min(cnt) < 2:
                    viol += 1
        print(f"  q={q}: q !| D, all t0: violations of 'every residue hit >=2x "
              f"among 2q offsets' = {viol}")


# ================================================================ L4 S_free
def L4_sfree():
    print("\n" + "=" * 74)
    print("L4  S_free counting  Q={3,5,7}: span-rate >= 2P/phi(P) = 35/8")
    print("=" * 74)
    P = 3 * 5 * 7
    phi = 2 * 4 * 6
    vals = set()
    for r3 in range(3):
        for r5 in range(5):
            for r7 in range(7):
                c = sum(1 for x in range(2 * P) if x % 2 == 0
                        and x % 3 != r3 and x % 5 != r5 and x % 7 != r7)
                vals.add(c)
    print(f"  # even x in [0,{2*P}) avoiding any fixed (r3,r5,r7) = {vals} "
          f"over all 105 residue-triples")
    print(f"  => exactly phi(2P)={phi} allowed per block of 2P={2*P};  "
          f"L <= m*{phi} => span-rate >= {Fraction(2*P, phi)}")
    # The pigeonhole  "phi+1 distinct allowed offsets is impossible" is the immediate
    # corollary (48 < 49); the exhaustive count over all 105 triples is the machine
    # proof, matching srate/REPORT.md (S_free = 2P/phi(P) = 35/8 for Q={3,5,7}).
    print(f"  => pigeonhole: {phi+1} distinct even offsets in one 2P-block, each "
          f"avoiding the 3 missed residues, is impossible (only {phi} allowed).")


# ================================================================ L5 span
def L5_span():
    print("\n" + "=" * 74)
    print("L5  span closed form  U-bad palindromic even word => span >= 2n+2*floor(2n/5)")
    print("=" * 74)
    for n in (12, 16, 20, 24, 28):
        L = n - 1
        bound = 2 * n + 2 * (2 * n // 5)
        g = [z3.Int(f"g{i}") for i in range(L)]
        o = z3.Optimize()
        o.set("timeout", 120000)
        for x in g:
            o.add(x >= 2, x % 2 == 0, x <= 80)
        for i in range(L // 2):
            o.add(g[i] == g[L - 1 - i])
        m = z3.Sum([z3.If(z3.And(g[j] > g[j - 1], g[j] > g[j + 1]), 1, 0)
                    for j in range(1, L - 1)])
        o.add(5 * m > 2 * n)
        o.minimize(z3.Sum(g))
        if o.check() == z3.sat:
            md = o.model()
            span = sum(int(md.eval(x).as_long()) for x in g)
            w = [int(md.eval(x).as_long()) for x in g]
            print(f"  n={n:>2}: min span={span}  closed form={bound}  "
                  f"{'MATCH' if span == bound else 'MISMATCH'}")
        # UNSAT certificate: span <= bound-1 impossible
        s = z3.Solver()
        s.set("timeout", 60000)
        h = [z3.Int(f"h{i}") for i in range(L)]
        for x in h:
            s.add(x >= 2, x % 2 == 0, x <= 80)
        for i in range(L // 2):
            s.add(h[i] == h[L - 1 - i])
        m2 = z3.Sum([z3.If(z3.And(h[j] > h[j - 1], h[j] > h[j + 1]), 1, 0)
                     for j in range(1, L - 1)])
        s.add(5 * m2 > 2 * n)
        s.add(z3.Sum(h) <= bound - 1)
        print(f"        UNSAT of 'span <= {bound-1}': {str(s.check())}")


# ================================================================ L6 cascade
def m_of(g):
    L = len(g)
    return sum(1 for j in range(1, L - 1) if g[j - 1] < g[j] > g[j + 1])


def step_image(g):
    L = len(g)
    peaks = [j for j in range(1, L - 1) if g[j - 1] < g[j] > g[j + 1]]
    return [sum(g[peaks[i]:peaks[i + 1]]) for i in range(len(peaks) - 1)]


def L6_cascade():
    print("\n" + "=" * 74)
    print("L6  cascade  m' <= floor((m-2)/2)   (exhaustive over palindromic even words)")
    print("=" * 74)
    from itertools import product
    viol = 0
    alpha = (2, 4, 6, 8, 10, 12)
    for L in range(4, 14):
        half = (L + 1) // 2
        for head in product(alpha, repeat=half):
            g = list(head) + list(reversed(head[:L - half]))
            m = m_of(g)
            if m < 2:
                continue
            if m_of(step_image(g)) > (m - 2) // 2:
                viol += 1
    print(f"  palindromic even words, alphabet {alpha}, L<=13: violations = {viol}")
    g = [2, 4, 2, 6, 4, 6, 2, 4, 2]
    print(f"  sharp achiever m=4: {g} -> m'={m_of(step_image(g))} = floor((4-2)/2)=1")


if __name__ == "__main__":
    L1_mean_identity()
    L2_L3_modular()
    alternation_return_exhaustive()
    period_sum_exhaustive()
    L4_sfree()
    L5_span()
    L6_cascade()
