# -*- coding: utf-8 -*-
"""
hpe_epsilon.py -- attack on the bridge hypothesis H(eps) for L-goldbach-hpe18v-peaks.
Phases: 'small' (all even N <= 200000, desk-exact; FFT eps for all even N <= 30000
and every 20th above), 'big' (grid + random + special samples up to 1e7), and the
telescoping/anchor checks inside 'big'. Lean row-wise computation (O(q) memory).
"""
import json, math, random, sys, time, gc
import numpy as np

T0T = time.time()
RNG = random.Random(12345)

def sieve(lim):
    s = np.ones(lim + 1, dtype=bool)
    if lim >= 2:
        s[:2] = False
    for i in range(2, int(lim ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return s

def g_full_small(N, isp):
    idx = np.arange(3, N // 2 + 1, 2, dtype=np.int64)
    ok = isp[idx] & isp[N - idx]
    half = idx[ok]
    return np.concatenate([half, N - half[::-1]])

def g_full_big(N, isp, P):
    j = np.searchsorted(P, N // 2, side='right')
    p = P[:j]
    ok = isp[N - p]
    half = p[ok]
    return np.concatenate([half, N - half[::-1]])

def desk_stats(g):
    n = len(g) + 1
    d = np.diff(g).astype(np.int64)
    A = np.sign(d)
    if len(A) < 2:
        return None
    m = int(((A[:-1] == 1) & (A[1:] == -1)).sum())
    mv = int(((A[:-1] == -1) & (A[1:] == 1)).sum())
    C = m + mv
    B = int(A[0] - A[-1])
    D0 = int(((A[:-1] == 0) | (A[1:] == 0)).sum())
    T1 = int((((A[:-1] == 1) & (A[1:] == 0)) | ((A[:-1] == 0) & (A[1:] == -1))).sum())
    T0 = int(((A[:-1] == 0) & (A[1:] == 0)).sum())
    S = int((A[:-1] * A[1:]).sum())
    ties = int((A == 0).sum())
    D = int(np.abs(d).max())
    return dict(n=n, m=m, mv=mv, C=C, B=B, T1=T1, T0=T0, D0=D0, S=S, ties=ties,
                D=D, maxgap=int(g.max()), meangap=float(g.sum() / (n - 1)),
                W=3 - B + 2 * T1 + T0, d=d)

def eps_measure(d, g, n, profile=False):
    """H(eps) quantities at q = 2D+1. Dense path when q <= 900 (or profile with
    q <= 2000); otherwise lean row-wise path, O(q) memory."""
    D = int(np.abs(d).max())
    q = 2 * D + 1
    di = (d[:-1] % q).astype(np.int64)
    dj = (d[1:] % q).astype(np.int64)
    H = np.bincount(di * q + dj, minlength=q * q).astype(np.complex128).reshape(q, q)
    L3 = np.fft.fft2(H)
    hg = np.bincount(g % q, minlength=q).astype(np.complex128)
    Ghat = np.fft.fft(hg) / n
    kk = np.arange(q)
    Gneg = Ghat[(-kk) % q]
    dense = (q <= 700) or (profile and q <= 2000)
    emax = 0.0
    kstar = lstar = 0
    out = dict(q=q, D=D)
    if dense:
        idx = (kk[None, :] - kk[:, None]) % q
        M = n * (Ghat[:, None] * Ghat[idx] * Gneg[None, :])
        delta = np.abs(L3 - M)
        emax = float(delta.max() / n)
        ij = np.unravel_index(int(delta.argmax()), (q, q))
        kstar, lstar = int(ij[0]), int(ij[1])
        out['M_dense'] = M
        out['delta_dense'] = delta
    else:
        rev = kk[::-1]
        B = 64
        for b0 in range(0, q, B):
            kb = kk[b0:b0 + B]
            idx = (kk[None, :] - kb[:, None]) % q
            Mblk = n * (Ghat[kb][:, None] * Ghat[idx] * Gneg[None, :])
            dblk = np.abs(L3[kb, :] - Mblk)
            m_ = float(dblk.max())
            if m_ > emax * n:
                emax = m_ / n
                flat = int(dblk.argmax())
                kstar = int(kb[flat // q])
                lstar = int(flat % q)
    if kstar > D:
        kstar -= q
    if lstar > D:
        lstar -= q
    out['emax'] = emax
    out['kstar'] = kstar
    out['lstar'] = lstar
    # exact closed-form SDD and X (Thm 5)
    di2 = d[:-1].astype(np.float64)
    dj2 = d[1:].astype(np.float64)
    SDD = float(((np.sign(di2) / 2 - di2 / q) * (np.sign(dj2) / 2 - dj2 / q)).sum())
    X = (2.0 / q) * float((di2 * np.sign(dj2) + dj2 * np.sign(di2)).sum()) \
        - (4.0 / q ** 2) * float((di2 * dj2).sum())
    out['SDD'] = SDD
    out['X'] = X
    cot = 1.0 / np.tan(np.pi * np.arange(1, q) / q)
    Lq = float(np.abs(cot).sum() / (2 * q))
    out['Lq'] = Lq
    # SDD_cot = -(1/4q^2) sum_{a,b=1}^{q-1} cot_a cot_b F(a,b)  (exact: SS-sum = -S1)
    v = L3[1:, 1:] @ cot
    SDD_cot_L3 = -float(np.real(cot @ v)) / (4 * q * q)
    out['SDD_cot_L3'] = SDD_cot_L3
    abs_cot = np.abs(cot)
    if dense:
        M = out['M_dense']
        w = M[1:, 1:] @ cot
        SDD_cot_M = -float(np.real(cot @ w)) / (4 * q * q)
        F = L3[1:, 1:]
        SS_L3 = -0.25 * F.copy()
        SS_L3 += 0.25 * F[:, ::-1]
        SS_L3 += 0.25 * F[::-1, :]
        SS_L3 += 0.25 * F[::-1, ::-1]
        Fm = M[1:, 1:]
        SS_M = -0.25 * Fm.copy()
        SS_M += 0.25 * Fm[:, ::-1]
        SS_M += 0.25 * Fm[::-1, :]
        SS_M += 0.25 * Fm[::-1, ::-1]
        WN = float((np.abs(cot[:, None] * cot[None, :])
                    * np.abs(SS_L3 - SS_M)).sum()) / (q * q)
    else:
        rev = kk[::-1]
        B = 64
        acc = np.zeros(q - 1, dtype=np.complex128)
        for b0 in range(0, q, B):
            kb = kk[b0:b0 + B]
            idx = (kk[None, :] - kb[:, None]) % q
            Mblk = n * (Ghat[kb][:, None] * Ghat[idx] * Gneg[None, :])
            msub = kb >= 1
            acc += cot[kb[msub] - 1] @ Mblk[msub, 1:]
        SDD_cot_M = -float(np.real(cot @ acc)) / (4 * q * q)
        sumSS = 0.0
        for b0 in range(1, q, B):
            kb = kk[b0:b0 + B]
            idx = (kk[None, :] - kb[:, None]) % q
            Mblk = n * (Ghat[kb][:, None] * Ghat[idx] * Gneg[None, :])
            qmb = q - kb
            SSrow = -0.25 * (L3[kb, :] - L3[kb, :][:, rev] - L3[qmb, :]
                             + L3[qmb, :][:, rev])
            Mq = n * (Ghat[qmb][:, None] * Ghat[(kk[None, :] - qmb[:, None]) % q]
                      * Gneg[None, :])
            SSrowM = -0.25 * (Mblk - Mblk[:, rev] - Mq + Mq[:, rev])
            sumSS += float((abs_cot[kb - 1]
                            * (np.abs(SSrow - SSrowM)[:, 1:] * abs_cot).sum(axis=1)).sum())
        WN = sumSS / (q * q)
    out['SDD_cot_M'] = SDD_cot_M
    out['Delta_cot'] = SDD - SDD_cot_M
    out['WN'] = WN
    out['E_N'] = 4 * (SDD - SDD_cot_M) + X
    if profile and dense:
        delta = out['delta_dense']
        out['delta_median'] = float(np.median(delta) / n)
        out['delta_p90'] = float(np.percentile(delta, 90) / n)
        out['delta_p99'] = float(np.percentile(delta, 99) / n)
        Pm = np.fft.ifft2(out['M_dense'])
        out['TV'] = float(0.5 * np.abs(H / n - Pm / n).sum())
        # TV vs the exchangeable (geometric-gap) model law: gaps = 2k, k>=1,
        # P(k) = (1-p)^{k-1} p, mean gap gbar = 2/p -> p = 2/gbar.
        gbar = float(g.sum() / (n - 1))
        pgeo = 2.0 / gbar if gbar > 2 else 1.0
        rgeo = 1.0 - pgeo
        z2 = np.exp(4j * np.pi * kk / q)
        Gg = pgeo * z2 / (1.0 - rgeo * z2)
        Mgeo = n * (Gg[(kk[:, None] - kk[None, :]) % q] * Gg[(-kk)[:, None] % q]
                    * Gg[kk[None, :]])
        out['TV_geo'] = float(0.5 * np.abs(H / n - np.fft.ifft2(Mgeo) / n).sum())
        Kmax = max(1, q // 4)
        out['emax_low'] = float(delta[:Kmax + 1, :Kmax + 1].max() / n)
    return out

def row_out(N, st, e):
    n = st['n']
    S_model = -(n - 3) / 3
    X_model = S_model - 4 * e['SDD_cot_M']   # exact model consistency: S_model = 4*SDD_model + X_model
    E_N = st['S'] - S_model                  # = 4*Delta_cot + (X - X_model), exact
    r = dict(N=N, n=n, m=st['m'], C=st['C'], S=st['S'], W=st['W'], ties=st['ties'],
             D=st['D'], maxgap=st['maxgap'], meangap=st['meangap'],
             q=e['q'], Lq=e['Lq'], emax=e['emax'], kstar=e['kstar'], lstar=e['lstar'],
             SDD=e['SDD'], X=e['X'], Delta_cot=e['Delta_cot'], WN=e['WN'],
             E_N=E_N, X_model=X_model, DeltaX=e['X'] - X_model,
             S_model=S_model,
             slack_U=st['S'] + 3 * n / 5 + st['W'],
             slack_L=n / 5 - st['W'] - st['S'],
             slack_U_model=4 * n / 15 + 1 + st['W'],
             slack_L_model=8 * n / 15 - 1 - st['W'])
    r['eps_needed_U'] = r['slack_U_model'] / (4 * e['Lq'] ** 2 * n)
    r['eps_needed_L'] = r['slack_L_model'] / (4 * e['Lq'] ** 2 * n)
    r['id_S_4SDDX'] = abs(st['S'] - (4 * e['SDD'] + e['X']))
    r['id_SDD_cot'] = abs(e['SDD'] - e['SDD_cot_L3'])
    r['id_EN'] = abs(E_N - (4 * e['Delta_cot'] + (e['X'] - X_model)))
    for kk_ in ('delta_median', 'delta_p90', 'delta_p99', 'TV', 'TV_geo',
                'emax_low'):
        if kk_ in e:
            r[kk_] = e[kk_]
    return r

def phase_small():
    EXACT_LIM = 200000
    FFT_ALL_LIM = 30000
    FFT_STEP = 20
    isp = sieve(EXACT_LIM)
    fdesk = open(r'F:\GoldBach\hpe_work\newtool\hpe-epsilon\results\small_desk.jsonl', 'w')
    feps = open(r'F:\GoldBach\hpe_work\newtool\hpe-epsilon\results\small_eps.jsonl', 'w')
    violL, violU = [], []
    cnt_desk = cnt_eps = 0
    t1 = time.time()
    for N in range(30, EXACT_LIM + 1, 2):
        G = g_full_small(N, isp)
        if len(G) < 5:
            continue
        g = np.diff(G)
        st = desk_stats(g)
        if st is None:
            continue
        n, m, D = st['n'], st['m'], st['D']
        if 5 * m < n:
            violL.append((N, n, m))
        if 5 * m > 2 * n:
            violU.append((N, n, m))
        row = dict(N=N, n=n, m=m, mv=st['mv'], C=st['C'], S=st['S'], B=st['B'],
                   T1=st['T1'], T0=st['T0'], D0=st['D0'], ties=st['ties'],
                   W=st['W'], D=D, maxgap=st['maxgap'], meangap=st['meangap'])
        fdesk.write(json.dumps(row) + '\n')
        cnt_desk += 1
        if cnt_desk % 100 == 0:
            fdesk.flush()
        do_fft = (N <= FFT_ALL_LIM and n >= 30 and D >= 2) or \
                 (N > FFT_ALL_LIM and N % (2 * FFT_STEP) == 0 and n >= 30 and D >= 2)
        if do_fft:
            try:
                e = eps_measure(st['d'], g, n, profile=(N % 200000 == 0))
                r = row_out(N, st, e)
                feps.write(json.dumps(r) + '\n')
                cnt_eps += 1
                if cnt_eps % 50 == 0:
                    feps.flush()
            except MemoryError:
                print('  MEMORY skip N=%d' % N)
        if N % 500 == 0:
            gc.collect()
        if N % 20000 == 0:
            print('  N=%d desk=%d eps=%d %.1fs' % (N, cnt_desk, cnt_eps, time.time() - t1),
                  flush=True)
    fdesk.close()
    feps.close()
    print('small phase done: desk=%d eps=%d violL=%d violU=%d %.1fs'
          % (cnt_desk, cnt_eps, len(violL), len(violU), time.time() - t1))
    print('worst L:', sorted(violL, key=lambda t: -t[1])[:8])
    print('worst U:', sorted(violU, key=lambda t: -t[1])[:8])

def phase_big():
    BIG = 10_000_000
    isp = sieve(BIG)
    P = np.nonzero(isp[3::2])[0] * 2 + 3
    print('sieve big done, pi=%d, %.1fs' % (len(P), time.time() - T0T))
    # anchor checks (report reproduction + telescoping)
    for Nv in (2 ** 16, 2 ** 20):
        Gv = g_full_big(Nv, isp, P)
        gv = np.diff(Gv)
        dv = np.diff(gv)
        qv = 2 * int(np.abs(dv).max()) + 1
        z = np.exp(2j * np.pi / qv)
        dvals = dv.astype(np.int64)
        s = Gv.astype(np.int64)
        N_ = int(s[0] + s[-1])
        vv = s - N_ // 2
        for (kk, ll) in ((1, 0), (2, 1), (3, 5), (qv - 1, 2)):
            ref = sum(z ** (int(kk) * int(dvals[i]) + int(ll) * int(dvals[i + 1]))
                      for i in range(len(dvals) - 1))
            c = (kk, ll - 2 * kk, kk - 2 * ll, ll)
            w1 = sum(z ** (int(c[0]) * int(s[i - 1]) + int(c[1]) * int(s[i])
                           + int(c[2]) * int(s[i + 1]) + int(c[3]) * int(s[i + 2]))
                     for i in range(2, len(s) - 2))
            w2 = sum(z ** (int(c[0]) * int(vv[i - 1]) + int(c[1]) * int(vv[i])
                           + int(c[2]) * int(vv[i + 1]) + int(c[3]) * int(vv[i + 2]))
                     for i in range(2, len(s) - 2))
            print('ANCHOR N=%d q=%d (k,l)=(%d,%d): |L3-s_window|=%.2e |L3-v_window|=%.2e csum=%d'
                  % (Nv, qv, kk, ll, abs(ref - w1), abs(ref - w2), sum(c)))
    N = 2 ** 20
    G = g_full_big(N, isp, P)
    g = np.diff(G)
    d = np.diff(g)
    q2 = N // 2 + 1
    z2 = np.exp(2j * np.pi / q2)
    FG = lambda t: sum(z2 ** (int(t) * int(x)) for x in G)
    L2 = lambda t: sum(z2 ** (int(t) * int(x)) for x in d)
    dec = FG(1) * FG(-2) * FG(1)
    print('ANCHOR decoupling 2^20: |F_G(1)F_G(-2)F_G(1)|=%.3e |L2(1)|=%.3f ratio=%.1f'
          % (abs(dec), abs(L2(1)), abs(dec) / abs(L2(1))))
    # samples
    EXACT_LIM = 200000
    samples = set()
    for N in range(EXACT_LIM, BIG + 1, 20000):
        samples.add(N)
    for _ in range(250):
        samples.add(RNG.randrange(EXACT_LIM + 1, BIG, 2))
    special = [2 ** k for k in range(18, 24)] + [30030, 510510, 9699690,
              7207200, 8648640, 9979200, 5045040, 3603600, 5542680]
    for cap in (5_000_000, 3_000_000):
        for x in range(cap - 1, cap - 4000, -2):
            if isp[x]:
                special.append(2 * x)
                break
    samples.update(s for s in special if s <= BIG and s > EXACT_LIM)
    samples = sorted(samples)
    print('sampled N count:', len(samples))
    fbig = open(r'F:\GoldBach\hpe_work\newtool\hpe-epsilon\results\big.jsonl', 'w')
    t2 = time.time()
    cnt = 0
    for ii, N in enumerate(samples):
        try:
            G = g_full_big(N, isp, P)
            g = np.diff(G)
            st = desk_stats(g)
            if st is None or st['n'] < 30 or st['D'] < 2:
                continue
            e = eps_measure(st['d'], g, st['n'], profile=(ii % 40 == 0))
            r = row_out(N, st, e)
            r['deskU'] = 5 * st['m'] <= 2 * st['n']
            r['deskL'] = 5 * st['m'] >= st['n']
            fbig.write(json.dumps(r) + '\n')
            cnt += 1
            if cnt % 20 == 0:
                fbig.flush()
                gc.collect()
            if ii % 20 == 0:
                print('  [%d/%d] N=%d n=%d D=%d q=%d emax=%.5f %.1fs'
                      % (ii, len(samples), N, st['n'], st['D'], e['q'], e['emax'],
                         time.time() - t2), flush=True)
        except MemoryError:
            print('  !! MEMORY skip N=%d' % N)
            gc.collect()
        except Exception as ex:
            print('  !! N=%d failed: %r' % (N, ex))
    fbig.close()
    print('big phase done: %d rows, %.1fs' % (cnt, time.time() - t2))

if __name__ == '__main__':
    ph = sys.argv[1] if len(sys.argv) > 1 else 'small'
    if ph == 'small':
        phase_small()
    else:
        phase_big()
    print('total %.1fs' % (time.time() - T0T))
