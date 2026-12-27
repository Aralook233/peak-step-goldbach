"""Details of cyclic-model violations for specific residue classes."""
import numpy as np

def coprime_mask(P):
    return np.gcd(np.arange(P, dtype=np.int64), P) == 1

def cyclic_rounds(h, maxrounds=10):
    ratios = []
    sizes = []
    cur = np.array(h, dtype=np.int64)
    for t in range(maxrounds):
        J = len(cur)
        if J == 0:
            return t, "empty", ratios, sizes
        pk = (cur > np.roll(cur, 1)) & (cur > np.roll(cur, -1))
        m = int(pk.sum())
        ratios.append(m / J)
        sizes.append(J)
        if 5 * m < J:
            return t, "lower", ratios, sizes
        if 5 * m > 2 * J:
            return t, "upper", ratios, sizes
        keep = np.nonzero(pk)[0]
        if m == 0:
            return t + 1, "empty", ratios, sizes
        newg = np.empty(m, dtype=np.int64)
        for i in range(m):
            j0 = keep[i]
            j1 = keep[(i + 1) % m]
            newg[i] = cur[j0:j1].sum() if j1 > j0 else cur[j0:].sum() + cur[:j1].sum()
        cur = newg
    return None, "pass", ratios, sizes

cop = coprime_mask(30030)
for c in (11440, 3432, 8176, 416):
    ar = np.arange(30030, dtype=np.int64)
    mask = cop & cop[(c - ar) % 30030]
    A = np.nonzero(mask)[0]
    h = np.diff(np.concatenate([A, A[:1] + 30030]))
    vr, vt, ratios, sizes = cyclic_rounds(h)
    print(f"c={c}: J0={len(A)}, first violation round={vr} ({vt}), "
          f"sizes={sizes[:8]}, ratios={[round(r,4) for r in ratios[:8]]}")

# mod 30 c=2 detail
cop30 = coprime_mask(30)
ar30 = np.arange(30, dtype=np.int64)
mask30 = cop30 & cop30[(2 - ar30) % 30]
A30 = np.nonzero(mask30)[0]
h30 = np.diff(np.concatenate([A30, A30[:1] + 30]))
vr, vt, ratios, sizes = cyclic_rounds(h30)
print(f"mod30 c=2: A={A30.tolist()}, cycle={h30.tolist()}, violation t={vr} ({vt}), ratios={[round(r,4) for r in ratios]}")
