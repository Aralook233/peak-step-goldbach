# mint_theorems2.py — refine: full chains, parity proof, mmax formula, longevity search.
import itertools, math, random
from collections import Counter

def peaks(g):
    L = len(g)
    return [i for i in range(1, L-1) if g[i-1] < g[i] and g[i] > g[i+1]]
def m_of(g): return len(peaks(g))
def step_gaps(g):
    ps = peaks(g)
    if len(ps) < 2: return []
    return [sum(g[ps[j]:ps[j+1]]) for j in range(len(ps)-1)]
def chain(g):
    out = [list(g)]; cur = list(g)
    while True:
        nxt = step_gaps(cur)
        if not nxt: break
        out.append(nxt); cur = nxt
    return out
def longevity(g): return len(chain(g)) - 1
def pal_words(L, G):
    free = (L+1)//2
    for half in itertools.product(range(2, 2*G+1, 2), repeat=free):
        w = list(half)
        w = w + (w[:-1][::-1] if L % 2 == 1 else w[::-1])
        yield tuple(w)

print("=== full chains of exhaustive longevity witnesses ===", flush=True)
for L in range(5, 15):
    best = -1; bw = None
    for w in pal_words(L, 8):
        ell = longevity(w)
        if ell > best: best = ell; bw = w
    print(f"L={L}: lmax={best}, witness={list(bw)}")
    for i, c in enumerate(chain(bw)):
        print(f"    g^({i}) = {c}  (m={m_of(c)})")

print("\n=== parity & mmax verification (G=8) ===", flush=True)
for L in range(3, 19):
    parity_ok = True
    mset = set()
    for w in pal_words(L, 8):
        mm = m_of(w); mset.add(mm)
        if L % 2 == 0 and mm % 2 == 1:
            parity_ok = False
    mmax = max(mset)
    if L % 2 == 1:
        pred = (L-1)//2
    else:
        pred = 2*((L-2)//4)
    print(f"L={L}: parity(no odd m for even L)={parity_ok}, m_set={sorted(mset)}, "
          f"mmax={mmax}, formula={pred}, match={mmax==pred}", flush=True)

print("\n=== longevity hill-climb for L=16..30 (find l>=3,4) ===", flush=True)
random.seed(12345)
def rand_pal(L, G):
    free = (L+1)//2
    half = [random.randrange(2, 2*G+1, 2) for _ in range(free)]
    w = half + (half[:-1][::-1] if L % 2 == 1 else half[::-1])
    return list(w)

for L in [16, 18, 20, 22, 24, 26, 28, 30]:
    G = 16
    best = -1; bw = None
    for trial in range(20000):
        w = rand_pal(L, G)
        ell = longevity(w)
        if ell > best:
            best = ell; bw = w
    # local improvement pass on the best
    for _ in range(2000):
        w = list(bw)
        free = (L+1)//2
        i = random.randrange(free)
        old = w[i]
        w[i] = random.randrange(2, 2*G+1, 2)
        w[L-1-i] = w[i]
        if longevity(w) > longevity(bw):
            bw = w
    best = longevity(bw)
    print(f"L={L}: lmax_found={best}, witness={bw}")
    if best >= 1:
        for i, c in enumerate(chain(bw)):
            print(f"    g^({i}) = {c}  (m={m_of(c)})")
    if best >= 4:
        break
print("DONE", flush=True)
