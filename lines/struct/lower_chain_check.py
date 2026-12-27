import numpy as np

def step(S):
    S=np.asarray(S,dtype=np.int64); n=len(S)
    if n<4: return np.array([],dtype=np.int64)
    g=S[1:]-S[:-1]
    idx=np.nonzero((g[1:-1]>g[:-2])&(g[1:-1]>g[2:]))[0]+1
    return S[idx]

def lift(L):
    L=np.asarray(L,dtype=np.int64); m=len(L)
    h=np.diff(L); c=(int(h.min())-1)//2
    assert c>=1 and h.min()>2*c
    b=h-c
    elems=[L[0]-c, L[0]]
    for j in range(m-1):
        elems.append(L[j]+b[j]); elems.append(L[j+1])
    bm=c+1
    elems.append(L[-1]+bm); elems.append(L[-1]+bm+c)
    return np.array(elems,dtype=np.int64)

def inflate_tail(S, target_size, start):
    """Append strictly increasing gaps starting at `start` until len >= target_size."""
    S=np.asarray(S,dtype=np.int64)
    need=target_size-len(S)
    if need<=0: return S
    gaps=start+np.arange(need,dtype=np.int64)
    T=np.concatenate([S, S[-1]+np.cumsum(gaps)])
    return T

T=4
B=np.array([0,10**6,2*10**6,3*10**6,4*10**6],dtype=np.int64)
chain=[B]
for r in range(T):
    pre=lift(chain[-1]); assert np.array_equal(step(pre),chain[-1])
    need=max(5*len(pre), len(pre)+1)
    pre=inflate_tail(pre, need, start=1000000)
    assert np.array_equal(step(pre),chain[-1]), 'tail changed step'
    print('round',r,'target size',len(chain[-1]),'inflated size',len(pre),'ratio',len(chain[-1])/len(pre),'min gap',int(np.diff(pre).min()))
    chain.append(pre)
S=chain[-1]
for t in range(T):
    S2=step(S)
    print('iterate',t,'size',len(S),'->',len(S2),'ratio',len(S2)/len(S))
    S=S2
print('final size',len(S))
