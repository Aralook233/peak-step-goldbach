#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
gen_artifacts.py — dump standard SMT-LIB2 (.smt2) artifacts for the key ATP proofs,
and re-verify each dumped file with z3 from disk (so the artifact is self-standing).

Artifacts:
  artifacts/units_q11.smt2        QF_BV : "no zero divisor mod 11"  (UNSAT)
  artifacts/units_q13.smt2        QF_BV : "no zero divisor mod 13"  (UNSAT)
  artifacts/span_n20_unsat.smt2   QF_LIA: U-bad palindromic span < 2n+2*floor(2n/5) (UNSAT)
  artifacts/bridge_ctrex_n16.smt2 QF_LIA: 3R>2n and no alternating stretch>=5  (SAT)
"""
import os
import z3

ART = os.path.join(os.path.dirname(os.path.abspath(__file__)), "artifacts")
os.makedirs(ART, exist_ok=True)


def dump_and_check(name, solver, expected, logic):
    path = os.path.join(ART, name)
    smt = "(set-logic %s)\n" % logic + solver.to_smt2() + "\n(check-sat)\n"
    with open(path, "w") as f:
        f.write(smt)
    # re-verify from disk
    s2 = z3.Solver()
    s2.set("timeout", 60000)
    s2.from_string(smt)
    r2 = str(s2.check())
    ok = (r2 == expected)
    print(f"  {name:28s}  dumped+rechecked -> {r2:6s}  {'OK' if ok else 'MISMATCH (expected '+expected+')'}")


def units(q):
    w = 16
    d = z3.BitVec("d", w)
    k = z3.BitVec("k", w)
    s = z3.Solver()
    s.add(d != 0, z3.ULT(d, q), k != 0, z3.ULT(k, q), z3.URem(d * k, q) == 0)
    return s


def span(n):
    L = n - 1
    bound = 2 * n + 2 * (2 * n // 5)
    h = [z3.Int(f"g{i}") for i in range(L)]
    s = z3.Solver()
    for x in h:
        s.add(x >= 2, x % 2 == 0, x <= 80)
    for i in range(L // 2):
        s.add(h[i] == h[L - 1 - i])
    m = z3.Sum([z3.If(z3.And(h[j] > h[j - 1], h[j] > h[j + 1]), 1, 0)
                for j in range(1, L - 1)])
    s.add(5 * m > 2 * n)
    s.add(z3.Sum(h) <= bound - 1)
    return s


def bridge(n, ell):
    s = [z3.Int(f"s{i}") for i in range(n)]
    sol = z3.Solver()
    for x in s:
        sol.add(x >= 0, x <= 1)
    R = z3.Sum([z3.If(s[i] != s[(i + 1) % n], 1, 0) for i in range(n)])
    sol.add(3 * R > 2 * n)
    for i in range(n):
        breaks = []
        for j in range(ell):
            expected = z3.If((j & 1) == 1, 1 - s[i], s[i])
            breaks.append(s[(i + j) % n] != expected)
        sol.add(z3.Or(breaks))
    return sol


if __name__ == "__main__":
    print("Generating SMT-LIB artifacts in artifacts/ ...")
    dump_and_check("units_q11.smt2", units(11), "unsat", "QF_BV")
    dump_and_check("units_q13.smt2", units(13), "unsat", "QF_BV")
    dump_and_check("span_n20_unsat.smt2", span(20), "unsat", "QF_LIA")
    dump_and_check("bridge_ctrex_n16.smt2", bridge(16, 5), "sat", "QF_LIA")
    print("done.")
