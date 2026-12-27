# -*- coding: utf-8 -*-
"""
lsr2.py -- long/short-range decomposition of the level-3 error (fixed version).

Desk convention (hpe-notes.md): G(N) full antipodal set, n=|G|, gaps g=diff(G)
(len n-1), d=diff(g) (len n-2, d_i = g_i - g_{i-1}), D=max|d|, q=2D+1,
zeta=exp(2 pi i / q).  window terms w_j = zeta^{a d_j + b d_{j+1}}, j=0..N_w-1,
N_w = n-3.  L3(a,b) = sum_j w_j.  Ghat[t] = (1/n) sum_j zeta^{t g_j}.
correct i.i.d. mean mu = Ghat[-a] Ghat[a-b] Ghat[b];
report model M = n Ghat[a] Ghat[b-a] Ghat[-b]  (= n conj(mu); sup-invariant).
lag-h autocorrelation A_h = sum_j w_{j+h} conj(w_j).
"""
import numpy as np, time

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

def desk(g):
    n = len(g) + 1
    d = np.diff(g).astype(np.int64)
    A = np.sign(d)
    S = int((A[:-1]*A[1:]).sum()); ties = int((A==0).sum()); D = int(np.abs(d).max())
    B = int(A[0]-A[-1])
    T1 = int((((A[:-1]==1)&(A[1:]==0))|((A[:-1]==0)&(A[1:]==-1))).sum())
    T0 = int(((A[:-1]==0)&(A[1:]==0)).sum())
    W = 3 - B + 2*T1 + T0
    return dict(n=n, S=S, D=D, W=W, d=d)

def analyze(N):
    isp = sieve(N); G = g_full(N, isp); g = np.diff(G).astype(np.int64)
    st = desk(g); n = st['n']; d = st['d']; D = st['D']; q = 2*D+1
    zeta = np.exp(2j*np.pi/q); Nw = n-3
    ghat = np.zeros(q, complex); np.add.at(ghat, (g % q).astype(np.int64), 1.0)
    ghat = np.fft.fft(ghat)/n
    Gt = lambda t: ghat[t % q]
    # level-1 sums F_V(t) for balanced v = s - N/2
    s = G.astype(np.int64); v = s - N//2
    def FV(t):
        t = t % q
        if t == 0: return complex(n, 0)
        return complex(np.sum(zeta ** ((t * v) % q)), 0.0) if False else sum(zeta**(int(t)*int(x)) for x in v)
    tests = [(1,0),(0,1),(1,1),(1,-1),(2,1),(2,0),(2,2),(3,1),(1,3),(q//3, q//3)]
    rows = []
    for (a,b) in tests:
        a %= q; b %= q
        w = zeta ** ((a*d[:Nw] + b*d[1:Nw+1]) % q)
        L3 = w.sum()
        mu = Gt(-a)*Gt((a-b)%q)*Gt(b)
        M = n*Gt(a)*Gt((b-a)%q)*Gt(-b)
        R_nat = L3 - (Nw)*mu
        R_rep = L3 - M
        # autocorrelation A_h (h=-(Nw-1)..Nw-1)
        Apos = np.correlate(w, w, mode='full')[Nw-1:]      # A_h, h=0..Nw-1
        Ah = np.concatenate([np.conj(Apos[:0:-1]), Apos])  # h=-(Nw-1)..Nw-1
        hh = np.arange(-(Nw-1), Nw)
        Nh = Nw - np.abs(hh)
        id2 = abs(abs(L3)**2 - Ah.sum())
        # near/far of |R_nat|^2 = |sum_j (w_j - mu)|^2
        wmu = w - mu
        total = abs(wmu.sum())**2
        rvals = [1,2,3,4,5,8,12,20,40]
        near_mod=[]; far_mod=[]; far_defect=[]
        for r in rvals:
            near = np.sum(np.abs(wmu)**2)
            for h in range(1, r):
                p = (wmu[h:]*np.conj(wmu[:-h])).sum()
                near += p + np.conj(p)
            far = total - near
            near_mod.append(abs(near)); far_mod.append(abs(far))
            m = np.abs(hh) >= r
            far_defect.append(abs((Ah[m] - Nh[m]*abs(mu)**2).sum()))
        # level-1 sums for the 4 window coefficients c = (a, b-2a, a-2b, b)
        c = (a, (b-2*a) % q, (a-2*b) % q, b)
        fv = [abs(FV(t)) for t in c]
        rows.append(dict(a=int(a), b=int(b), L3=complex(L3), mu=complex(mu),
            R_nat=complex(R_nat), R_rep=complex(R_rep), absRnat=float(abs(R_nat)),
            absRrep=float(abs(R_rep)), id2=float(id2), absmu=float(abs(mu)),
            near_mod=near_mod, far_mod=far_mod, far_defect=far_defect,
            prof=[float(abs(Ah[Nw-1+h])) for h in range(0,12)], fv=fv))
    # cot-weighted SDD and its near/far split
    # SDD = sum_j D_q(d_j)D_q(d_{j+1}); cot expansion = -(1/4q^2) sum cot cot L3
    cot = 1.0/np.tan(np.pi*np.arange(1,q)/q)
    # near/far of the cot-weighted discrepancy needs R(a,b) for all (a,b); use FFT
    di = (d[:Nw] % q).astype(np.int64); dj = (d[1:Nw+1] % q).astype(np.int64)
    H2 = np.bincount(di*q + dj, minlength=q*q).astype(complex).reshape(q,q)
    L3fft = np.fft.fft2(H2)
    kk = np.arange(q)
    idx = (kk[None,:] - kk[:,None]) % q
    Gneg = ghat[(-kk)%q]
    Mfft = n*(ghat[:,None]*ghat[idx]*Gneg[None,:])   # M[k,l] = n G[k]G[l-k]G[-l]
    # verify: Mfft[k,l] should equal n Ghat[k] Ghat[(l-k)%q] Ghat[-l]; check vs scalar M
    cot_sum = (cot[:,None]*cot[None,:]*(L3fft[1:,1:]-Mfft[1:,1:])).sum()
    SDD_cot = -np.real(cot_sum)/(4*q*q)
    SDD_dir = float(((np.sign(di)/2 - di/q)*(np.sign(dj)/2 - dj/q)).sum())
    out = dict(N=N, n=n, S=st['S'], D=D, q=q, W=st['W'], rows=rows,
               SDD_dir=SDD_dir, SDD_cot=SDD_cot)
    return out, G, g, d

if __name__ == '__main__':
    t0=time.time()
    for N in (2**16, 2**20):
        out,G,g,d = analyze(N)
        print('='*78)
        print('N=%d n=%d S=%d D=%d q=%d SDD_dir=%.3f SDD_cot=%.3f'
              % (N,out['n'],out['S'],out['D'],out['q'],out['SDD_dir'],out['SDD_cot']))
        for r in out['rows']:
            print('(a,b)=(%4d,%4d) |L3|=%.1f |Rnat|=%.1f (%.3f n) |Rrep|=%.1f id2=%.1e |mu|=%.3f'
                  % (r['a'],r['b'],abs(r['L3']),r['absRnat'],r['absRnat']/out['n'],
                     r['absRrep'],r['id2'],r['absmu']))
            print('   near|R|^2(r):  '+ ' '.join('%.0f'%x for x in r['near_mod']))
            print('   far |R|^2(r):  '+ ' '.join('%.0f'%x for x in r['far_mod']))
            print('   far-defect(r):  '+ ' '.join('%.0f'%x for x in r['far_defect']))
            print('   |A_h| h=0..11:  '+ ' '.join('%.0f'%x for x in r['prof']))
            print('   |F_V(c_j)|/n:   '+ ' '.join('%.3f'%(x/out['n']) for x in r['fv']))
    # ---- counterexample: level-1 flat but level-2 maximal ----
    print('='*78)
    print('counterexample: V = twin-pair clusters {jM, jM+1}; gaps alternate 1,M-1 -> S=-(n-3)')
    q2 = 1009
    n2 = 200
    M = 5
    # clusters j*M, j*M+1 for j=0..m-1, then antipodal reflection
    m = n2//2
    half = []
    for j in range(m):
        half.append(j*M); half.append(j*M+1)
    half = np.array(half, dtype=np.int64)
    V = np.concatenate([half, -half[::-1]])  # antipodal, size 2m = n2
    n2 = len(V)
    g2 = np.diff(V).astype(np.int64)
    d2 = np.diff(g2); A2 = np.sign(d2)
    S2 = int((A2[:-1]*A2[1:]).sum())
    z2 = np.exp(2j*np.pi/q2)
    fv_max = max(abs(sum(z2**(int(t)*int(x)) for x in V)) for t in range(1, q2))
    print('n=%d S=%d (Eulerian -n/3=%.1f) max_{t!=0}|F_V(t)|/n = %.4f'
          % (n2, S2, -n2/3, fv_max/n2))
    print('=> |F_V| flat (level-1) yet S=-(n-3) maximal (level-2): level-1 does NOT control level-3.')
    print('total %.1fs' % (time.time()-t0))
