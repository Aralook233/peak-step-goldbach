# -*- coding: utf-8 -*-
"""
image_law.py -- Part 1: exact image distribution of i.i.d. (exchangeable) gaps
under the peak map, one-shot and multi-round.

Claim: i.i.d. input (marginal mu on finite alphabet A) => the step image
(merged gaps = block sums between consecutive strict peaks) is EXACTLY i.i.d.
with the renewal block law B_mu:
  sigma(a,b) = mu(a) mu(b) F(a) / rho   (a > b),  F(a)=P(g<a),  rho=P(peak);
  block sum = a + b + (sum of internal gaps) - v_closing,
where the scan runs over relation states {DOWN, FLAT, UP} and stops when an UP
state (u,v) draws y < v (peak at v); internal draws add their value, the
closing peak gap v is subtracted (it belongs to the next block).

Value iteration merges duplicate (sum, state) entries and processes sums in
increasing order (sums only grow), so the state count is O(S_max * |A|^2).
"""
from fractions import Fraction
from collections import Counter
import heapq, itertools, random
import numpy as np
from peakmap import invariants

DOWN, FLAT, UP = 0, 1, 2


def rel_of(u, v):
    return UP if u < v else (FLAT if u == v else DOWN)


def _start_sigma(mu):
    vals = [v for v, _ in mu]
    w = {v: p for v, p in mu}
    F = {v: sum(w[c] for c in vals if c < v) for v in vals}
    rho = sum(w[a] * F[a] * F[a] for a in vals)
    sigma = {}
    for a in vals:
        for b in vals:
            if a > b:
                p = w[a] * w[b] * F[a] / rho
                if p != 0:
                    sigma[(a, b)] = p
    return vals, w, rho, sigma


def block_law(mu, S_max=400, exact=Fraction):
    vals, w, rho, sigma = _start_sigma(mu)
    Z = exact(0) if exact is Fraction else 0.0
    # frontier[s] = {(rel,u,v): prob}
    frontier = {}
    sched = set()
    sumheap = []
    for (a, b), p in sigma.items():
        s = a + b
        d = frontier.setdefault(s, {})
        d[(DOWN, a, b)] = d.get((DOWN, a, b), Z) + p
        if s not in sched:
            sched.add(s)
            heapq.heappush(sumheap, s)
    B = {}
    tail = Z
    while sumheap:
        s = heapq.heappop(sumheap)
        if s > S_max:
            for d in frontier.pop(s, {}).values():
                tail += d
            continue
        for (rel, u, v), p in frontier.pop(s, {}).items():
            if rel == UP:
                for y in vals:
                    py = w[y]
                    if py == 0:
                        continue
                    if y < v:
                        bs = s - v
                        B[bs] = B.get(bs, Z) + p * py
                    else:
                        _push(frontier, sched, sumheap, s + y, rel_of(v, y), v, y, p * py, Z)
            else:
                for y in vals:
                    py = w[y]
                    if py == 0:
                        continue
                    _push(frontier, sched, sumheap, s + y, rel_of(v, y), v, y, p * py, Z)
    tot = sum(B.values()) + tail
    E_sum = sum(x * p for x, p in B.items()) + tail * (S_max + 1)
    return dict(rho=rho, sigma=sigma, B=B, tail=tail, tot=tot, E_sum=E_sum, S_max=S_max)


def _push(frontier, sched, sumheap, s, rel, u, v, p, Z):
    d = frontier.setdefault(s, {})
    d[(rel, u, v)] = d.get((rel, u, v), Z) + p
    if s not in sched:
        sched.add(s)
        heapq.heappush(sumheap, s)


def block_length_law(mu, L_max=200):
    vals, w, rho, sigma = _start_sigma(mu)
    frontier = {}
    sched = set()
    lheap = []
    for (a, b), p in sigma.items():
        d = frontier.setdefault(2, {})
        d[(DOWN, a, b)] = d.get((DOWN, a, b), 0.0) + p
    sched.add(2)
    heapq.heappush(lheap, 2)
    dist = {}
    tail = 0.0
    while lheap:
        l = heapq.heappop(lheap)
        if l > L_max:
            for d in frontier.pop(l, {}).values():
                tail += d
            continue
        for (rel, u, v), p in frontier.pop(l, {}).items():
            if rel == UP:
                for y in vals:
                    py = w[y]
                    if y < v:
                        dist[l - 1] = dist.get(l - 1, 0) + p * py   # peak gap v not in block
                    else:
                        _push(frontier, sched, lheap, l + 1, rel_of(v, y), v, y, p * py, 0.0)
            else:
                for y in vals:
                    py = w[y]
                    _push(frontier, sched, lheap, l + 1, rel_of(v, y), v, y, p * py, 0.0)
    E_len = sum(l * p for l, p in dist.items()) + tail * (L_max + 1)
    return dict(dist=dist, tail=tail, E_len=E_len, rho=rho)


def E_sign_autocorr_from_B(B):
    """E[A'A'] for the image d-pairs (X2-X1, X3-X2), iid X~B.
    E[sign(X2-X1) sign(X3-X2) | X2=x] = h(x)*(-h(x)) = -h(x)^2 with
    h(x) = P(X1<x) - P(X1>x).  So E[A'A'] = -sum_x B(x) h(x)^2."""
    items = sorted(B.items())
    total = sum(p for _, p in items)
    below = Fraction(0)
    E = Fraction(0)
    for x, p in items:
        above = total - below - p
        h = below - above
        E += p * h * h
        below += p
    return -E


def exhaustive_first_block(alphabet, L):
    k = len(alphabet)
    cnt = Counter()
    nseq = 0
    for combo in itertools.product(range(k), repeat=L):
        g = [alphabet[i] for i in combo]
        st = invariants(g)
        if len(st['peaks']) >= 2:
            cnt[st['new_gaps'][0]] += 1
            nseq += 1
    return cnt, nseq


def mc_check(mu, M=30000, L=200, seed=20261221):
    rng = random.Random(seed)
    vals = [v for v, _ in mu]
    probs = [p for _, p in mu]
    aa, ratios = [], []
    for _ in range(M):
        g = rng.choices(vals, weights=probs, k=L)
        st = invariants(g)
        A = st['A']
        if len(A) >= 2:
            pairs = len(A) - 1
            aa.append(sum(A[i] * A[i + 1] for i in range(pairs)) / pairs)
        ratios.append(st['m'] / st['n'])
    return dict(E_AA=float(np.mean(aa)), E_AA_se=float(np.std(aa) / np.sqrt(len(aa))),
                ratio=float(np.mean(ratios)))


def mc_block_hist(mu, M=20000, L=600, seed=20261221):
    """Direct-engine check: apply the actual peak map to iid sequences; return
    the empirical marginal of image gaps (block sums) and of consecutive image
    pairs, to compare against B and B (x) B (test of 'image is iid ~ B')."""
    rng = random.Random(seed)
    vals = [v for v, _ in mu]
    probs = [p for _, p in mu]
    marg = Counter()
    pairs = Counter()
    marg_int = Counter()
    pairs_int = Counter()
    nblocks = 0
    nint = 0
    for _ in range(M):
        g = rng.choices(vals, weights=probs, k=L)
        st = invariants(g)
        ng = st['new_gaps']
        for x in ng:
            marg[x] += 1
        for j in range(len(ng) - 1):
            pairs[(ng[j], ng[j + 1])] += 1
        # interior blocks (exclude the two boundary-truncated blocks)
        if len(ng) >= 4:
            for x in ng[1:-1]:
                marg_int[x] += 1
            for j in range(1, len(ng) - 2):
                pairs_int[(ng[j], ng[j + 1])] += 1
            nint += len(ng) - 2
        nblocks += len(ng)
    return marg, pairs, nblocks, marg_int, pairs_int, nint


def per_state_block_law_f(mu, V_max=200):
    """Float per-state block law T[(a,b)] = list of (V, prob, (a',b')).
    Uses merged-frontier DP (sum levels with a heap of distinct sums)."""
    vals, w, rho, sigma = _start_sigma(mu)
    wf = {v: float(p) for v, p in w.items()}
    out = {}
    down_states = [(a, b) for a in vals for b in vals if a > b]
    for (a, b) in down_states:
        frontier = {a + b: {(DOWN, a, b): 1.0}}
        sched = {a + b}
        sumheap = [a + b]
        T = {}
        while sumheap:
            s = heapq.heappop(sumheap)
            if s > V_max:
                continue
            for (rel, u, v), p in frontier.pop(s, {}).items():
                if rel == UP:
                    for y in vals:
                        py = wf[y]
                        if y < v:
                            V = s - v
                            T[(V, v, y)] = T.get((V, v, y), 0.0) + p * py
                        else:
                            _pushf(frontier, sched, sumheap, s + y, rel_of(v, y), v, y, p * py)
                else:
                    for y in vals:
                        py = wf[y]
                        _pushf(frontier, sched, sumheap, s + y, rel_of(v, y), v, y, p * py)
        out[(a, b)] = T
    return out, down_states, sigma


def _pushf(frontier, sched, sumheap, s, rel, u, v, p):
    d = frontier.setdefault(s, {})
    d[(rel, u, v)] = d.get((rel, u, v), 0.0) + p
    if s not in sched:
        sched.add(s)
        heapq.heappush(sumheap, s)


def stationary_law(T, down_states):
    """Perron vector pi of the DOWN-state transition matrix (marginal over V)."""
    S = len(down_states)
    idx = {s: i for i, s in enumerate(down_states)}
    Pmat = [[0.0] * S for _ in range(S)]
    for i, s in enumerate(down_states):
        for (V, a1, b1), p in T[s].items():
            Pmat[i][idx[(a1, b1)]] += p
    # exact (I-Q)^-1 R on relation states avoids sum-truncation leakage
    return stationary_law_exact(mu_of(), down_states)


def stationary_law_exact(mu, down_states=None):
    """Exact stationary law of the DOWN-state chain via (I-Q)^{-1} R on the
    relation-state space (no block-value truncation).  Returns pi over the
    DOWN states (normalized)."""
    import numpy as np
    vals = [v for v, _ in mu]
    w = {v: float(p) for v, p in mu}
    if down_states is None:
        down_states = [(a, b) for a in vals for b in vals if a > b]
    # relation states
    rels = []
    for a in vals:
        for b in vals:
            for rel in (DOWN, FLAT, UP):
                if rel_of(a, b) == rel:
                    rels.append((rel, a, b))
    N = len(rels)
    ri = {s: i for i, s in enumerate(rels)}
    Q = np.zeros((N, N))
    R = np.zeros((N, len(down_states)))
    didx = {s: i for i, s in enumerate(down_states)}
    for i, (rel, u, v) in enumerate(rels):
        if rel == UP:
            for y in vals:
                py = w[y]
                if y < v:
                    R[i][didx[(v, y)]] += py      # absorb into DOWN (v,y)
                else:
                    Q[i][ri[(rel_of(v, y), v, y)]] += py
        else:
            for y in vals:
                py = w[y]
                Q[i][ri[(rel_of(v, y), v, y)]] += py
    I = np.eye(N)
    fund = np.linalg.inv(I - Q)          # (I-Q)^{-1}
    P_down = fund @ R                    # DOWN -> DOWN transition (N x D)
    # restrict to DOWN rows
    Pdd = np.zeros((len(down_states), len(down_states)))
    for di, s in enumerate(down_states):
        # find s as a relation state (it's DOWN)
        Pdd[di] = P_down[ri[(DOWN, s[0], s[1])]]
    # Perron vector
    pi = np.ones(len(down_states)) / len(down_states)
    for _ in range(20000):
        npi = pi @ Pdd
        npi /= npi.sum()
        if np.abs(npi - pi).max() < 1e-15:
            pi = npi
            break
        pi = npi
    return list(pi)


def mu_of():
    """Tiny helper returning the default uniform {2,4,6} mu (Fraction)."""
    from fractions import Fraction
    return [(2, Fraction(1, 3)), (4, Fraction(1, 3)), (6, Fraction(1, 3))]


def image_pair_TV_f(mu, V_max=200):
    """TV between the exact image pair law (DOWN-chain, stationary law pi) and
    the product B(x)B(y) (the 'exchangeable' law of the image)."""
    T, down_states, sigma = per_state_block_law_f(mu, V_max)
    pi = stationary_law_exact(mu, down_states)
    B = {}
    for i, (a, b) in enumerate(down_states):
        p0 = pi[i]
        for (V, a1, b1), p in T[(a, b)].items():
            B[V] = B.get(V, 0.0) + p0 * p
    Zb = sum(B.values())
    pair = {}
    for i, (a, b) in enumerate(down_states):
        p0 = pi[i]
        for (V1, a1, b1), p1 in T[(a, b)].items():
            for (V2, a2, b2), p2 in T[(a1, b1)].items():
                pair[(V1, V2)] = pair.get((V1, V2), 0.0) + p0 * p1 * p2
    tv = 0.0
    for (x, y), p in pair.items():
        tv += abs(p - (B.get(x, 0) / Zb) * (B.get(y, 0) / Zb))
    return tv, B, pair, pi, down_states


def E_sign_autocorr_chain_f(mu, V_max=200):
    """E[sign(V2-V1) sign(V3-V2)] under the DOWN-state chain (stationary pi)."""
    import bisect
    T, down_states, sigma = per_state_block_law_f(mu, V_max)
    pi = stationary_law_exact(mu, down_states)
    R = []
    for s in down_states:
        r = {}
        for (V, a1, b1), p in T[s].items():
            r[V] = r.get(V, 0.0) + p
        R.append(r)
    pre = []
    for r in R:
        vs = sorted(r)
        cs = []
        acc = 0.0
        for v in vs:
            acc += r[v]
            cs.append(acc)
        pre.append((vs, cs, acc))
    def h(i, V2):
        vs, cs, tot = pre[i]
        le = bisect.bisect_right(vs, V2)
        lt = bisect.bisect_left(vs, V2)
        sum_leq = cs[le - 1] if le > 0 else 0.0
        sum_lt = cs[lt - 1] if lt > 0 else 0.0
        return (tot - sum_leq) - sum_lt
    idx = {s: i for i, s in enumerate(down_states)}
    E = 0.0
    for i0, s0 in enumerate(down_states):
        p0 = pi[i0]
        for (V1, a1, b1), p1 in T[s0].items():
            i1 = idx[(a1, b1)]
            for (V2, a2, b2), p2 in T[(a1, b1)].items():
                i2 = idx[(a2, b2)]
                sg = 1 if V2 > V1 else (-1 if V2 < V1 else 0)
                E += p0 * p1 * p2 * sg * h(i2, V2)
    return E, pi, down_states


if __name__ == '__main__':
    import time
    t0 = time.time()
    mu = [(2, Fraction(1, 3)), (4, Fraction(1, 3)), (6, Fraction(1, 3))]
    bl = block_law(mu, S_max=200)
    rho = bl['rho']
    print('=== iid uniform {2,4,6}: renewal block law + DOWN-chain image pair law ===')
    print('rho (peak density) =', float(rho), '=', rho, '(= 5/27)')
    print('E[block sum] =', float(bl['E_sum']), ' tail =', float(bl['tail']))
    blen = block_length_law(mu)
    print('E[block length] =', float(blen['E_len']), ' 1/rho =', float(1 / rho))
    tv, B, pair, pi, down_states = image_pair_TV_f(mu, V_max=200)
    print('TV(image pair law, B(x)B(y)) [exact chain, exact pi] =', round(tv, 5))
    E, pi2, ds = E_sign_autocorr_chain_f(mu, V_max=200)
    print('E[A A] (image d-pairs, exact chain) =', round(E, 5),
          '  iid-model -1/3 =', -1 / 3, '  shift =', round(E + 1 / 3, 5))
    print('  exact pi =', [round(x, 5) for x in pi], 'states', down_states)
    # sigma (generic peak-state law) for comparison
    _, _, sigma = per_state_block_law_f(mu, V_max=200)
    print('  sigma (peak-state law) =', [round(float(sigma.get(s, 0)), 5) for s in down_states])
    # engine cross-check: follower gap b at peaks (should match pi's b-marginal)
    rng = random.Random(7)
    bhist = Counter()
    for _ in range(20000):
        g = rng.choices([2, 4, 6], k=600)
        for p in range(1, len(g) - 1):
            if g[p - 1] < g[p] > g[p + 1]:
                bhist[g[p + 1]] += 1
    tot_b = sum(bhist.values())
    print('  engine follower-gap law at peaks: b=2:', round(bhist[2] / tot_b, 4),
          ' b=4:', round(bhist[4] / tot_b, 4),
          ' (pi marginal b=2:', round(pi[0] + pi[1], 4),
          ', sigma marginal b=2:', round(float(sigma.get((4, 2), 0)) + float(sigma.get((6, 2), 0)), 4), ')')
    # engine cross-check of image E[A A] (round-1)
    aa = []
    for _ in range(30000):
        g = rng.choices([2, 4, 6], k=600)
        st = invariants(g)
        st1 = invariants(st['new_gaps'])
        A = st1['A']
        if len(A) >= 2:
            prs = len(A) - 1
            aa.append(sum(A[i] * A[i + 1] for i in range(prs)) / prs)
    import numpy as np
    print('  engine image E[A A] =', round(float(np.mean(aa)), 5),
          ' (exact chain', round(E, 5), ')')
    # pair-law TV engine cross-check
    marg_mc, pairs_mc, nblocks, marg_int, pairs_int, nint = mc_block_hist(mu, M=20000, L=600, seed=1)
    Zb = sum(B.values())
    def tv_pair_mc(p, nb):
        t = 0.0
        for (x, y), c in p.items():
            t += abs(c / nb - (B.get(x, 0) / Zb) * (B.get(y, 0) / Zb))
        return t
    print(f'[engine] all-blocks pair TV vs B(x)B(y) = {tv_pair_mc(pairs_mc, sum(pairs_mc.values())):.4f}')
    print(f'[engine] interior pair TV vs B(x)B(y)  = {tv_pair_mc(pairs_int, sum(pairs_int.values())):.4f}')
    print('elapsed %.1fs' % (time.time() - t0))
