import numpy as np

def step(S):
    S=np.asarray(S,dtype=np.int64); n=len(S)
    if n<4: return np.array([],dtype=np.int64)
    g=S[1:]-S[:-1]
    idx=np.nonzero((g[1:-1]>g[:-2])&(g[1:-1]>g[2:]))[0]+1
    return S[idx]

def lift(L):
    """L sorted np array, gaps > 2. Return S with step(S)=L."""
    L=np.asarray(L,dtype=np.int64); m=len(L)
    h=np.diff(L)
    c=(int(h.min())-1)//2
    assert c>=1 and h.min()>2*c
    b=h-c
    elems=[L[0]-c, L[0]]
    for j in range(m-1):
        elems.append(L[j]+b[j])
        elems.append(L[j+1])
    # after last peak l_m: need element after l_m+b_m and then one valley
    bm=c+1
    elems.append(L[-1]+bm)
    elems.append(L[-1]+bm+c)
    return np.array(elems,dtype=np.int64)

# start target L0 of size 5 with huge gaps
L=np.array([0,1000,2000,3000,4000],dtype=np.int64)
targets=[L]
for t in range(4):
    S=lift(targets[-1])
    got=step(S)
    print('lift',t,'target size',len(targets[-1]),'S size',len(S),'step match',np.array_equal(got,targets[-1]),'ratio',len(targets[-1])/len(S),'min gap S',np.diff(S).min())
    targets.append(S)
    print('  S=',S.tolist()[:20], '...' if len(S)>20 else '')
# verify iterated from final
S=targets[-1]
for t in range(4):
    print('iter',t,'size',len(S))
    S=step(S)
print('end size',len(S))

# inflation by increasing tail
S=lift(np.array([0,1000,2000,3000,4000],dtype=np.int64))
for K in [10,100,1000]:
    tail_start=int(S[-1])+1
    gaps=np.arange(1000,1000+K)  # increasing
    # add K new elements after S[-1] with gaps
    T=np.concatenate([S, S[-1]+np.cumsum(gaps)])
    print('inflate K',K,'size',len(T),'step equals original L?', np.array_equal(step(T),np.array([0,1000,2000,3000,4000])) if False else len(step(T)))
    # need target L original: lift(L) has step = L
