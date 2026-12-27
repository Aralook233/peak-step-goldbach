"""Examine the structure of U-wall (5m>2R) failures over F_q[t].
Print the gap sequence and sign pattern of the worst alternating cases."""
import sys
sys.path.insert(0, 'F:/GoldBach/hpe_work/fq')
from fq_experiment import build_irreducibles, irred_divisible, poly_value

def dump_N(q, D, Nval_target=None, top=3):
    irreducibles = build_irreducibles(q, D)
    P_D = set(); P_D_list = []
    for a in range(q ** D):
        coef = [0]*(D+1); coef[D] = 1
        v = a
        for i in range(D):
            coef[i] = v % q; v //= q
        if not irred_divisible(coef, irreducibles, q, D):
            val = poly_value(coef, q); P_D.add(val); P_D_list.append((val, tuple(coef)))
    P_D_list.sort()
    P_D_vals = [x for x,_ in P_D_list]
    # find worst m/R
    rows = []
    for a in range(q ** D):
        Ncoef = [0]*(D+1); Ncoef[D] = 2
        v = a
        for i in range(D):
            Ncoef[i] = v % q; v //= q
        G = []
        for Aval, Acoef in P_D_list:
            Bcoef = tuple((Ncoef[i]-Acoef[i]) % q for i in range(D+1))
            if poly_value(Bcoef, q) in P_D:
                G.append(Aval)
        G.sort(); R = len(G)
        if R < 4: continue
        gaps = [G[i+1]-G[i] for i in range(R-1)]
        d = [gaps[i]-gaps[i-1] for i in range(1, R-1)]
        signs = [1 if x>0 else (-1 if x<0 else 0) for x in d]
        m = sum(1 for j in range(len(signs)-1) if signs[j]>0>signs[j+1])
        rows.append((m/R, m, R, a, G, gaps, signs))
    rows.sort(reverse=True)
    for i in range(min(top, len(rows))):
        mr, m, R, a, G, gaps, signs = rows[i]
        print(f"\n=== rank{i}: m/R={mr:.4f} m={m} R={R} Nval={a+2*q**D} (a={a}) ===")
        print("gaps:", gaps)
        print("signs:", signs)
        # alternating run lengths
        alt = 1; maxalt = 1
        for j in range(1, len(signs)):
            if signs[j] == -signs[j-1] and signs[j-1] != 0:
                alt += 1
            else:
                alt = 1
            maxalt = max(maxalt, alt)
        print("max alternating sign run:", maxalt, "/", len(signs))
        # count distance-2 peaks b
        # peaks at j (signs[j]>0>signs[j+1]); distance-2 = two peaks at j, j+2
        peakidx = [j for j in range(len(signs)-1) if signs[j]>0>signs[j+1]]
        b = sum(1 for j in peakidx if j+2 in peakidx)
        print("peaks:", peakidx, "b(distance-2):", b)

if __name__ == '__main__':
    q = int(sys.argv[1]); D = int(sys.argv[2]); top = int(sys.argv[3]) if len(sys.argv)>3 else 3
    dump_N(q, D, top=top)
