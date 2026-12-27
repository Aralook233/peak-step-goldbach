"""Derive the LEAN-convention (frozen hpeStatement) failure list from census3's
ceil-convention output.

census3 failures_full_census.txt: lines "N t chain...", where t is the FIRST
round the round-condition fails (0-based), under ceil((1+log2N)/5) rounds.

Lean (frozen) convention: rounds L(N) = (1 + floor(log2 N)) // 5.  A census3
failure at first-fail round t is a LEAN failure iff t < L(N).
"""
from collections import Counter

def L(N):
    k = 1 + (N.bit_length() - 1)   # 1 + floor(log2 N)
    return k // 5

lean_fails = []
census = []
with open("F:/GoldBach/hpe_work/census3/failures_full_census.txt") as fp:
    for line in fp:
        parts = line.split()
        if not parts:
            continue
        N = int(parts[0]); t = int(parts[1]); chain = list(map(int, parts[2:]))
        census.append((N, t, chain))
        if t < L(N):
            lean_fails.append((N, t, chain))

print("census3 total failures =", len(census))
print("LEAN-convention failures =", len(lean_fails))
print("census-only (dropped by lean round count) =", len(census) - len(lean_fails))
print("LEAN largest failure N =", max(f[0] for f in lean_fails))
c = Counter(f[1] for f in lean_fails)
print("LEAN per-round:", dict(sorted(c.items())))

# how many lean failures <= 2^17
X = 1 << 17
sub = [f for f in lean_fails if f[0] <= X]
print(f"LEAN failures <= 2^17: {len(sub)}")
c2 = Counter(f[1] for f in sub)
print("  per-round <= 2^17:", dict(sorted(c2.items())))

# save the lean failure list
with open("F:/GoldBach/hpe_work/ladder/failures_lean.txt", "w") as fp:
    for N, t, chain in lean_fails:
        fp.write(" ".join(map(str, [N, t] + chain)) + "\n")
print("wrote failures_lean.txt")

# print the N list (sorted) for hardcoding, in chunks
ns = sorted(f[0] for f in lean_fails)
print("all LEAN failure N (sorted):")
for i in range(0, len(ns), 20):
    print(" ", ns[i:i+20])
