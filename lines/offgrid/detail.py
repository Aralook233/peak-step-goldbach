import numpy as np, json, sys

def sieve(n):
    is_p = np.ones(n+1, dtype=bool)
    is_p[0:2] = False
    for i in range(2, int(n**0.5)+1):
        if is_p[i]:
            is_p[i*i::i] = False
    return is_p

def goldbach(N, is_p):
    p = np.nonzero(is_p[:N-2])[0]
    p = p[p>=3]
    ok = is_p[N-p]
    return p[ok].tolist()

def gaps(S):
    return [S[i+1]-S[i] for i in range(len(S)-1)]

def maxima_count(g):
    return sum(1 for i in range(1, len(g)-1) if g[i-1]<g[i]>g[i+1])

def step(S):
    if len(S) < 3: return []
    g = gaps(S)
    return [S[i] for i in range(1, len(g)-1) if g[i-1]<g[i]>g[i+1]]

def iterate(S, maxrounds=60):
    trace = []
    cur = S
    for t in range(maxrounds+1):
        n = len(cur)
        g = gaps(cur) if n>=2 else []
        m = maxima_count(g) if n>=3 else 0
        trace.append((t, n, m, m/n if n else None))
        if n < 3: break
        cur = step(cur)
    return trace

def main():
    Nmax = int(sys.argv[1])
    is_p = sieve(Nmax)
    # detail a few failing N
    for N in [1838, 4078, 100, 62, 152]:
        if N <= Nmax:
            S = goldbach(N, is_p)
            g = gaps(S)
            print(f"N={N} n={len(S)} m={maxima_count(g)} gaps={g}")
            print("  trace:", [(t,n,m) for t,n,m,_ in iterate(S, 10)])
    # iteration on some large N
    for N in [10**5, 10**6, 2**20, 2**21, 3*10**6]:
        if N <= Nmax:
            S = goldbach(N, is_p)
            tr = iterate(S, 80)
            print(f"N={N}: trace (t,n,m,ratio):")
            print("   ", tr)

if __name__ == "__main__":
    main()
