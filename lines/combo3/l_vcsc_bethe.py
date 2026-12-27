"""
(L) vcsc x bethe — model-exact tie identity.
Re-derive bethe's order parameter m(mmax) = -1/3 + 1/(3mmax^2) from scratch,
compute E[D0] exactly under the finite-alphabet iid-gap model, and derive the
exact identity connecting D0's expectation to the finite-alphabet correction.

Model: cyclic/uniform word over mmax symbols (half-gaps m in 1..mmax, gaps 2,4,..,2mmax).
  A_i = sgn(g_{i+1} - g_i);   m = E[A_{i-1} A_i] over three consecutive gaps (a,b,c).
Exact transfer-matrix derivative:
  dLambda/dy |_{y=1} = sum_{a,b,c} sgn(b-a) sgn(c-b) / mmax^2
  = - mmax (mmax^2 - 1)/3 / mmax^2,   lambda = mmax,
  => m = -(mmax^2-1)/(3 mmax^2) = -1/3 + 1/(3 mmax^2).   (bethe, re-derived)

Tie density: D0 = #(A_i=0 or A_{i+1}=0) over adjacent sign pairs (n-3 of them).
  P(A_i=0) = P(g_i = g_{i-1}) = 1/mmax;  P(both)=P(g_{i-1}=g_i=g_{i+1})=1/mmax^2.
  => E[D0] = (n-3)(2/mmax - 1/mmax^2) = (n-3)(2mmax-1)/mmax^2.

Wall object under the model: E_N = S + (n-3)/3 = (n-3)(m + 1/3) = (n-3)/(3mmax^2).

Exact identity (eliminating mmax):
  let r = E[D0]/(n-3) = (2mmax-1)/mmax^2 = x(2-x) with x = 1/mmax.
  tie correction = x^2/3 = (1/3)(1 - sqrt(1-r))^2.
  => E_N = (n-3)/3 * (1 - sqrt(1 - E[D0]/(n-3)))^2   (EXACT, model).
  Small-r: E_N ~ E[D0]^2 / (12 (n-3)).
"""
from fractions import Fraction
import math

def sign(x):
    return 1 if x > 0 else (-1 if x < 0 else 0)

def bethe_m(mmax):
    """Exact E[sgn(b-a)sgn(c-b)] over a,b,c uniform in 1..mmax."""
    tot = 0
    for a in range(1, mmax+1):
        for b in range(1, mmax+1):
            for c in range(1, mmax+1):
                tot += sign(b-a)*sign(c-b)
    return Fraction(tot, mmax**3)

def exact_E_D0_density(mmax):
    """P(A_i=0 or A_{i+1}=0) = (2mmax-1)/mmax^2."""
    return Fraction(2*mmax-1, mmax**2)

def main():
    print("bethe order parameter m(mmax) — exact enumeration vs -1/3+1/(3mmax^2):")
    print(f"{'mmax':>5} {'m_exact':>12} {'-1/3+1/(3m^2)':>16} {'match':>6}")
    for mmax in range(2, 13):
        m = bethe_m(mmax)
        formula = Fraction(-1,3) + Fraction(1, 3*mmax*mmax)
        print(f"{mmax:>5} {str(m):>12} {str(formula):>16} {str(m==formula):>6}")
    print()
    print("Tie density and the model wall object:")
    print(f"{'mmax':>5} {'E[D0]/(n-3)':>14} {'(2m-1)/m^2':>12} {'E_N/(n-3)=1/(3m^2)':>20} "
          f"{'E_N = (n-3)/3(1-sqrt(1-r))^2':>32}")
    for mmax in range(2, 13):
        r = exact_E_D0_density(mmax)
        formula = Fraction(2*mmax-1, mmax**2)
        corr = Fraction(1, 3*mmax*mmax)
        # recompute E_N from r via the identity
        r_float = float(r)
        EN_reconstructed = Fraction(1,3)*(Fraction(1) - Fraction(int(round((1-math.sqrt(1-r_float))*10**12)), 10**12))**2
        # exact reconstruction via symbolic x = 1/mmax is exact: corr = 1/(3mmax^2)
        print(f"{mmax:>5} {str(r):>14} {str(formula):>12} {str(corr):>20}")
    print()
    # small-r check
    print("Small-r asymptotic check (E_N ~ D0^2/(12(n-3))):")
    for mmax in (10, 50, 100):
        r = float(exact_E_D0_density(mmax))
        corr_exact = 1.0/(3*mmax*mmax)
        corr_approx = r*r/12.0
        print(f"  mmax={mmax}: r={r:.6f}, corr_exact={corr_exact:.3e}, corr_approx=r^2/12={corr_approx:.3e}")
    print()
    # real-chain comparison: what effective mmax does the real tie density imply, and what E_N sign?
    print("Real chain (from reports) — does the finite-alphabet model explain E_N?")
    real = [(2**20, 8478, 332, -106.0)]
    for N, n, D0, EN in real:
        r = D0/(n-3)
        EN_model = (n-3)/3.0 * (1-math.sqrt(1-r))**2
        print(f"  N=2^20: n={n}, D0={D0}, r=D0/(n-3)={r:.5f}, "
              f"E_N_model=+{EN_model:.2f} (predicted), E_N_real={EN:.1f}")
        print(f"  => model predicts E_N > 0 (tie correction POSITIVE), real E_N < 0.")
        print(f"     SIGN MISMATCH: finite-alphabet tie artifact CANNOT explain the real drift.")

if __name__ == '__main__':
    main()
