# -*- coding: utf-8 -*-
"""
verify_lsr2.py -- exact reduction of LSR-2 (lag-h autocorrelation A_h of the
4-window Goldbach-chain sequence) to reflected k-tuple counts.

Desk convention (lsr/REPORT.md + hpe_notes.md):
  N even; G(N) full antipodal set {p in [3,N-3] : p, N-p prime}, n=|G|;
  gaps g=diff(G) (len n-1), d=diff(g) (len n-2), d_j = g_{j+1}-g_j = G[j+2]-2G[j+1]+G[j];
  D=max|d|, q=2D+1, zeta=e^{2pi i/q}; windows w_j = zeta^{a d_j + b d_{j+1}}, j=0..N_w-1,
  N_w=n-3; L3(a,b)=sum_j w_j; Ghat[t]=(1/n) sum_j zeta^{t g_j};
  i.i.d. gap mean mu(a,b)=Ghat[-a] Ghat[a-b] Ghat[b]; |L3|^2 = sum_h A_h (exact);
  A_h = sum_j w_{j+h} conj(w_j), N_h = N_w - |h|.

This script verifies (1) the 8-element telescoping of A_h with explicit
coefficient vector c_h, (2) the balanced-form equality, (3) A_h = conj(A_{-h}),
(4) the palindrome law d_j = -d_{n-3-j} and reflection law L3(a,b)=L3(-b,-a),
(5) computes delta_h(a,b) = |A_h - N_h |mu|^2|/n and sum_{|h|>=3} delta_h vs the
targets eps^2/2 = 2/225 (U) and 8/225 (L), and the trivial bound 2 sum N_h / n.
"""
import numpy as np
from fractions import Fraction

def sieve(lim):
    s = np.ones(lim + 1, dtype=bool)
    if lim >= 2:
        s[:2] = False
    for i in range(2, int(lim ** 0.5) + 1):
        if s[i]:
            s[i*i::i] = False
    return s

def g_full(N, isp):
    idx = np.arange(3, N // 2 + 1, 2, dtype=np.int64)
    ok = isp[idx] & isp[N - idx]
    half = idx[ok]
    return np.concatenate([half, N - half[::-1]])

def analyze(N, freqs):
    isp = sieve(N)
    G = g_full(N, isp)
    g = np.diff(G).astype(np.int64)
    d = np.diff(g).astype(np.int64)          # len n-2
    n = len(G)
    D = int(np.abs(d).max()); q = 2*D + 1
    Nw = n - 3
    zeta = np.exp(2j*np.pi/q)

    # Ghat via FFT
    ghat = np.zeros(q, complex)
    np.add.at(ghat, (g % q).astype(np.int64), 1.0)
    ghat = np.fft.fft(ghat)/n
    Gt = lambda t: ghat[t % q]

    # palindrome laws (exact)
    d_ok = all(int(d[j]) == -int(d[n-3-j]) for j in range(n-2))
    g_ok = all(int(g[j]) == int(g[n-2-j]) for j in range(n-1))

    hh = np.arange(-(Nw-1), Nw)
    Nh = Nw - np.abs(hh)
    trivial_sum = 2.0*np.sum(Nh[np.abs(hh) >= 3]) / n
    trivial_sum4 = 2.0*np.sum(Nh[np.abs(hh) >= 4]) / n

    print('='*80)
    print('N=%d n=%d D=%d q=%d N_w=%d  palindrome d/g: %s/%s'
          % (N, n, D, q, Nw, d_ok, g_ok))
    print('trivial bound 2*sum_{|h|>=3} N_h/n = %.6f   (>=4): %.6f'
          % (trivial_sum, trivial_sum4))
    print('targets eps^2/2: U=2/225=%.6f  L=8/225=%.6f' % (2/225, 8/225))

    results = []
    for (a, b) in freqs:
        a %= q; b %= q
        w = zeta ** ((a*d[:Nw] + b*d[1:Nw+1]) % q)
        L3 = w.sum()
        mu = Gt(-a)*Gt((a-b) % q)*Gt(b)
        # reflection law L3(a,b)=L3(-b,-a) exact
        w2 = zeta ** (((-b) % q)*d[:Nw] + ((-a) % q)*d[1:Nw+1] % q)
        L3_refl = w2.sum()
        refl_err = abs(L3 - L3_refl)

        # A_h via correlate
        Apos = np.correlate(w, w, mode='full')[Nw-1:]
        Ah = np.concatenate([np.conj(Apos[:0:-1]), Apos])   # h=-(Nw-1)..Nw-1
        id2 = abs(abs(L3)**2 - Ah.sum())
        # conjugation symmetry A_h = conj(A_{-h})
        conj_err = max(abs(Ah[Nw-1+h] - np.conj(Ah[Nw-1-h])) for h in range(1, Nw-1))

        # ---- 8-element telescoping of A_h for a sample of h (incl. h>=4 disjoint) ----
        # c_h on (G[j],G[j+1],G[j+2],G[j+3],G[j+h],G[j+h+1],G[j+h+2],G[j+h+3])
        #   = (-a, 2a-b, 2b-a, -b, a, b-2a, a-2b, b)
        cvec = np.array([(-a) % q, (2*a-b) % q, (2*b-a) % q, (-b) % q,
                         a, (b-2*a) % q, (a-2*b) % q, b], dtype=np.int64)
        v = (G.astype(np.int64) - N//2) % q     # balanced coords mod q
        tel_errs = []
        for h in [3, 4, 5, 10, 40, 120]:
            tau = np.array([0, 1, 2, 3, h, h+1, h+2, h+3])
            # terms j = 0 .. Nw-1-h ; need G[j+h+3] valid -> j <= n-4-h
            jmax = Nw-1-h
            if jmax < 0:
                continue
            tel = 0j
            for j in range(0, jmax+1):
                idx = j + tau
                tel += zeta ** int(np.sum(cvec * v[idx]) % q)
            tel_errs.append((h, abs(tel - Ah[Nw-1+h])))
        # balanced-form check: sum over j of zeta^{sum cvec * v[idx]} == Ah (same as above, mod-q vs int)

        # ---- delta_h and its sum ----
        delta = np.abs(Ah - Nh*abs(mu)**2) / n
        s3 = float(np.sum(delta[np.abs(hh) >= 3]))
        s4 = float(np.sum(delta[np.abs(hh) >= 4]))
        # where is the defect concentrated?
        results.append(dict(a=int(a), b=int(b), absL3=float(abs(L3)), absmu=float(abs(mu)),
                            id2=float(id2), refl_err=float(refl_err), conj_err=float(conj_err),
                            tel_errs=tel_errs, s3=s3, s4=s4,
                            prof=[float(abs(Ah[Nw-1+h])) for h in range(0, 8)]))
        print('-'*80)
        print('(a,b)=(%3d,%3d) |L3|/n=%.4f |mu|=%.4f  id2=%.1e refl=%.1e conj=%.1e'
              % (a, b, abs(L3)/n, abs(mu), id2, refl_err, conj_err))
        print('   telescoping A_h errors (h, |tel - A_h|): %s'
              % ' '.join('(%d,%.1e)' % (h, e) for h, e in tel_errs))
        print('   |A_h| h=0..7: %s' % ' '.join('%.0f' % x for x in results[-1]['prof']))
        print('   sum_{|h|>=3} delta_h = %.6f   (>=4): %.6f   vs U-target 0.00889'
              % (s3, s4))
    return results, G, g, d, q

if __name__ == '__main__':
    freqs = [(1, 0), (1, 1), (1, -1), (2, 1), (3, 1), (2, -2)]
    for N in (2**16, 2**20):
        analyze(N, freqs)
    print('done')
