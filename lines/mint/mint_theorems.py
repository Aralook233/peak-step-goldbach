# mint_theorems.py — NEW small theorems for the hpe catalogue (bounded exact enumeration).
import itertools, math, sys
from collections import Counter
from pathlib import Path

def peaks(g):
    L = len(g)
    return [i for i in range(1, L-1) if g[i-1] < g[i] and g[i] > g[i+1]]

def m_of(g):
    return len(peaks(g))

def step_gaps(g):
    ps = peaks(g)
    if len(ps) < 2:
        return []
    return [sum(g[ps[j]:ps[j+1]]) for j in range(len(ps)-1)]

def chain(g):
    out = [list(g)]; cur = list(g)
    while True:
        nxt = step_gaps(cur)
        if not nxt: break
        out.append(nxt); cur = nxt
    return out

def longevity(g):
    return len(chain(g)) - 1

def pal_words(L, G):
    free = (L + 1) // 2
    for half in itertools.product(range(2, 2*G+1, 2), repeat=free):
        w = list(half)
        w = w + (w[:-1][::-1] if L % 2 == 1 else w[::-1])
        yield tuple(w)

def sign_autocorr(g):
    A = []
    for i in range(1, len(g)):
        x = g[i]-g[i-1]
        A.append(1 if x > 0 else (-1 if x < 0 else 0))
    return sum(A[i]*A[i+1] for i in range(len(A)-1)), A

print("=== THEOREM 1 (INTERPOLATION): full-range peak attainability, palindromic ===", flush=True)
for L in range(3, 17):
    G = 8
    mmax = (L - 2 + 1) // 2  # ceil((L-2)/2) = max non-adjacent peaks in [1,L-2]
    found = {}; missing = set(range(1, mmax+1))
    for w in pal_words(L, G):
        mm = m_of(w)
        if mm in missing:
            found[mm] = w; missing.discard(mm)
            if not missing: break
    full = not missing
    print(f"L={L} (n={L+1}): m_max={mmax}, full_range={full}"
          + ("" if full else f", MISSING={sorted(missing)}"), flush=True)

print("\nClean witness table, L=12 (n=13), G=8:", flush=True)
found = {}; missing = set(range(1, 6))
for w in pal_words(12, 8):
    mm = m_of(w)
    if mm in missing:
        found[mm] = w; missing.discard(mm)
        if not missing: break
for mm in sorted(found):
    print(f"  m={mm}: {list(found[mm])}", flush=True)

print("\n=== THEOREM 2 (LONGEVITY): extremal survival depth ===", flush=True)
for L in range(3, 15):
    G = 8
    best = -1; bw = None
    for w in pal_words(L, G):
        ell = longevity(w)
        if ell > best:
            best = ell; bw = w
    ch = chain(bw) if bw else []
    print(f"L={L}: lmax={best}, witness={list(bw) if bw else None}, "
          f"log3(n)={math.log(L+1,3):.3f}, ceil_log3(n)={math.ceil(math.log(L+1,3))}, "
          f"chain_lens={[len(c) for c in ch]}", flush=True)

print("\n=== THEOREM 3 (COUNTING): palindromic words by length & peak count ===", flush=True)
for (L, G) in [(5,4),(6,4),(7,4),(8,4),(9,4),(6,6),(7,6),(8,6),(9,6)]:
    cnt = Counter()
    for w in pal_words(L, G):
        cnt[m_of(w)] += 1
    total = sum(cnt.values())
    print(f"L={L}, G={G}, total={total}: " + ", ".join(f"m={m}:{c}" for m,c in sorted(cnt.items())), flush=True)

print("\n=== THEOREM 4 (ADJACENT-SWAP): local move effect on S and m ===", flush=True)
dS = set(); dm = set(); joint = set()
for G in [6, 8]:
    for w4 in itertools.product(range(2, 2*G+1, 2), repeat=4):
        base = list(w4)
        S0, _ = sign_autocorr(base); m0 = m_of(base)
        sw = base[:1] + [base[2], base[1]] + base[3:]
        S1, _ = sign_autocorr(sw); m1 = m_of(sw)
        dS.add(S1-S0); dm.add(m1-m0); joint.add((S1-S0, m1-m0))
print("delta-S set:", sorted(dS))
print("delta-m set:", sorted(dm))
print("joint (dS,dm) set:", sorted(joint))

print("\n=== THEOREM 6 (CENTER-SEAM): odd-n (even L) center structure ===", flush=True)
for L in [4,6,8,10,12]:
    G = 8
    n_peak = n_valley = n_flat = 0
    for w in pal_words(L, G):
        v = w[L//2-1]; u = w[L//2-2]
        assert w[L//2-1] == w[L//2] and (w[L//2] - w[L//2-1]) == 0
        if v > u: n_peak += 1
        elif v < u: n_valley += 1
        else: n_flat += 1
    print(f"L={L}: center always tie d=0; (break-left peak, valley, flat) = ({n_peak},{n_valley},{n_flat})", flush=True)

print("\n=== THEOREM 5 (MINIMAL FAILURE WITNESSES): from census ===", flush=True)
census = Path(r"F:\GoldBach\hpe_work\census3\failures_full_census.txt")
minN = {}
for line in census.read_text().splitlines():
    parts = line.split()
    if not parts: continue
    N = int(parts[0]); t = int(parts[1])
    if t not in minN or N < minN[t]: minN[t] = N
for t in sorted(minN):
    print(f"round t={t}: minimal failing N = {minN[t]}", flush=True)
print("DONE", flush=True)
