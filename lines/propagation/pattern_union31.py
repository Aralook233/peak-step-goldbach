# -*- coding: utf-8 -*-
"""pattern_union31.py -- n=31 {2,4,6}: pattern-union coverage of round-0-valid lists."""
import sys, json, time
sys.path.insert(0, r'F:\GoldBach\hpe_work\propagation')
from sweep_main import gen_pal_full, step_analysis, conds, all_conds, mod3_fast, patterns

t0 = time.time()
tot = valid0 = 0
union = {k: 0 for k in ('d22', 'd44', 'd242', 'd262', 'd464', 'any')}
certs = {}
bad1 = {'U': 0, 'L': 0, 'Sup': 0, 'Slo': 0}
for g in gen_pal_full((2, 4, 6), 30):
    tot += 1
    st = step_analysis(g)
    if not all_conds(st):
        continue
    valid0 += 1
    p = patterns(g)
    anyp = False
    for k in ('d22', 'd44', 'd242', 'd262', 'd464'):
        if p[k]:
            union[k] += 1
            anyp = True
    if anyp:
        union['any'] += 1
    m3 = mod3_fast(g)
    q = m3[1][0] if m3 else None
    certs[q] = certs.get(q, 0) + 1
    st1 = step_analysis(st['new_gaps'])
    c1 = conds(st1)
    for k in ('U', 'L', 'Sup', 'Slo'):
        if not c1[k]:
            bad1[k] += 1
print(json.dumps(dict(valid0=valid0, union=union, certs=certs, bad1=bad1,
                      secs=round(time.time() - t0, 1))))
