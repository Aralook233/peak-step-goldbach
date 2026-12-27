"""C7 verification: Beurling planted palindromic even-gap word and asymptotics."""
from fractions import Fraction

def analyze_gap_word(g):
    """g = list of gaps (length n-1). Return dict n, A signs, m peaks, S, E_N, span."""
    n = len(g) + 1
    d = [g[i]-g[i-1] for i in range(1, len(g))]
    A = [1 if x>0 else (-1 if x<0 else 0) for x in d]
    m = sum(1 for k in range(len(A)-1) if A[k]==1 and A[k+1]==-1)
    q = sum(1 for k in range(len(A)-1) if A[k]==-1 and A[k+1]==1)
    S = sum(A[k]*A[k+1] for k in range(len(A)-1))
    E = S + (n-3)/3.0
    span = sum(g)
    return dict(n=n, A=A, m=m, q=q, S=S, E=E, span=span, g=g)

print("=== C7 Beurling example ===")
g = [2,10,2,10,2,4,2,10,2,10,2]
r = analyze_gap_word(g)
print("gaps:", r['g'])
print("A:", r['A'])
print("n =", r['n'], " span =", r['span'])
print("m (peaks) =", r['m'])
print("S =", r['S'], " (claimed -9)")
print("E_N =", r['E'], " (claimed -6)")
print("E_N/n =", r['E']/r['n'], " (claimed -0.5)")
print("5m - 2n =", 5*r['m'] - 2*r['n'], " (claimed +1, upper-wall violation)")
print("walls: 5m<=2n?", 5*r['m'] <= 2*r['n'], " 5m>=n?", 5*r['m'] >= r['n'])

print()
print("=== C7 alternation family: gaps [a,b,a,b,...] -> E_N/n -> -2/3 ===")
# alternating strictly: A = +,-,+,-,... ; every adjacent pair opposite -> S = -(n-3)
# verify a concrete example
for a, b, k in [(2,10,5), (3,7,6)]:
    gal = []
    for i in range(2*k+1):
        gal.append(a if i%2==0 else b)
    ra = analyze_gap_word(gal)
    print(f"alt {a},{b}, n={ra['n']}: S={ra['S']}, E/n={ra['E']/ra['n']:.6f} (limit -2/3={-2/3:.6f})")

print()
print("=== C7 Lambda-hump (monotone increasing gaps) -> E_N/n -> +4/3, span~n^2/2 ===")
for k in [6, 20, 100]:
    gm = list(range(1, k+1))  # gaps 1,2,...,k (monotone), n = k+1 points
    rm = analyze_gap_word(gm)
    print(f"monotone 1..{k}, n={rm['n']}: S={rm['S']}, E/n={rm['E']/rm['n']:.6f} "
          f"(limit 4/3={4/3:.6f}), span={rm['span']} vs n^2/2={rm['n']**2/2:.1f}")
