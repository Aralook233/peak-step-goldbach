# mint_theorems3.py — longevity: exhaustive L=15,16 + hill-climb L=18..30.
import itertools, math, random, time

def peaks(g):
    L=len(g); return [i for i in range(1,L-1) if g[i-1]<g[i] and g[i]>g[i+1]]
def m_of(g): return len(peaks(g))
def step_gaps(g):
    ps=peaks(g)
    if len(ps)<2: return []
    return [sum(g[ps[j]:ps[j+1]]) for j in range(len(ps)-1)]
def chain(g):
    out=[list(g)]; cur=list(g)
    while True:
        nxt=step_gaps(cur)
        if not nxt: break
        out.append(nxt); cur=nxt
    return out
def longevity(g): return len(chain(g))-1

def pal_words(L,G):
    free=(L+1)//2
    for half in itertools.product(range(2,2*G+1,2), repeat=free):
        w=list(half); w = w+(w[:-1][::-1] if L%2==1 else w[::-1]); yield tuple(w)

# exhaustive L=15,16 (G=8)
print("=== exhaustive longevity L=15,16 ===", flush=True)
for L in [15,16]:
    t0=time.time(); best=-1; bw=None
    for w in pal_words(L,8):
        ell=longevity(w)
        if ell>best: best=ell; bw=w
    print(f"L={L}: lmax={best}, witness={list(bw)}  ({time.time()-t0:.1f}s)", flush=True)
    for i,c in enumerate(chain(bw)):
        print(f"    g^({i})={c} (m={m_of(c)})")

# hill-climb for L=18..30
print("\n=== hill-climb longevity L=18..30 ===", flush=True)
random.seed(777)
def rand_pal(L,G):
    free=(L+1)//2; half=[random.randrange(2,2*G+1,2) for _ in range(free)]
    return list(half + (half[:-1][::-1] if L%2==1 else half[::-1]))

for L in [18,20,22,24,26,28,30,34,38,42]:
    G=24; best=-1; bw=None
    for _ in range(30000):
        w=rand_pal(L,G); ell=longevity(w)
        if ell>best: best=ell; bw=w
    for _ in range(4000):
        w=list(bw); free=(L+1)//2; i=random.randrange(free)
        w[i]=random.randrange(2,2*G+1,2); w[L-1-i]=w[i]
        if longevity(w)>longevity(bw): bw=w
    best=longevity(bw)
    print(f"L={L}: lmax_found={best}, witness={bw}", flush=True)
    if best>=3:
        for i,c in enumerate(chain(bw)): print(f"    g^({i})={c} (m={m_of(c)})")
print("DONE", flush=True)
