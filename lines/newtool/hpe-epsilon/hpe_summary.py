# -*- coding: utf-8 -*-
"""hpe_summary.py -- reads the JSONL results and prints the analysis."""
import json, math
import numpy as np

BASE = r'F:\GoldBach\hpe_work\newtool\hpe-epsilon\results'

def load(path):
    rows = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows

desk = load(BASE + r'\small_desk.jsonl')
small = load(BASE + r'\small_eps.jsonl')
big = load(BASE + r'\big.jsonl')
eps = small + big
print('rows: desk=%d small_eps=%d big=%d' % (len(desk), len(small), len(big)))

# ---- desk-bound violation census over the exact range
violL = [(r['N'], r['n'], r['m']) for r in desk if 5 * r['m'] < r['n']]
violU = [(r['N'], r['n'], r['m']) for r in desk if 5 * r['m'] > 2 * r['n']]
print('\n== desk census (all even N<=200000, n>=5) ==')
print('5m<n violations: %d  %s' % (len(violL), sorted(violL, key=lambda t: -t[1])[:10]))
print('5m>2n violations: %d  %s' % (len(violU), sorted(violU, key=lambda t: -t[1])[:10]))
bigU = [r for r in big if not r['deskU']]
bigL = [r for r in big if not r['deskL']]
print('sampled big N desk violations: U=%d L=%d' % (len(bigU), len(bigL)))

# ---- worst emax (sup-Fourier H(eps), correct i.i.d. comparison)
srt = sorted(eps, key=lambda r: -r['emax'])
print('\n== worst sup-emax = max|L3 - model|/n over the full (2D+1)-torus ==')
for r in srt[:20]:
    print('  N=%9d n=%6d D=%5d q=%5d emax=%.5f (k,l)=(%d,%d) emax_low=%s'
          % (r['N'], r['n'], r['D'], r['q'], r['emax'], r['kstar'], r['lstar'],
             ('%.5f' % r['emax_low']) if 'emax_low' in r else '-'))
print('min emax over all measured:', min(r['emax'] for r in eps))

# ---- E_N: the quantity the desk claim actually needs
print('\n== E_N = S - S_model (S_model = -(n-3)/3; needed: E_N/n in [-0.2667, +0.5333] - O(W/n)) ==')
srtE = sorted(eps, key=lambda r: -abs(r['E_N']) / r['n'])
for r in srtE[:10]:
    print('  N=%9d n=%6d  E_N/n=%+.5f  4Dcot/n=%+.5f  DX/n=%+.5f  X/n=%+.5f  X_model/n=%+.5f'
          % (r['N'], r['n'], r['E_N'] / r['n'], 4 * r['Delta_cot'] / r['n'],
             r['DeltaX'] / r['n'], r['X'] / r['n'], r['X_model'] / r['n']))
print('min E_N/n:', min(r['E_N'] / r['n'] for r in eps),
      '  max E_N/n:', max(r['E_N'] / r['n'] for r in eps))

# ---- emax scaling and needed-eps margins
bigs = [r for r in big if r['n'] > 500]
if bigs:
    xs = np.array([1.0 / math.sqrt(r['n']) for r in bigs])
    ys = np.array([r['emax'] for r in bigs])
    a = float((xs * ys).sum() / (xs * xs).sum())
    print('\nemax ~ a/sqrt(n): a = %.3f   max emax*sqrt(n) = %.3f'
          % (a, max(ys * np.sqrt([r['n'] for r in bigs]))))
print('\n== eps_needed (cot-route, uniform): emax vs eps_needed_U/L ==')
for r in sorted(big, key=lambda r: -r['N'])[:8]:
    print('  N=%9d n=%6d  emax=%.5f  eps_needed_U=%.5f eps_needed_L=%.5f  Lq=%.3f'
          % (r['N'], r['n'], r['emax'], r['eps_needed_U'], r['eps_needed_L'], r['Lq']))
marg = min((r['eps_needed_U'] / r['emax']) for r in big if r['emax'] > 0)
Narg = min((r for r in big if r['emax'] > 0),
           key=lambda r: r['eps_needed_U'] / r['emax'])
print('smallest ratio eps_needed_U/emax = %.4f at N=%d' % (marg, Narg['N']))

# ---- identity validations
bad = [r for r in eps if r['id_S_4SDDX'] > 1e-6 or r['id_SDD_cot'] > 1e-6
       or r['id_EN'] > 1e-6]
print('\nidentity violations (S=4SDD+X, SDD=cot-form, E_N=4Dcot+DX):', len(bad))

# ---- D growth
print('\n== D and maxgap growth ==')
big2 = [r for r in eps if r['N'] > 10 ** 5]
print('max D/log^2N = %.3f   max maxgap/log^2N = %.3f' %
      (max(r['D'] / math.log(r['N']) ** 2 for r in big2),
       max(r['maxgap'] / math.log(r['N']) ** 2 for r in big2)))
for r in sorted(big2, key=lambda r: -r['N'])[:5]:
    print('  N=%9d D=%5d D/log^2N=%.3f maxgap=%5d maxgap/log^2N=%.3f q=%d'
          % (r['N'], r['D'], r['D'] / math.log(r['N']) ** 2, r['maxgap'],
             r['maxgap'] / math.log(r['N']) ** 2, r['q']))
print('maxgap <= q=2D+1 always? ', all(r['maxgap'] <= r['q'] for r in eps))

# ---- TV
tvs = [r for r in eps if 'TV' in r]
if tvs:
    print('\n== TV: empirical pair law vs models (needed for S-transfer: <= 0.133/0.267) ==')
    for r in sorted(tvs, key=lambda r: -r['N'])[:10]:
        print('  N=%9d n=%6d TV(iid-empirical-law)=%.4f  TV(geometric)=%s'
              % (r['N'], r['n'], r['TV'],
                 ('%.4f' % r['TV_geo']) if 'TV_geo' in r else '-'))

# ---- argmax census
low = sum(1 for r in eps if abs(r['kstar']) <= 10 and abs(r['lstar']) <= 10)
hi = sum(1 for r in eps if max(abs(r['kstar']), abs(r['lstar'])) > r['D'] // 2)
print('\nargmax census: |k|,|l|<=10: %d/%d;  max(|k|,|l|) > D/2: %d/%d'
      % (low, len(eps), hi, len(eps)))

# ---- m/n, S/n ranges at big N
print('\nm/n range over big samples: [%.4f, %.4f]' %
      (min(r['m'] / r['n'] for r in big), max(r['m'] / r['n'] for r in big)))
print('S/n range over big samples: [%.4f, %.4f]' %
      (min(r['S'] / r['n'] for r in big), max(r['S'] / r['n'] for r in big)))
print('E_N/n range over big samples: [%.5f, %.5f]' %
      (min(r['E_N'] / r['n'] for r in big), max(r['E_N'] / r['n'] for r in big)))
