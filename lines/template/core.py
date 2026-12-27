# -*- coding: utf-8 -*-
"""
core.py -- combinatorial + arithmetic core for hpe-template (plan 4, falsification side).

Conventions (desk / newtool):
  template = palindrome gap sequence g (length L = n-1), positive even gaps,
  elements s_i = r + pref_i (r = a_1 >= 3 odd free shift), N = 2r + pref_{n-1}.
  d_i = g_i - g_{i-1} (i = 2..n-1), A_i = sign(d_i), S = sum A_i A_{i+1},
  W = 3 - B + 2*T1 + T0, B = A_2 - A_{n-1}.
  Walls (Thm 4, newtool): 5m <= 2n  <=>  S >= -3n/5 - W ;  5m >= n  <=>  S <= n/5 - W.

Local admissibility engine (exact):
  For each prime q <= Q, forbidden shift residues are {-s_i mod q}.
  F_q = free residues mod q.  If the CRT product F = prod F_q is nonempty the
  template is locally admissible (density |F|/P).  If F is empty the ONLY
  possible realizations are exact "pins" r = q - s_i (element a_i equals the
  prime q): enumerate all pins from all q <= Q and value-check (deterministic
  Miller-Rabin).  If no pin works => PROVABLY IMPOSSIBLE (local certificate).
"""
from math import gcd, isqrt

# ---------------------------------------------------------------- prime tools

def sieve_upto(lim):
    """Return boolean numpy-free sieve array via bytearray."""
    if lim < 2:
        return bytearray(lim + 1)
    s = bytearray(b'\x01') * (lim + 1)
    s[0] = s[1] = 0
    for i in range(2, isqrt(lim) + 1):
        if s[i]:
            s[i * i::i] = b'\x00' * (((lim - i * i) // i) + 1)
    return s

_MR_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)  # deterministic < 2^64

def is_prime_mr(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in _MR_BASES:
        if a >= n:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True

def goldbach_full(N, isprime=None):
    """G(N) = {p in [3, N-3] : p and N-p prime} as sorted list."""
    if isprime is None or len(isprime) <= N:
        isprime = sieve_upto(N)
    return [p for p in range(3, N - 2, 2) if isprime[p] and isprime[N - p]]

# ---------------------------------------------------------------- combinatorics

def stats_from_gaps(g):
    """Full peak statistics of a gap sequence (newtool dfpeak.py conventions)."""
    L = len(g)
    n = L + 1
    A = []
    for i in range(1, L):
        dd = g[i] - g[i - 1]
        A.append(1 if dd > 0 else (-1 if dd < 0 else 0))
    # A has length n-2, A[j] = A_{j+2} (1-based)
    m = sum(1 for j in range(len(A) - 1) if A[j] == 1 and A[j + 1] == -1)
    mv = sum(1 for j in range(len(A) - 1) if A[j] == -1 and A[j + 1] == 1)
    C = m + mv
    B = A[0] - A[-1]
    D0 = T1 = T0 = S = 0
    for j in range(len(A) - 1):          # pairs (A_j, A_{j+1}) = (A_i, A_{i+1}), i = 2..n-2
        a0, a1 = A[j], A[j + 1]
        S += a0 * a1
        if a0 == 0 or a1 == 0:
            D0 += 1
        if (a0 == 1 and a1 == 0) or (a0 == 0 and a1 == -1):
            T1 += 1
        if a0 == 0 and a1 == 0:
            T0 += 1
    W = 3 - B + 2 * T1 + T0
    ties = sum(1 for a in A if a == 0)
    TV = sum(abs(g[i] - g[i - 1]) for i in range(1, L))
    span = sum(g)
    # monotone runs
    runs = []
    if A:
        cur = 1
        prev = A[0]
        for a in A[1:]:
            if a != 0 and a == prev:
                cur += 1
            elif a != 0 and a != prev:
                runs.append((prev, cur))
                cur = 1
                prev = a
            else:  # a == 0 breaks a run
                if prev != 0:
                    runs.append((prev, cur))
                cur = 0
                prev = a
        if prev != 0:
            runs.append((prev, cur))
    return dict(n=n, m=m, mv=mv, C=C, B=B, D0=D0, T1=T1, T0=T0, S=S, W=W,
                ties=ties, T=ties, TV=TV, span=span, A=A, runs=runs)

def offsets_from_gaps(g):
    s = [0]
    for x in g:
        s.append(s[-1] + x)
    return s

def wall_verdicts(st):
    """Exact integer-scaled wall verdicts.  Returns dict with margins*5."""
    n, m, S, W = st['n'], st['m'], st['S'], st['W']
    up_ok = 5 * m <= 2 * n
    lo_ok = 5 * m >= n
    up_m5 = -(5 * S + 3 * n + 5 * W)      # >0  <=>  upper wall violated (S < -3n/5 - W)
    lo_m5 = 5 * S - (n - 5 * W)           # >0  <=>  lower wall violated (S >  n/5 - W)
    # Thm-4 equivalence self-check
    assert up_ok == (up_m5 <= 0), (n, m, S, W, up_m5)
    assert lo_ok == (lo_m5 <= 0), (n, m, S, W, lo_m5)
    return dict(up_ok=up_ok, lo_ok=lo_ok, up_margin=up_m5 / 5.0, lo_margin=lo_m5 / 5.0,
                ratio=('nan' if n == 0 else m / n))

def constraint_report(g, verbose=False):
    """Check C1-C6 style constraints and exact identities on a palindrome template."""
    st = stats_from_gaps(g)
    n, m, mv, C, B, D0, T1, T0, S = (st[k] for k in ('n', 'm', 'mv', 'C', 'B', 'D0', 'T1', 'T0', 'S'))
    out = {}
    out['palindrome'] = list(g) == list(g[::-1])
    out['even_positive'] = all(x > 0 and x % 2 == 0 for x in g)
    # C6: strictly monotone run of s gaps has run-sum >= s(s+1)  (automatic, verify)
    #     and the sqrt-law constraint: s(s+1) <= total span for every monotone run
    runs6 = []
    if len(g) >= 2:
        i = 0
        while i < len(g) - 1:
            j = i
            while j < len(g) - 1 and g[j + 1] > g[j]:
                j += 1
            if j > i:
                runs6.append((g[i:j + 1], 'inc'))
            i = j + 1
        i = 0
        while i < len(g) - 1:
            j = i
            while j < len(g) - 1 and g[j + 1] < g[j]:
                j += 1
            if j > i:
                runs6.append((g[i:j + 1], 'dec'))
            i = j + 1
    ok6 = all(sum(rg) >= len(rg) * (len(rg) + 1) for rg, _ in runs6)
    out['C6_span_law'] = ok6
    out['C6_sqrt'] = all(len(r) * (len(r) + 1) <= st['span'] for r, _ in runs6)
    # C5/G5 parity: m = eps (mod 2), eps = 1_{middle gap > its predecessor} for n even
    if n % 2 == 0:
        eps = 1 if g[n // 2 - 1] > g[n // 2 - 2] else 0
    else:
        eps = 0
    out['C5_parity'] = (m % 2 == eps)
    # n odd => central tie, T odd
    if n % 2 == 1:
        out['central_tie'] = (g[(n - 1) // 2 - 1] == g[(n - 1) // 2])
        out['T_odd'] = (st['T'] % 2 == 1)
    # exact identities I3, I11 (I4 follows from I3 since C = m + mv)
    out['I3'] = (2 * (m - mv) == B + D0 - 2 * T1 - T0)
    out['I11'] = (2 * C == (n - 3) - D0 - S)
    out['I4'] = (4 * m - 2 * C == B + D0 - 2 * T1 - T0)
    # G2: m <= TV/4 for even gaps
    out['G2'] = (4 * m <= st['TV'])
    return st, out

# ---------------------------------------------------------------- admissibility

def primes_upto(Q):
    if Q < 2:
        return []
    s = bytearray(b'\x01') * (Q + 1)
    s[0] = s[1] = 0
    for i in range(2, isqrt(Q) + 1):
        if s[i]:
            s[i * i::i] = b'\x00' * (((Q - i * i) // i) + 1)
    return [i for i in range(2, Q + 1) if s[i]]

def local_analysis(offsets, Q=47):
    """
    Exact local admissibility of an offset set {s_i} (s_1 = 0, even gaps).
    Returns dict:
      verdict: 'ADMISSIBLE' | 'PINNED' | 'IMPOSSIBLE'
      Fq: per-prime allowed residue lists (for CRT reconstruction at smaller Q)
      r0: one CRT representative of an allowed shift mod P (for ADMISSIBLE)
      density: prod_q |F_q| / q
      pins: list of viable pinned shift values (for PINNED)
      cert: dict with witness prime q and class structure (for IMPOSSIBLE)
    """
    ps = primes_upto(Q)
    P = 1
    for q in ps:
        P *= q
    Fq = {}
    sizeF = 1
    pins = []  # exact candidate values r = q - s_i
    witness = None
    for q in ps:
        classes = {}
        for i, s in enumerate(offsets):
            classes.setdefault(s % q, []).append(i)
        forbidden = set((-s) % q for s in offsets)
        free_q = [r for r in range(q) if r not in forbidden]
        Fq[q] = free_q
        sizeF *= len(free_q)
        for rmod, idxs in classes.items():
            if len(idxs) == 1:
                i = idxs[0]
                r = q - offsets[i]
                if r >= 3:
                    pins.append((q, i, r))
        if witness is None and not free_q:
            witness = (q, classes)
    # exact pin value checks (cheap: only singleton classes with r = q - s_i >= 3)
    ok_pins = []
    seen = set()
    for q, i, r in pins:
        if r % 2 == 0 or r in seen:
            continue
        seen.add(r)
        if all(is_prime_mr(r + s) for s in offsets):
            ok_pins.append(dict(q=q, i=i, r=r))
    if sizeF > 0:
        # CRT representative from min elements of each F_q
        r0 = 0
        mod = 1
        for q in ps:
            y = min(Fq[q])
            inv = pow(mod % q, -1, q)
            t = ((y - r0) * inv) % q
            r0 = r0 + t * mod
            mod *= q
        return dict(verdict='ADMISSIBLE', Fq=Fq, r0=r0, P=mod, nfree=sizeF,
                    density=sizeF / mod, pins=ok_pins, cert=None)
    if ok_pins:
        return dict(verdict='PINNED', Fq=Fq, r0=None, P=P, nfree=0, density=0.0,
                    pins=ok_pins, cert=None)
    return dict(verdict='IMPOSSIBLE', Fq=Fq, r0=None, P=P, nfree=0, density=0.0,
                pins=[], cert=witness)

def crt_classes(Fq, Qs):
    """Enumerate all allowed residues mod primorial(Qs) from per-prime lists."""
    ps = [q for q in primes_upto(Qs) if q in Fq]
    res = [0]
    mod = 1
    for q in ps:
        free_q = Fq[q]
        nres = []
        inv = pow(mod % q, -1, q)
        for x in res:
            for y in free_q:
                t = ((y - x) * inv) % q
                nres.append(x + t * mod)
        res = nres
        mod *= q
    return res, mod

# ---------------------------------------------------------------- embedding search

def search_embed(offsets, isp=None, B=20000000, Q=47, Qs=13, max_r=None):
    """
    Search shifts r >= 3 (odd) making all elements r + s_i prime.
    Uses sieve table up to B over all allowed residue classes mod primorial(Qs),
    then deterministic MR beyond (up to max_r) on a limited number of classes.
    Returns (hits, analysis).  N = 2r + offsets[-1].
    """
    an = local_analysis(offsets, Q)
    if an['verdict'] == 'IMPOSSIBLE':
        return [], an
    hits = [(p['r'], 2 * p['r'] + offsets[-1]) for p in an['pins']]
    if an['verdict'] == 'PINNED':
        return hits[:5], an
    # admissible: enumerate allowed classes mod primorial(Qs)
    res_list, Ps = crt_classes(an['Fq'], Qs)
    if B is not None:
        if isp is None or len(isp) <= B + offsets[-1] + 1:
            isp = sieve_upto(B + offsets[-1] + 1)
        for r0 in res_list:
            r = r0 if r0 >= 3 else r0 + Ps
            if r % 2 == 0:
                r += Ps
            while r + offsets[-1] <= B:
                if all(isp[r + s] for s in offsets):
                    hits.append((r, 2 * r + offsets[-1]))
                    if len(hits) >= 5:
                        return hits, an
                r += Ps
    if max_r is not None and not hits:
        small = primes_upto(1000)
        for r0 in res_list[:64]:
            r = r0 if r0 >= 3 else r0 + Ps
            if r % 2 == 0:
                r += Ps
            while r <= max_r:
                good = True
                for s in offsets:
                    v = r + s
                    for p in small:
                        if v % p == 0:
                            good = False
                            break
                    if not good:
                        break
                if good and all(is_prime_mr(r + s) for s in offsets):
                    hits.append((r, 2 * r + offsets[-1]))
                    if len(hits) >= 5:
                        return hits, an
                r += Ps
    return hits, an

if __name__ == '__main__':
    # self-tests: known real G(N)
    for N in (24, 26, 34, 52, 110, 422, 830, 4834, 5188):
        G = goldbach_full(N)
        g = [G[i + 1] - G[i] for i in range(len(G) - 1)]
        st = stats_from_gaps(g)
        wv = wall_verdicts(st)
        print(N, len(G), st['m'], 'S=', st['S'], 'W=', st['W'],
              'up_ok=', wv['up_ok'], 'lo_ok=', wv['lo_ok'], 'ratio=%.4f' % wv['ratio'])
