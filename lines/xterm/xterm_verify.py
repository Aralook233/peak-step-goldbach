# -*- coding: utf-8 -*-
"""
X-term reflection identities (L-goldbach-hpe18v-peaks).
Derives and machine-verifies the exact structural identities for the X term of
S = 4*SDD + X under the palindrome d_{n+1-i} = -d_i (and evenness d even).

X = (2/q) * M - (4/q^2) * P,  with
    M = sum_p [d_p sgn(d_{p+1}) + d_{p+1} sgn(d_p)]   (mixed term)
    P = sum_p d_p d_{p+1}                             (pair term)
q = 2D+1, D = max|d_i|.

Conventions (0-based arrays, identical to positive/anchor.py):
    g[i] = s_{i+1}-s_i  (i=0..n-2, gaps)
    d[j] = g[j+1]-g[j]  (j=0..n-3, m = n-2 values)  == d_{j+2} in i-index
    A[j] = sgn(d[j])
    S = sum_j A[j] A[j+1]  (j=0..n-4)
Reflection: d[j] = -d[m-1-j], A[j] = -A[m-1-j];  fixed-point-free on d.
Pairs (d[j], d[j+1]), j=0..m-2: reflection j -> m-2-j maps the pair to
(-d[j+1], -d[j]); central pair j* = m/2 - 1 = K-1 (K = m/2 = k-1).
"""
import numpy as np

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
        dd = g[i]-g[i-1]
        A[i-1] = 1 if dd > 0 else (-1 if dd < 0 else 0)
    m=0; mv=0
    for i in range(len(A)-1):
        if A[i]==1 and A[i+1]==-1: m+=1
        if A[i]==-1 and A[i+1]==1: mv+=1
    C=m+mv; B=int(A[0]-A[-1])
    D0=0; T1=0; T0=0
    for i in range(len(A)-1):
        a,b=A[i],A[i+1]
        if a==0 or b==0: D0+=1
        if (a==1 and b==0) or (a==0 and b==-1): T1+=1
        if a==0 and b==0: T0+=1
    S=int((A[:-1]*A[1:]).sum()); ties=int((A==0).sum())
    return dict(n=n,m=m,mv=mv,C=C,B=B,D0=D0,T1=T1,T0=T0,S=S,ties=ties,A=A)

def run(N):
    primes = sieve_upto(N)
    x = goldbach_full(N, primes)
    g = (x[1:]-x[:-1]).astype(np.int64)
    st = stats(g)
    n = st['n']
    d = np.diff(g.astype(np.int64))          # d[j]=g[j+1]-g[j], j=0..n-3, m=n-2
    A = st['A']                              # A[j]=sgn(d[j])
    m = len(d)                               # n-2
    K = m // 2                               # k-1
    W = 3 - st['B'] + 2*st['T1'] + st['T0']
    D = int(np.max(np.abs(d)))
    q = 2*D + 1
    S = int((A[:-1]*A[1:]).sum())

    dj = d[:-1]; djp = d[1:]                 # pair (d[j], d[j+1]), j=0..m-2
    sgn_dj = np.sign(dj).astype(np.int64)
    sgn_djp = np.sign(djp).astype(np.int64)

    P  = int((dj*djp).sum())
    M1 = int((dj*sgn_djp).sum())
    M2 = int((djp*sgn_dj).sum())
    M  = M1 + M2
    TV = int(np.abs(d).sum())
    sumd2 = int((d.astype(np.int64)**2).sum())
    d0 = int(d[0]); dm = int(d[-1])
    sumdd = int(((djp - dj).astype(np.int64)**2).sum())   # sum (d_{p+1}-d_p)^2

    # SDD and X (Thm 5)
    Dq_dj  = np.sign(dj).astype(float)/2 - dj.astype(float)/q
    Dq_djp = np.sign(djp).astype(float)/2 - djp.astype(float)/q
    SDD = float((Dq_dj*Dq_djp).sum())
    X  = (2.0/q)*M - (4.0/q**2)*P
    Xs = (4.0/q)*M1 - (4.0/q**2)*P          # simplified: M = 2 M1

    # ---- identities (exact integers) ----
    # I0 telescoping: sum d_i = g_{n-1}-g_1 = 0
    I0 = int(d.sum())
    # I1 energy: P = sum d^2 - (d0^2+dm^2)/2 - (1/2) sum(d'-d)^2  (any sequence)
    I1_lhs = P
    I1_rhs_num = 2*sumd2 - (d0*d0 + dm*dm) - sumdd   # *2 to keep integer
    I1_ok = (2*I1_lhs == I1_rhs_num)
    # I1' reflection boundary dm^2 = d0^2 : P = sum d^2 - d0^2 - (1/2) sumdd
    I1p_num = 2*sumd2 - 2*d0*d0 - sumdd
    I1p_ok = (2*P == I1p_num)
    # Unified halving (parity-correct). K = m//2. Central pair (d[K-1], d[K]):
    #   n even: d[K] = -d[K-1]  =>  d[K-1] d[K] = -d[K-1]^2,  d[K-1]sgn(d[K])=-|d[K-1]|
    #   n odd : d[K] = 0        =>  d[K-1] d[K] = 0,           d[K-1]sgn(d[K])= 0
    # I2 halving:  P = 2 sum_{j=0}^{K-2} d[j]d[j+1] + d[K-1] d[K]
    halfP = int((d[:K-1]*d[1:K]).sum())          # sum_{j=0}^{K-2} d[j]d[j+1]
    I2_rhs = 2*halfP + int(d[K-1])*int(d[K])
    I2_ok = (P == I2_rhs)
    # I3 reflection: M1 == M2
    I3_ok = (M1 == M2)
    # I4 mixed halving: M = 2 sum_{j=0}^{K-2}[...] + 2 d[K-1] sgn(d[K])
    halfM = int((d[:K-1]*np.sign(d[1:K]).astype(np.int64)).sum()
                + (d[1:K]*np.sign(d[:K-1]).astype(np.int64)).sum())
    I4_rhs = 2*halfM + 2*int(d[K-1])*int(np.sign(d[K]))
    I4_ok = (M == I4_rhs)
    dcenter_ok = (int(d[K]) == 0) if (m % 2 == 1) else (int(d[K]) == -int(d[K-1]))
    # I5 case analysis: M1 = sum_{j<m-1}|d_j| - 2 sum_{turn}|d_j| - sum_{tie}|d_j|
    Bprod = sgn_dj * sgn_djp            # B_j = A_j A_{j+1}
    turn = (Bprod == -1)
    tie_into_zero = (dj != 0) & (djp == 0)
    sum_abs_first = int(np.abs(dj).sum())   # sum_{j=0}^{m-2}|d_j| = TV - |d_m| = TV-|d_0|
    I5_rhs = sum_abs_first - 2*int(np.abs(dj[turn]).sum()) - int(np.abs(dj[tie_into_zero]).sum())
    I5_ok = (M1 == I5_rhs)
    I5b_ok = (sum_abs_first == TV - abs(dm))

    # reflection exactness: d[j] = -d[m-1-j]  <=>  d == -d[::-1]
    refl_ok = bool(np.all(d == -d[::-1])) if m > 0 else True
    # (d is even)
    even_ok = bool(np.all(d % 2 == 0))

    # X decomposition check: S = 4 SDD + X
    S4DDX = float(4*SDD + X)
    S4DDXs = float(4*SDD + Xs)

    # energy-expressible P (sign-blind RHS)
    P_energy = sumd2 - d0*d0 - (sumdd//2) if (sumdd % 2 == 0) else (sumd2 - d0*d0 - sumdd/2)
    P_energy_ok = abs(P_energy - P) < 1e-9

    return dict(N=N, n=n, m=m, K=K, S=S, W=W, D=D, q=q, D0=st['D0'], ties=st['ties'],
                P=P, M=M, M1=M1, M2=M2, TV=TV, sumd2=sumd2, sumdd=sumdd, d0=d0, dm=dm,
                X=X, Xs=Xs, SDD=SDD, S4DDX=S4DDX, S4DDXs=S4DDXs,
                I0=I0, I1_ok=I1_ok, I1p_ok=I1p_ok, I2_ok=I2_ok, I3_ok=I3_ok,
                I4_ok=I4_ok, I5_ok=I5_ok, I5b_ok=I5b_ok, dcenter_ok=dcenter_ok,
                refl_ok=refl_ok, even_ok=even_ok, P_energy_ok=P_energy_ok,
                wallU=-3*n/5-W, wallL=n/5-W)

def report(r):
    print('='*70)
    print('N=%d  n=%d  k=%d  K=%d  S=%d  W=%d  D0=%d  D=%d  q=2D+1=%d' %
          (r['N'], r['n'], r['n']//2, r['K'], r['S'], r['W'], r['D0'], r['D'], r['q']))
    print('wallU=-3n/5-W=%.3f  wallL=n/5-W=%.3f' % (r['wallU'], r['wallL']))
    print('-'*70)
    print('STRUCTURE: reflection d[j]=-d[m-1-j]: %s ; d even: %s' % (r['refl_ok'], r['even_ok']))
    print('central element (n %s): d[K]=%s : %s' % ('odd -> 0' if r['m']%2==1 else 'even -> -d[K-1]',
          'correct', r['dcenter_ok']))
    print('I0 telescoping  sum d_i = 0 : %d  (%s)' % (r['I0'], r['I0']==0))
    print('-'*70)
    print('PAIR TERM  P = sum d_j d_{j+1} = %d' % r['P'])
    print('  I1 energy (any seq):  2P == 2 sumd^2 - (d0^2+dm^2) - sum(d''-d)^2 : %s' % r['I1_ok'])
    print('  I1'' reflection bound: 2P == 2 sumd^2 - 2 d0^2 - sum(d''-d)^2       : %s' % r['I1p_ok'])
    print('    => P = sumd^2 - d0^2 - (1/2)sum(d''-d)^2   (sign-blind RHS)')
    print('    [sumd^2=%d  d0^2=%d  sum(d''-d)^2=%d  -> P=%s, ok=%s]'
          % (r['sumd2'], r['d0']**2, r['sumdd'], (r['sumd2']-r['d0']**2 - r['sumdd']/2), r['P_energy_ok']))
    print('  I2 reflection halving: P == 2 sum_{half} d d + d[K-1]d[K] : %s' % r['I2_ok'])
    print('-'*70)
    print('MIXED TERM  M = sum [d_j sgn d_{j+1} + d_{j+1} sgn d_j] = %d' % r['M'])
    print('  M1 = sum d_j sgn d_{j+1} = %d ;  M2 = sum d_{j+1} sgn d_j = %d' % (r['M1'], r['M2']))
    print('  I3 reflection M1 == M2 : %s  => M = 2 M1' % r['I3_ok'])
    print('  I4 mixed halving: M == 2 sum_{half}[...] + 2 d[K-1]sgn(d[K]) : %s' % r['I4_ok'])
    print('  I5 case analysis: M1 == (TV-|d_m|) - 2 sum_{turn}|d_j| - sum_{tie}|d_j| : %s' % r['I5_ok'])
    print('    (TV=%d ; sum_{j<m-1}|d_j|=TV-|d_m|=%s : %s)' % (r['TV'], r['TV']-abs(r['dm']), r['I5b_ok']))
    print('-'*70)
    print('X-term:  X = (2/q)M - (4/q^2)P = %.6f  (measured X/n = %.6f)' % (r['X'], r['X']/r['n']))
    print('        simplified Xs = (4/q)M1 - (4/q^2)P = %.6f' % r['Xs'])
    print('  S = 4 SDD + X      : 4*SDD=%.4f  X=%.4f  -> %.4f (S=%d, diff %.2e)'
          % (4*r['SDD'], r['X'], r['S4DDX'], r['S'], abs(r['S4DDX']-r['S'])))
    print('  S = 4 SDD + Xs     : diff %.2e' % abs(r['S4DDXs']-r['S']))
    print()

if __name__ == '__main__':
    for N in [2**20, 4834, 5188, 4078]:
        report(run(N))
