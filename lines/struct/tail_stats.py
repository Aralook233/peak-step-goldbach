import numpy as np, sys

def sieve(n):
    a = np.ones(n+1, dtype=bool); a[:2]=False
    for i in range(2,int(n**0.5)+1):
        if a[i]: a[i*i::i]=False
    return a

def step_arr(S):
    n=len(S)
    if n<4: return np.array([],dtype=np.int64)
    g=S[1:]-S[:-1]
    idx=np.nonzero((g[1:-1]>g[:-2]) & (g[1:-1]>g[2:]))[0]+1
    return S[idx]

def gset(N, isp):
    rr=isp[3:N-2:2]; ll=isp[N-3:2:-2]
    return (3+2*np.nonzero(rr&ll)[0]).astype(np.int64)

def tailstats(X, lo=31624):
    isp=sieve(X)
    per={}
    worstlow=[]; worsthigh=[]
    fullstats={}
    for N in range(lo+2 if (lo+2)%2==0 else lo+3, X+1, 2):
        S=gset(N,isp)
        kbits=1+N.bit_length()-1
        t=0
        while t<kbits//5:
            n=len(S); Sc=step_arr(S); m=len(Sc)
            if n==0 or m==0:
                print('unexpected empty',N,t,n,m); break
            r=m/n
            if t not in per: per[t]=[r,r,r,r]
            p=per[t]; p[0]=min(p[0],r); p[1]=max(p[1],r); p[2]+=r; p[3]+=1
            # margins
            lowmargin = m/n - 0.2
            highmargin = 0.4 - m/n
            worstlow.append((lowmargin,N,t,n,m))
            worsthigh.append((highmargin,N,t,n,m))
            S=Sc; t+=1
    print('N in (31624,%d] tail stats'%X)
    for t,p in per.items():
        print(' t',t,'min',p[0],'max',p[1],'mean',p[2]/p[3],'count',p[3])
    worstlow.sort(); worsthigh.sort()
    print('closest to lower boundary:',worstlow[:12])
    print('closest to upper boundary:',worsthigh[:12])

if __name__=='__main__':
    X=int(sys.argv[1]) if len(sys.argv)>1 else 50000
    tailstats(X)
