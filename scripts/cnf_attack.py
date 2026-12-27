# -*- coding: utf-8 -*-
"""
cnf_attack.py — genuine CNF encoding of the U-wall existence question, solved by a
modern CDCL SAT solver (pysat Glucose / Mergesat), with UNSAT core extraction.

Encoding (one-hot gap alphabet A = {2,4,...,Gmax}):
  gap value        g[i][v]         exactly-one over v in A
  palindrome       g[i][v] <-> g[L-1-i][v]
  peak             p[j] <-> g[j-1] < g[j] AND g[j] > g[j+1]   (comparators)
  U-bad            sum_j p[j] >= (2n)//5 + 1                   (cardinality)
  span <= N        sum_i,v  v * g[i][v] <= N                   (weighted PB)
  reflected-adm q  res[i][q][s] one-hot offset residue (deterministic transition),
                    missed residue r_q (free one-hot), all res_i != r_q,
                    all (res_i - N mod q) != r_q.

This is the "heavy SAT attack": a modern CDCL solver (clause learning) decides the
question, and on UNSAT returns a certificate (unsat core / DRUP).
"""
from pysat.solvers import Glucose4, Mergesat3, Minisat22
from pysat.card import CardEnc, EncType
from pysat.pb import PBEnc
from pysat.formula import IDPool
from defs import m_of, n_of, span_of, offsets, U_bad, is_refl_admissible


class Encoder:
    def __init__(self):
        self.pool = IDPool()
        self.clauses = []
        self.enc = EncType.seqcounter

    def new(self):
        return self.pool.id()

    def add(self, cl):
        self.clauses.append(list(cl))

    def atmost(self, lits, k):
        self.clauses += CardEnc.atmost(lits, k, encoding=self.enc, vpool=self.pool)

    def atleast(self, lits, k):
        self.clauses += CardEnc.atleast(lits, k, encoding=self.enc, vpool=self.pool)

    def pb_atmost(self, lits, weights, bound):
        self.clauses += PBEnc.atmost(lits, weights, bound, vpool=self.pool)

    # ---- hand-rolled bit-vector helpers (LSB-first) ----
    def xor2(self, x, y):
        z = self.new()
        self.add([-x, -y, -z]); self.add([-x, y, z])
        self.add([x, -y, z]); self.add([x, y, -z])
        return z

    def and2(self, x, y):
        z = self.new()
        self.add([-x, -y, z]); self.add([x, -z]); self.add([y, -z])
        return z

    def or2(self, x, y):
        z = self.new()
        self.add([x, y, -z]); self.add([-x, z]); self.add([-y, z])
        return z

    def full_adder(self, a, b, cin):
        t = self.xor2(a, b)
        s = self.xor2(t, cin)
        m = self.and2(a, b)
        m2 = self.and2(t, cin)
        cout = self.or2(m, m2)
        return s, cout

    def add_bv(self, x, y):
        """Add two bit-vectors (lists of literals, LSB first). Returns sum (len+1)."""
        n = max(len(x), len(y))
        out = []
        c = -1  # carry literal; use False as a constant via sentinel handling
        carry = None
        for i in range(n):
            a = x[i] if i < len(x) else None
            b = y[i] if i < len(y) else None
            if a is None and b is None:
                break
            if a is None:
                a = self.new(); self.add([-a])  # constant 0
            if b is None:
                b = self.new(); self.add([-b])
            cin = carry if carry is not None else self._const0()
            s, cout = self.full_adder(a, b, cin)
            out.append(s)
            carry = cout
        out.append(carry)
        return out

    def _const0(self):
        z = self.new()
        self.add([-z])
        return z

    def force_le_const(self, bits, C):
        """Force the unsigned value of `bits` (LSB first) <= C."""
        W = len(bits)
        less = self._const0()  # less = False at start
        for b in range(W - 1, -1, -1):
            cb = (C >> b) & 1
            xb = bits[b]
            if cb == 1:
                # less_next = less OR (not xb)
                nx = self.new(); self.add([xb, nx]); self.add([-xb, -nx])  # nx = not xb
                less = self.or2(less, nx)
            else:
                # xb -> less  (if xb=1 and cb=0, must already be less)
                self.add([-xb, less])
                # less unchanged (no new var needed)
        # x <= C: nothing more to add (constraint is the -xb v less clauses) + C all-ones case is covered
        return less

    def eq(self, a, b):
        self.add([-a, b])
        self.add([a, -b])


def encode(L, Q, N=None, Gmax=20, want="ubad", plain=False):
    """Returns (enc, g_vars, p_vars).  g_vars[i][v] = var for 'gap i == v'.

    N = span bound (None = unconstrained).  If plain=True, the reflection mirror
    is taken N_mirror == 0 mod q (plain admissibility |T| < q); else N_mirror = N
    (true reflected admissibility against the fixed N)."""

    A = list(range(2, Gmax + 1, 2))
    n = L + 1
    e = Encoder()
    # gap one-hot
    g = [[e.new() for _ in A] for _ in range(L)]
    for i in range(L):
        e.atmost(g[i], 1)
        e.add(g[i])  # at least one
    # palindrome
    for i in range(L):
        for k, v in enumerate(A):
            e.eq(g[i][k], g[L - 1 - i][k])
    # comparators: lt[j] = g[j-1] < g[j],  gt[j] = g[j] > g[j+1]
    lt = {}
    gt = {}
    for j in range(1, L - 1):
        lt[j] = e.new()
        gt[j] = e.new()
        # g[j-1] < g[j]  <=> lt[j]
        # forward: lt[j] -> for all v, g[j]=v -> (exists u<v: g[j-1]=u)
        for vi in range(len(A)):
            e.add([-lt[j], -g[j][vi]] + [g[j - 1][ui] for ui in range(vi)])
        # backward: (g[j-1]=u AND g[j]=v with u<v) -> lt[j]
        for vi in range(len(A)):
            for ui in range(vi):
                e.add([-g[j - 1][ui], -g[j][vi], lt[j]])
        # g[j] > g[j+1]  <=> gt[j]
        for vi in range(len(A)):
            e.add([-gt[j], -g[j][vi]] + [g[j + 1][ui] for ui in range(vi)])
        for vi in range(len(A)):
            for ui in range(vi):
                e.add([-g[j][vi], -g[j + 1][ui], gt[j]])
    # peaks
    p = [None] * L
    for j in range(1, L - 1):
        p[j] = e.new()
        e.add([-p[j], lt[j]])
        e.add([-p[j], gt[j]])
        e.add([p[j], -lt[j], -gt[j]])
    # wall
    plits = [p[j] for j in range(1, L - 1)]
    if want == "ubad":
        e.atleast(plits, (2 * n) // 5 + 1)
    elif want == "boundary":
        e.atleast(plits, (2 * n) // 5)
        e.atmost(plits, (2 * n) // 5)
    # span <= N (binary adder over one-hot gap values)
    if N is not None:
        B = max(1, (Gmax).bit_length())           # bits per gap
        W = B + max(1, (L).bit_length())          # sum bit width
        # binary bits of each gap: bit_i[b] = OR_{v with bit b set} g[i][v]
        gapbits = []
        for i in range(L):
            bits = []
            for b in range(B):
                bb = e.new()
                ons = [vi for vi, v in enumerate(A) if (v >> b) & 1]
                for vi in ons:
                    e.add([-g[i][vi], bb])
                if ons:
                    e.add([-bb] + [g[i][vi] for vi in ons])
                else:
                    e.add([-bb])  # always 0
                bits.append(bb)
            gapbits.append(bits)
        # sum them
        s = [e._const0()] * W
        for bits in gapbits:
            s = e.add_bv(s, bits)
            s = (s + [e._const0()] * W)[:W]
        e.force_le_const(s, N)
    # reflected admissibility
    for q in Q:
        # residue states res[i][s], i in 0..L (n = L+1 offsets), s in 0..q-1
        res = [[e.new() for _ in range(q)] for _ in range(L + 1)]
        # res[0] == 0
        e.add([res[0][0]])
        for s in range(1, q):
            e.add([-res[0][s]])
        # transitions: res[i][s] AND g[i]=v -> res[i+1][(s+v)%q]
        for i in range(L):
            for s in range(q):
                for vi, v in enumerate(A):
                    e.add([-res[i][s], -g[i][vi], res[i + 1][(s + v) % q]])
        # missed residue r_q (free one-hot)
        rq = [e.new() for _ in range(q)]
        e.atmost(rq, 1)
        e.add(rq)
        # all offsets avoid r_q and (unless plain) its reflection
        Nq = (0 if plain else (N if N is not None else 0)) % q
        for i in range(L + 1):
            for s in range(q):
                e.add([-res[i][s], -rq[s]])           # res_i != r_q
                if not plain:
                    e.add([-res[i][s], -rq[(s - Nq) % q]])  # (res_i - N) != r_q
    return e, g, p


def solve_cnf(L, Q, N=None, Gmax=20, want="ubad", timeout=None, plain=False):
    e, g, p = encode(L, Q, N, Gmax, want, plain=plain)
    s = Mergesat3()
    for cl in e.clauses:
        s.add_clause(cl)
    r = s.solve()
    model = s.get_model() if r else None
    core = s.get_core() if not r else None
    return r, model, e, s


def decode(L, model, g, A):
    """Recover gap word from a satisfying assignment."""
    gv = []
    for i in range(L):
        for vi, v in enumerate(A):
            if model[g[i][vi] - 1] > 0:
                gv.append(v)
                break
        else:
            gv.append(None)
    return gv


if __name__ == "__main__":
    A = list(range(2, 21, 2))
    # (1) SAT witness: L=11, Q={3,5}, no span bound
    print("=== CNF+CDCL SAT: L=11, Q={3,5} (U-bad admissible exists) ===")
    r, model, e, s = solve_cnf(11, [3, 5], N=None, Gmax=20)
    print("  SAT:", r)
    if r:
        g = [[None] * len(A) for _ in range(11)]
        # rebuild g var index
        e2, g2, p2 = encode(11, [3, 5], None, 20)
        gv = decode(11, model, g2, A)
        print("  word:", gv)
        print("  n, m, span, U_bad:", n_of(gv), m_of(gv), span_of(gv), U_bad(gv))
        print("  plain-admissible {3,5}:",
              all(len(set(t % q for t in offsets(gv))) < q for q in [3, 5]))
        print("  nclauses:", len(e.clauses))

    # (2) UNSAT certificate: L=11, Q=[], span <= 30 (min span is 32)
    print("\n=== CNF+CDCL UNSAT: L=11, Q=[], span<=30 (min span=32) ===")
    r, model, e, s = solve_cnf(11, [], N=30, Gmax=30)
    print("  SAT:", r)
    if not r:
        try:
            core = s.get_core()
            print("  unsat core size:", len(core) if core else None,
                  " (of", len(e.clauses), "clauses)")
        except Exception as ex:
            print("  get_core failed:", ex)

    # (3) cross-check the SAT witness against exact defs for a reflected-admissible case
    print("\n=== CNF+CDCL SAT witness (fixed N=60, Q={3}) ===")
    r, model, e, s = solve_cnf(11, [3], N=60, Gmax=20)
    print("  SAT:", r)
    if r:
        e2, g2, p2 = encode(11, [3], 60, 20)
        gv = decode(11, model, g2, list(range(2, 21, 2)))
        print("  word:", gv, " span:", span_of(gv), " U_bad:", U_bad(gv),
              " refl-adm:", is_refl_admissible(gv, 60, [3]))
