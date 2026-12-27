import sys, time
import numpy as np

def sieve(n):
    a = np.ones(n+1, dtype=bool)
    a[:2] = False
    for i in range(2, int(n**0.5)+1):
        if a[i]:
            a[i*i::i] = False
    return a

def step(S):
    # S: sorted list/array of ints
    n = len(S)
    if n < 4:
        return []
    g = S[1:] - S[:-1]
    out = []
    for i in range(1, n-2):  # gap i (0-indexed), candidates i=1..n-3
        if g[i] > g[i-1] and g[i] > g[i+1]:
            out.append(S[i])
    return out

def scan(X, verbose_every=None):
    isp = sieve(X)
    bad = []
    total_rounds = 0
    minratio = (2.0, None, None)
    maxratio = (0.0, None, None)
    for N in range(32, X+1, 2):
        # odd p from 3..N-3
        rr = isp[3:N-2:2]
        ll = isp[N-3:2:-2]
        lens = (N-6)//2 + 1 if N>=8 else 0
        # indices p = 3+2k, k=0..N/2-3
        if rr.shape[0] != ll.shape[0]:
            print('len mismatch', N, rr.shape, ll.shape); sys.exit(1)
        mask = rr & ll
        k = np.nonzero(mask)[0]
        S = 3 + 2*k
        kbits = 1 + N.bit_length() - 1  # 1 + floor log2 N
        kmax = kbits // 5
        t = 0
        while t < kmax:
            total_rounds += 1
            nS = len(S)
            if nS == 0:
                bad.append((N, t, 'empty-input', nS, 0)); break
            st = step(S)
            m = len(st)
            if m == 0:
                bad.append((N, t, 'step-empty', nS, m)); break
            r = m / nS
            if r < minratio[0]: minratio = (r, N, t)
            if r > maxratio[0]: maxratio = (r, N, t)
            if nS > 5*m:
                bad.append((N, t, 'lower', nS, m)); break
            if 5*m > 2*nS:
                bad.append((N, t, 'upper', nS, m)); break
            S = np.array(st, dtype=np.int64)
            t += 1
        if verbose_every and N % verbose_every == 0:
            print('N', N, 'bad so far', len(bad), flush=True)
    return bad, total_rounds, minratio, maxratio

if __name__ == '__main__':
    X = int(sys.argv[1]) if len(sys.argv) > 1 else 50000
    t0 = time.time()
    bad, tr, mn, mx = scan(X)
    print('X', X, 'time', time.time()-t0, 'total rounds', tr)
    print('num bad N', len(set(b[0] for b in bad)))
    print('min ratio', mn, 'max ratio', mx)
    # summarize failure kinds
    from collections import Counter
    print(Counter(b[2] for b in bad))
    print('first 40 bad:', bad[:40])
    # last bad per N max
    if bad:
        print('max N bad', max(b[0] for b in bad), 'min N bad', min(b[0] for b in bad))
    print('tail:', bad[-30:])
