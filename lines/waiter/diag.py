"""Diagnostic: compute many candidate quantities for G(2^20) full set."""
import sys
sys.path.insert(0, r"F:\GoldBach\hpe_work\waiter")
from core import sieve, analyze_sorted
from full_anchor import goldbach_full

N = 1 << 20
ip = sieve(N)
s = goldbach_full(N, ip)
r = analyze_sorted(s)
n = r['n']; g = r['g']; d = r['d']; A = r['A']

# up/down/ties on d (indices 2..n-1, length n-2)
U = sum(1 for x in d if x > 0)
L = sum(1 for x in d if x < 0)
T = sum(1 for x in d if x == 0)

# pairs in S = sum_{i=2}^{n-2} A_i A_{i+1}
Pp = sum(1 for k in range(len(A)-1) if A[k]*A[k+1] == 1)
Pm = sum(1 for k in range(len(A)-1) if A[k]*A[k+1] == -1)
P0 = sum(1 for k in range(len(A)-1) if A[k]*A[k+1] == 0)

# peaks/valleys
m = r['m']; v = r['q']

# reduced sequence: collapse consecutive equal gaps
gred = [g[0]]
for x in g[1:]:
    if x != gred[-1]:
        gred.append(x)
# reduced d and A
dred = [gred[i]-gred[i-1] for i in range(1, len(gred))]
Ared = [1 if x>0 else (-1 if x<0 else 0) for x in dred]
mred = sum(1 for k in range(len(Ared)-1) if Ared[k]==1 and Ared[k+1]==-1)
vred = sum(1 for k in range(len(Ared)-1) if Ared[k]==-1 and Ared[k+1]==1)

print("n =", n)
print("m (peaks) =", m)
print("v (valleys) =", v)
print("m-v =", m-v)
print("U (up d>0) =", U)
print("L (down d<0) =", L)
print("T (ties d=0) =", T)
print("U+L+T =", U+L+T, " (should be n-2 =", n-2, ")")
print("P+ (same-sign pairs) =", Pp)
print("P- (sign-change pairs) =", Pm, " (= m+v =", m+v, ")")
print("P0 (tie-involving pairs) =", P0)
print("P+ + P- + P0 =", Pp+Pm+P0, " (should be n-3 =", n-3, ")")
print("S =", r['S'], " = P+ - P- =", Pp - Pm)
print("E_N =", r['E'])
print("span =", r['span'])
print("max gap =", max(g), " min gap =", min(g), " #distinct gaps =", len(set(g)))
print("--- reduced (collapse ties) ---")
print("n_red =", len(gred)+1, " (num reduced points)")
print("m_red =", mred, " v_red =", vred)
print("gaps original:", len(g), " reduced:", len(gred))
