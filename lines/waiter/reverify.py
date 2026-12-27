"""Minimal independent re-verification of the two headline findings, zero shared code."""
import math

def sieve(n):
    b = bytearray([1])*(n+1)
    b[0]=b[1]=0
    for i in range(2, int(n**0.5)+1):
        if b[i]: b[i*i::i]=bytearray(len(b[i*i::i]))
    return b

def full_goldbach(N, ip):
    s=[]
    for p in range(3, N//2, 2):
        if ip[p] and ip[N-p]: s.append(p)
    full = sorted(s + [N-p for p in s])
    return full

def peaks(s):
    out=[]
    for i in range(1, len(s)-1):
        a=s[i]-s[i-1]; b=s[i+1]-s[i]
        if i+2 < len(s):
            c=s[i+2]-s[i+1]
            if b>a and c<b: out.append(s[i])
    return out

def fails(N, ip):
    S = full_goldbach(N, ip)
    max_t = math.ceil((1+math.log2(N))/5)-1
    for t in range(max_t+1):
        n=len(S); P=peaks(S); m=len(P)
        if not(n>0 and n<=5*m and 5*m<=2*n): return t
        S=P
    return None

# headline 1: C5 variance via exact small-permutation enumeration
from itertools import permutations
def peak_count(p):
    return sum(1 for i in range(1,len(p)-1) if p[i-1]<p[i]>p[i+1])
for L in [3,4,5,6,7]:
    c={}
    for p in permutations(range(L)):
        c[peak_count(p)]=c.get(peak_count(p),0)+1
    tot=math.factorial(L)
    E=sum(k*v for k,v in c.items())/tot
    V=sum(k*k*v for k,v in c.items())/tot - E*E
    print(f"L={L}: Var[M_L]={V:.6f} = {round(V*45)}/45 ; 2(L+1)/45={2*(L+1)/45:.6f}")

# headline 2: census — confirm failures > 31624 exist
ip=sieve(70000)
bad=[N for N in range(34,70000,2) if fails(N,ip) is not None]
above=[N for N in bad if N>31624]
print(f"\ncensus [34,70000]: total failures={len(bad)}, failures>31624={len(above)}")
print("largest failure:", max(bad))
print("sample failures>31624:", sorted(above)[:15])
print("31624 fails at step:", fails(31624,ip))
