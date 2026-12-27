import sys, math
sys.path.insert(0, r'F:\GoldBach\hpe_work\m1')
from m1_split import stats
for k in (16, 20, 22):
    r = stats(1 << k)
    n, q, TV, D = r['n'], r['q'], r['TV'], r['D']
    M1star_actual = -q*(3*n-5)/20 - q*r['SDD'] + r['P']/q
    M1star_trivial_SDD = -q*(3*n-5)/20 + q*(n-3) + D*TV/q
    Lq = (1/math.pi)*math.log(q)
    print(f'N=2^{k}: n={n} q={q} TV={TV} D={D}')
    print(f'  M1* (actual SDD)   = {M1star_actual:12.1f} = {M1star_actual/TV:8.3f} x TV   (vs -TV)')
    print(f'  M1* (trivial SDD)  = {M1star_trivial_SDD:12.1f} = {M1star_trivial_SDD/TV:8.3f} x TV')
    print(f'  actual M1          = {r["M1"]:12d} = {r["M1"]/TV:8.3f} x TV ;  E_N/n = {r["EN"]/n:.4f}')
    print(f'  (4/q)TV / n  (M1 trivial bound -> X) = {4*TV/q/n:.4f}')
    print(f'  trivial 4SDD/n  = -4*Lq^2 = {-4*Lq*Lq:.2f}')
    print()
