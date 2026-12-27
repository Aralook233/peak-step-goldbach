# -*- coding: utf-8 -*-
"""
globalmath.py -- "global math" pass (lead seed): TV bounds, circular/antipodal
balance, parity (mod 2) identities for m(N), and where classical global
theorems fail to bound curvature sign changes.

Setup: full set G(N) = {s_1<...<s_k<N-s_k<...<N-s_1} (desk convention, k=n/2).
gaps g_i = s_{i+1}-s_i (i=1..k-1), h = N-2s_k (middle gap), 2s_1 (wrap gap).
d_i = g_i - g_{i-1}, A_i = sign(d_i).

Claims verified (exact):
 G1 (TV lower sandwich, tie-corrected): TV(g) := sum |d_i| <= R*range(g),
     R = # maximal nonzero-sign runs = C + 1 + Z, C = m + m_v, Z = # run-pairs
     separated by >= 1 zero (Z <= #ties).  Tie-free: Z = 0, m_v <= m+1 ->
     TV <= 2(m+1)*range(g)  (the lead's form; FAILS in general with ties).
 G2 (TV upper): m <= TV/2; for even gaps m <= TV/4 (each downward crossing at
     i consumes |d_i|+|d_{i+1}| >= 4 on disjoint index sets).
 G3 (circular): R_c = F_c exactly (up-steps = down-steps around the closed
     cycle; true turning number 0).  m_c = m_v,c FAILS exactly when ties are
     present; the exact circular identity is
        2(m_c - m_v,c) = D0_c - 2*T1_c - T0_c    (cyclic analogue of I3).
 G4 (antipodal pairing): m = 2*m_half + eps, eps = 1_{h > g_{k-1}} (middle).
 G5 (parity, exact): m == eps (mod 2); m_v == 1_{h < g_{k-1}} (mod 2);
     C = m + m_v == 1_{h != g_{k-1}} (mod 2).   (ties at center: all even.)

Survey verdicts (why classical global theorems give no density bound):
 * Gauss-Bonnet / Hopf index: net turning = 0 (G3 balance) -- parity only.
 * Discrete four-vertex: lower bound m_c >= 2 (one antipodal pair) -- O(1).
 * Borsuk-Ulam: antipodal pairing -> G4/G5 parity -- no counts.
 * 0-dim persistence (elder rule): bijection max<->min around the circle --
   structures but does not bound the NUMBER of pairs.
 * Sturm oscillation: requires g_i to solve a fixed 2nd-order linear
   recurrence; the Goldbach gap sequence is not one.  Discrete maximum
   principle: g discrete-harmonic => no strict peaks; here the deviation
   from harmonicity IS d_i - d_{i+1}, whose crossings we count -- circular.
"""
import random
import numpy as np

def sieve_upto(lim):
    s = np.ones(lim + 1, dtype=bool)
    if lim >= 2:
        s[:2] = False
    for i in range(2, int(lim ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return np.nonzero(s)[0]

def goldbach_full(N, primes):
    isp = np.zeros(N + 1, dtype=bool)
    isp[primes[primes <= N]] = True
    p = primes[(primes >= 3) & (primes <= N - 3)]
    return p[isp[N - p]]

def global_stats(g, wrap):
    """g: linear gap list of the FULL set (palindromic); wrap = 2*s_1."""
    n = len(g) + 1
    gg = np.asarray(g, dtype=np.int64)
    d = np.diff(gg)                     # d_i = g_i - g_{i-1}
    A = np.sign(d).astype(np.int64)
    m = int(((A[:-1] == 1) & (A[1:] == -1)).sum())
    mv = int(((A[:-1] == -1) & (A[1:] == 1)).sum())
    TV = int(np.abs(d).sum())
    rng = int(gg.max() - gg.min())
    G2u4 = (m <= TV / 4.0)
    G2u2 = (m <= TV / 2.0)
    # maximal nonzero-sign runs
    R = 0
    prev = 0
    for a in A:
        if a != 0 and a != prev:
            R += 1
        prev = a
    C = m + mv
    Z = (R - 1 - C) if R >= 1 else 0
    G1 = (Z >= 0) and (TV <= (C + 1 + Z) * rng)
    # circular sequence c = [g_1..g_{n-1}, h, g_{n-1}..g_1, wrap]
    c = np.concatenate([gg, [wrap], gg[::-1]])
    dc = np.diff(np.concatenate([c, [c[0]]]))
    Ac = np.sign(dc).astype(np.int64)
    Rc = int((Ac == 1).sum())
    Fc = int((Ac == -1).sum())
    roll = np.roll(Ac, -1)
    mc = int(((Ac == 1) & (roll == -1)).sum())
    mvc = int(((Ac == -1) & (roll == 1)).sum())
    D0c = int(((Ac == 0) | (roll == 0)).sum())
    T1c = int(((Ac == 1) & (roll == 0)).sum()) + \
          int(((Ac == 0) & (roll == -1)).sum())
    T0c = int(((Ac == 0) & (roll == 0)).sum())
    return dict(n=n, m=m, mv=mv, TV=TV, rng=rng, G1=G1, G2u4=G2u4,
                G2u2=G2u2, R=R, C=C, Z=Z, Rc=Rc, Fc=Fc, mc=mc, mvc=mvc,
                balance=(Rc == Fc), circ_m=(mc == mvc),
                circI3=(2 * (mc - mvc) == D0c - 2 * T1c - T0c))

def parity_stats(x):
    """x: full sorted set (size 2k). Parity identities G4/G5."""
    n = len(x)
    if n % 2 == 1 or n < 8:
        return None
    k = n // 2
    g = (x[1:] - x[:-1]).astype(np.int64)   # length 2k-1: g_1..g_{k-1},h,g_{k-1}..g_1
    s_k = int(x[k - 1])
    h = int(x[k] - x[k - 1])                 # middle gap N - 2 s_k
    glast = int(g[k - 2])                    # g_{k-1}
    d = np.diff(g)
    A = np.sign(d).astype(np.int64)
    m = int(((A[:-1] == 1) & (A[1:] == -1)).sum())
    mv = int(((A[:-1] == -1) & (A[1:] == 1)).sum())
    m_half = int(((A[:k - 2] == 1) & (A[1:k - 1] == -1)).sum())
    eps = 1 if h > glast else 0
    return dict(m=m, mv=mv, m_half=m_half, eps=eps,
                G4=(m == 2 * m_half + eps),
                G5m=(m % 2 == eps % 2),
                G5mv=(mv % 2 == (1 if h < glast else 0)),
                G5C=((m + mv) % 2 == (1 if h != glast else 0)),
                h=h, glast=glast)

def main():
    rng = random.Random(999)
    print('=== G1/G2/G3 on random even-gap sequences (with ties) ===')
    vG1 = vG2u2 = vG2u4 = vbal = vcm = vci3 = 0
    trials = 100000
    for _ in range(trials):
        L = rng.randint(4, 60)
        half = [2 * rng.randint(1, 10) for _ in range(L)]
        g = half + half[::-1]
        wrap = 2 * rng.randint(1, 10)
        st = global_stats(g, wrap)
        if not st['G1']:
            vG1 += 1
        if not st['G2u2']:
            vG2u2 += 1
        if not st['G2u4']:
            vG2u4 += 1
        if not st['balance']:
            vbal += 1
        if not st['circ_m']:
            vcm += 1
        if not st['circI3']:
            vci3 += 1
    print('trials:', trials)
    print(' G1 (TV <= (C+1+Z)rng) viol:', vG1)
    print(' G2 (m <= TV/2) viol:', vG2u2, '  (m <= TV/4) viol:', vG2u4)
    print(' G3 balance (Rc=Fc) viol:', vbal, '  (m_c=m_vc) viol:', vcm,
          '  (circ I3) viol:', vci3)

    print()
    print('=== G1-G5 on real G(N), all even N in [64, 120000] ===')
    primes = sieve_upto(120000)
    vG1 = vG2u2 = vG2u4 = vbal = vcm = vci3 = 0
    vG4 = vG5m = vG5mv = vG5C = 0
    cnt = 0
    TVn = []
    for N in range(64, 120001, 2):
        x = goldbach_full(N, primes)
        if len(x) < 8:
            continue
        cnt += 1
        g = x[1:] - x[:-1]
        wrap = 2 * int(x[0])
        st = global_stats(g, wrap)
        if not st['G1']:
            vG1 += 1
        if not st['G2u2']:
            vG2u2 += 1
        if not st['G2u4']:
            vG2u4 += 1
        if not st['balance']:
            vbal += 1
        if not st['circ_m']:
            vcm += 1
        if not st['circI3']:
            vci3 += 1
        TVn.append(st['TV'] / st['n'])
        ps = parity_stats(x)
        if ps is not None:
            if not ps['G4']:
                vG4 += 1
            if not ps['G5m']:
                vG5m += 1
            if not ps['G5mv']:
                vG5mv += 1
            if not ps['G5C']:
                vG5C += 1
    print('instances:', cnt)
    print(' G1 viol:', vG1, ' G2(TV/2) viol:', vG2u2, ' G2(TV/4) viol:', vG2u4)
    print(' G3 viol: balance', vbal, ' m_c=m_vc', vcm, ' circI3', vci3)
    print(' G4 (m=2m_half+eps) viol:', vG4)
    print(' G5 parity viol: m:', vG5m, ' mv:', vG5mv, ' C:', vG5C)
    med = np.median(TVn)
    print(' median TV/n = %.1f -> TV/range ~ %.1e, so G1 lower bound on m is'
          % (med, med / 60000),
          'vacuous for G(N) (target n/5); G2 upper TV/4 >> 2n/5 also vacuous.')

    print()
    print('=== TV vs bounds margin at N = 2^20 ===')
    N = 2 ** 20
    x = goldbach_full(N, sieve_upto(N))
    g = (x[1:] - x[:-1]).astype(np.int64)
    st = global_stats(g, 2 * int(x[0]))
    n = st['n']
    print(' N =', N, ' n =', n, ' m =', st['m'], ' m_v =', st['mv'],
          ' TV =', st['TV'], ' range =', st['rng'], ' Z =', st['Z'],
          ' R =', st['R'])
    print(' m >= TV/(2 range) - 1 -> %.3f  (target n/5 = %.1f)'
          % (st['TV'] / (2 * st['rng']) - 1, n / 5))
    print(' m <= TV/4 -> %.1f  (target 2n/5 = %.1f)'
          % (st['TV'] / 4, 2 * n / 5))

if __name__ == '__main__':
    main()
