# -*- coding: utf-8 -*-
"""
lsr.py -- long/short-range decomposition of the level-3 error for
L-goldbach-hpe18v-peaks, at N = 2^20 (and a smaller N for the counterexample).

Objects (desk convention, cf. hpe-notes.md / hpe_epsilon.py):
  G(N) full antipodal set, n = |G|, gaps g = diff(G) (length n-1),
  d = diff(g) (length n-2, d_i = g_i - g_{i-1}), D = max|d|, q = 2D+1,
  zeta = exp(2*pi*i/q).
  window terms  w_j = zeta^{a*d_j + b*d_{j+1}},  j = 0..N_w-1, N_w = n-3.
  L3(a,b) = sum_j w_j.
  Ghat[t] = (1/n) sum_j zeta^{t*g_j}.
  natural i.i.d. mean  mu = Ghat[-a]*Ghat[a-b]*Ghat[b].
  report model        M  = n*Ghat[a]*Ghat[a-b]*Ghat[-b]  (= n*conj(mu)  ; sup-invariant).
  lag-h autocorrelation  A_h = sum_j w_{j+h} conj(w_j).
"""
import numpy as np, time, json, math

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

def desk_stats(g):
    n = len(g) + 1
    d = np.diff(g).astype(np.int64)
    A = np.sign(d)
    S = int((A[:-1] * A[1:]).sum())
    ties = int((A == 0).sum())
    D = int(np.abs(d).max())
    B = int(A[0] - A[-1])
    T1 = int((((A[:-1]==1)&(A[1:]==0)) | ((A[:-1]==0)&(A[1:]==-1))).sum())
    T0 = int(((A[:-1]==0)&(A[1:]==0)).sum())
    D0 = int(((A[:-1]==0)|(A[1:]==0)).sum())
    W = 3 - B + 2*T1 + T0
    m = int(((A[:-1]==1)&(A[1:]==-1)).sum())
    return dict(n=n, S=S, ties=ties, D=D, W=W, m=m, d=d, A=A)

def analyze(N):
    isp = sieve(N)
    G = g_full(N, isp)
    g = np.diff(G).astype(np.int64)
    st = desk_stats(g)
    n, d = st['n'], st['d']
    D = st['D']; q = 2*D + 1
    zeta = np.exp(2j*np.pi/q)
    N_w = n - 3
    # gap Fourier transform (over n-1 gaps)
    ghat = np.zeros(q, dtype=np.complex128)
    np.add.at(ghat, (g % q).astype(np.int64), 1.0)
    ghat = np.fft.fft(ghat) / n
    def Gt(t):
        return ghat[t % q]

    # window terms for a set of test frequencies
    tests = [(1,0),(0,1),(1,1),(1,-1),(2,1),(2,0),(1,2),(3,1),(1,3),(2,2),(q//3, q//3)]
    out = dict(N=N, n=n, S=st['S'], D=D, q=q, W=st['W'], m=st['m'])
    rows = []
    for (a,b) in tests:
        a = a % q; b = b % q
        w = np.empty(N_w, dtype=np.complex128)
        z = zeta
        # w_j = zeta^{a d_j + b d_{j+1}}
        da = d[:N_w].astype(np.int64)     # d_j for j=0..N_w-1  (d_2..d_{n-2})
        db = d[1:N_w+1].astype(np.int64)  # d_{j+1}
        ph = (a*da + b*db) % q
        w = zeta ** ph
        L3 = w.sum()
        mu = Gt(-a) * Gt((a - b) % q) * Gt(b)          # natural i.i.d mean
        Mrep = n * Gt(a) * Gt((a-b) % q) * Gt((-b) % q)  # report model
        R_nat = L3 - (N_w)*mu
        R_rep = L3 - Mrep
        # exact second-moment identity |L3|^2 = sum_h A_h
        # A_h = sum_j w_{j+h} conj(w_j); use direct double sum via convolution
        wc = np.conj(w)
        # autocorrelation via FFT for speed/accuracy
        # A_h for h=0..N_w-1  =  correlate(w, w)  =  sum_j w_{j+h} conj w_j
        Apos = np.correlate(w, wc, mode='full')[N_w-1:]  # length N_w: A_h for h=0..N_w-1
        Aneg = np.conj(Apos[1:])[::-1]                   # A_{-h} = conj(A_h), h=1..N_w-1
        Ah = np.concatenate([Aneg[::-1], Apos])          # index h = -(N_w-1)..N_w-1
        sum_Ah = Ah.sum()
        id_second = abs(abs(L3)**2 - sum_Ah)
        # near/far decomposition of |R_nat|^2 = sum_{j,j'} (w_j-mu)(conj w_{j'} - conj mu)
        wc_mu = w - mu
        # exact: |R_nat|^2 = |sum_j (w_j - mu)|^2 ; decompose via double sum
        # far(r) and near(r)
        rvals = [1,2,3,4,5,6,8,10,15,20,30,50]
        near_mod = []; far_mod = []; far_defect = []
        Nf = N_w
        # precompute full double-sum pieces: sum over pairs with |j-j'|>=r
        # |R|^2 = |w_mu|^2 inner product: sum_{j,j'} (w_j-mu) conj(w_{j'}-mu)
        # far part = total - near part
        wmu = w - mu
        # total = |R_nat|^2 exactly = |wmu.sum()|^2
        total = abs(wmu.sum())**2
        # near(r) = sum_{|j-j'|<r} (w_j-mu) conj(w_{j'}-mu)
        # = sum_{h=-(r-1)}^{r-1} sum_j (w_{j+h}-mu) conj(w_j - mu)  (boundary-aware)
        for r in rvals:
            if r == 1:
                # h=0 only
                near = np.sum(np.abs(wmu)**2)
            else:
                near = np.sum(np.abs(wmu)**2)  # h=0
                for h in range(1, r):
                    # sum over j, j+h valid
                    pair = (wmu[h:] * np.conj(wmu[:-h])).sum()
                    near += pair + np.conj(pair)
            far = total - near
            near_mod.append(abs(near)); far_mod.append(abs(far))
            # far defect vs decoupled prediction: D_far = sum_{|h|>=r} (A_h - N_h |mu|^2)
            # N_h = N_w - |h|
            Nh = Nf - np.abs(np.arange(-(Nf-1), Nf))
            far_mask = np.abs(np.arange(-(Nf-1), Nf)) >= r
            D_far = (Ah[far_mask] - Nh[far_mask]*abs(mu)**2).sum()
            far_defect.append(abs(D_far))
        # autocorrelation profile vs decorrelated prediction N_h |mu|^2
        prof = []
        for h in range(0, 16):
            prof.append(abs(Ah[Nf-1+h]))   # A_h for h=0..15
        rows.append(dict(a=int(a), b=int(b), L3=complex(L3), mu=complex(mu),
                         Mrep=complex(Mrep), R_nat=complex(R_nat), R_rep=complex(R_rep),
                         absL3=float(abs(L3)), absR_nat=float(abs(R_nat)),
                         absR_rep=float(abs(R_rep)), id_second=float(id_second),
                         near_mod=near_mod, far_mod=far_mod, far_defect=far_defect,
                         prof=prof, absmu=float(abs(mu))))
    out['rows'] = rows
    # level-1 sums F_V(t) for balanced v = s - N/2
    s = G.astype(np.int64)
    v = s - N//2
    fv = {}
    for t in [1,2,3,5, q//3, q//2, q-1, (a for a in [2,3])]:
        pass
    return out, G, g, d

if __name__ == '__main__':
    t0 = time.time()
    for N in (2**16, 2**20):
        out, G, g, d = analyze(N)
        print('='*70)
        print('N=%d n=%d S=%d D=%d q=%d m=%d W=%d' % (N, out['n'], out['S'], out['D'], out['q'], out['m'], out['W']))
        for r in out['rows']:
            print('  (a,b)=(%d,%d): |L3|=%.1f |R_nat|=%.1f |R_rep|=%.1f id2=%.1e |mu|=%.4f'
                  % (r['a'], r['b'], r['absL3'], r['absR_nat'], r['absR_rep'], r['id_second'], r['absmu']))
            print('      far_mod(r):', ['%.0f'%x for x in r['far_mod']])
            print('      far_defect(r):', ['%.0f'%x for x in r['far_defect']])
            print('      prof |A_h| h=0..15:', ['%.0f'%x for x in r['prof']])
    print('total %.1fs' % (time.time()-t0))
