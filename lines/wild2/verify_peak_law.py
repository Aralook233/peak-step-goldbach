"""Brute-force verification of the peak-count law used in the census:
for L=3..8 gaps, enumerate all L! permutations of ranks and count peaks;
compare with the DP p(m,k) = [(2+2k)p(m-1,k) + (m-2k)p(m-1,k-1)]/m."""
from itertools import permutations

def peaks(perm):
    c = 0
    for i in range(1, len(perm) - 1):
        if perm[i - 1] < perm[i] > perm[i + 1]:
            c += 1
    return c

def dp_table(Lmax):
    p = [[0.0] * (Lmax // 2 + 2) for _ in range(Lmax + 1)]
    p[1][0] = 1.0
    for m in range(2, Lmax + 1):
        for k in range(0, (m - 1) // 2 + 1):
            v = (2 + 2 * k) * p[m - 1][k]
            if k >= 1:
                v += (m - 2 * k) * p[m - 1][k - 1]
            p[m][k] = v / m
    return p

p = dp_table(8)
ok = True
for L in range(3, 9):
    cnt = {}
    for perm in permutations(range(L)):
        cnt[peaks(perm)] = cnt.get(peaks(perm), 0) + 1
    for k in range(0, (L - 1) // 2 + 1):
        emp = cnt.get(k, 0) / sum(cnt.values())
        dpm = p[L][k]
        if abs(emp - dpm) > 1e-12:
            ok = False
            print(f"MISMATCH L={L} k={k}: empirical {emp} vs dp {dpm}")
    E = sum(k * v for k, v in cnt.items()) / sum(cnt.values())
    E2 = sum(k * k * v for k, v in cnt.items()) / sum(cnt.values())
    var = E2 - E * E
    print(f"L={L}: E={E:.6f} (theory {(L-2)/3:.6f}), Var={var:.6f} "
          f"(theory {2*(L+1)/45:.6f})")
print("DP verified" if ok else "DP WRONG")
