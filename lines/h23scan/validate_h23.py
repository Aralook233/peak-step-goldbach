# -*- coding: utf-8 -*-
"""
validate_h23.py -- cross-check h23scan.exe desk stats against the verified
numpy instrument (newtool/hpe-epsilon/hpe_epsilon.py desk_stats + g_full_big)
and against the verified desk census small_desk.jsonl.

Gates:
  A/B (exact invariants): row-exact equality of n,m,mv,C,S,B,T1,T0,D0,ties,W,D,maxgap
      between C# (h23scan) and the verified Python desk convention, at 21 anchors,
      the full small-N census (small_desk.jsonl), and 2000 Ns in [1e7, 1e7+4000).
  C (walls): exact integer wall forms 5S+3n+5W >= 0, 5S-n+5W <= 0 checked inside
      h23scan (viols.txt); here we re-verify Thm 4 equivalences on all compared rows.
  D (seeds): LCG seeds fixed (12345 / 54321), anchor list fixed.
"""
import json, math, sys, importlib.util
import numpy as np

HPE = r"F:\GoldBach\hpe_work\newtool\hpe-epsilon\hpe_epsilon.py"
spec = importlib.util.spec_from_file_location("hpe_epsilon", HPE)
hpe = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hpe)

ANCHOR_FILE = r"F:\GoldBach\hpe_work\h23scan\h23_anchors.rows.txt"
DESKCSV_SMALL = r"F:\GoldBach\hpe_work\h23scan\h23_deskcsv_small.txt"
DESKCSV_1E7 = r"F:\GoldBach\hpe_work\h23scan\h23_deskcsv_1e7.txt"
SMALL_DESK = r"F:\GoldBach\hpe_work\newtool\hpe-epsilon\results\small_desk.jsonl"

INT_FIELDS = ["n", "m", "mv", "C", "S", "B", "T1", "T0", "D0", "ties", "W", "D", "maxgap"]
FLOAT_FIELDS = ["meangap", "ENn"]

def desk_row_py(N, isp=None, P=None):
    if isp is None:
        isp = hpe.sieve(N)
        P = np.nonzero(isp[3::2])[0] * 2 + 3
    G = g_full_big_correct(N, isp, P)
    if len(G) < 5:
        return None
    g = np.diff(G)
    st = hpe.desk_stats(g)
    EN = st["S"] + (st["n"] - 3) / 3
    return dict(N=N, n=st["n"], m=st["m"], mv=st["mv"], C=st["C"], S=st["S"],
                B=st["B"], T1=st["T1"], T0=st["T0"], D0=st["D0"],
                ties=st["ties"], W=st["W"], D=st["D"], maxgap=st["maxgap"],
                meangap=st["meangap"], ENn=EN / st["n"])


def g_full_big_correct(N, isp, P):
    """Junction-corrected full antipodal set: N/2 appears once when prime.
    (hpe_epsilon.g_full_big duplicates N/2 for N=2p; the desk convention is a
    SET with n = r(N), as in t5scan BuildG mid-handling.)"""
    j = np.searchsorted(P, N // 2, side="right")
    p = P[:j]
    ok = isp[N - p]
    half = p[ok]
    mid = (half.size > 0 and 2 * half[-1] == N)
    low = half[:-1] if mid else half
    return np.concatenate([half, N - low[::-1]])


def desk_row_py_small(N, isp):
    idx = np.arange(3, N // 2 + 1, 2, dtype=np.int64)
    ok = isp[idx] & isp[N - idx]
    half = idx[ok]
    mid = (half.size > 0 and 2 * half[-1] == N)
    low = half[:-1] if mid else half
    G = np.concatenate([half, N - low[::-1]])
    if len(G) < 5:
        return None
    g = np.diff(G)
    st = hpe.desk_stats(g)
    EN = st["S"] + (st["n"] - 3) / 3
    return dict(N=N, n=st["n"], m=st["m"], mv=st["mv"], C=st["C"], S=st["S"],
                B=st["B"], T1=st["T1"], T0=st["T0"], D0=st["D0"],
                ties=st["ties"], W=st["W"], D=st["D"], maxgap=st["maxgap"],
                meangap=st["meangap"], ENn=EN / st["n"])

def parse_rows(path, ncols, fields):
    rows = {}
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split()
            assert len(parts) == ncols, "bad row %r" % line
            N = int(parts[0])
            rows[N] = dict(zip(fields, parts[1:]))
    return rows

def compare_row(cs, py, label):
    bad = 0
    for f in INT_FIELDS:
        a, b = int(cs[f]), int(py[f])
        if a != b:
            bad += 1
            print("  MISMATCH %s %s: cs=%d py=%d" % (label, f, a, b))
    for f in FLOAT_FIELDS:
        if f not in cs:
            continue
        a, b = float(cs[f]), float(py[f])
        if b != 0:
            rel = abs(a - b) / abs(b)
        else:
            rel = abs(a - b)
        if rel > 1e-9:
            bad += 1
            print("  MISMATCH %s %s: cs=%.17g py=%.17g rel=%.3g" % (label, f, a, b, rel))
    # Thm 4 equivalence re-verification (gate C)
    n, m, S, W = int(cs["n"]), int(cs["m"]), int(cs["S"]), int(cs["W"])
    slackU = 5 * S + 3 * n + 5 * W
    slackL = n - 5 * S - 5 * W
    du, dl = 2 * n - 5 * m, 5 * m - n
    if (du >= 0) != (slackU >= 0) or (dl >= 0) != (slackL >= 0):
        bad += 1
        print("  THM4 MISMATCH %s" % label)
    return bad

def main():
    total_bad = 0

    # ---- gate 1: anchors vs Python (fresh numpy computation)
    print("=== anchors vs Python ===")
    anchors = [65536, 131072, 262144, 524288, 1048576, 2097152, 4194304, 8388608,
               100000, 200000, 30030, 510510, 1000000, 3603600, 5045040, 5542680,
               7207200, 8648640, 9699690, 9979200, 10000000]
    cs_rows = parse_rows(ANCHOR_FILE, 20,
                         ["n", "m", "mv", "C", "S", "B", "T1", "T0", "D0",
                          "ties", "W", "D", "maxgap", "meangap", "ENn", "Dll2",
                          "Dl2", "slackU", "slackL"])
    # published desk values for echo
    published = {100000: -0.063, 1000000: -0.0019, 1048576: -0.0125, 2097152: -0.0214,
                 8388608: -0.0066, 10000000: 0.0033, 9699690: -0.0062, 200000: 0.0278}
    isp = hpe.sieve(10000000)
    P = np.nonzero(isp[3::2])[0] * 2 + 3
    for N in anchors:
        py = desk_row_py(N, isp, P)
        cs = cs_rows.get(N)
        if py is None or cs is None:
            print("  N=%d missing: py=%s cs=%s" % (N, py is not None, cs is not None))
            continue
        bad = compare_row(cs, py, "N=%d" % N)
        total_bad += bad
        if N in published:
            print("  N=%-9d EN/n cs=%.6f py=%.6f published=%.4f%s"
                  % (N, float(cs["ENn"]), py["ENn"], published[N],
                     "  <-- NOTE" if abs(float(cs["ENn"]) - published[N]) > 0.0005 else ""))
        else:
            print("  N=%-9d EN/n cs=%.6f py=%.6f D=%-5d Dll2=%.4f Dl2=%.4f"
                  % (N, float(cs["ENn"]), py["ENn"], py["D"],
                     float(cs["Dll2"]), float(cs["Dl2"])))

    # ---- gate 2: full small census vs small_desk.jsonl
    # For N = 2p (N/2 prime), small_desk.jsonl (written by g_full_small) carries
    # the duplicated-N/2 junction quirk; those rows are compared against the
    # junction-corrected numpy computation instead.
    print("=== small census (deskcsv [30,200000]) vs small_desk.jsonl ===")
    cs_rows = parse_rows(DESKCSV_SMALL, 15,
                         ["n", "m", "mv", "C", "S", "B", "T1", "T0", "D0",
                          "ties", "W", "D", "maxgap", "meangap"])
    jsonl = {}
    with open(SMALL_DESK) as f:
        for line in f:
            r = json.loads(line)
            jsonl[r["N"]] = r
    isp_c = hpe.sieve(200000)
    ncs, njs, nboth, bad_rows, n2p = len(cs_rows), len(jsonl), 0, 0, 0
    for N, cs in cs_rows.items():
        if N % 4 == 2 and isp_c[N // 2]:
            n2p += 1
            py = desk_row_py_small(N, isp_c)
            if py is None:
                print("  N=%d (2p): py None" % N); continue
            bad_rows += compare_row(cs, py, "N=%d" % N)
            continue
        py = jsonl.get(N)
        if py is None:
            print("  N=%d in cs but not jsonl" % N); continue
        nboth += 1
        for f in INT_FIELDS:
            if int(cs[f]) != int(py[f]):
                bad_rows += 1
                print("  MISMATCH N=%d %s: cs=%s jsonl=%s" % (N, f, cs[f], py[f]))
        a, b = float(cs["meangap"]), float(py["meangap"])
        if abs(a - b) > 1e-6 * max(1.0, abs(b)):
            bad_rows += 1
            print("  MISMATCH N=%d meangap: cs=%.17g jsonl=%.17g" % (N, a, b))
        # Thm 4 (gate C) on every census row
        n, m, S, W = int(cs["n"]), int(cs["m"]), int(cs["S"]), int(cs["W"])
        if ((2 * n - 5 * m >= 0) != (5 * S + 3 * n + 5 * W >= 0)) or \
           ((5 * m - n >= 0) != (n - 5 * S - 5 * W >= 0)):
            bad_rows += 1
            print("  THM4 MISMATCH N=%d" % N)
    missing = [N for N in jsonl if N not in cs_rows]
    print("  cs rows=%d jsonl rows=%d both=%d (2p rows=%d) missing_in_cs=%d bad=%d"
          % (ncs, njs, nboth, n2p, len(missing), bad_rows))
    if missing[:5]:
        print("  missing sample:", missing[:5])
    total_bad += bad_rows

    # ---- gate 3: 2000 Ns in [1e7, 1e7+4000) vs Python
    print("=== [1e7, 1e7+4000) vs Python ===")
    cs_rows = parse_rows(DESKCSV_1E7, 15,
                         ["n", "m", "mv", "C", "S", "B", "T1", "T0", "D0",
                          "ties", "W", "D", "maxgap", "meangap"])
    isp2 = hpe.sieve(10004000)
    P2 = np.nonzero(isp2[3::2])[0] * 2 + 3
    bad3, done = 0, 0
    for N in sorted(cs_rows):
        py = desk_row_py(N, isp2, P2)
        if py is None:
            print("  N=%d: py None" % N); continue
        bad3 += compare_row(cs_rows[N], py, "N=%d" % N)
        done += 1
    print("  compared=%d bad=%d" % (done, bad3))
    total_bad += bad3

    print()
    print("TOTAL MISMATCHES: %d" % total_bad)
    print("VERDICT:", "OK" if total_bad == 0 else "FAIL")

if __name__ == "__main__":
    main()
