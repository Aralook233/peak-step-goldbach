"""Gap statistics for 2^20 to identify D=930, q=1861, W=245."""
from core import sieve, analyze_sorted

N = 1 << 20
ip = sieve(N)
half = N//2
small = [p for p in range(3, half, 2) if ip[p] and ip[N-p]]
full = small + [N-p for p in small]
full.sort()
r = analyze_sorted(full)
g = r['g']; d = r['d']; A = r['A']

print("n =", r['n'], "m =", r['m'], "S =", r['S'])
print("max gap =", max(g), "min gap =", min(g))
print("small-half: n =", len(small), "max gap =", max(small[i+1]-small[i] for i in range(len(small)-1)))
print("max |d| =", max(abs(x) for x in d))
print("TV = sum|d| =", sum(abs(x) for x in d))
# distinct gap values sorted, and their counts (top 15)
from collections import Counter
cnt = Counter(g)
print("top gaps by frequency:", cnt.most_common(10))
print("distinct gaps:", len(cnt))
# number of gap values that are "large"
big = [x for x in g if x >= 900]
print("gaps >= 900:", big)
print("gaps == 930:", g.count(930), " gaps == 990:", g.count(990))
print("gaps == 1861:", g.count(1861))

# what about second differences: max positive, max negative
pos = [x for x in d if x > 0]; neg = [x for x in d if x < 0]
print("max d (up) =", max(pos), "min d (down) =", min(neg), "ties =", len(d)-len(pos)-len(neg))

# tie-run details
B=0; T1=0; T0=0; i=0; runs=[]
while i < len(A):
    if A[i]==0:
        j=i
        while j<len(A) and A[j]==0: j+=1
        runs.append(j-i); B+=1
        if j-i==1: T1+=1
        else: T0+=1
        i=j
    else: i+=1
print("tie zero-runs lengths:", sorted(runs, reverse=True)[:20])
print("B =", B, "T1 =", T1, "T0 =", T0, "W = 3-B+2T1+T0 =", 3-B+2*T1+T0)
print("total zeros =", sum(runs))
