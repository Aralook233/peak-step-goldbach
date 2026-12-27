# -*- coding: utf-8 -*-
"""vcsc_followup.py -- distributional + structural follow-up for the VCSC check."""
import json, math, os

SMALL = r"F:\GoldBach\hpe_work\newtool\hpe-epsilon\results\small_desk.jsonl"
H23 = r"F:\GoldBach\hpe_work\h23scan"
EXH = os.path.join(H23, "h23_exhaust_w1e7.rows.txt")
BIG_FILES = [
    ("stride", os.path.join(H23, "h23_big_stride.rows.txt")),
    ("lcg1",   os.path.join(H23, "h23_big_lcg1.rows.txt")),
    ("lcg2",   os.path.join(H23, "h23_big_lcg2.rows.txt")),
    ("special", os.path.join(H23, "h23_big_special.rows.txt")),
]

def load_small():
    return [json.loads(l) for l in open(SMALL, encoding="utf-8") if l.strip()]

def load_rows(path):
    out = []
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        p = line.split()
        out.append(dict(N=int(p[0]), n=int(p[1]), m=int(p[2]), mv=int(p[3]),
                        C=int(p[4]), S=int(p[5]), B=int(p[6]), T1=int(p[7]),
                        T0=int(p[8]), D0=int(p[9]), ties=int(p[10]), W=int(p[11])))
    return out

def stats(rows, label):
    n = len(rows)
    rD = []   # delta/D0
    eD = []   # E_N/D0 signed
    del_neg = 0
    d0zero = 0
    for r in rows:
        N = r["N"]; nn = r["n"]; S = r["S"]; C = r["C"]; D0 = r["D0"]
        delta3 = 3 * C - 2 * (nn - 3 - D0)
        EN3 = 3 * S + (nn - 3)
        if delta3 < 0:
            del_neg += 1
        if D0 == 0:
            d0zero += 1
            continue
        rD.append(delta3 / (3.0 * D0))
        eD.append(EN3 / (3.0 * D0))
    def pct(v):
        v = sorted(v)
        return (v[0], v[int(len(v)*0.25)], v[int(len(v)*0.5)], v[int(len(v)*0.75)], v[-1])
    print("=" * 70)
    print("%s : %d rows, delta<0: %d (%.4f), D0=0: %d" %
          (label, n, del_neg, del_neg / n if n else 0, d0zero))
    print("  delta/D0  [min,p25,med,p75,max] = %.4f %.4f %.4f %.4f %.4f  (mean=%.4f)" %
          (pct(rD) + (sum(rD) / len(rD),)) if rD else "  (no D0>0 rows)")
    print("  E_N/D0    [min,p25,med,p75,max] = %.4f %.4f %.4f %.4f %.4f  (mean=%.4f)" %
          (pct(eD) + (sum(eD) / len(eD),)) if eD else "  (no D0>0 rows)")
    return rD, eD

def main():
    small = load_small()
    exh = load_rows(EXH)
    bigs = {}
    for name, path in BIG_FILES:
        bigs[name] = load_rows(path)
    combined = bigs["stride"] + bigs["lcg1"] + bigs["lcg2"] + bigs["special"]

    stats(small, "small (N<=2e5 exact)")
    stats(exh, "exhaust [1e7,1e7+2^20) exact")
    stats(combined, "big combined samples to 2^31")

    # ---- inspect the small-N blowup: N=57264 and top ratio rows ----
    print("=" * 70)
    print("TOP |E_N|/D0 rows in small set (the blowup):")
    top = []
    for r in small:
        N = r["N"]; nn = r["n"]; S = r["S"]; D0 = r["D0"]
        if D0 == 0:
            continue
        EN3 = 3 * S + (nn - 3)
        top.append((abs(EN3) / (3.0 * D0), N, nn, D0, r["ties"], S, EN3 / 3.0, r["C"], r["B"], r["T1"], r["T0"]))
    top.sort(reverse=True)
    for t in top[:12]:
        print("   |E|/D0=%.3f N=%d n=%d D0=%d ties=%d S=%d E=%.3f C=%d B=%d T1=%d T0=%d" % t)

    # ---- octave trend of max |E_N|/D0 and max |delta|/D0 over combined big + exhaust ----
    print("=" * 70)
    print("OCTAVE TREND (max |E_N|/D0, max |delta|/D0), combined exhaust+big samples:")
    allbig = exh + combined
    from collections import defaultdict
    acc = defaultdict(lambda: [-1e9, None, -1e9, None, 0])  # maxEND0,N, maxDelD0,N,cnt
    for r in allbig:
        N = r["N"]; nn = r["n"]; S = r["S"]; C = r["C"]; D0 = r["D0"]
        if D0 == 0:
            continue
        octv = N.bit_length()
        EN3 = abs(3 * S + (nn - 3)) / (3.0 * D0)
        del3 = abs(3 * C - 2 * (nn - 3 - D0)) / (3.0 * D0)
        a = acc[octv]
        if EN3 > a[0]: a[0] = EN3; a[1] = N
        if del3 > a[2]: a[2] = del3; a[3] = N
        a[4] += 1
    for octv in sorted(acc):
        a = acc[octv]
        print("   bitlen %2d (N~2^%d) : max|E|/D0=%.4f @N=%s   max|delta|/D0=%.4f @N=%s   rows=%d" %
              (octv, octv - 1, a[0], a[1], a[2], a[3], a[4]))

    # ---- sharper-law test: is delta/D0 -> 1/3 or -> 0?  compute by octave ----
    print("=" * 70)
    print("mean(delta/D0) and mean(E_N/D0) by octave (combined exhaust+big):")
    acc2 = defaultdict(lambda: [0.0, 0.0, 0])  # sum delta/D0, sum E/D0, cnt
    for r in allbig:
        N = r["N"]; nn = r["n"]; S = r["S"]; C = r["C"]; D0 = r["D0"]
        if D0 == 0:
            continue
        octv = N.bit_length()
        delta3 = (3 * C - 2 * (nn - 3 - D0)) / (3.0 * D0)
        EN3 = (3 * S + (nn - 3)) / (3.0 * D0)
        a = acc2[octv]
        a[0] += delta3; a[1] += EN3; a[2] += 1
    for octv in sorted(acc2):
        a = acc2[octv]
        print("   bitlen %2d : mean(delta/D0)=%.4f   mean(E_N/D0)=%.4f   (rows=%d)" %
              (octv, a[0] / a[2], a[1] / a[2], a[2]))

    print("done.")


if __name__ == "__main__":
    main()
