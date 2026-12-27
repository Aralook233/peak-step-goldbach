#!/usr/bin/env python3
# analyze_cotscan.py -- read cotscan.rows.txt and produce the 4*SDD wall verdict.
# Columns: N n m C S D q Amix Bprod X fourSDD fourSDDn ratio wallOK B T1 T0 D0 ties W maxgap
import sys, math

def main(path):
    rows = []
    with open(path) as f:
        for line in f:
            if line.startswith('#'):
                continue
            t = line.split()
            if len(t) < 14:
                continue
            N = int(t[0]); n = int(t[1]); m = int(t[2]); C = int(t[3]); S = int(t[4])
            D = int(t[5]); q = int(t[6]); Amix = int(t[7]); Bprod = int(t[8])
            X = float(t[9]); fourSDD = float(t[10]); fourSDDn = float(t[11])
            ratio = float(t[12]); wallOK = int(t[13])
            rows.append(dict(N=N, n=n, m=m, C=C, S=S, D=D, q=q, Amix=Amix, Bprod=Bprod,
                             X=X, fourSDD=fourSDD, fourSDDn=fourSDDn, ratio=ratio,
                             wallOK=wallOK, W=int(t[19]), maxgap=int(t[20])))

    print("total rows:", len(rows))
    viols = [r for r in rows if r['wallOK'] == 0]
    print("violations (4*SDD < -0.348 n):", len(viols))
    for v in viols:
        print("  VIOLATION N=%d n=%d 4SDD=%.6f 4SDDn=%.6f ratio=%.6f" %
              (v['N'], v['n'], v['fourSDD'], v['fourSDDn'], v['ratio']))

    # anchor check
    a = [r for r in rows if r['N'] == 1048576]
    if a:
        r = a[0]
        print("\nanchor 2^20: n=%d S=%d D=%d q=%d 4SDD=%.4f 4SDDn=%.6f ratio=%.6f" %
              (r['n'], r['S'], r['D'], r['q'], r['fourSDD'], r['fourSDDn'], r['ratio']))
        print("  (expect n=8478 S=-2931 D=930 q=1861 4SDD=-1990.93 4SDDn=-0.23483 ratio=0.6748)")

    # sign of 4SDD: should be negative throughout
    pos = [r for r in rows if r['fourSDD'] > 0]
    print("\n# N with 4SDD > 0:", len(pos), "(first few:", [(r['N'], round(r['fourSDDn'],4)) for r in pos[:5]], ")")

    # global stats
    mn = min(rows, key=lambda r: r['fourSDDn'])     # most negative
    mx = max(rows, key=lambda r: r['ratio'])        # tightest (largest ratio)
    print("\nmin 4SDDn  = %.6f @ N=%d (n=%d, D=%d)" % (mn['fourSDDn'], mn['N'], mn['n'], mn['D']))
    print("max ratio  = %.6f @ N=%d (n=%d, D=%d)  headroom=%.4fx" % (mx['ratio'], mx['N'], mx['n'], mx['D'], 1.0/mx['ratio']))
    print("   at that N: S/n=%.6f X/n=%.6f 4SDDn=%.6f" % (mx['S']/mx['n'], mx['X']/mx['n'], mx['fourSDDn']))

    # octave table (bit length of N)
    bins = {}
    for r in rows:
        b = r['N'].bit_length()
        bins.setdefault(b, []).append(r)

    print("\noctave table (bit length of N):")
    print("  bit  range         count  mean4SDDn  min4SDDn  meanRatio  maxRatio  minMargin  meanS_n")
    for b in sorted(bins):
        rs = bins[b]
        n_ = len(rs)
        mean4 = sum(r['fourSDDn'] for r in rs)/n_
        min4 = min(r['fourSDDn'] for r in rs)
        meanr = sum(r['ratio'] for r in rs)/n_
        maxr = max(r['ratio'] for r in rs)
        meanS = sum(r['S']/r['n'] for r in rs)/n_
        print("  %3d  [2^%d,2^%d) %6d  %+.5f  %+.5f  %.5f  %.5f  %7.3fx  %+.5f" %
              (b, b-1, b, n_, mean4, min4, meanr, maxr, 1.0/maxr, meanS))

    # trend: fit ratio vs log2(N) (linear), over ALL samples
    xs = [math.log2(r['N']) for r in rows]
    ys = [r['ratio'] for r in rows]
    xm = sum(xs)/len(xs); ym = sum(ys)/len(ys)
    sxy = sum((x-xm)*(y-ym) for x,y in zip(xs,ys))
    sxx = sum((x-xm)**2 for x in xs)
    slope = sxy/sxx
    inter = ym - slope*xm
    # correlation
    syy = sum((y-ym)**2 for y in ys)
    r2 = sxy*sxy/(sxx*syy) if sxx*syy > 0 else 0
    print("\nlinear fit ratio vs log2(N) [all %d samples]: slope=%+.6f per octave, R^2=%.4f" % (len(rows), slope, r2))
    print("  -> ratio at 2^16: %.5f ; at 2^20: %.5f ; at 2^31: %.5f (fit)" %
          (inter+16*slope, inter+20*slope, inter+31*slope))

    # trend of 4SDDn (should be decreasing / more negative)
    ys2 = [r['fourSDDn'] for r in rows]
    ym2 = sum(ys2)/len(ys2)
    sxy2 = sum((x-xm)*(y-ym2) for x,y in zip(xs,ys2))
    slope2 = sxy2/sxx
    inter2 = ym2 - slope2*xm
    syy2 = sum((y-ym2)**2 for y in ys2)
    r22 = sxy2*sxy2/(sxx*syy2) if sxx*syy2 > 0 else 0
    print("linear fit 4SDDn vs log2(N): slope=%+.6f per octave, R^2=%.4f" % (slope2, r22))
    print("  -> 4SDDn at 2^16: %+.5f ; 2^20: %+.5f ; 2^31: %+.5f (fit)" %
          (inter2+16*slope2, inter2+20*slope2, inter2+31*slope2))

    # fit X/n vs 1/(lnlnN)^2 to test the X/n -> 0 law
    print("\nX/n vs 1/(lnlnN)^2 (test X/n -> 0 law):")
    pts = []
    for r in rows:
        ln = math.log(r['N']); ll = math.log(ln)
        if ll <= 0: continue
        pts.append((1.0/(ll*ll), r['X']/r['n'], r['N']))
    pts.sort()
    # print a few octave means
    print("  bit   <X/n>   <1/(lnlnN)^2>")
    for b in sorted(bins):
        rs = bins[b]
        xs_ = [1.0/(math.log(math.log(r['N']))**2) for r in rs if math.log(math.log(r['N'])) > 0]
        ys_ = [r['X']/r['n'] for r in rs]
        if xs_:
            print("  %3d  %+.5f  %.5f" % (b, sum(ys_)/len(ys_), sum(xs_)/len(xs_)))

    # asymptotic projections
    print("\n=== ASYMPTOTIC PROJECTION ===")
    # S/n -> -1/3, X/n -> 0  =>  4SDD/n -> -1/3 = -0.3333 ; wall -0.348
    wall = -0.348
    asym = -1.0/3.0
    print("If S/n -> -1/3 and X/n -> 0:  4SDD/n -> %.6f" % asym)
    print("  wall = %.3f ; asymptotic headroom = %.4fx ; ratio -> %.5f" % (wall, wall/asym, abs(asym)/abs(wall)))
    # empirical: extrapolate 4SDDn to 1/(lnlnN)^2 -> 0 using the law 4SDDn = -1/3 + c/(lnlnN)^2 + ...
    print("\nExtrapolate 4SDDn = a + b/(lnlnN)^2  (a = lim 4SDDn):")
    xs3 = [1.0/(math.log(math.log(r['N']))**2) for r in rows if math.log(math.log(r['N'])) > 0]
    # need matching ys3
    rows3 = [r for r in rows if math.log(math.log(r['N'])) > 0]
    ys3 = [r['fourSDDn'] for r in rows3]
    xm3 = sum(xs3)/len(xs3); ym3 = sum(ys3)/len(ys3)
    sxy3 = sum((x-xm3)*(y-ym3) for x,y in zip(xs3,ys3)); sxx3 = sum((x-xm3)**2 for x in xs3)
    b3 = sxy3/sxx3; a3 = ym3 - b3*xm3
    syy3 = sum((y-ym3)**2 for y in ys3); r23 = sxy3*sxy3/(sxx3*syy3) if sxx3*syy3>0 else 0
    print("  a (lim 4SDDn) = %+.6f ; b = %+.5f ; R^2=%.4f" % (a3, b3, r23))
    print("  => projected headroom = %.4fx ; ratio -> %.5f" % (wall/a3, abs(a3)/abs(wall)))

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'cotscan.rows.txt')
