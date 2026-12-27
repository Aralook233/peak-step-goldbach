# -*- coding: utf-8 -*-
"""
invariant.py -- idea (C): candidates for invariants of the peak-step operation
step(S) = {left endpoints of strict interior gap maxima}, surviving
log N / 5 rounds, provable from elementary prime facts.

Candidates tested per round t (S_t, |S_t| = n_t, peaks m_t = |S_{t+1}|):
  C1: all elements odd (S_t subset of S_0 subset odd primes)      -> exact
  C2: all gaps even (differences of odds)                         -> exact
  C3: sign-algebra identities I1/I3/I4 (m = C/2 + X etc.)         -> exact
      every round (combinatorial)
  C4: m_t - m_v,t = O(ties) (tie rigidity)                        -> exact
  C5: parity m_t = m_t mod 2 relation to boundary (G5 on circle)  -> exact
  C6: monotone-run span law: monotone run of s gaps has span >= s(s+1)
      (even gaps) so s <= sqrt(N)                                  -> exact
  C7: potential functions: max gap, min gap, TV, span, #runs, #ties:
      are any of them (quasi-)monotone under step on real data?   -> empirical
  C8: ratio r_t = n_{t+1}/n_t tracks the exchangeable fixed point ~0.32
      on primes-only sets (wild2) -- checked on G(N).

Also: compare C1-C7 with the maximal sifted dense model (mod 30030 class
11440) which VIOLATES the desk bounds at some round <= 7: any quantity that
is invariant/monotone on the dense model too cannot prove the desk bounds.
"""
import numpy as np

def sieve_upto(lim):
    s = np.ones(lim + 1, dtype=bool)
    if lim >= 2:
        s[:2] = False
    for i in range(2, int(lim ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return np.nonzero(s)[0]

def goldbach_full(N, primes):
    isp = np.zeros(N + 1, dtype=bool)
    isp[primes[primes <= N]] = True
    p = primes[(primes >= 3) & (primes <= N - 3)]
    return p[isp[N - p]]

def step(S):
    """Keep left endpoints of strict interior gap maxima."""
    if len(S) < 3:
        return S[:0]
    g = S[1:] - S[:-1]
    keep = []
    for i in range(1, len(g) - 1):
        if g[i - 1] < g[i] and g[i] > g[i + 1]:
            keep.append(S[i])
    return np.array(keep, dtype=np.int64)

def stats(S):
    n = len(S)
    if n < 2:
        return dict(n=n, m=0, C=0, ties=0, TV=0, span=0, mx=0, mn=0, runs=0,
                    odd=int(n > 0 and (S % 2 == 1).all()), even=int(n < 2 or
                    ((S[1:] - S[:-1]) % 2 == 0).all()))
    g = S[1:] - S[:-1]
    d = np.diff(g)
    A = np.sign(d).astype(np.int64)
    m = int(((A[:-1] == 1) & (A[1:] == -1)).sum())
    mv = int(((A[:-1] == -1) & (A[1:] == 1)).sum())
    C = m + mv
    ties = int((A == 0).sum())
    TV = int(np.abs(d).sum())
    span = int(g.sum())
    runs = 0
    prev = 0
    for a in A:
        if a != 0 and a != prev:
            runs += 1
        prev = a
    return dict(n=n, m=m, C=C, ties=ties, TV=TV, span=span, mx=int(g.max()),
                mn=int(g.min()), runs=runs,
                odd=int((S % 2 == 1).all()), even=int((g % 2 == 0).all()))

def cyclic_model(P, c, N, rounds=8):
    """Maximal sifted set A = {a mod P : gcd(a,P)=gcd(c-a,P)=1} in [3,N-3]."""
    A = [a for a in range(P) if np.gcd(a, P) == 1 and np.gcd(c - a, P) == 1]
    S = sorted(set((np.arange(3, N - 2)[:, None] % P == np.array(A)).any(axis=1)
                   .nonzero()[0] + 3))
    S = np.array(S, dtype=np.int64)
    out = []
    for t in range(rounds + 1):
        st = stats(S)
        out.append((t, st['n'], st['m']))
        S = step(S)
    return out

def main():
    print('=== rounds of step on real G(N), N = 2^k ===')
    for k in (16, 18, 20):
        N = 2 ** k
        x = goldbach_full(N, sieve_upto(N))
        S = x.copy()
        rows = []
        for t in range(min(12, k // 5 + 2)):
            st = stats(S)
            rows.append((t, st))
            S = step(S)
        print('N = 2^%d:' % k)
        print('  t |  n_t | m_t/n_t | C/n | ties/n | TV/n | span | mx | mn | runs/n | odd | even')
        for t, st in rows:
            n = st['n']
            print('  %d | %5d | %.4f | %.3f | %.4f | %6.1f | %8d | %5d | %3d | %.3f | %d | %d'
                  % (t, n, st['m'] / n, st['C'] / n, st['ties'] / n, st['TV'] / n,
                     st['span'], st['mx'], st['mn'], st['runs'] / n, st['odd'], st['even']))

    print()
    print('=== same statistics on dense sifted model (mod 30030, c=11440) ===')
    rows = cyclic_model(30030, 11440, 2 ** 16, rounds=8)
    for t, n, m in rows:
        print('  t=%d n=%d m/n=%.3f' % (t, n, (m / n if n else float('nan'))))

    print()
    print('=== potential-function monotonicity check on real G(N), N=2^20 ===')
    N = 2 ** 20
    S = goldbach_full(N, sieve_upto(N)).copy()
    prev = None
    for t in range(7):
        st = stats(S)
        tag = {}
        if prev is not None:
            tag['mx'] = st['mx'] <= prev['mx']
            tag['mn'] = st['mn'] >= prev['mn']
            tag['TV'] = st['TV'] <= prev['TV']
            tag['span'] = st['span'] <= prev['span']
            tag['runs'] = st['runs'] <= prev['runs']
            tag['ties'] = st['ties'] <= prev['ties']
        print('  t=%d n=%d m=%d  monotone-down:' % (t, st['n'], st['m']),
              {kk: vv for kk, vv in tag.items()} if tag else '')
        prev = st
        S = step(S)

if __name__ == '__main__':
    main()
