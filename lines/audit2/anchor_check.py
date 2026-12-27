import numpy as np, time, json

N = 1 << 20
t0 = time.time()
isp = np.ones(N + 1, bool); isp[:2] = False
for i in range(2, int(N ** 0.5) + 1):
    if isp[i]:
        isp[i*i::i] = False
# full G: both orientations, sorted
idx = np.arange(3, N // 2 + 1, 2, dtype=np.int64)
ok = isp[idx] & isp[N - idx]
G = np.concatenate([idx[ok], (N - idx[ok][::-1]).astype(np.int64)])
g = np.diff(G).astype(np.int64)
d = np.diff(g).astype(np.int64)
n = len(G)
A = np.sign(d).astype(np.int64)
m = int(np.sum((A[:-1] == 1) & (A[1:] == -1)))
mv = int(np.sum((A[:-1] == -1) & (A[1:] == 1)))
C = m + mv
D0 = int(np.sum((A[:-1] == 0) | (A[1:] == 0)))
T1 = int(np.sum(((A[:-1] == 1) & (A[1:] == 0)) | ((A[:-1] == 0) & (A[1:] == -1))))
T0 = int(np.sum((A[:-1] == 0) & (A[1:] == 0)))
B = int(A[0] - A[-1])
S = int(np.sum(A[:-1] * A[1:]))
W = 3 - B + 2 * T1 + T0
ties = int(np.sum(A == 0))
D = int(np.max(np.abs(d)))
q = 2 * D + 1
EN = S + (n - 3) / 3.0
print(json.dumps(dict(N=N, n=n, m=m, mv=mv, C=C, D0=D0, T1=T1, T0=T0, B=B, S=S,
                      W=W, ties=ties, D=D, q=q, E_N=EN,
                      wallU=-3*n/5-W, wallL=n/5-W), indent=1))
# independent checks of wall equivalences
print('5m<=2n', 5*m <= 2*n, 'S>=wallU', S >= -3*n/5-W)
print('5m>=n', 5*m >= n, 'S<=wallL', S <= n/5-W)
print('2C', 2*C, '(n-3)-D0-S', (n-3)-D0-S)
print('I4', m, C/2 + (B + D0 - 2*T1 - T0)/4)
# SDD, X
dq = np.sign(d).astype(float)/2.0 - d.astype(float)/q
SDD = float(np.sum(dq[:-1] * dq[1:]))
X = float((2.0/q)*np.sum(d[:-1]*np.sign(d[1:]) + d[1:]*np.sign(d[:-1])) - (4.0/q**2)*np.sum(d[:-1]*d[1:]))
print('4SDD', 4*SDD, '4SDD/n', 4*SDD/n, 'X', X, 'X/n', X/n)
print('4SDD+X', 4*SDD+X, 'S', S, 'diff', 4*SDD+X-S)
print('4 sum D^2', 4*float(np.sum(dq**2)), 'sumD2', float(np.sum(dq**2)), '/n', 4*float(np.sum(dq**2))/n)
print('time', time.time()-t0)
