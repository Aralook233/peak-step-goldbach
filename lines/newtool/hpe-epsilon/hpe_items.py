# -*- coding: utf-8 -*-
"""hpe_items.py -- targeted measurements for the itemized hypotheses
(H2.1 twisted level-1 main/error split; H2.2 decoupling at q_obs; H2.4 D-growth)."""
import json, math, sys
import numpy as np
sys.path.insert(0, r'F:\GoldBach\hpe_work\newtool\hpe-epsilon')
import hpe_epsilon as H

def phi(n):
    r = n
    x = n
    p = 2
    while p * p <= x:
        if x % p == 0:
            r -= r // p
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        r -= r // x
    return r

def mobius(n):
    if n == 1:
        return 1
    c = 0
    x = n
    p = 2
    while p * p <= x:
        if x % p == 0:
            c += 1
            cnt = 0
            while x % p == 0:
                x //= p
                cnt += 1
            if cnt > 1:
                return 0
        p += 1
    if x > 1:
        c += 1
    return -1 if c % 2 else 1

def pi_upto(N, isp):
    return int(isp[:N + 1].sum())

def main():
    BIG = 10_000_000
    isp = H.sieve(BIG)
    P = np.nonzero(isp[3::2])[0] * 2 + 3
    for N in (100000, 1000000, 2 ** 20, 2 ** 21, 2 ** 23, 10_000_000, 9699690):
        G = H.g_full_big(N, isp, P)
        g = np.diff(G)
        d = np.diff(g)
        n = len(G)
        D = int(np.abs(d).max())
        q = 2 * D + 1
        # ---- H2.1: T(a) = sum_{s in G} zeta^{a s}; main = n c_q(a)/phi(q)
        hs = np.bincount(G % q, minlength=q).astype(np.complex128)
        T = np.fft.fft(hs)          # T[k] = sum zeta^{-k s}
        phiq = phi(q)
        err_max = 0.0
        err_arg = 0
        for a in range(1, q):
            gg = math.gcd(a, q)
            m = q // gg
            mu = mobius(m)
            c = mu * phiq / phi(m) if mu != 0 else 0.0
            main = n * c / phiq
            e = abs(T[a] - main)
            if e > err_max:
                err_max = e
                err_arg = a
        triv = pi_upto(N, isp) / n
        print('H2.1 N=%9d n=%6d q=%5d: max_a |T(a)-main|/n = %.4f at a=%d | '
              'main scale n/phi(q)=%.4f | trivial bound pi(N)/n = %.2f'
              % (N, n, q, err_max / n, err_arg, n / phiq, triv))
        # ---- H2.2: decoupling at q_obs and at q2 = N/2+1
        z = np.exp(2j * np.pi / q)
        FG1 = sum(z ** int(x) for x in G)
        FGm2 = sum(z ** (-2 * int(x)) for x in G)
        L21 = sum(z ** int(x) for x in d)
        ratio_obs = abs(FG1 * FGm2 * FG1) / abs(L21)
        z2 = np.exp(2j * np.pi / (N // 2 + 1))
        FG1b = sum(z2 ** int(x) for x in G)
        FGm2b = sum(z2 ** (-2 * int(x)) for x in G)
        L21b = sum(z2 ** int(x) for x in d)
        ratio_big = abs(FG1b * FGm2b * FG1b) / abs(L21b)
        print('H2.2 N=%9d: at q_obs: |F_G(1)F_G(-2)F_G(1)|/|L2(1)| = %8.2f '
              '|L2(1)|/n = %.4f ;  at q=N/2+1: ratio = %8.2f |L2(1)|/n = %.4f'
              % (N, ratio_obs, abs(L21) / n, ratio_big, abs(L21b) / n))
    # ---- H2.4: D growth slope
    rows = [json.loads(l) for l in open(r'F:\GoldBach\hpe_work\newtool\hpe-epsilon\results\big.jsonl')]
    rows = [r for r in rows if r['N'] > 10 ** 6]
    xs = np.array([math.log(math.log(r['N'])) for r in rows])
    ys = np.array([math.log(r['D']) for r in rows])
    A = np.vstack([xs, np.ones_like(xs)]).T
    alpha, beta = np.linalg.lstsq(A, ys, rcond=None)[0]
    print('H2.4 D ~ (log N)^alpha: alpha = %.2f (over %d samples > 1e6)'
          % (alpha, len(rows)))
    for r in sorted(rows, key=lambda r: -r['N'])[:4]:
        print('   N=%9d D=%5d D/log^2N=%.3f D/(logN loglogN)^2=%.3f'
              % (r['N'], r['D'], r['D'] / math.log(r['N']) ** 2,
                 r['D'] / (math.log(r['N']) * math.log(math.log(r['N']))) ** 2))

if __name__ == '__main__':
    main()
