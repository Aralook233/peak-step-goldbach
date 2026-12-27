"""
Larger-N main-term check for the binary-weight shifted convolution (k=2).
R_2((0,h);N) vs S_2(h;N) * N/log^4 N, and the off-diagonal decay rate.
Also locates a reflected-admissible k=3 and k=4 offset set for a sanity row.
"""
from math import log
import sympy as sp

def sieve(n):
    s=[True]*(n+1); s[0]=s[1]=False
    for i in range(2,int(n**0.5)+1):
        if s[i]:
            for j in range(i*i,n+1,i): s[j]=False
    return s

def G_set(N):
    s=sieve(N); ps=set(i for i in range(N+1) if s[i])
    return sorted(p for p in ps if (N-p) in ps), ps

def R_k(N, delta, ps):
    half=N//2; lo=2-half-max(delta); hi=(N-2)-half-min(delta); c=0
    for v in range(lo,hi+1):
        if all((half+v+d) in ps and (half-v-d) in ps for d in delta):
            c+=1
    return c

def nu_p(N, delta, p):
    return len({d%p for d in delta} | {(N-d)%p for d in delta})

def singular_series(N, delta, Pmax):
    S=1.0
    for p in sp.primerange(2,Pmax+1):
        nu=nu_p(N,delta,p)
        S*= (1.0-nu/p)*(1.0-1.0/p)**(-2*len(delta))
    return S

def admissible(N, delta, Pmax=2000):
    return [p for p in sp.primerange(2,Pmax+1) if nu_p(N,delta,p)==p]

def fit_delta(Ns, ys):
    xs=[log(N) for N in Ns]; ys=[log(y) for y in ys]; n=len(xs)
    mx=sum(xs)/n; my=sum(ys)/n
    slope=sum((x-mx)*(y-my) for x,y in zip(xs,ys))/sum((x-mx)**2 for x in xs)
    return -slope

print("=== k=2 larger-N main-term + off-diagonal decay ===")
print(f"{'N':>8} {'h':>4} {'adm':>4} {'R_2':>7} {'S_2':>9} {'main':>10} {'ratio':>8} {'off/main':>9}")
Ns=[10**4, 3*10**4, 10**5, 3*10**5, 10**6]
for h in [6,30,210]:
    data=[]
    for N in Ns:
        G,ps=G_set(N); bad=admissible(N,(0,h))
        R=R_k(N,(0,h),ps); S=singular_series(N,(0,h),50000)
        if S==0.0:
            print(f"{N:>8} {h:>4} {'False':>4} {R:>7} {'S=0':>9} {'-':>10} {'-':>8} {'-':>9} blocked={bad}")
            continue
        main=S*N/log(N)**4; ratio=R/main; off=abs(R-main)/main
        data.append((N,off))
        print(f"{N:>8} {h:>4} {'True':>4} {R:>7} {S:>9.5f} {main:>10.2f} {ratio:>8.3f} {off:>9.4f}")
    if data:
        d=fit_delta([x[0] for x in data],[x[1] for x in data])
        print(f"    -> delta_eff(h={h}) ~ {d:.3f}  (off/main ~ N^-delta)")

print("\n=== admissible k=3 / k=4 examples (first hit) ===")
for k,target in [(3,None),(4,None)]:
    found=False
    for N in [1000,1001,1002,3002,3004,10000,30000]:
        G,ps=G_set(N)
        # candidate: small even arithmetic progressions
        cands=[(0,6,12),(0,6,18),(0,30,60),(0,6,12,18),(0,30,60,90),(0,12,24,36)]
        for delta in cands:
            if len(delta)!=k: continue
            bad=admissible(N,delta)
            if not bad:
                R=R_k(N,delta,ps); S=singular_series(N,delta,50000)
                if S==0: continue
                main=S*N/log(N)**(2*k)
                print(f"  N={N} k={k} delta={delta} R={R} S={S:.5f} main={main:.3f} ratio={R/main:.3f}")
                found=True; break
        if found: break
    if not found:
        print(f"  k={k}: no admissible candidate found in sweep")
print("done.")
