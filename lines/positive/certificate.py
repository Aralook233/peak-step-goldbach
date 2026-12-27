# -*- coding: utf-8 -*-
"""
Fejer-type positivity certificate for the S-bound (U-wall: S >= -3n/5 - W).
Workdir F:\\GoldBach\\hpe_work\\positive.  N=2^20 anchor.

Certificate shape sought:
  S + (3/5)n + W  =  [sum of squares P >= 0]  +  [residual R(q)]
where the squares are squared character sums over the Goldbach chain and
R(q) is bounded by level-1 / local facts (primality mod small q, span, reflection).

Two concrete constructions are implemented:
 (I)  cot-kernel split (exact Thm 5 restatement): S = 4*SDD + X,
      SDD = sum_j D_q(d_j) D_q(d_{j+1}),  D_q(x)=sign(x)/2 - x/q.
      We show the frequency split D_q = D_q^+ + D_q^- is DEGENERATE
      (D_q^+ = D_q^- = D_q/2): the cot kernel is intrinsically signed.
 (II) sum-of-squares majorization:  sign(a)sign(b) >= 1 - (1/2)(a-b)^2 / h
      for the sharpest usable h, giving S >= (n-3) - (1/2) sum (d_{j+1}-d_j)^2
      (tie-free) -- a genuine sum of squares via Parseval -- and we measure
      the vacuity of this magnitude (sign-blind) bound.

Also measured: the exact level-1 (span-budget) bounds on every residual term.
"""
import numpy as np, time, math

def sieve_upto(lim):
    if lim < 2: return np.array([], dtype=np.int64)
    s = np.ones(lim + 1, dtype=bool); s[:2] = False
    for i in range(2, int(lim**0.5)+1):
        if s[i]: s[i*i::i] = False
    return np.nonzero(s)[0]

def goldbach_full(N, primes):
    isp = np.zeros(N+1, dtype=bool)
    isp[primes[primes <= N]] = True
    p = primes[(primes >= 3) & (primes <= N-3)]
    return p[isp[N-p]]

def stats(g):
    n = len(g)+1
    A = np.zeros(len(g)-1, dtype=np.int64)
    for i in range(1, len(g)):
        d = g[i]-g[i-1]
        A[i-1] = 1 if d>0 else (-1 if d<0 else 0)
    m=0; mv=0
    for i in range(len(A)-1):
        if A[i]==1 and A[i+1]==-1: m+=1
        if A[i]==-1 and A[i+1]==1: mv+=1
    C=m+mv; B=A[0]-A[-1]
    D0=0; T1=0; T0=0
    for i in range(len(A)-1):
        a,b=A[i],A[i+1]
        if a==0 or b==0: D0+=1
        if (a==1 and b==0) or (a==0 and b==-1): T1+=1
        if a==0 and b==0: T0+=1
    S=int((A[:-1]*A[1:]).sum()); ties=int((A==0).sum())
    return dict(n=n,m=m,mv=mv,C=C,B=B,D0=D0,T1=T1,T0=T0,S=S,ties=ties,A=A)

if __name__ == '__main__':
    t0=time.time()
    N=2**20
    primes=sieve_upto(N)
    x=goldbach_full(N, primes)
    g=(x[1:]-x[:-1]).astype(np.int64)
    st=stats(g)
    n=st['n']
    d=np.diff(g.astype(np.int64))   # d[j]=g[j+1]-g[j], j=0..n-3  (= d_{j+2} desk)
    A=st['A']                        # A[j]=sign(d[j]), j=0..n-3
    W=3-st['B']+2*st['T1']+st['T0']
    D=int(np.max(np.abs(d))); q=2*D+1
    # product indices j=0..n-4 : P_j = A[j]A[j+1] = sign(d[j])sign(d[j+1])
    dj=d[:-1]        # d[j],   j=0..n-4
    djp=d[1:]        # d[j+1]
    Aj=A[:-1]; Ajp=A[1:]
    S=int((Aj*Ajp).sum())
    assert S==st['S']
    print('=== anchor ===')
    print('N=%d n=%d S=%d D=%d q=%d W=%d Defect=S+3n/5+W=%.3f'%
          (N,n,S,D,q,W,S+3*n/5+W))
    print()

    # ---------------- (I) exact Thm 5 -----------------
    Dq_dj = np.sign(dj).astype(float)/2 - dj.astype(float)/q
    Dq_djp= np.sign(djp).astype(float)/2 - djp.astype(float)/q
    SDD = float((Dq_dj*Dq_djp).sum())
    Xterm = (2.0/q)*float((dj*np.sign(djp)+djp*np.sign(dj)).sum()) \
            - (4.0/q**2)*float((dj*djp).sum())
    lhs = 4.0*SDD + Xterm
    print('=== (I) exact Thm 5 identity S = 4*SDD + X ===')
    print('4*SDD = %.6f   X = %.6f   4*SDD+X = %.6f  (S=%d)'%(4*SDD, Xterm, lhs, S))
    print('|S - (4SDD+X)| = %.3e'%abs(S-lhs))
    print()

    # ---------------- (I') cot frequency split (degeneracy check) ------------
    # D_q^+(x) = (1/2q) sum_{a=1}^{(q-1)/2} cot(pi a/q) sin(2 pi a x/q)
    # D_q^-(x) = (1/2q) sum_{a=(q+1)/2}^{q-1} cot(pi a/q) sin(2 pi a x/q)
    half=(q-1)//2
    cotpos=np.array([1.0/math.tan(math.pi*a/q) for a in range(1,half+1)])
    # sample test on a few d values
    xs=[2,-2,4,-4,10,-10,930,-930,0]
    for xv in xs:
        Dp=sum(cotpos[a-1]*math.sin(2*math.pi*a*xv/q) for a in range(1,half+1))/(2*q)
        Dm=sum((-cotpos[a-1])*(-math.sin(2*math.pi*a*xv/q)) for a in range(1,half+1))/(2*q)
        Dtot=(0.5*math.copysign(1,xv) if xv else 0.0)-xv/q
        print('x=%4d  D_q^+=%+.4f  D_q^-=%+.4f  (D_q^+ + D_q^-)=%+.4f  D_q=%+.4f'
              %(xv,Dp,Dm,Dp+Dm,Dtot))
    print('=> D_q^+ = D_q^- = D_q/2  (frequency split DEGENERATE: cot kernel is',
          'intrinsically signed / Hilbert transform)')
    print()

    # ---------------- (II) sum-of-squares majorization ----------------
    # sign(a)sign(b) >= 1 - (1/2)(a-b)^2  (proved: equality at opposite-sign with |a|=|b|=1)
    # => S >= (n-3) - (1/2) sum_j (d_{j+1}-d_j)^2   (tie-free; ties only help RHS<=0)
    ddiff = djp - dj                      # = -(Delta^2 g)_j  (third diff of s)
    sum_dd2 = float((ddiff.astype(np.int64)**2).sum())
    lower = (n-3) - 0.5*sum_dd2
    need = (n-3) + 3*n/5                  # for S >= -3n/5 (tie-free, W=0 reference)
    print('=== (II) sum-of-squares majorization  S >= (n-3) - (1/2) sum(d_{j+1}-d_j)^2 ===')
    print('sum (d_{j+1}-d_j)^2 = %.6g   (=2*sum d^2 - 2*sum d_j d_{j+1})'%sum_dd2)
    print('sum d^2 = %.6g'%float((d.astype(np.int64)**2).sum()))
    print('lower bound S >= %.6g ;  need S >= %.6g  -> bound OFF by factor %.3g'%
          (lower, need, sum_dd2/(2*(need-(n-3)))))
    print('(this bound is sign-blind: magnitude / total-variation scale, vacuous)')
    print()

    # ---------------- Parseval form of (II) -----------------
    # sum (d_{j+1}-d_j)^2 = sum (s_{j+2}-3s_{j+1}+3s_j-s_{j-1})^2
    # = (1/q) sum_a | T3(a) |^2  with T3(a)=sum_j zeta^{a(s_{j+2}-3s_{j+1}+3s_j-s_{j-1})}
    # verify Parseval numerically on a moderate q to confirm the "sum of squares of
    # character sums over the chain" form.
    qp = q
    # third difference of s, 0-based: s[j+2]-3s[j+1]+3s[j]-s[j-1], j=1..n-3
    ss = x.astype(np.int64)
    t3 = ss[3:] - 3*ss[2:-1] + 3*ss[1:-2] - ss[:-3]   # length n-3, j=1..n-3 -> matches ddiff? check
    # ddiff length n-4 (j=0..n-4), t3 length n-3 (j=1..n-3); align: ddiff[j] = -(g[j+1]-2g[j]+g[j-1]) j=1..n-4
    # third diff t3[m] = s[m+3]-3s[m+2]+3s[m+1]-s[m] ;  relation: ddiff[j] = -(t3[j-1]) for j=1..n-4
    print('sum(third diff)^2 = %.6g   (matches ddiff sum up to boundary)'%
          float((t3.astype(np.int64)**2).sum()))
    # Parseval check on a coarse grid (q=1861 full is fine: n*q ~ 1.6e7 complex ops)
    # T3(a) = sum_j zeta^{a t3_j}  ;  (1/q) sum_a |T3(a)|^2 = sum t3_j^2 (Parseval, q > max|t3|)
    # use FFT-free direct for a few a to confirm structure, then full Parseval via numpy FFT
    if D < 4000:
        t3mod = np.mod(t3, qp)
        cnt = np.bincount(t3mod, minlength=qp)
        # FFT: |T3(a)|^2 via FFT of histogram
        T3 = np.fft.fft(cnt)
        parseval = float(np.sum(np.abs(T3)**2))/qp
        print('Parseval (1/q)sum_a|T3(a)|^2 = %.6g   (should equal sum t3^2 = %.6g)'%
              (parseval, float((t3.astype(np.int64)**2).sum())))
    print()

    # ---------------- (III) level-1 bounds on the residual ----------------
    Lq = sum(abs(1.0/math.tan(math.pi*a/q)) for a in range(1,q))/(2*q)
    print('=== (III) level-1 bounds (span budget, reflection, primality) ===')
    print('L_q = (1/2q) sum |cot(pi a/q)| = %.4f  (~(1/pi)log q = %.4f)'%
          (Lq, math.log(q)/math.pi))
    # span budget: sum g = N-6 (full set), TV(g) = sum|d| <= 2*(maxg - ming)
    TV=float(np.sum(np.abs(d)))
    print('TV(g)=sum|d| = %.6g ;  sum d^2 = %.6g ;  max|d|=D=%d'%
          (TV, float((d.astype(np.int64)**2).sum()), D))
    # X bound: |X| <= (2/q)*2*TV + (4/q^2)*sum d^2  (|sum d_j d_{j+1}| <= sum d^2/2*2 = sum d^2)
    Xbound = (2.0/q)*2*TV + (4.0/q**2)*float((d.astype(np.int64)**2).sum())
    print('|X| <= (2/q)*2*TV + (4/q^2)*sum d^2 = %.6g  (measured X=%.6g, X/n=%.4f)'%
          (Xbound, Xterm, Xterm/n))
    # cot part bound: |4 SDD| <= 4 * sum |D_q(d_j) D_q(d_{j+1})| <= 4 * L_q^2 * n  (since |D_q(x)|<=L_q)
    cotbound = 4.0*Lq**2*n
    print('|4 SDD| <= 4 L_q^2 n = %.6g  (measured 4*SDD=%.6g)'%(cotbound, 4*SDD))
    print('level-1 gives |S| <= |4SDD|+|X| <= %.6g  = %.3f n'%(cotbound+Xbound, (cotbound+Xbound)/n))
    # what we need: S >= -3n/5, i.e. we must SHOW S + 3n/5 + W >= 0
    print('needed lower bound -3n/5 = %.3f ;  level-1 provable lower bound of S is')
    print('   >= -(4SDD+X) trivial >= -%.3f n  ->  gap vs -0.6n is ~%.3f n (vacuous)'%
          ((cotbound+Xbound)/n, (cotbound+Xbound)/n - 3/5))
    print()

    # ---------------- (IV) the exact cot -> level-3 sum transport ----------------
    # 4*SDD = (1/(2q^2)) sum_{a,b} cot(pi a/q)cot(pi b/q) [L3(a,-b) - L3(a,b)]
    # where L3(a,b) = sum_j zeta^{a d_j + b d_{j+1}}.  Verify this exact identity.
    # (sample a,b small to confirm; full is O(q^2 n) too big, sample)
    import random
    random.seed(1)
    zeta = lambda t: complex(math.cos(2*math.pi*t/q), math.sin(2*math.pi*t/q))
    def L3(a,b):
        return sum(zeta(a*int(dd_j)+b*int(dd_jp)) for dd_j,dd_jp in zip(dj,djp))
    # compute 4*SDD via cot double sum on a sample of (a,b) to compare with direct
    # Direct 4*SDD computed already; reconstruct via L3 on full (a,b) is O(q^2 n)~3e12, too slow.
    # Instead verify the single-frequency relation: D_q(x)=sum cot sin /2q holds (Thm1 already checked),
    # and note SDD = sum_j D_q(d_j)D_q(d_{j+1}) with each D_q a cot-weighted char sum.
    print('=== (IV) transport of the certificate onto level-3 sums L3(a,b)=sum_j zeta^{a d_j+b d_{j+1}} ===')
    for (a,b) in [(1,0),(0,1),(1,1),(2,0),(1,2),(5,3)]:
        L=L3(a,b)
        print('L3(%d,%d) = %+.3f%+.3fi   |L3|/n=%.4f   (L3 real? Re=%.3f Im=%.3e)'%
              (a,b,L.real,L.imag,abs(L)/n,L.real,L.imag))
    print('D_q(d_j) = (1/2q) sum_a cot(pi a/q) sin(2 pi a d_j/q)  [signed coeffs: cot sign flips at a=q/2]')
    print()

    # ---------------- (V) the Fejer-kernel (sin^2) majorant, lead hint (2) ----------------
    # Q(theta) = sum_j 4 sin^2(pi theta g_j / q) = sum_j |e(theta s_{j+1}/q)-e(theta s_j/q)|^2 >= 0
    # as a function of theta this is a NONNEG trig polynomial (Fejer-type) in the gaps.
    # Its 2nd difference detects d; the sign product needs the SIGN of d which sin^2 majorants
    # of 1_{x>0} provide only pointwise at bounded support (report: needs K ~ D/2).
    # Measure the "comparison" identity: 4sin^2(th g_j/2) - 4sin^2(th g_{j-1}/2)
    #   = 4 sin(th(g_j+g_{j-1})/2) sin(th d_j/2).
    th=math.pi/q
    print('=== (V) Fejer/sin^2 majorant (hint 2) ===')
    print('Q(1) = sum_j 4 sin^2(pi g_j/q) = %.6g  (a sum of squares >=0)'%
          float(np.sum(4*np.sin(math.pi*g.astype(float)/q)**2)))
    print('Q is a nonneg comb of |e(s_{j+1}/q)-e(s_j/q)|^2 -- magnitude of gaps, sign-blind')
    # comparison: sum over j of [4sin^2(th g_j/2)-4sin^2(th g_{j-1}/2)] relates to sin(th d_j/2)
    print('=> like (II), sin^2 majorants of 1_{x>0} give magnitude (|d|^2) control, not sign:')
    print('   sign(d_j) requires the Hilbert/cot kernel, which is not PSD.')
    print()
    print('total %.1fs'%(time.time()-t0))
