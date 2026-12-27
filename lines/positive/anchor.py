# -*- coding: utf-8 -*-
"""Reproduce anchor data for N=2^20 (full set, desk convention)."""
import numpy as np, time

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
    d=np.diff(g.astype(np.int64))  # d_i = g_i - g_{i-1}, index 0..n-3 -> i=2..n-1
    # desk convention: A index 0..n-3 corresponds to i=2..n-1; S over i=2..n-2 = A[0..n-4]*A[1..n-3]
    W=3-st['B']+2*st['T1']+st['T0']
    D=int(np.max(np.abs(d))) if len(d) else 0
    print('N=%d n=%d'%(N,n))
    print('m=%d m/n=%.4f'%(st['m'], st['m']/n))
    print('C=%d C/n=%.4f'%(st['C'], st['C']/n))
    print('S=%d S/n=%.6f'%(st['S'], st['S']/n))
    print('B=%d D0=%d T1=%d T0=%d W=%d'%(st['B'],st['D0'],st['T1'],st['T0'],W))
    print('D=max|d|=%d q=2D+1=%d'%(D,2*D+1))
    print('ties=%d ties/n=%.4f'%(st['ties'], st['ties']/n))
    print('span = s_n-s_1 = %d'%(int(x[-1]-x[0])))
    # S wall: U: S >= -3n/5 - W ; L: S <= n/5 - W
    print('wallU = -3n/5 - W = %.3f'%(-3*n/5-W))
    print('wallL = n/5 - W = %.3f'%(n/5-W))
    print('Defect = S + 3n/5 + W = %.3f'%(st['S']+3*n/5+W))
    # E_N = S + (n-3)/3 ; U-wall: E_N >= -4n/15-1-W
    EN=st['S']+(n-3)/3
    print('E_N = S+(n-3)/3 = %.3f  E_N/n=%.6f'%(EN, EN/n))
    print('E_N wall: [-4n/15-1-W, 8n/15-1-W] = [%.3f, %.3f]'%(-4*n/15-1-W, 8*n/15-1-W))
    # cross checks
    print('I11: S = (n-3)-2C-D0 =', (n-3)-2*st['C']-st['D0'], '(should equal S=%d)'%st['S'])
    print('I1: m = (1/4)sum(1+A)(1-A\') - T1/2 - T0/4 =', 
          sum((1+st['A'][i])*(1-st['A'][i+1]) for i in range(len(st['A'])-1))/4 - st['T1']/2 - st['T0']/4)
    print('done %.1fs'%(time.time()-t0))
