import numpy as np, random

def step_pos(S):
    S=np.asarray(S,dtype=np.int64)
    n=len(S)
    if n<4: return np.array([],dtype=np.int64)
    g=S[1:]-S[:-1]
    idx=np.nonzero((g[1:-1]>g[:-2])&(g[1:-1]>g[2:]))[0]+1
    return S[idx]

def ratio_seq(S,T=5):
    out=[]
    cur=np.asarray(S,dtype=np.int64)
    for t in range(T):
        if len(cur)<4:
            out.append(0.0); cur=np.array([],dtype=np.int64); continue
        nxt=step_pos(cur)
        out.append(len(nxt)/len(cur))
        cur=nxt
    return out

def from_gaps(g):
    return np.concatenate([[0],np.cumsum(g)])

rng=random.Random(0)
np.random.seed(0)

# random iid gap patterns stats
for n in [20,50,100,200]:
    L=n-1
    best=np.zeros(4); worst=np.zeros(4); allr=[]
    for _ in range(300):
        # random heavy-ish gaps: geometric
        g=np.random.randint(1,6,size=L) 
        S=from_gaps(g)
        r=ratio_seq(S,4)
        allr.append(r)
    allr=np.array(allr)
    print('n',n,'iid uniform1..5: mean ratios',allr.mean(0),'max per t',allr.max(0),'min',allr.min(0))

# hill climbing to maximize min over first T ratios (arbitrary S, gaps positive)
def hill(n,T,tries=30,iters=4000):
    L=n-1
    bestval=-1; best=None
    for tr in range(tries):
        g=np.random.randint(1,4,size=L).astype(np.int64)
        def val(g):
            r=ratio_seq(from_gaps(g),T)
            return min(r)
        v=val(g)
        for it in range(iters):
            j=rng.randrange(L)
            old=g[j]
            g[j]=max(1,old+rng.choice([-1,1,1,1,-1]))
            nv=val(g)
            if nv>=v:
                v=nv
            else:
                g[j]=old
        if v>bestval:
            bestval=v; best=(g.copy(),ratio_seq(from_gaps(g),T))
    return bestval,best

for n in [30,50,80]:
    for T in [2,3,4]:
        bv,b=hill(n,T,tries=10,iters=1500)
        print('hill n',n,'T',T,'best minratio',bv,'seq',b[1])
