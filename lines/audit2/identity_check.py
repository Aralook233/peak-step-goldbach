import numpy as np, math, json, time
N=1<<20
isp=np.ones(N+1,bool); isp[:2]=False
for i in range(2,int(N**0.5)+1):
    if isp[i]: isp[i*i::i]=False
idx=np.arange(3,N//2+1,2,dtype=np.int64); ok=isp[idx]&isp[N-idx]
G=np.concatenate([idx[ok],(N-idx[ok][::-1]).astype(np.int64)])
g=np.diff(G).astype(np.int64); d=np.diff(g).astype(np.int64); n=len(G); Nw=n-3
A=np.sign(d).astype(np.int64)
m=int(np.sum((A[:-1]==1)&(A[1:]==-1))); mv=int(np.sum((A[:-1]==-1)&(A[1:]==1)))
C=m+mv; D0=int(np.sum((A[:-1]==0)|(A[1:]==0)))
T1=int(np.sum(((A[:-1]==1)&(A[1:]==0))|((A[:-1]==0)&(A[1:]==-1))))
T0=int(np.sum((A[:-1]==0)&(A[1:]==0))); B=int(A[0]-A[-1]); S=int(np.sum(A[:-1]*A[1:]))
W=3-B+2*T1+T0; D=int(np.abs(d).max()); q=2*D+1
print('ANCHOR n,m,mv,C,D0,T1,T0,B,S,W,D,q:',n,m,mv,C,D0,T1,T0,B,S,W,D,q)
# (1) I11 and wall equivalences / E_N constants
print('I11: 2C=',2*C,'(n-3)-D0-S=',(n-3)-D0-S)
print('E_N=',S+(n-3)/3,'lower=',-4*n/15-1-W,'upper=',8*n/15-1-W)
print('wallU RHS -3n/5-W=',-3*n/5-W,'wallL RHS n/5-W=',n/5-W)
# (2) Thm5 identity
dq=np.sign(d).astype(float)/2-d.astype(float)/q
SDD=float(np.sum(dq[:-1]*dq[1:])); X=float((2/q)*np.sum(d[:-1]*np.sign(d[1:])+d[1:]*np.sign(d[:-1]))-(4/q**2)*np.sum(d[:-1]*d[1:]))
print('Thm5: S=',S,'4SDD=',4*SDD,'4SDD/n=',4*SDD/n,'X=',X,'X/n=',X/n,'4SDD+X=',4*SDD+X)
# (3) D_q theta identity and Thm2
mx=0.0
for qq in (3,5,7,11,37):
    for x in range(-(qq-1),qq):
        s=sum(1.0/math.tan(math.pi*a/qq)*math.sin(2*math.pi*a*x/qq) for a in range(1,qq))/(2*qq)
        rhs=(1 if x>0 else (-1 if x<0 else 0))/2-x/qq
        mx=max(mx,abs(s-rhs))
print('D_q Fourier identity max abs err q<=37 all |x|<q:',mx)
mt2=0.0
for x in range(-10,11):
  for y in range(-10,11):
    qq=11
    Dx=sum(1/math.tan(math.pi*a/qq)*math.sin(2*math.pi*a*x/qq) for a in range(1,qq))/(2*qq)
    Dy=sum(1/math.tan(math.pi*a/qq)*math.sin(2*math.pi*a*y/qq) for a in range(1,qq))/(2*qq)
    lhs=(0.5+x/qq+Dx)*(0.5-y/qq-Dy); rhs=((1+(1 if x>0 else (-1 if x<0 else 0)))*(1-(1 if y>0 else (-1 if y<0 else 0))))/4
    mt2=max(mt2,abs(lhs-rhs))
print('Thm2 product identity max err:',mt2)
# (4) LSR decomposition |L3|^2 = sum_h A_h and telescoping 8-vector
for (a,b) in [(1,0),(2,-2),(-2,2)]:
    w=np.exp(2j*np.pi*((a*d[:Nw]+b*d[1:Nw+1])%q)/q)
    L=w.sum(); Ah=np.correlate(w,w,mode='full')  # check: numpy correlate gives sum_j w[j+h] conj(w[j])? need compare symmetric total only
    # compute all A_h directly for h>=0 via np.correlate(w,w,'full')[Nw-1:]
    Apos=np.correlate(w,w,'full')[Nw-1:]
    Aall=np.concatenate([np.conj(Apos[:0:-1]),Apos])
    err=abs(Aall.sum()-abs(L)**2)
    # telescoping: c_h=(-a,2a-b,2b-a,-b,a,b-2a,a-2b,b)
    h=5
    if h<Nw:
        ch=np.array([-a,2*a-b,2*b-a,-b,a,b-2*a,a-2*b,b])
        # A_h = sum_{j=0}^{Nw-1-h} zeta^{c . (G[j..j+3],G[j+h..j+h+3])}
        A5=np.sum(np.conj(w[h:])*w[:Nw-h])
        tel=np.sum(np.exp(2j*np.pi*((ch[0]*G[:Nw-h]+ch[1]*G[1:Nw-h+1]+ch[2]*G[2:Nw-h+2]+ch[3]*G[3:Nw-h+3]+ch[4]*G[h:Nw]+ch[5]*G[h+1:Nw+1]+ch[6]*G[h+2:Nw+2]+ch[7]*G[h+3:Nw+3])%q)/q))
        # A_h definition in lsr: A_h=sum_j w_{j+h} wbar_j
        print('LSR (a,b)=',(a,b),'|L3|=',abs(L),'A_sum err=',err,'A5 vs tel err=',abs(A5-tel))
# (5) Fejer certificate identity with j=0..n-4
sumDq2=float(np.sum(dq[:-1]**2))
lhs=S+3*n/5+W
R=4*(SDD-sumDq2)+X+3*n/5+W
print('Fejer: lhs=',lhs,'4sumDq2=',4*sumDq2,'R=',R,'sum=',4*sumDq2+R,'diff=',lhs-(4*sumDq2+R))
# (6) emax both model conventions via FFT2
ghat=np.fft.fft(np.bincount((g%q).astype(np.int64),minlength=q))/n
H=np.bincount((d[:Nw]%q).astype(np.int64)*q+(d[1:Nw+1]%q).astype(np.int64),minlength=q*q).astype(np.float64).reshape(q,q)
F=np.fft.fft2(H); L3p=np.conj(F)
mxM=(-1,None); mxMu=(-1,None)
for a in range(q):
    bb=np.arange(q)
    Mpos=n*ghat[a]*ghat[(bb-a)%q]*ghat[(-bb)%q]
    mu=ghat[(-a)%q]*ghat[(a-bb)%q]*ghat[bb]
    rM=np.abs(L3p[a]-Mpos); rmu=np.abs(L3p[a]-n*mu)
    iM=int(np.argmax(rM)); iU=int(np.argmax(rmu))
    if rM[iM]>mxM[0]: mxM=(float(rM[iM]), (a,iM))
    if rmu[iU]>mxMu[0]: mxMu=(float(rmu[iU]), (a,iU))
def signed(t):
    return tuple(v if v<=D else v-q for v in t)
print('emax literal Mpos (n*ghat[k]ghat[l-k]ghat[-l]):',mxM[0]/n,'at',signed(mxM[1]))
print('emax n*mu (correct iid expectation mu=ghat[-a]ghat[a-b]ghat[b]):',mxMu[0]/n,'at',signed(mxMu[1]))
