"""
F_q[t] Goldbach-peaks experiment: function-field analogue of H2.3.

Symmetric set-up (q odd): N monic of degree D with lc(N)=2 (so N = 2 t^D + lower).
G(N) = { A monic irreducible of degree D : N - A is monic irreducible of degree D }.
lc(A)=1, lc(N)=2  =>  lc(N-A)=1, deg(N-A)=D.  Involution A -> N-A is a bijection
of G(N) (the exact analogue of p -> N-p in Z, where both elements have "size" ~ N/2).

Order G(N) by base-q value v(A) = sum_i a_i q^i (a_D=1). Gaps g_i = v(A_{i+1})-v(A_i).
Curvature d_i = g_i - g_{i-1}, signs A_i = sign(d_i), S = sum A_i A_{i+1},
m = # strict peaks = #{i : d_i>0>d_{i+1}},  E_N = S + (R-3)/3  (R = |G(N)|).
Check walls 5m<=2R (U), 5m>=R (L), and H2.3 window on E_N.
"""
import sys, time

def irred_divisible(f, irreducibles, q, D):
    """test whether monic poly f (coef tuple low->high, len D+1, f[D]=1) is
    divisible by any precomputed monic irreducible of degree <= D//2."""
    fdeg = D
    for g, gdeg in irreducibles:
        if gdeg * 2 > fdeg:
            break
        # long division of f by g (both monic)
        rem = list(f)
        for i in range(fdeg, gdeg - 1, -1):
            if rem[i] != 0:
                c = rem[i]  # g monic so quotient coeff = rem[i]
                for j in range(gdeg + 1):
                    rem[i - gdeg + j] = (rem[i - gdeg + j] - c * g[j]) % q
        if all(x == 0 for x in rem):
            return True
    return False

def build_irreducibles(q, D):
    """return list of (poly_tuple, degree) monic irreducibles degree <= D//2."""
    half = D // 2
    irreducibles = []
    for d in range(1, half + 1):
        # enumerate monic degree-d polys: coef tuple length d+1, coef[d]=1
        for a in range(q ** d):
            coef = [0] * (d + 1)
            coef[d] = 1
            v = a
            for i in range(d):
                coef[i] = v % q
                v //= q
            if not irred_divisible(coef, irreducibles, q, d):
                irreducibles.append((tuple(coef), d))
    return irreducibles

def is_irreducible_monic(coef, q, D, irreducibles):
    return not irred_divisible(coef, irreducibles, q, D)

def value(coef):
    return sum(c << (0) for c in [])  # placeholder

def poly_value(coef, q):
    v = 0
    p = 1
    for c in coef:
        v += c * p
        p *= q
    return v

def analyze(q, D, max_N=None, verbose=False):
    irreducibles = build_irreducibles(q, D)
    half = D // 2
    # build set of monic degree-D irreducibles (values)
    P_D = set()
    P_D_list = []
    for a in range(q ** D):
        coef = [0] * (D + 1)
        coef[D] = 1
        v = a
        for i in range(D):
            coef[i] = v % q
            v //= q
        if not irred_divisible(coef, irreducibles, q, D):
            val = poly_value(coef, q)
            P_D.add(val)
            P_D_list.append((val, tuple(coef)))
    P_D_list.sort()
    P_D_vals = [x for x, _ in P_D_list]
    coef_of = {val: c for val, c in P_D_list}

    # enumerate N: monic degree D with lc = 2, i.e. N = 2 t^D + lower.
    # coef tuple length D+1, coef[D] = 2.
    counts = {'R': [], 'U_fail': [], 'L_fail': [], 'E_low': [], 'E_high': [],
              'nonempty': 0, 'empty': 0}
    min_Umargin = None; min_Lmargin = None
    worst_E = None; worst_E_high = None
    S_vals = []
    Ntotal = q ** D
    t0 = time.time()
    for a in range(Ntotal):
        if max_N is not None and a >= max_N:
            break
        # build N coef
        Ncoef = [0] * (D + 1)
        Ncoef[D] = 2
        v = a
        for i in range(D):
            Ncoef[i] = v % q
            v //= q
        Nval = poly_value(Ncoef, q)
        # G(N): A monic degree-D irred with N-A monic degree-D irred.
        # N-A coef: (Ncoef[i] - Acoef[i]) mod q; lc = 2-1 = 1.
        G = []
        for Aval, Acoef in P_D_list:
            Bcoef = tuple((Ncoef[i] - Acoef[i]) % q for i in range(D + 1))
            Bval = poly_value(Bcoef, q)
            if Bval in P_D:
                G.append(Aval)
        G.sort()
        R = len(G)
        if R == 0:
            counts['empty'] += 1
            continue
        counts['nonempty'] += 1
        if R < 3:
            # need at least curvature at i=2..R-1 (3+ elements) for S,m
            continue
        # gaps, curvature, signs
        gaps = [G[i + 1] - G[i] for i in range(R - 1)]
        d = [gaps[i] - gaps[i - 1] for i in range(1, R - 1)]  # i=1..R-2  (0-based d[0] = g1-g0 = g2-g1)
        # curvature d_i defined for i=2..R-1 in 1-based; here d has length R-2, index j corresponds i=j+2
        signs = [1 if x > 0 else (-1 if x < 0 else 0) for x in d]
        # S = sum_{i=2}^{R-2} A_i A_{i+1}; A_i = sign(d_i), i=2..R-1 => signs index 0..R-3
        S = 0
        for j in range(len(signs) - 1):
            S += signs[j] * signs[j + 1]
        # m = # strict peaks: d_i>0>d_{i+1}, i=2..R-2 => signs[j]>0>signs[j+1]
        m = 0
        for j in range(len(signs) - 1):
            if signs[j] > 0 > signs[j + 1]:
                m += 1
        # ties W (for the H2.3 window; here use W=0 approximation but compute #ties)
        W = signs.count(0)
        E_N = S + (R - 3) / 3.0
        # walls
        U_ok = (5 * m <= 2 * R)
        L_ok = (5 * m >= R)
        Umargin = 2 * R - 5 * m
        Lmargin = 5 * m - R
        counts['R'].append(R)
        S_vals.append((R, S, E_N, m, Umargin, Lmargin))
        if not U_ok:
            counts['U_fail'].append((R, m, Nval))
            if min_Umargin is None or Umargin < min_Umargin[0]:
                min_Umargin = (Umargin, R, m, Nval)
        if not L_ok:
            counts['L_fail'].append((R, m, Nval))
            if min_Lmargin is None or Lmargin < min_Lmargin[0]:
                min_Lmargin = (Lmargin, R, m, Nval)
        low = -(4 * R / 15.0 + 1 + W)
        high = 8 * R / 15.0 - 1 - W
        if E_N < low:
            if worst_E is None or E_N < worst_E[0]:
                worst_E = (E_N, R, Nval, low)
        if E_N > high:
            if worst_E_high is None or E_N > worst_E_high[0]:
                worst_E_high = (E_N, R, Nval, high)
    return dict(counts=counts, min_Umargin=min_Umargin, min_Lmargin=min_Lmargin,
               worst_E=worst_E, worst_E_high=worst_E_high, S_vals=S_vals,
               P_D_size=len(P_D_vals))

if __name__ == '__main__':
    q = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    D = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    maxN = int(sys.argv[3]) if len(sys.argv) > 3 else None
    res = analyze(q, D, maxN)
    c = res['counts']
    print(f"q={q} D={D}  #monic irred deg D = {res['P_D_size']}")
    print(f"  N enumerated (lc=2): {c['nonempty']+c['empty']}, nonempty G: {c['nonempty']}, empty: {c['empty']}")
    Rs = c['R']
    if Rs:
        print(f"  R=|G(N)|: min={min(Rs)} max={max(Rs)} mean={sum(Rs)/len(Rs):.1f}")
    print(f"  U-wall failures (5m>2R): {len(c['U_fail'])}  min 2R-5m = {res['min_Umargin']}")
    print(f"  L-wall failures (5m<R):  {len(c['L_fail'])}  min 5m-R  = {res['min_Lmargin']}")
    print(f"  E_N below window: {res['worst_E']}")
    print(f"  E_N above window: {res['worst_E_high']}")
    # summary of S centering
    sv = res['S_vals']
    if sv:
        import statistics
        ratios = [S / R for R, S, E, m, U, L in sv]
        Erat = [E / R for R, S, E, m, U, L in sv]
        mrat = [m / R for R, S, E, m, U, L in sv]
        print(f"  S/R: min={min(ratios):.4f} max={max(ratios):.4f} mean={statistics.mean(ratios):.4f}")
        print(f"  E_N/R: min={min(Erat):.4f} max={max(Erat):.4f} mean={statistics.mean(Erat):.4f}")
        print(f"  m/R: min={min(mrat):.4f} max={max(mrat):.4f} mean={statistics.mean(mrat):.4f}")
