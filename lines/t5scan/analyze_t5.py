# analyze_t5.py -- margin scaling analysis for L-goldbach-hpe18v-peaks T=5 scans.
# Reads <prefix>.bins.txt files produced by t5scan.exe (t=4 bin table) and
# prints per-bin minima, mean |S_4|, and log-log scaling fits of the margins.
import sys, math, glob, os
import numpy as np

def read_bins(path):
    rows = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            p = line.split()
            rows.append(dict(
                bin=int(p[0]), count=int(p[1]), sumS=float(p[2]),
                minUp=int(p[3]), aUpN=int(p[4]), aUpn=int(p[5]), aUpm=int(p[6]),
                minLo=int(p[7]), aLoN=int(p[8]), aLon=int(p[9]), aLom=int(p[10]),
                minUpN=int(p[11]), aUpNN=int(p[12]), aUpNn=int(p[13]), aUpNm=int(p[14]),
                minLoN=int(p[15]), aLoNN=int(p[16]), aLoNn=int(p[17]), aLoNm=int(p[18]),
                maxRat=int(p[19]), aRatN=int(p[20]), aRatn=int(p[21]), aRatm=int(p[22]),
            ))
    return rows

def main(paths):
    for path in paths:
        rows = read_bins(path)
        if not rows:
            print(f"{path}: empty"); continue
        print("=" * 100)
        print(path)
        hdr = ("bin       count      meanS4   minUp      @N          minLo      @N          "
               "minUp/n     @N          minLo/n     @N          maxRat     @N")
        print(hdr)
        for r in rows:
            if r["bin"] >= 1:  # bitlen bins: bin = bitlen-24
                Nlo, Nhi = 2**(r["bin"]+23), 2**(r["bin"]+24)
                nb = f"2^{r['bin']+23}"
            else:
                nb = str(r["bin"])
            print("{:>4} {:>10} {:>10.1f} {:>10} {:>10} {:>10} {:>10} {:>10.4f} {:>10} {:>10.4f} {:>10} {:>10.6f} {:>10}".format(
                nb, r["count"], r["sumS"]/r["count"] if r["count"] else 0,
                r["minUp"], r["aUpN"], r["minLo"], r["aLoN"],
                r["minUpN"]/1e9, r["aUpNN"], r["minLoN"]/1e9, r["aLoNN"],
                r["maxRat"]/1e9, r["aRatN"]))
        print()
        # scaling fits for bitlen-binned tables (bin = bitlen-24, values 1..8)
        big = [r for r in rows if 1 <= r["bin"] <= 8 and r["count"] > 0]
        if len(big) >= 3:
            xs = np.array([r["aUpN"] for r in big], dtype=float)   # argmin N for minUp
            ys = np.array([r["minUp"] for r in big], dtype=float)
            c = np.polyfit(np.log(xs), np.log(ys), 1)
            print(f"fit log(minUp) vs log N: slope={c[0]:.3f} intercept={c[1]:.2f}  (minUp ~ N^{c[0]:.3f})")
            xs2 = np.array([r["aLoN"] for r in big], dtype=float)
            ys2 = np.array([r["minLo"] for r in big], dtype=float)
            c2 = np.polyfit(np.log(xs2), np.log(ys2), 1)
            print(f"fit log(minLo) vs log N: slope={c2[0]:.3f} intercept={c2[1]:.2f}  (minLo ~ N^{c2[0]:.3f})")
            # normalized margins vs log N
            un = np.array([r["minUpN"]/1e9 for r in big], dtype=float)
            ln = np.array([r["minLoN"]/1e9 for r in big], dtype=float)
            cu = np.polyfit(np.log(xs), un, 1)
            cl = np.polyfit(np.log(xs2), ln, 1)
            print(f"fit minUp/n vs log N: slope={cu[0]:.4f}  minLo/n slope={cl[0]:.4f} (normalized margins)")
            # mean |S_4| scaling
            ms = np.array([r["sumS"]/r["count"] for r in big], dtype=float)
            nb = np.array([(2**(r["bin"]+23) + 2**(r["bin"]+24))/2 for r in big], dtype=float)
            cm = np.polyfit(np.log(nb), np.log(ms), 1)
            print(f"fit log(mean|S_4|) vs log N: slope={cm[0]:.3f}  (expect ~1 with log^2 corrections)")
        print()

if __name__ == "__main__":
    main(sys.argv[1:] or sorted(glob.glob("t5_*.bins.txt")))
