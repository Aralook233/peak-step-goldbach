# -*- coding: utf-8 -*-
"""sweep_A2.py -- even-n full palindromic sweeps over {2,4,6} + n=33;
completes the small-alphabet picture and the n=31 pattern-union analysis."""
import sys, json, time
sys.path.insert(0, r'F:\GoldBach\hpe_work\propagation')
from sweep_main import gen_pal_full, step_analysis, conds, all_conds, mod3_fast, patterns
from attack import admissible_offsets
from core import offsets_from_gaps

out = {}
for n in (12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 33):
    L = n - 1
    t0 = time.time()
    tot = by_v = 0
    by_verdict = {'ADMISSIBLE': 0, 'PINNED': 0, 'IMPOSSIBLE': 0}
    cert_q = {}
    valid0 = 0
    valid0_by_v = {'ADMISSIBLE': 0, 'PINNED': 0, 'IMPOSSIBLE': 0}
    pat_union = {k: 0 for k in ('d22', 'd44', 'd242', 'd262', 'd464', 'any')}
    for g in gen_pal_full((2, 4, 6), L):
        tot += 1
        m3 = mod3_fast(g)
        if m3 is not None:
            ver = 'IMPOSSIBLE'
            q = m3[1][0]
        else:
            an = admissible_offsets(offsets_from_gaps(list(g)))
            ver = an['verdict']
            q = an['cert'][0] if an['cert'] else None
        by_verdict[ver] += 1
        if ver == 'IMPOSSIBLE':
            cert_q[q] = cert_q.get(q, 0) + 1
        st = step_analysis(g)
        if all_conds(st):
            valid0 += 1
            valid0_by_v[ver] += 1
            p = patterns(g)
            anyp = False
            for k in ('d22', 'd44', 'd242', 'd262', 'd464'):
                if p[k]:
                    pat_union[k] += 1
                    anyp = True
            if anyp:
                pat_union['any'] += 1
    out[n] = dict(n=n, total=tot, by_verdict=by_verdict, cert_q=cert_q,
                  valid0=valid0, valid0_by_v=valid0_by_v, pat_union=pat_union,
                  secs=round(time.time() - t0, 1))
    print(json.dumps(out[n]), flush=True)
json.dump({str(k): v for k, v in out.items()},
          open(r'F:\GoldBach\hpe_work\propagation\partA2.json', 'w'), indent=1)
