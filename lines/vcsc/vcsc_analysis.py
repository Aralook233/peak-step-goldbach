# -*- coding: utf-8 -*-
"""
vcsc_analysis.py -- VCSC conjecture (Value-Conditioned Slope Cancellation)
verification / sharpening for L-goldbach-hpe18v-peaks.

Desk convention (== h23scan / dfpeak.py / hpe_epsilon.py), full set:
  G(N) = {p in [3,N-3] : p, N-p prime}, n = |G|;
  g_i gaps; d_i = g_i - g_{i-1}; A = sign(d); S = sum A_i A_{i+1} (i=2..n-2);
  m = #peaks; mv = #valleys; C = m+mv; B = A_2 - A_{n-1};
  D0 = #(A_i=0 or A_{i+1}=0); T1 = #(+1,0)+#(0,-1); T0 = #(0,0);
  ties = #(A=0); W = 3 - B + 2 T1 + T0;
  E_N = S + (n-3)/3.

VCSC conjecture (prime/REPORT.md S5):
  C = (2/3)(n-3-D0) + O(D0 log^c N)  <=>  E_N = D0/3 + O(D0 log^c N) = o(n).

Exact identities (deliverables), all rational-exact, verified per row:
  I3 : 2(m - mv) = B + D0 - 2 T1 - T0
  I11: 2 C = (n-3) - D0 - S
  J1 : E_N = (4/3)(n-3) - 4 m + B - 2 T1 - T0
  A  : E_N = D0/3 + (4/3)(n-3-D0) - 2 C        (the conjecture-native form)
  B  : E_N = (4/3) D0 + B - 2 T1 - T0 - 4 (m - m_exch), m_exch=(n-3-D0)/3
  D  : E_N = D0/3 - 2 delta,  delta := C - C_exch, C_exch=(2/3)(n-3-D0)

All integers; use 3-multiples for exact rational arithmetic.
"""
import json, math, os

HERE = r"F:\GoldBach\hpe_work\vcsc"
SMALL = r"F:\GoldBach\hpe_work\newtool\hpe-epsilon\results\small_desk.jsonl"
H23 = r"F:\GoldBach\hpe_work\h23scan"
BIG_FILES = [
    ("exhaust1e7", os.path.join(H23, "h23_exhaust_w1e7.rows.txt")),
    ("stride",     os.path.join(H23, "h23_big_stride.rows.txt")),
    ("lcg1",       os.path.join(H23, "h23_big_lcg1.rows.txt")),
    ("lcg2",       os.path.join(H23, "h23_big_lcg2.rows.txt")),
    ("special",    os.path.join(H23, "h23_big_special.rows.txt")),
]


def load_small():
    rows = []
    with open(SMALL, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            d = json.loads(line)
            rows.append(d)
    return rows


def load_big():
    out = {}
    for name, path in BIG_FILES:
        rows = []
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                p = line.split()
                # N n m mv C S B T1 T0 D0 ties W D maxgap meangap ENn Dll2 Dl2 slackU slackL
                rows.append({
                    "N": int(p[0]), "n": int(p[1]), "m": int(p[2]), "mv": int(p[3]),
                    "C": int(p[4]), "S": int(p[5]), "B": int(p[6]), "T1": int(p[7]),
                    "T0": int(p[8]), "D0": int(p[9]), "ties": int(p[10]), "W": int(p[11]),
                })
        out[name] = rows
    return out


def analyze(rows, label):
    """rows: list of dicts with N,n,m,mv,C,S,B,T1,T0,D0,ties,W.
    Returns a dict of aggregates. All arithmetic exact (integers, 3-mult)."""
    nrows = len(rows)
    vI3 = vI11 = vJ1 = vA = vB = vD = 0
    d0zero = 0
    maxEND0 = -1.0; argEN = None
    maxAbsDeltaD0 = -1.0; argDelta = None
    maxAbsEdevD0 = -1.0; argEdev = None   # |E_N - D0/3| / D0 = 2|delta|/D0
    minDelta = None; argMinDelta = None    # min of 3*delta (integer)
    maxDelta = None; argMaxDelta = None
    # effective constants K_c = max |E_N| / (D0 * log^c N) and |delta| version
    maxK = {}   # c -> (K_EN, K_delta)
    maxENabs = 0; argENabs = None  # for D0=0 rows report max |E_N|
    ENsigned_byD0 = []  # (E_N/D0 signed) samples for distribution
    for r in rows:
        N = r["N"]; n = r["n"]; m = r["m"]; mv = r["mv"]; C = r["C"]; S = r["S"]
        B = r["B"]; T1 = r["T1"]; T0 = r["T0"]; D0 = r["D0"]
        # exact identities (integer forms)
        if 2 * (m - mv) != B + D0 - 2 * T1 - T0:
            vI3 += 1
        if 2 * C != (n - 3) - D0 - S:
            vI11 += 1
        EN3 = 3 * S + (n - 3)          # = 3 * E_N
        if EN3 != 4 * (n - 3) - 12 * m + 3 * B - 6 * T1 - 3 * T0:
            vJ1 += 1
        if EN3 != D0 + 4 * (n - 3 - D0) - 6 * C:
            vA += 1
        mexc3 = n - 3 - D0             # = 3*m_exch ; m_exch = (n-3-D0)/3
        if EN3 != 4 * D0 + 3 * B - 6 * T1 - 3 * T0 - 4 * (3 * m - mexc3):
            vB += 1
        # delta = C - C_exch ; 3*delta = 3C - 2(n-3-D0)
        delta3 = 3 * C - 2 * (n - 3 - D0)
        if EN3 != D0 - 2 * delta3:
            vD += 1
        ENabs3 = abs(EN3)
        deltaabs3 = abs(delta3)
        Edev3 = abs(EN3 - D0)          # |E_N - D0/3| * 3 = |3E_N - D0| = |D0 - 2delta3|
        # track delta sign/extremes
        if minDelta is None or delta3 < minDelta:
            minDelta = delta3; argMinDelta = N
        if maxDelta is None or delta3 > maxDelta:
            maxDelta = delta3; argMaxDelta = N
        if D0 == 0:
            d0zero += 1
            if ENabs3 > maxENabs:
                maxENabs = ENabs3; argENabs = N
            continue
        # ratios (rational exact, /3 for both numerator and D0)
        rEN = ENabs3 / (3.0 * D0)
        rDelta = deltaabs3 / (3.0 * D0)
        rEdev = Edev3 / (3.0 * D0)
        if rEN > maxEND0:
            maxEND0 = rEN; argEN = N
        if rDelta > maxAbsDeltaD0:
            maxAbsDeltaD0 = rDelta; argDelta = N
        if rEdev > maxAbsEdevD0:
            maxAbsEdevD0 = rEdev; argEdev = N
        ENsigned_byD0.append((N, EN3 / (3.0 * D0)))
        ln = math.log(N)
        for c in (0.0, 0.5, 1.0, 1.5):
            denom = D0 * (ln ** c)
            kEN = ENabs3 / (3.0 * denom)
            kDel = deltaabs3 / (3.0 * denom)
            cur = maxK.get(c)
            if cur is None or kEN > cur[0]:
                maxK[c] = (kEN, N, kDel if cur is None else cur[2], cur[3] if cur is not None else None)
            if cur is None or kDel > cur[2]:
                maxK[c] = (cur[0] if cur is not None else 0.0, cur[1] if cur is not None else None,
                           kDel, N)
    return dict(
        label=label, nrows=nrows, vI3=vI3, vI11=vI11, vJ1=vJ1, vA=vA, vB=vB, vD=vD,
        d0zero=d0zero, maxENabs_0D0=(maxENabs / 3.0 if maxENabs else 0.0, argENabs),
        maxEN_D0=(maxEND0, argEN), maxDelta_D0=(maxAbsDeltaD0, argDelta),
        maxEdev_D0=(maxAbsEdevD0, argEdev),
        minDelta=(minDelta, argMinDelta), maxDelta=(maxDelta, argMaxDelta),
        maxK=maxK, ENsigned=ENsigned_byD0,
    )


def fmt(r):
    print("=" * 78)
    print("DATASET %s : %d rows" % (r["label"], r["nrows"]))
    print("  identity violations  I3=%d I11=%d J1=%d A=%d B=%d D=%d" %
          (r["vI3"], r["vI11"], r["vJ1"], r["vA"], r["vB"], r["vD"]))
    print("  rows with D0=0: %d   (max |E_N| among them = %.6f at N=%s)" %
          (r["d0zero"], r["maxENabs_0D0"][0], r["maxENabs_0D0"][1]))
    print("  max |E_N|/D0        = %.6f  at N=%s" % r["maxEN_D0"])
    print("  max |delta|/D0      = %.6f  at N=%s   (delta = C - C_exch)" % r["maxDelta_D0"])
    print("  max |E_N-D0/3|/D0   = %.6f  at N=%s   (= 2|delta|/D0)" % r["maxEdev_D0"])
    print("  delta range: 3*delta in [%d (N=%s), %d (N=%s)]" %
          (r["minDelta"][0], r["minDelta"][1], r["maxDelta"][0], r["maxDelta"][1]))
    print("  effective constants K_c = max over D0>0 of |E_N|/(D0 log^c N) and |delta|/(D0 log^c N):")
    for c in (0.0, 0.5, 1.0, 1.5):
        kEN, aEN, kDel, aDel = r["maxK"][c]
        print("     c=%-3.1f : K_EN=%.6f @N=%s    K_delta=%.6f @N=%s" % (c, kEN, aEN, kDel, aDel))
    return r


def main():
    small = load_small()
    big = load_big()
    rs = [analyze(small, "small (all even N<=2e5, exact, n>=5)")]
    for name in ("exhaust1e7", "stride", "lcg1", "lcg2", "special"):
        rs.append(analyze(big[name], "big/" + name))
    for r in rs:
        fmt(r)

    # combined big samples (stride+lcg1+lcg2+special) -- same population as REPORT S2
    combined = big["stride"] + big["lcg1"] + big["lcg2"] + big["special"]
    rc = analyze(combined, "big combined samples (stride+lcg1+lcg2+special, to 2^31)")
    fmt(rc)

    # ---- sign-convention / empirical-law diagnostic: is E_N ~ +D0/3 or -D0/3? ----
    print("=" * 78)
    print("SIGN-CONVENTION DIAGNOSTIC (which leading term matches E_N?):")
    print("  For each row with D0>0, compare |E_N - D0/3| vs |E_N + D0/3| (=3-mult exact).")
    for r in rs:
        rows = None
        if r["label"].startswith("small"):
            rows = small
        else:
            name = r["label"].split("/")[1]
            rows = big[name]
        # count how often |E_N + D0/3| < |E_N - D0/3|  (i.e. E_N closer to -D0/3)
        plus_wins = 0; minus_wins = 0; tot = 0
        for x in rows:
            N = x["N"]; n = x["n"]; S = x["S"]; D0 = x["D0"]
            if D0 == 0:
                continue
            EN3 = 3 * S + (n - 3)
            if abs(EN3 + D0) < abs(EN3 - D0):
                minus_wins += 1    # closer to -D0/3
            elif abs(EN3 + D0) > abs(EN3 - D0):
                plus_wins += 1     # closer to +D0/3
            tot += 1
        print("    %-30s : closer to -D0/3: %d   closer to +D0/3: %d   (total %d)" %
              (r["label"], minus_wins, plus_wins, tot))

    print()
    print("done.")


if __name__ == "__main__":
    main()
