"""
verify_delta2.py — exact box->binary identity from the Lambda = 1+lambda split.

Claim (clean statement, to verify): for parallelogram offsets {0, a, b, a+b},
  B(a,b) = sum_s Lambda(s)Lambda(s+a)Lambda(s+b)Lambda(s+a+b)
         = 2*rho(a) + 2*rho(b) + rho(a+b) + rho(b-a) - 3N + E4,
where rho(h) = sum Lambda(n)Lambda(n+h) (binary, twin-type) and
E4 = triple + quadruple lambda terms = o(N)  (lambda = Lambda - 1).

The four binary shifts {a, b, a+b, b-a} are exactly the four distinct pairwise
differences of the parallelogram offsets -> the "diagonal" IS the binary set.
"""
import math, time

def sieve_lambda(N):
    mu = [1]*(N+1)
    is_comp=[False]*(N+1)
    for i in range(2,N+1):
        if not is_comp[i]:
            for j in range(i,N+1,i):
                is_comp[j]=True; mu[j]=-mu[j]
            ii=i*i
            for j in range(ii,N+1,ii):
                mu[j]=0
    mu[0]=0
    lam=[0.0]*(N+1)
    for n in range(2,N+1):
        s=0.0
        d=1
        while d*d<=n:
            if n%d==0:
                s += mu[d]*math.log(n//d)
                d2=n//d
                if d2!=d: s += mu[d2]*math.log(n//d2)
            d+=1
        lam[n]=s
    return lam

def box(lam,N,a,b):
    A,B,C = a,b,a+b
    m=max(A,B,C)
    return sum(lam[s]*lam[s+A]*lam[s+B]*lam[s+C] for s in range(1,N-m+1))

def rho(lam,N,h):
    return sum(lam[n]*lam[n+h] for n in range(1,N-h+1))

for N in (1<<16, 1<<17, 1<<18):
    t0=time.time()
    lam=sieve_lambda(N)
    a,b=4,6
    B=box(lam,N,a,b)
    r2=rho(lam,N,2); r4=rho(lam,N,4); r6=rho(lam,N,6); r10=rho(lam,N,10)
    # identity: B = 2 rho(4)+2 rho(6)+rho(10)+rho(2) - 3N + E4
    pred = 2*r4 + 2*r6 + r10 + r2 - 3*N
    E4 = B - pred
    print(f"N=2^{int(math.log2(N))}: B={B:.1f}  pred(binary)={pred:.1f}  E4={E4:.1f}  E4/N={E4/N:.4f}  B/N={B/N:.4f}  ({time.time()-t0:.1f}s)")
