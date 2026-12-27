# -*- coding: utf-8 -*-
"""
Cross-disciplinary probes (B) and (D) for L-goldbach-hpe18v-peaks.
Exact integer / Fraction arithmetic throughout.

Probe B1 / D1 : permutation (order) model of palindromic even-gap chains.
Probe B2     : span-budget transfer matrix over the free half (finite alphabet).
Probe D2     : tie-rule sensitivity (strict vs sign(0)=+/- conventions).
Probe D3     : convention invariances (peak<->valley, full/half, t-range).

Notation (main_en.tex): gaps g_i (i=1..n-1), palindrome g_i = g_{n-i};
d_i = g_i - g_{i-1} (i=2..n-1), A_i = sgn(d_i);
m = #{i in [2,n-2] : A_i=+1 and A_{i+1}=-1}  (peaks);
S = sum_{i=2}^{n-2} A_i A_{i+1};  E_N = S + (n-3)/3.
Tie-free identity: S = (n-3) + 2 A_2 - 4 m, so E_N = 4[(n-3)/3 - m] + 2 A_2.
"""
from fractions import Fraction
from itertools import permutations, product
import time

def full_gap_ranks_from_half(half):
    """half = h distinct ranks for free half g_1..g_h (h=n/2). Full palindrome length 2h-1."""
    return list(half) + list(reversed(half[:-1]))

def signs(gaps):
    return [(gaps[i] > gaps[i-1]) - (gaps[i] < gaps[i-1]) for i in range(1, len(gaps))]

def stats_from_gaps(gaps):
    n = len(gaps) + 1
    A = signs(gaps)
    m = 0; S = 0
    for i in range(2, n-1):
        ai = A[i-2]; aj = A[i-1]
        if ai == 1 and aj == -1:
            m += 1
        S += ai * aj
    A2 = A[0]
    return dict(n=n, m=m, S=S, A2=A2, EN3=3*S+(n-3))

def permutation_model(h, full=True):
    t0 = time.time()
    n = 2*h
    cnt = 0
    s_m=s_m2=s_S=s_S2=s_E3=s_E32=0
    hist_E3 = {}
    hist_m = {}
    base = list(range(1, (2*h-1)+1)) if full else list(range(1, h+1))
    it = permutations(base)
    for perm in it:
        gaps = list(perm) if full else full_gap_ranks_from_half(list(perm))
        st = stats_from_gaps(gaps)
        cnt += 1
        s_m += st['m']; s_m2 += st['m']**2
        s_S += st['S']; s_S2 += st['S']**2
        s_E3 += st['EN3']; s_E32 += st['EN3']**2
        hist_E3[st['EN3']] = hist_E3.get(st['EN3'],0)+1
        hist_m[st['m']] = hist_m.get(st['m'],0)+1
    Em = Fraction(s_m, cnt); Vm = Fraction(s_m2, cnt) - Em*Em
    ES = Fraction(s_S, cnt); VS = Fraction(s_S2, cnt) - ES*ES
    E3 = Fraction(s_E3, cnt); V3 = Fraction(s_E32, cnt) - E3*E3
    return dict(n=n, cnt=cnt, Em=Em, Vm=Vm, ES=ES, VS=VS, E3=E3, V3=V3,
                hist_E3=hist_E3, hist_m=hist_m, secs=time.time()-t0)

def tail(hist, cnt, n, eps, upper=False):
    thresh = 3*eps*n
    if upper:
        c = sum(v for k,v in hist.items() if k >= thresh)
    else:
        c = sum(v for k,v in hist.items() if k <= -thresh)
    return Fraction(c, cnt)

def run_b1_d1():
    print("="*72)
    print("B1/D1  permutation (order) model  [exact]")
    print("="*72)
    print("Baseline (full exchangeable, NO palindrome):")
    print("  n | n-3 |  E[m]        | Var[m]       |  E[S]        | Var[S]")
    for h in range(2, 6):
        r = permutation_model(h, full=True)
        print(f" {r['n']:2d} | {r['n']-3:3d} | {float(r['Em']):+.9f} | {float(r['Vm']):.9f} | {float(r['ES']):+.9f} | {float(r['VS']):.9f}")
    print()
    print("Palindromic (reflection-conditioned):")
    print("  n | E[m]-(n-3)/3 | Var[m]        | E[S]+(n-3)/3 | E[E_N]        | Var[E_N]=Var[S]")
    pal = {}
    for h in range(2, 11):
        r = permutation_model(h, full=False)
        pal[r['n']] = r
        n = r['n']
        dm = r['Em'] - Fraction(n-3,3)
        dS = r['ES'] + Fraction(n-3,3)
        EEN = Fraction(r['E3'],3)
        VEN = Fraction(r['V3'],9)
        print(f" {n:2d} | {float(dm):+.9f} | {float(r['Vm']):.9f} | {float(dS):+.9f} | {float(EEN):+.9f} | {float(VEN):.9f}")
    print()
    print("Exact laws extracted:")
    print("  E[m] = (n-3)/3 + 1/6   (constant +1/6 shift from palindrome)")
    print("  E[S] = -(n-3)/3 - 2/3  (constant -2/3 shift)")
    print("  E[E_N] = -2/3  (O(1), NOT o(n)-violating)")
    print("  Var[E_N] = (128/45)n + O(1)   (linear -> E_N = O(sqrt(n)) = o(n) a.s.)")
    # exact variance slope check
    for n in [10, 14, 18, 20]:
        r = pal[n]
        VEN = Fraction(r['V3'],9)
        print(f"    n={n}: Var[E_N] = {VEN} = {float(VEN/n):.6f}*n  (vs 128/45={128/45:.6f})")
    print()
    print("Chebyshev bound P(|E_N + 2/3| >= eps*n) <= Var/(eps^2 n^2):")
    for n in [20, 100, 1000]:
        VEN = Fraction(128,45)*n
        print(f"    n={n}: Var[E_N]={float(VEN):.1f}; bound at eps=4/15: {float(VEN/((4/15)**2*n*n)):.3e}")
    print()
    print("Lower-tail P(E_N <= -eps*n) [exact rationals, small n -- eps*sqrt(n) not yet Gaussian]:")
    eps = [0.05,0.10,0.15,0.20,4/15,0.30,0.40]
    for h in range(3,11):
        r = pal[2*h]; n = r['n']
        t = [float(tail(r['hist_E3'], r['cnt'], n, e)) for e in eps]
        print(f"  n={n:2d}: " + " ".join(f"e={e:.2f}:{v:.3f}" for e,v in zip(eps,t)))
    return pal

def run_b2(alphabet, n_list, N_list):
    print("="*72)
    print("B2  span-budget transfer matrix (finite alphabet, ties included)")
    print("="*72)
    print(f"alphabet = {alphabet}")
    for n in n_list:
        h = n//2
        k = h - 1
        dp = {}
        for g1 in alphabet:
            dp[(None, g1, 0, g1)] = 1
        for j in range(2, h+1):
            ndp = {}
            for (pa, pb, H3, sf), c in dp.items():
                for gc in alphabet:
                    add = 0
                    if pa is not None:
                        Aj = (pb>pa)-(pb<pa); Aj1=(gc>pb)-(gc<pb)
                        if 2 <= j-1 <= k:
                            add = 3*(Aj*Aj1)
                    ns = (pb, gc, H3+add, sf+gc)
                    ndp[ns] = ndp.get(ns,0)+c
            dp = ndp
        by_span = {}
        for (pa, pb, H3, sf), c in dp.items():
            span = 2*sf - pb
            center = 0 if pb==pa else 1
            EN3 = 2*H3 - 3*center + (n-3)
            d = by_span.setdefault(span, {})
            d[EN3] = d.get(EN3,0)+c
        spans = sorted(by_span)
        print(f"\n n={n} (h={h}): span range [{spans[0]}, {spans[-1]}], #distinct spans={len(spans)}")
        print("   N | Z(N)    | Z_bad(eps=4/15) | Z_bad(eps=0.15) | ratio(4/15)")
        for N in N_list:
            tot=0; b415=0; b015=0
            t415 = -3*Fraction(4,15)*n; t015=-3*Fraction(3,20)*n
            for s in spans:
                if s <= N:
                    for e,cc in by_span[s].items():
                        tot += cc
                        if e <= t415: b415 += cc
                        if e <= t015: b015 += cc
            r = (b415/tot) if tot else 0.0
            print(f"  {N:3d} | {tot:7d} | {b415:9d} | {b015:9d} | {r:.6e}")

def run_d2(alphabet, n):
    print("="*72)
    print("D2  tie-rule sensitivity (finite alphabet => ties occur)")
    print("="*72)
    h = n//2
    rows = []
    cnt = 0
    sE = dict(strict=0, plus=0, minus=0)
    sE2 = dict(strict=0, plus=0, minus=0)
    ntie = 0
    for half in product(alphabet, repeat=h):
        gaps = list(half) + list(reversed(half[:-1]))
        L = len(gaps)
        A = signs(gaps)  # sign(0)=0
        ntie += sum(1 for i in range(1,L) if gaps[i]==gaps[i-1])
        # strict
        S = sum(A[i-2]*A[i-1] for i in range(2, n-1))
        E3 = 3*S + (n-3)
        sE['strict'] += E3; sE2['strict'] += E3*E3
        # sign(0)=+1
        Ap = [(1 if gaps[i]>gaps[i-1] else (1 if gaps[i]==gaps[i-1] else -1)) for i in range(1,L)]
        Sp = sum(Ap[i-2]*Ap[i-1] for i in range(2, n-1))
        E3p = 3*Sp + (n-3)
        sE['plus'] += E3p; sE2['plus'] += E3p*E3p
        # sign(0)=-1
        Am = [(1 if gaps[i]>gaps[i-1] else (-1 if gaps[i]==gaps[i-1] else -1)) for i in range(1,L)]
        Sm = sum(Am[i-2]*Am[i-1] for i in range(2, n-1))
        E3m = 3*Sm + (n-3)
        sE['minus'] += E3m; sE2['minus'] += E3m*E3m
        cnt += 1
    print(f" n={n}, alphabet={alphabet}, chains={cnt}, avg #ties = {ntie/cnt:.3f}")
    print(f" (n-3)/3 target: E[E_N]=0 would be the fully-exchangeable wall center; real O(1) baseline -2/3)")
    for name in ['strict','plus','minus']:
        mu = sE[name]/cnt; var = sE2[name]/cnt - mu*mu
        print(f"  sign(0)={name:6s}: E[3E_N]={mu:+.4f}  E[E_N]={mu/3:+.4f}  Var[3E_N]={var:.4f}  spread/ties~{var**0.5/(ntie/cnt+1):.2f}")

if __name__ == "__main__":
    pal = run_b1_d1()
    run_b2([2,4,6,8], [4,6,8,10], [12,20,32,48,64,96])
    run_d2([2,4,6,8], 8)
    run_d2([2,4,6,8], 12)
