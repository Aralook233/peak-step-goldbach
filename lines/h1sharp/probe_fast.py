# -*- coding: utf-8 -*-
import sys, math
sys.path.insert(0, r'F:\GoldBach\hpe_work\template')
from core import local_analysis, offsets_from_gaps

def E_nonpeak(g):
    L = len(g)
    peaks = set(p for p in range(2, L) if g[p-2] < g[p-1] > g[p])
    E, cur, runs = 0, 0, []
    for p in range(2, L):
        if p not in peaks:
            cur += 1
        else:
            if cur >= 4:
                E += cur - 3; runs.append(cur)
            cur = 0
    if cur >= 4:
        E += cur - 3; runs.append(cur)
    return E, runs

def peak4(a, b, c, d, v1=2, v2=2):
    P1 = 2*a+2; P2 = 2*c+2
    left = (list(range(2, 2*a+1, 2)) + [P1] + list(range(2*b, 1, -2)) + [v1] +
            list(range(4, 2*c+1, 2)) + [P2] + list(range(2*d, 1, -2)) + [v2])
    return left + left[-2::-1]

def peak5(a, b, c, d, e, v1=2, v2=2):
    P1 = 2*a+2; P2 = 2*c+2; P3 = 2*e+2
    left = (list(range(2, 2*a+1, 2)) + [P1] + list(range(2*b, 1, -2)) + [v1] +
            list(range(4, 2*c+1, 2)) + [P2] + list(range(2*d, 1, -2)) + [v2] +
            list(range(4, 2*e+1, 2)) + [P3])
    return left + left[-2::-1]

def middle_tiefree(a):
    left = list(range(2, 2*a+1, 2)) + [2*a+2] + list(range(2*a, 2, -2)) + [2]
    return left + left[:-1][::-1]

def probe(g, label):
    offs = offsets_from_gaps(g); n = len(offs)
    an = local_analysis(offs, n)
    sp = sum(g); E, runs = E_nonpeak(g)
    return f"{label:<22} n={n:>5} span={sp:>8} E={E:>5} ratio={E/math.sqrt(2*sp):.4f} " \
           f"{an['verdict']:<11} w={an['cert'] and an['cert'][0]}"

out = []
out.append("="*94)
out.append("Multi-peak admissibility probe (m = 4,5 peaks)")
out.append("="*94)
for (a,b,c,d) in [(2,2,2,2),(3,3,3,3),(4,4,4,4),(5,5,5,5),(6,6,6,6),(4,2,4,2)]:
    out.append(probe(peak4(a,b,c,d), f"4peak {a}{b}{c}{d}"))
for (a,b,c,d,e) in [(2,2,2,2,2),(3,3,3,3,3),(4,4,4,4,4),(3,2,3,2,3)]:
    out.append(probe(peak5(a,b,c,d,e), f"5peak {a}{b}{c}{d}{e}"))

out.append("")
out.append("="*94)
out.append("Exact closed forms, middle-V:  E(a)=4a-12,  span(a)=4(a+1)^2-2")
out.append("="*94)
for a in (5, 10, 20, 50, 100):
    g = middle_tiefree(a); sp = sum(g); E, runs = E_nonpeak(g)
    span_closed = 4*(a+1)**2 - 2; E_closed = 4*a - 12
    sqrt2_rt = math.sqrt(2)*math.sqrt(2*sp)
    out.append(f"a={a:>3}  span={sp} (closed {span_closed}, match={sp==span_closed})  "
               f"E={E} (closed {E_closed}, match={E==E_closed})  "
               f"E-sqrt2*sqrt(2span)={E-sqrt2_rt:.3f}  runs={runs}")

print("\n".join(out))
