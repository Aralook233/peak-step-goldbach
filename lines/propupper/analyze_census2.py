# -*- coding: utf-8 -*-
"""Analyze census2.json for round-1 S-upper (Sup1) failures and their N-range."""
import json

d = json.load(open(r'F:\GoldBach\hpe_work\propagation\census2.json'))
print("Nmax =", d['Nmax'], " worst =", d['worst'])

viol = d['viol']
sup1_fails = [v for v in viol if 5 * v['m1'] > 2 * v['n1']]
sup1_fails.sort(key=lambda v: v['N'])
print(f"\nround-1 S-upper failures (5m' > 2n') among round-0-valid: {len(sup1_fails)}")
print("N list:", [v['N'] for v in sup1_fails])
for v in sup1_fails:
    print(f"  N={v['N']:>6} n={v['n']:>4} m={v['m']:>3} n1={v['n1']:>3} m1={v['m1']:>3} "
          f"5m'-2n'={5*v['m1']-2*v['n1']:>3} b1={v['b1']} E1={v['E1']}")
