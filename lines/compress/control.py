#!/usr/bin/env python3
# control.py -- compare the Goldbach sign word against random surrogates with the
# same marginal distribution (iid) and same order-1 transition matrix (Markov).
# If the real p(L) matches the surrogates' p(L) ~ 3^L, the chain is random-like
# (full topological entropy) and NOT a finite substitution (which would give p(L)=o(3^L)).
import numpy as np, json, math, random
from math import isqrt
from collections import Counter, defaultdict

def sieve_upto(N):
    s = np.ones(N + 1, dtype=np.uint8); s[0] = s[1] = 0
    for i in range(2, isqrt(N) + 1):
        if s[i]:
            s[i*i::i] = 0
    return s

def goldbach(s, N):
    p = np.nonzero(s[3:N-2])[0] + 3
    return p[s[N - p] == 1]

def factor_complexity(w, Lmax):
    n = len(w); res = []
    for L in range(1, Lmax + 1):
        if L > n:
            res.append(0); continue
        pw = 3 ** (L - 1); val = 0
        for i in range(L):
            val = val * 3 + w[i]
        seen = {val}
        for i in range(L, n):
            val = (val - w[i - L] * pw) * 3 + w[i]
            seen.add(val)
        res.append(len(seen))
    return res

def marginals(w):
    c = Counter(w); t = len(w)
    return [c[0]/t, c[1]/t, c[2]/t]

def transition(w):
    T = np.zeros((3, 3))
    for a, b in zip(w, w[1:]):
        T[a][b] += 1
    T /= T.sum(axis=1, keepdims=True)
    return T

def sample_iid(p, n, seed):
    r = random.Random(seed)
    return [r.choices([0,1,2], weights=p)[0] for _ in range(n)]

def sample_markov(T, n, seed):
    r = random.Random(seed)
    w = [r.choices([0,1,2])[0]]
    for _ in range(n - 1):
        w.append(r.choices([0,1,2], weights=T[w[-1]])[0])
    return w

def main():
    for N in [10_000_000, 1_000_000_000]:
        s = sieve_upto(N)
        G = goldbach(s, N)
        g = np.diff(G); d = np.diff(g)
        A = np.sign(d).astype(np.int8); del s, G, g, d
        w = (A + 1).tolist()
        p = marginals(w)
        T = transition(w)
        n = len(w)
        print(f"\n===== N={N}  sign word length n={n}  marginals (P0,P1,P2)={[round(x,4) for x in p]} =====")
        print("transition matrix (rows=prev symbol 0,1,2):")
        for row in T:
            print("   ", " ".join(f"{x:.4f}" for x in row))
        Lmax = 12
        real = factor_complexity(w, Lmax)
        iid = factor_complexity(sample_iid(p, n, 1), Lmax)
        mk = factor_complexity(sample_markov(T, n, 2), Lmax)
        print(f"{'L':>3} {'3^L':>8} {'real p(L)':>10} {'iid':>8} {'Markov1':>8}")
        for L in range(1, Lmax + 1):
            print(f"{L:>3} {3**L:>8} {real[L-1]:>10} {iid[L-1]:>8} {mk[L-1]:>8}")

if __name__ == '__main__':
    main()
