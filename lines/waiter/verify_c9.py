"""C9: verify TV/(nD) with D=max|d|, and C10 upper wall E <= sqrt(4 span)-16."""
import math
from core import sieve, analyze_sorted

def compute(N):
    ip = sieve(N)
    half = N//2
    small = [p for p in range(3, half, 2) if ip[p] and ip[N-p]]
    full = small + [N-p for p in small]
    full.sort()
    r = analyze_sorted(full)
    d = r['d']
    maxd = max(abs(x) for x in d)
    TV = sum(abs(x) for x in d)
    r['maxd'] = maxd
    r['TV'] = TV
    return r

print("k  | n      | max|d|=D | TV/(n*D) | D/(lnN lnlnN)^2 | D/(lnN)^2 | sqrt(4span)-16 | E_N")
for k in [16,17,18,19,20,21,22,23,24,25,26,27]:
    N = 1<<k
    r = compute(N)
    n=r['n']; D=r['maxd']; TV=r['TV']; E=r['E']; span=r['span']
    lnN=math.log(N); lnln=math.log(lnN)
    L2=(lnN*lnln)**2
    l2=lnN**2
    print(f"{k:2d} | {n:7d} | {D:8d} | {TV/(n*D):.4f} | {D/L2:.3f} | {D/l2:.3f} | {math.sqrt(4*span)-16:8.1f} | {E:8.2f}")

# C10 for the Lambda-hump family (max energy), verify E <= sqrt(4 span)-16+O(log span) asymptotically
print("\nC10 Lambda-hump check (monotone gaps 1..m): E_N vs sqrt(4 span)-16")
for m in [100, 1000, 10000, 100000]:
    n = m+1
    S = n-3
    E = S + (n-3)/3
    span = m*(m+1)//2
    rhs = math.sqrt(4*span) - 16
    print(f"m={m}: E={E:.2f}  sqrt(4span)-16={rhs:.2f}  E/sqrt(4span)={E/math.sqrt(4*span):.4f}  holds? {E <= rhs + 0*m}")
