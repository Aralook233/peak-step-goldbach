# -*- coding: utf-8 -*-
"""
analyze_h23.py -- aggregate the h23scan outputs: H2.3 (E_N walls, margins) and
H2.4 (D vs (logN loglogN)^2 law, drift detection, C=8 survival) over
  exact: all even N in [1e7, 1e7+2^20)
  stride: every 131072nd even N in [1e7, 2^31)
  lcg1/lcg2: 2x2000 uniform LCG samples over [1e7, 2^31)
  special: 2^k, 2^k +- 2 (k=24..30), 2^31-2, 2^31-4
Emits summary tables + h23_analysis.json.
"""
import math, json, sys
import numpy as np

FILES = {
    "exact":   r"F:\GoldBach\hpe_work\h23scan\h23_exhaust_w1e7.rows.txt",
    "stride":  r"F:\GoldBach\hpe_work\h23scan\h23_big_stride.rows.txt",
    "lcg1":    r"F:\GoldBach\hpe_work\h23scan\h23_big_lcg1.rows.txt",
    "lcg2":    r"F:\GoldBach\hpe_work\h23scan\h23_big_lcg2.rows.txt",
    "special": r"F:\GoldBach\hpe_work\h23scan\h23_big_special.rows.txt",
}
OUT = r"F:\GoldBach\hpe_work\h23scan\h23_analysis.json"


def load(path):
    rows = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            p = line.split()
            rows.append(dict(
                N=int(p[0]), n=int(p[1]), m=int(p[2]), mv=int(p[3]), C=int(p[4]),
                S=int(p[5]), B=int(p[6]), T1=int(p[7]), T0=int(p[8]), D0=int(p[9]),
                ties=int(p[10]), W=int(p[11]), D=int(p[12]), maxgap=int(p[13]),
                meangap=float(p[14]), ENn=float(p[15]), Dll2=float(p[16]),
                Dl2=float(p[17]), slackU=int(p[18]), slackL=int(p[19])))
    return rows


def check_walls(rows, label):
    """Re-verify all wall conditions + Thm 4 from the row data (gate C replay)."""
    v = dict(deskU=0, deskL=0, H23U=0, H23L=0, Thm4=0)
    for r in rows:
        du, dl = 2 * r["n"] - 5 * r["m"], 5 * r["m"] - r["n"]
        sU, sL = 5 * r["S"] + 3 * r["n"] + 5 * r["W"], r["n"] - 5 * r["S"] - 5 * r["W"]
        if (du >= 0) != (sU >= 0) or (dl >= 0) != (sL >= 0):
            v["Thm4"] += 1
        if du < 0: v["deskU"] += 1
        if dl < 0: v["deskL"] += 1
        if sU < 0: v["H23U"] += 1
        if sL < 0: v["H23L"] += 1
    print("%-8s walls: %s" % (label, v))
    return v


def summarize(rows, label, octave=False):
    en = np.array([r["ENn"] for r in rows])
    su = np.array([r["slackU"] / r["n"] for r in rows])
    sl = np.array([r["slackL"] / r["n"] for r in rows])
    Dll2 = np.array([r["Dll2"] for r in rows])
    Dl2 = np.array([r["Dl2"] for r in rows])
    i = en.argmin(); j = en.argmax()
    ku = su.argmin(); kl = sl.argmin()
    kD = Dll2.argmax(); kD2 = Dl2.argmax()
    im = max(range(len(rows)), key=lambda t: rows[t]["D"])
    ig = max(range(len(rows)), key=lambda t: rows[t]["maxgap"])
    print("[%s] Ns=%d" % (label, len(rows)))
    print("  EN/n  min=%+.6f @N=%d   max=%+.6f @N=%d   mean=%+.6f  sd=%.6f  p01=%+.6f p99=%+.6f"
          % (en[i], rows[i]["N"], en[j], rows[j]["N"], en.mean(), en.std(),
             np.percentile(en, 1), np.percentile(en, 99)))
    print("  slackU/n min=%.6f @N=%d   slackL/n min=%.6f @N=%d   (window -4/15..+8/15)"
          % (su[ku], rows[ku]["N"], sl[kl], rows[kl]["N"]))
    print("  margins: U gap=%.6f (%.1fx inside) ;  L gap=%.6f (%.1fx inside)"
          % (0.2666666667 + en[i], 0.2666666667 / max(abs(en[i]), 1e-300),
             0.5333333333 - en[j], 0.5333333333 / max(en[j], 1e-300)))
    print("  D      max=%d @N=%d ; D/ln2N max=%.4f @N=%d ; Dll2 max=%.4f @N=%d (0.7 law; C=8)"
          % (rows[im]["D"], rows[im]["N"], Dl2[kD2], rows[kD2]["N"],
             Dll2[kD], rows[kD]["N"]))
    print("  Dll2   mean=%.4f median=%.4f sd=%.4f p90=%.4f p99=%.4f p999=%.4f"
          % (Dll2.mean(), np.median(Dll2), Dll2.std(),
             np.percentile(Dll2, 90), np.percentile(Dll2, 99),
             np.percentile(Dll2, 99.9)))
    print("  maxgap max=%d @N=%d ; maxgap/ln2N max=%.4f"
          % (rows[ig]["maxgap"], rows[ig]["N"],
             max(r["maxgap"] / math.log(r["N"]) ** 2 for r in rows)))
    if octave:
        print("  Dll2 slope vs lnN: %.3e per e-fold (drift)" %
              np.polyfit([math.log(r["N"]) for r in rows], Dll2, 1)[0])
    return dict(label=label, ns=len(rows),
                ENn_min=float(en[i]), ENn_min_N=rows[i]["N"],
                ENn_max=float(en[j]), ENn_max_N=rows[j]["N"],
                ENn_mean=float(en.mean()), ENn_sd=float(en.std()),
                ENn_p01=float(np.percentile(en, 1)), ENn_p99=float(np.percentile(en, 99)),
                slackU_n_min=float(su[ku]), slackU_n_min_N=rows[ku]["N"],
                slackL_n_min=float(sl[kl]), slackL_n_min_N=rows[kl]["N"],
                D_max=int(rows[im]["D"]), D_max_N=rows[im]["N"],
                Dl2_max=float(Dl2[kD2]), Dl2_max_N=rows[kD2]["N"],
                Dll2_max=float(Dll2[kD]), Dll2_max_N=rows[kD]["N"],
                Dll2_mean=float(Dll2.mean()), Dll2_median=float(np.median(Dll2)),
                maxgap_max=int(rows[ig]["maxgap"]), maxgap_max_N=rows[ig]["N"])


def octave_table(rows, label):
    bins = {}
    for r in rows:
        b = r["N"].bit_length() - 24
        bins.setdefault(b, []).append(r)
    print("[%s] octave table (bin = bitlen-24):" % label)
    out = {}
    for b in sorted(bins):
        rs = bins[b]
        en = np.array([r["ENn"] for r in rs])
        su = np.array([r["slackU"] / r["n"] for r in rs])
        sl = np.array([r["slackL"] / r["n"] for r in rs])
        Dll2 = np.array([r["Dll2"] for r in rs])
        Dl2 = np.array([r["Dl2"] for r in rs])
        i, j = en.argmin(), en.argmax()
        kD = Dll2.argmax()
        dmax = max(rs, key=lambda r: r["D"])
        # fluctuation scale: sd(E_N) / sqrt(n) per octave
        EN = np.array([r["S"] + (r["n"] - 3) / 3.0 for r in rs])
        n_arr = np.array([r["n"] for r in rs], dtype=float)
        flu = EN.std() / math.sqrt(n_arr.mean())
        print("  bin%d [2^%d,2^%d) Ns=%-6d meanENn=%+.6f min=%+.6f@%d max=%+.6f@%d "
              "minSlackU/n=%.6f minSlackL/n=%.6f maxD=%d maxDll2=%.4f@%d maxDl2=%.4f "
              "sd(EN)/sqrt(n)=%.3f"
              % (b, 24 + b, 25 + b, len(rs), en.mean(), en[i], rs[i]["N"],
                 en[j], rs[j]["N"], su.min(), sl.min(), dmax["D"],
                 Dll2[kD], rs[kD]["N"], Dl2.max(), flu))
        out[b] = dict(ns=len(rs), meanENn=float(en.mean()),
                      minENn=float(en[i]), minENn_N=rs[i]["N"],
                      maxENn=float(en[j]), maxENn_N=rs[j]["N"],
                      minSlackU_n=float(su.min()), minSlackL_n=float(sl.min()),
                      maxD=int(dmax["D"]), maxD_N=dmax["N"],
                      maxDll2=float(Dll2[kD]), maxDll2_N=rs[kD]["N"],
                      maxDl2=float(Dl2.max()), flu=float(flu))
    return out


def fits(rows, label, Nmin=1000000):
    rs = [r for r in rows if r["N"] >= Nmin]
    lnN = np.array([math.log(r["N"]) for r in rs])
    lnlnN = np.array([math.log(math.log(r["N"])) for r in rs])
    logD = np.array([math.log10(r["D"]) for r in rs])
    Dll2 = np.array([r["Dll2"] for r in rs])
    Dl2 = np.array([r["Dl2"] for r in rs])
    ll2 = lnlnN ** 2
    # log D = a + b log10(log N)   (law D = c (logN loglogN)^2 predicts b ~ 2)
    b1, a1 = np.polyfit(np.log10(lnN), logD, 1)
    # D/ln^2N = c * (lnlnN)^2 -> slope of Dl2 vs ll2
    b2, a2 = np.polyfit(ll2, Dl2, 1)
    # Dll2 drift vs lnN
    b3, a3 = np.polyfit(lnN, Dll2, 1)
    resid1 = logD - (a1 + b1 * np.log10(lnN))
    r2_1 = 1 - (resid1 ** 2).sum() / ((logD - logD.mean()) ** 2).sum()
    print("[%s] fits over N>=%d (n=%d):" % (label, Nmin, len(rs)))
    print("  log10 D = %.4f + %.4f * log10(log N)   (R2=%.4f ; 0.7-law predicts slope ~2)"
          % (a1, b1, r2_1))
    print("  D/ln2N = %.4f + %.4f * (lnlnN)^2   (0.7-law predicts slope ~0.7)"
          % (a2, b2))
    print("  Dll2 = %.4f + %.4e * lnN   (drift per e-fold of N)" % (a3, b3))
    return dict(a1=a1, b1=b1, r2_1=r2_1, a2=a2, b2=b2, a3=a3, b3=b3)


def special_table(rows):
    print("[special]")
    for r in sorted(rows, key=lambda r: r["N"]):
        print("  N=%-10d n=%-7d EN/n=%+.6f D=%-5d Dll2=%.4f Dl2=%.4f maxgap=%d"
              % (r["N"], r["n"], r["ENn"], r["D"], r["Dll2"], r["Dl2"], r["maxgap"]))


def main():
    data, walls, sums, octs = {}, {}, {}, {}
    for key, path in FILES.items():
        try:
            rows = load(path)
        except IOError as e:
            print("MISSING %s (%s) -- scan not finished?" % (path, e))
            continue
        data[key] = rows
        walls[key] = check_walls(rows, key)
        sums[key] = summarize(rows, key, octave=(key in ("stride", "lcg1", "lcg2")))
        if key in ("stride", "lcg1", "lcg2"):
            octs[key] = octave_table(rows, key)
        if key == "special":
            special_table(rows)
    big = data.get("stride", []) + data.get("lcg1", []) + data.get("lcg2", [])
    if big:
        fits(big, "big(stride+lcg)")
        summarize(big, "big-combined", octave=True)
        octave_table(big, "big-combined")
    with open(OUT, "w") as f:
        json.dump(dict(walls=walls, sums=sums, octs=octs), f, indent=1)
    print("saved", OUT)


if __name__ == "__main__":
    main()
