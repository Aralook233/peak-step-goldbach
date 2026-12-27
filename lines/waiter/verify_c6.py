"""C6 verification: finite-state laws.
S_free(Q) = 2P/phi(P) = 2 prod_{q in Q} q/(q-1).
Check values {3}->3, {5}->5/2, {7}->7/3, {3,5}->15/4, {3,5,7}->35/8,
and Q<=97 -> 8.311357 with exact fraction 2807455661493975149742813527/337785458319471925002240000.
Also verify S_refl algebra: 2P / (prod_{q|N}(q-1) prod_{q!|N}(q-2)).
"""
from fractions import Fraction
import math

def primes_upto(x):
    s = []
    for n in range(2, x+1):
        if all(n % p for p in range(2, int(n**0.5)+1)):
            s.append(n)
    return s

def S_free(Q):
    P = 1
    for q in Q:
        P *= q
    phi = P
    for q in Q:
        phi = phi // q * (q-1)
    return Fraction(2*P, phi)

print("=== S_free values ===")
for Q in [[3],[5],[7],[3,5],[3,5,7]]:
    v = S_free(Q)
    print(f"Q={Q}: S_free = {v} = {float(v):.6f}")

# Q = all primes <= 97  vs  odd primes <= 97
pr97 = primes_upto(97)
print("\nprimes <=97:", pr97, "count", len(pr97))
odd97 = [p for p in pr97 if p > 2]
print("odd primes <=97:", odd97, "count", len(odd97))

v_all = S_free(pr97)
v_odd = S_free(odd97)
print(f"\nS_free(all primes<=97) = {v_all} = {float(v_all):.9f}")
print(f"S_free(odd primes<=97) = {v_odd} = {float(v_odd):.9f}")

claimed = Fraction(2807455661493975149742813527, 337785458319471925002240000)
print(f"claimed fraction = {claimed} = {float(claimed):.9f}")
print("matches all-primes product?", v_all == claimed)
print("matches odd-primes product?", v_odd == claimed)

# also check the "2P/phi(P)" identity: 2 prod q/(q-1)
def prod_form(Q):
    f = Fraction(2,1)
    for q in Q:
        f *= Fraction(q, q-1)
    return f
print("\nidentity 2 prod q/(q-1) == 2P/phi(P)?", prod_form(pr97) == v_all)

# S_refl algebra check
def S_refl(Q, N):
    P = 1
    for q in Q:
        P *= q
    num = 2*P
    den = 1
    for q in Q:
        if N % q == 0:
            den *= (q-1)
        else:
            den *= (q-2)
    return Fraction(num, den)

print("\n=== S_refl algebra (N=2^20) ===")
for Q in [[3],[5],[7],[3,5],[3,5,7]]:
    v = S_refl(Q, 1<<20)
    print(f"Q={Q}: S_refl = {v} = {float(v):.6f}")
