# Check whether the U/L conditions propagate under the peak step (fast version).
# Definitions transcribed exactly from PeakReductions.lean.
def step_analysis(g):
    L = len(g)
    n = L + 1
    peaks = [p + 1 for p in range(L - 2) if g[p] < g[p + 1] and g[p + 2] < g[p + 1]]
    m = len(peaks)
    b = sum(1 for i in range(m - 1) if peaks[i + 1] == peaks[i] + 2)
    is_peak = [False] * L
    for p in peaks:
        is_peak[p] = True
    E = 0; R = 0; lam = 0; run = 0
    for i in range(1, L - 1):
        if is_peak[i]:
            if run > 0:
                R += 1
                if run >= 3: E += run - 3
                else: lam += 3 - run
                run = 0
        else:
            run += 1
    if run > 0:
        R += 1
        if run >= 3: E += run - 3
        else: lam += 3 - run
    new_gaps = [sum(g[peaks[i]:peaks[i + 1]]) for i in range(m - 1)]
    return dict(n=n, m=m, b=b, E=E, R=R, lam=lam, new_gaps=new_gaps)

def conditions(st):
    n, b, E, m = st['n'], st['b'], st['E'], st['m']
    return (n > 0) and (15 * b <= n) and (5 * E + 30 <= n) and (n <= 5 * m) and (5 * m <= 2 * n)

def show(tag, g):
    st = step_analysis(g)
    st1 = step_analysis(st['new_gaps'])
    print(f"{tag}: n={st['n']} m={st['m']} b={st['b']} E={st['E']} | U={15*st['b']<=st['n']} L={5*st['E']+30<=st['n']} n<=5m={st['n']<=5*st['m']} 5m<=2n={5*st['m']<=2*st['n']} -> round0_ok={conditions(st)}")
    print(f"    new gaps: {st['new_gaps']}")
    print(f"    round1: n={st1['n']} m={st1['m']} b={st1['b']} E={st1['E']} | U={15*st1['b']<=st1['n']} L={5*st1['E']+30<=st1['n']} -> round1_ok={conditions(st1)}")

# hand-built witness
H = [4, 12, 4, 12, 4, 12, 4, 4, 4, 4]
g = []
for h in H:
    g += [2, h, 2]
show("witness", g)

# random search over longer lists (alphabet {2,4,6,8,10}, length 10..40)
import random
random.seed(20261220)
found = 0
for trial in range(200000):
    L = random.randint(10, 40)
    gg = [random.choice([2, 4, 6, 8, 10]) for _ in range(L)]
    st = step_analysis(gg)
    if conditions(st):
        st1 = step_analysis(st['new_gaps'])
        if not conditions(st1):
            found += 1
            if found <= 5:
                show(f"RANDOM FAIL #{found}", gg)
print("random fails:", found, "/ 200000 trials (only counting trials where round0 conditions hold)")
