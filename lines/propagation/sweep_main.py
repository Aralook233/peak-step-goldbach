# -*- coding: utf-8 -*-
"""
sweep_main.py -- exhaustive propagation attack.

Part A (small full): unfiltered palindromic sweeps -> failure mechanisms,
    cert primes, and the hypothesis test at the witness's own n=31.
Part B (constrained): mod-3-confined palindromes -> engine verdicts ->
    propagation tests restricted to locally admissible lists.
Part C (supplementary): real-G(N) census, randomized scan with admissibility
    filter, witness-family scan.
"""
import sys, itertools, json, time, random
sys.path.insert(0, r'F:\GoldBach\hpe_work\propagation')
from attack import (step_analysis, conds, all_conds, analyse, gen_pal_mod3,
                    gen_pal_full, WITNESS, witness_block, block_list,
                    admissible_offsets, fast_is_prime)
from core import offsets_from_gaps

MOD3 = [0, 1, 2]


def mod3_fast(g):
    """Rigorous mod-3 shortcut. Returns ('IMPOSSIBLE', (3, classes)) or None."""
    s = 0
    cls = {}
    for i, x in enumerate(g):
        s += x
        cls.setdefault(s % 3, []).append(s)
    if len(cls) < 3:
        return None
    c0 = cls.get(0, [])
    if len(c0) >= 2:
        return ('IMPOSSIBLE', (3, cls))
    # c0 == [0]: only mod-3 escape is pin r=3 (a_1 = 3), all elements prime
    offs = c0 + cls.get(1, []) + cls.get(2, [])
    if not all(fast_is_prime(3 + x) for x in offs):
        return ('IMPOSSIBLE', (3, cls))
    return None  # engine decides PINNED vs killed by other primes


def patterns(g):
    """Local pattern flags used for failure-mechanism classification."""
    d22 = any(g[i] == 2 and g[i + 1] == 2 for i in range(len(g) - 1))
    d44 = any(g[i] == 4 and g[i + 1] == 4 for i in range(len(g) - 1))
    d242 = any(tuple(g[i:i + 3]) == (2, 4, 2) for i in range(len(g) - 2))
    d262 = any(tuple(g[i:i + 3]) == (2, 6, 2) for i in range(len(g) - 2))
    d464 = any(tuple(g[i:i + 3]) == (4, 6, 4) for i in range(len(g) - 2))
    return dict(d22=d22, d44=d44, d242=d242, d262=d262, d464=d464)


def verdict_of(g):
    offs = offsets_from_gaps(list(g))
    an = admissible_offsets(offs)
    return an


# ================================================================ Part A

def partA_full(nlist_alphabet):
    """Full palindromic enumeration (no pruning). Returns tallies + examples."""
    out = {}
    for (n, alpha) in nlist_alphabet:
        L = n - 1
        t0 = time.time()
        tot = 0
        by_verdict = {'ADMISSIBLE': 0, 'PINNED': 0, 'IMPOSSIBLE': 0}
        cert_q = {}
        valid0 = 0
        valid0_by_v = {'ADMISSIBLE': 0, 'PINNED': 0, 'IMPOSSIBLE': 0}
        valid0_bad1 = []          # round-0-valid, round-1-invalid (examples)
        valid0_bad1_by_v = {'ADMISSIBLE': 0, 'PINNED': 0, 'IMPOSSIBLE': 0}
        bad1_breakdown = {k: 0 for k in ('U', 'L', 'Sup', 'Slo', 'npos')}
        certq_valid0 = {}
        pat_valid0 = {}
        for g in gen_pal_full(alpha, L):
            tot += 1
            st = step_analysis(g)
            c0 = conds(st)
            # verdict
            m3 = mod3_fast(g)
            if m3 is not None:
                ver, cert = m3
            else:
                an = verdict_of(g)
                ver = an['verdict']
                cert = an['cert']
            by_verdict[ver] += 1
            if ver == 'IMPOSSIBLE':
                q = cert[0] if cert else None
                cert_q[q] = cert_q.get(q, 0) + 1
            if all_conds(st):
                valid0 += 1
                valid0_by_v[ver] += 1
                if ver == 'IMPOSSIBLE':
                    q = cert[0] if cert else None
                    certq_valid0[q] = certq_valid0.get(q, 0) + 1
                p = patterns(g)
                for k, v in p.items():
                    if v:
                        pat_valid0[k] = pat_valid0.get(k, 0) + 1
                st1 = step_analysis(st['new_gaps'])
                c1 = conds(st1)
                if not all_conds(st1):
                    valid0_bad1_by_v[ver] += 1
                    for k in ('U', 'L', 'Sup', 'Slo', 'npos'):
                        if not c1[k]:
                            bad1_breakdown[k] += 1
                    if len(valid0_bad1) < 8:
                        valid0_bad1.append(dict(g=list(g), ver=ver, cert=cert,
                                                c0=c0, c1=c1))
        out[(n, tuple(alpha))] = dict(
            n=n, alpha=list(alpha), total=tot, by_verdict=by_verdict, cert_q=cert_q,
            valid0=valid0, valid0_by_v=valid0_by_v, bad1_by_v=valid0_bad1_by_v,
            bad1_breakdown=bad1_breakdown, certq_valid0=certq_valid0,
            pat_valid0=pat_valid0, examples=valid0_bad1, secs=round(time.time() - t0, 1))
        print(json.dumps({k: v for k, v in out[(n, tuple(alpha))].items()
                          if k != 'examples'}, default=str), flush=True)
    return out


# ================================================================ Part B

def partB_constrained(nlist_alphabet):
    """mod-3-confined palindromes -> engine -> propagation tests on admissible."""
    out = {}
    for (n, alpha) in nlist_alphabet:
        L = n - 1
        t0 = time.time()
        leaves = 0
        tot = 0
        by_verdict = {'ADMISSIBLE': 0, 'PINNED': 0, 'IMPOSSIBLE': 0}
        cert_q = {}
        valid0_U = 0            # U only
        valid0_UL = 0           # U and L
        valid0_full = 0         # all four + npos
        bad = {}                # per-antecedent -> per-consequent fail counts
        for key in ('U', 'L', 'Sup', 'Slo', 'UL'):
            bad[key] = {'U1': 0, 'L1': 0, 'Sup1': 0, 'Slo1': 0, 'any': 0}
        examples = []
        w_lists = []            # admissible lists with b' >= 1 (merged W-shapes)
        for g in gen_pal_mod3(alpha, L):
            leaves += 1
            an = verdict_of(g)
            ver = an['verdict']
            tot += 1
            by_verdict[ver] += 1
            if ver == 'IMPOSSIBLE':
                q = an['cert'][0] if an['cert'] else None
                cert_q[q] = cert_q.get(q, 0) + 1
                continue
            st = step_analysis(g)
            st1 = step_analysis(st['new_gaps'])
            c0 = conds(st)
            c1 = conds(st1)
            if st1['b'] >= 1:
                w_lists.append(dict(g=list(g), ver=ver, st1=dict(n=st1['n'], m=st1['m'], b=st1['b'], E=st1['E']),
                                    new_gaps=st['new_gaps']))
            ants = {'U': c0['U'], 'L': c0['L'], 'Sup': c0['Sup'], 'Slo': c0['Slo']}
            if c0['U']:
                valid0_U += 1
            if c0['U'] and c0['L']:
                valid0_UL += 1
                for k in ('U1', 'L1'):
                    if not c1[k[0]]:
                        bad['UL'][k] = bad['UL'].setdefault(k, 0) + 1
                if (not c1['U']) or (not c1['L']):
                    bad['UL']['any'] += 1
            if all_conds(st):
                valid0_full += 1
            for k in ('U', 'L', 'Sup', 'Slo'):
                if ants[k]:
                    conv = {'U1': 'U', 'L1': 'L', 'Sup1': 'Sup', 'Slo1': 'Slo'}
                    f = [kk for kk in ('U1', 'L1', 'Sup1', 'Slo1')
                         if not c1[conv[kk]]]
                    if f:
                        bad[k]['any'] += 1
                        for kk in f:
                            bad[k][kk] += 1
                        if len(examples) < 6:
                            examples.append(dict(g=list(g), ver=ver, ante=k,
                                                 c0=c0, c1=c1,
                                                 new_gaps=st['new_gaps']))
        out[(n, tuple(alpha))] = dict(n=n, alpha=list(alpha), leaves=leaves,
                                      by_verdict=by_verdict, cert_q=cert_q,
                                      valid0_U=valid0_U, valid0_UL=valid0_UL,
                                      valid0_full=valid0_full, bad=bad,
                                      n_w=len(w_lists), w_examples=w_lists[:6],
                                      examples=examples, secs=round(time.time() - t0, 1))
        print(json.dumps({k: v for k, v in out[(n, tuple(alpha))].items()
                          if k not in ('examples', 'w_examples')}, default=str), flush=True)
    return out


# ================================================================ Part C

def partC_census(Nmax=20000):
    from core import goldbach_full, sieve_upto
    isp = sieve_upto(Nmax)
    rows = []
    worst = dict(U1=0, L1=0, Sup1=0, Slo1=0)
    for N in range(4, Nmax, 2):
        G = goldbach_full(N, isp)
        if len(G) < 4:
            continue
        g = [G[i + 1] - G[i] for i in range(len(G) - 1)]
        st = step_analysis(g)
        st1 = step_analysis(st['new_gaps'])
        c0 = conds(st)
        c1 = conds(st1)
        marg = dict(U1=15 * st1['b'] - st1['n'], L1=5 * st1['E'] + 30 - st1['n'],
                    Sup1=5 * st1['m'] - 2 * st1['n'], Slo1=st1['n'] - 5 * st1['m'])
        for k in worst:
            worst[k] = max(worst[k], marg[k])
        if not all_conds(st1) and all_conds(st):
            rows.append((N, len(G), st['m'], st1['n'], st1['m'], st1['b'], st1['E'], c1))
    return dict(worst=worst, n_violations_t1=len(rows), rows=rows[:12])


def partC_random(seed=20261220, trials=200000):
    random.seed(seed)
    found = 0
    bad_admissible = 0
    bad_impossible = 0
    ex = []
    for _ in range(trials):
        L = random.randint(10, 40)
        gg = [random.choice([2, 4, 6, 8, 10]) for _ in range(L)]
        st = step_analysis(gg)
        if not all_conds(st):
            continue
        st1 = step_analysis(st['new_gaps'])
        if all_conds(st1):
            continue
        found += 1
        m3 = mod3_fast(gg)
        if m3 is None:
            an = verdict_of(gg)
            ver = an['verdict']
        else:
            ver = 'IMPOSSIBLE'
        if ver == 'IMPOSSIBLE':
            bad_impossible += 1
        else:
            bad_admissible += 1
            if len(ex) < 6:
                ex.append(dict(g=gg, ver=ver, c1=conds(st1)))
    return dict(trials=trials, round0valid_bad1=found,
                bad_admissible=bad_admissible, bad_impossible=bad_impossible,
                admissible_examples=ex)


def partC_witness_family():
    rows = []
    # palindromic [2,h,2]-block lists with alternating h1,h2 and general h-list
    for h1 in range(4, 26, 2):
        for h2 in range(4, 26, 2):
            for reps in (3, 4, 5):
                g = witness_block(h1, h2, reps)
                if len(g) % 2 == 0:      # palindrome needs even #groups or a mirror tail
                    pass
                an = verdict_of(g)
                st = step_analysis(g)
                st1 = step_analysis(st['new_gaps'])
                rows.append(dict(g=list(g), ver=an['verdict'],
                                 cert=(an['cert'][0] if an['cert'] else None),
                                 c0=conds(st), c1=conds(st1)))
    return rows


if __name__ == '__main__':
    which = sys.argv[1] if len(sys.argv) > 1 else 'A'
    if which == 'A':
        cfg = [((n, (2, 4, 6, 8, 10))) for n in (11, 13, 15, 17, 19)] + \
              [((n, (2, 4, 6))) for n in (21, 23, 25, 27)] + \
              [((31, (2, 4, 6))), ((31, (2, 4)))]
        res = partA_full(cfg)
        json.dump(res, open(r'F:\GoldBach\hpe_work\propagation\partA.json', 'w'), indent=1, default=str)
    elif which == 'B':
        cfg = [((n, (2, 4, 6, 8, 10))) for n in (21, 25, 29, 31, 33)] + \
              [((n, (2, 4, 6))) for n in (35, 37, 39)] + \
              [((n, (2, 4))) for n in (41, 45, 47)]
        res = partB_constrained(cfg)
        json.dump(res, open(r'F:\GoldBach\hpe_work\propagation\partB.json', 'w'), indent=1, default=str)
    elif which == 'C':
        res = dict(census=partC_census(), rnd=partC_random(),
                   family=partC_witness_family())
        json.dump(res, open(r'F:\GoldBach\hpe_work\propagation\partC.json', 'w'), indent=1, default=str)
        print(json.dumps({k: v for k, v in res.items() if k != 'family'}, default=str)[:3000])
    elif which == 'Cfast':
        res = dict(census=partC_census(6000), rnd=partC_random(trials=40000))
        json.dump(res, open(r'F:\GoldBach\hpe_work\propagation\partCfast.json', 'w'), indent=1, default=str)
        print(json.dumps(res, default=str)[:3000])
