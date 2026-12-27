#!/usr/bin/env python3
"""Direct transcription of the frozen Lean statement for L-goldbach-hpe18v-peaks.

G = sorted {p in [3,N-3] : p prime, N-p prime}
step(S) = {b in S : exists consecutive a<b<c<d in S with b-a < c-b and d-c < c-b}
k = 1 + floor(log2 N), T = floor(k/5)
Claim (for N>=N0 even): for all t<T, S=step^t(G):
   0 < |S| <= 5|step S| and 5|step S| <= 2|S|.
"""
import sys, math, json, time

def sieve(n):
    bs = bytearray(b'\x01') * (n + 1)
    if n >= 0: bs[0] = 0
    if n >= 1: bs[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if bs[i]:
            bs[i*i::i] = bytearray(len(bs[i*i::i]))
    return bs

def goldbach_starts(N, isp):
    # p in [3, N-3], p and N-p prime
    return [p for p in range(3, N - 2) if isp[p] and isp[N - p]]

def step(S):
    # S sorted, distinct
    n = len(S)
    out = []
    if n < 4:
        return out
    for i in range(1, n - 2):
        # a=S[i-1], b=S[i], c=S[i+1], d=S[i+2]
        g1 = S[i] - S[i-1]
        g2 = S[i+1] - S[i]
        g3 = S[i+2] - S[i+1]
        if g1 < g2 and g3 < g2:
            out.append(S[i])
    return out

def classify(N, isp):
    """Return (T, first_failure_t or None, detail)."""
    G = goldbach_starts(N, isp)
    k = N.bit_length()          # 1 + floor(log2 N)
    T = k // 5
    S = G
    for t in range(T):
        ns = step(S)
        a, b = len(S), len(ns)
        ok = (a > 0) and (a <= 5 * b) and (5 * b <= 2 * a)
        if not ok:
            kind = []
            if a == 0: kind.append('empty')
            if a > 5 * b: kind.append('upper: |S|>5|stepS|')
            if 5 * b > 2 * a: kind.append('lower: 5|stepS|>2|S|')
            return T, t, dict(N=N, T=T, t=t, Slen=a, nextlen=b, kind=kind,
                              ratio=(b / a if a else None),
                              S=S if a <= 40 else None)
        S = ns
    return T, None, None

def main():
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 50000
    outp = sys.argv[2] if len(sys.argv) > 2 else None
    isp = sieve(limit)
    fails = []
    tcount = {0: 0, 1: 0, 2: 0, 3: 0, 4: 0, 5: 0, 6: 0}
    last = None
    t0 = time.time()
    for N in range(32, limit + 1, 2):
        T, ft, det = classify(N, isp)
        if ft is not None:
            det['T'] = T
            fails.append(det)
            tcount[ft] = tcount.get(ft, 0) + 1
            last = det
    elapsed = time.time() - t0
    print('limit', limit, 'checked', len(range(32, limit + 1, 2)), 'even N in [32,limit]')
    print('elapsed %.2fs' % elapsed)
    print('num failures', len(fails))
    print('by first failing t:', {k: v for k, v in sorted(tcount.items()) if v})
    if last:
        print('last failing N:', last['N'], 'T', last['T'], 't', last['t'])
        d = dict(last)
        print('last detail:', json.dumps(d))
    # next failures after maybe
    print('top 20 largest failing N:', [f['N'] for f in fails[-20:]])
    print('top 10 failing N by t:')
    for t in sorted(set(f['t'] for f in fails)):
        sel = [f for f in fails if f['t'] == t]
        print(' t=%d count=%d maxN=%d' % (t, len(sel), max(f['N'] for f in sel)))
    if outp:
        with open(outp, 'w') as fh:
            json.dump(dict(limit=limit, elapsed=elapsed, num_failures=len(fails),
                           counts_by_t={str(k): v for k, v in tcount.items() if v},
                           failures=fails), fh, indent=1)
        print('wrote', outp)

if __name__ == '__main__':
    main()
