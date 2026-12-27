"""C5 verification (numpy-fast). #peaks in random permutation of length L.
Candidates: A) E=(L-2)/3, Var=(7L-8)/90   B) C5 claim with n=L+1: Var=2(n+1)/45.
"""
import itertools, math
import numpy as np

def peaks_vec(P):
    """P: (M, L) array of permutations (each row 0..L-1). Count interior local maxima."""
    mid = P[:, 1:-1]
    left = P[:, :-2]
    right = P[:, 2:]
    return ((mid > left) & (mid > right)).sum(axis=1)

# --- exact for small L ---
print("=== Exact enumeration (L = permutation length) ===")
for L in range(3, 9):
    perms = list(itertools.permutations(range(L)))
    P = np.array(perms, dtype=np.int64)
    k = peaks_vec(P)
    E = k.mean(); Var = k.var()
    print(f"L={L}: E={E:.6f} (A={(L-2)/3:.6f}) | Var={Var:.6f}  "
          f"A={(7*L-8)/90:.6f}  B=2(n+1)/45={2*(L+1+1)/45:.6f}")

# --- Monte Carlo for larger L ---
print("\n=== Monte Carlo ===")
rng = np.random.default_rng(12345)
for L in [10, 20, 50, 100, 200, 500, 1000]:
    M = 200000
    # generate M random permutations: argsort of random
    R = rng.random((M, L))
    P = np.argsort(R, axis=1)
    k = peaks_vec(P)
    E = k.mean(); Var = k.var()
    print(f"L={L}: E={E:.5f} (A={(L-2)/3:.5f}) | Var={Var:.5f}  "
          f"A={(7*L-8)/90:.5f}  B={2*(L+1+1)/45:.5f}")
