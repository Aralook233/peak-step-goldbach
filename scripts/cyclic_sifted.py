"""Exact cyclic (infinite-periodic) multi-round analysis of the maximal
sifted models.  For modulus P and residue class c, the allowed residues
A = {a mod P : gcd(a,P)=1 and gcd(c-a,P)=1} form a periodic set; its gap
cycle h = (h_0..h_{J-1}) (cyclic, summing to P) generates the infinite gap
sequence.  The step map on the bi-infinite periodic set is exact on the cycle:
  peak j iff h[j-1] < h[j] > h[j+1]  (indices mod J),
  keep left endpoint of gap j; new cycle = arc sums between kept positions.
Round-t bounds: 0 < J_t, J_t <= 5*J_{t+1}, 5*J_{t+1} <= 2*J_t.
This is the large-q (many periods) limit of the truncated arrays used in
struct/REPORT.md, which only checked t=0.
"""
import numpy as np
import time

def coprime_mask(P):
    ar = np.arange(P, dtype=np.int64)
    return np.gcd(ar, P) == 1

def allowed_mask(cop, c, P):
    ar = np.arange(P, dtype=np.int64)
    idx = (c - ar) % P
    return cop & cop[idx]

def cyclic_rounds(h, maxrounds=8):
    """Return (violation_round, violation_type, ratios) for gap cycle h."""
    ratios = []
    cur = np.array(h, dtype=np.int64)
    for t in range(maxrounds):
        J = len(cur)
        if J == 0:
            return t, "empty", ratios
        pk = (cur > np.roll(cur, 1)) & (cur > np.roll(cur, -1))
        m = int(pk.sum())
        ratios.append(m / J)
        if 5 * m < J:
            return t, "lower", ratios
        if 5 * m > 2 * J:
            return t, "upper", ratios
        keep = np.nonzero(pk)[0]
        if m == 0:
            return t + 1, "empty", ratios
        newg = np.empty(m, dtype=np.int64)
        for i in range(m):
            j0 = keep[i]
            j1 = keep[(i + 1) % m]
            if j1 > j0:
                newg[i] = cur[j0:j1].sum()
            else:
                newg[i] = cur[j0:].sum() + cur[:j1].sum()
        cur = newg
    return None, "pass", ratios

def analyze(P, classes, label, maxrounds=8):
    cop = coprime_mask(P)
    t0 = time.time()
    nviol = 0
    first_round = {}
    examples = {}
    t0_min, t0_max = 1.0, 0.0
    for idx, c in enumerate(classes):
        mask = allowed_mask(cop, c, P)
        A = np.nonzero(mask)[0]
        h = np.diff(np.concatenate([A, A[:1] + P]))
        vr, vtype, ratios = cyclic_rounds(h, maxrounds)
        if ratios:
            t0_min = min(t0_min, ratios[0])
            t0_max = max(t0_max, ratios[0])
        if vr is not None:
            nviol += 1
            first_round[vr] = first_round.get(vr, 0) + 1
            examples.setdefault((vr, vtype), []).append(c)
    print(f"[{label}] P={P}: {len(classes)} classes, {nviol} violate some round "
          f"in {time.time()-t0:.1f}s")
    print(f"  t=0 ratio range: [{t0_min:.5f}, {t0_max:.5f}]")
    print(f"  violations by first failing round: {dict(sorted(first_round.items()))}")
    for k in sorted(examples):
        print(f"  round {k[0]} ({k[1]}): example classes {examples[k][:5]}")

if __name__ == "__main__":
    P30 = 30
    analyze(P30, list(range(0, P30, 2)), "mod30")
    P210 = 210
    analyze(P210, list(range(0, P210, 2)), "mod210")
    P2310 = 2310
    analyze(P2310, list(range(0, P2310, 2)), "mod2310")
    P30030 = 30030
    analyze(P30030, list(range(0, P30030, 2)), "mod30030")
    P510510 = 510510
    rng = np.random.default_rng(20261220)
    sample = rng.choice(list(range(0, P510510, 2)), size=300, replace=False)
    analyze(P510510, sample, "mod510510-sample")
