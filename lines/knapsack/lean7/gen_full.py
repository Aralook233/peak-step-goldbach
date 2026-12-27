# -*- coding: utf-8 -*-
"""Generate the split InR2 proof:
  InR2Common.lean   — CqSet20, coveredByWitness20, covers_of_mem, 90 coverWitness, 20 bridges
  InR2Chunk_<lo>_<hi>.lean (40 files) — one decide chunk each
  InR2Assembly.lean — imports chunks, InR2_full + InR2_full_coversV
"""
from collections import defaultdict

PRIMES = [3,5,7,11,13,17,19,23,29,31,37,41,43,47,59,61,71,191,211,887]
LARGE = {191, 211, 887}

def read_witness_table(path):
    d = {}
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            a, q = map(int, line.split())
            d[a] = q
    return d

def families(r, q):
    up = {}; down = {}; mirup = {}; mirdown = {}
    for k in range(q):
        up[k] = (k*(k+1)) % q
    for d in range(q):
        down[d] = ((r+1)*(r+2) + d*(2*r+1-d)) % q
    S = 4*(r+1)*(r+1)-2
    for k in range(q):
        mirup[k] = (S - k*(k+1)) % q
    for d in range(q):
        mirdown[d] = (S - ((r+1)*(r+2) + d*(2*r+1-d))) % q
    return up, down, mirup, mirdown

def witness_lines(r, q):
    up, down, mirup, mirdown = families(r, q)
    lines = []
    for t in range(q):
        found = None
        for name, fam in [('up', up), ('down', down), ('mirup', mirup), ('mirdown', mirdown)]:
            for idx in range(q):
                if fam[idx] == t:
                    found = (name, idx); break
            if found: break
        assert found is not None, f"no witness t={t} q={q} r={r}"
        name, idx = found
        if name == 'up':
            lines.append(f"  · left; refine ⟨⟨{idx}, by decide⟩, by decide⟩")
        elif name == 'down':
            lines.append(f"  · right; left; refine ⟨⟨{idx}, by decide⟩, by decide⟩")
        elif name == 'mirup':
            lines.append(f"  · right; right; left; refine ⟨⟨{idx}, by decide⟩, by decide⟩")
        else:
            lines.append(f"  · right; right; right; refine ⟨⟨{idx}, by decide⟩, by decide⟩")
    return lines

def gen_cover_witness_decide(r, q):
    return (f"lemma coverWitness_{q}_{r} : coversVmod {q} ({r} : ZMod {q}) := by\n"
            f"  decide\n")

def gen_cover_witness_explicit(r, q):
    body = "\n".join(witness_lines(r, q))
    return (f"lemma coverWitness_{q}_{r} : coversVmod {q} ({r} : ZMod {q}) := by\n"
            f"  intro t\n"
            f"  rw [← ZMod.natCast_zmod_val t]\n"
            f"  have htval : t.val < {q} := ZMod.val_lt t\n"
            f"  interval_cases t.val\n"
            f"{body}\n")

def write(path, text):
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)
    return f"{path}: {len(text)} chars, {text.count(chr(10))} lines"

def main():
    d = read_witness_table(r'F:\GoldBach\hpe_work\knapsack\lean7\witness_table.txt')
    Uq = defaultdict(set)
    for a, q in d.items():
        Uq[q].add(a % q)

    # ---------------- Common ----------------
    out = []
    W = out.append
    W("import SymVReverse")
    W("")
    W("set_option autoImplicit false")
    W("")
    W("namespace KnapsackSymV")
    W("")
    W("set_option maxRecDepth 1000000")
    W("set_option maxHeartbeats 0")
    W("")
    W("/-! Used residue sets `CqSet20` (witness table), cover lemmas, bridges. -/")
    W("")
    W("def CqSet20 (q : ℕ) : Finset ℕ :=")
    W("  match q with")
    for q in PRIMES:
        res = sorted(Uq[q])
        lit = ", ".join(map(str, res))
        W(f"  | {q} => {{{lit}}}")
    W("  | _ => ∅")
    W("")
    W("abbrev coveredByWitness20 (a : ℕ) : Prop :=")
    for i, q in enumerate(PRIMES):
        sep = " ∨" if i < len(PRIMES) - 1 else ""
        W(f"  a % {q} ∈ CqSet20 {q}{sep}")
    W("")
    W("lemma covers_of_mem (a q r : ℕ) (hr : r < q) (h : a % q = r)")
    W("    (hcov : coversVmod q (r : ZMod q)) : coversVmod q (a : ZMod q) := by")
    W("  have ha : (a : ZMod q) = (r : ZMod q) := by")
    W("    rw [ZMod.natCast_eq_natCast_iff']")
    W("    simpa [Nat.mod_eq_of_lt hr] using h")
    W("  rwa [ha]")
    W("")
    for q in PRIMES:
        for r in sorted(Uq[q]):
            if q in LARGE:
                W(gen_cover_witness_explicit(r, q))
            else:
                W(gen_cover_witness_decide(r, q))
            W("")
    for q in PRIMES:
        res = sorted(Uq[q])
        k = len(res)
        W(f"lemma covers_of_mem_{q} (a : ℕ) (h : a % {q} ∈ CqSet20 {q}) :")
        W(f"    coversVmod {q} (a : ZMod {q}) := by")
        W(f"  have hcases : {' ∨ '.join(f'a % {q} = {r}' for r in res)} := by")
        W(f"    simpa [CqSet20] using h")
        if k == 1:
            W(f"  exact covers_of_mem a {q} {res[0]} (by decide) hcases coverWitness_{q}_{res[0]}")
        else:
            W("  rcases hcases with " + " | ".join(f"h{i}" for i in range(k)))
            for i, r in enumerate(res):
                W(f"  · exact covers_of_mem a {q} {r} (by decide) h{i} coverWitness_{q}_{r}")
        W("")
    W("end KnapsackSymV")
    W("")
    print(write(r'F:\GoldBach\hpe_work\knapsack\lean7\InR2Common.lean', "\n".join(out)))

    # ---------------- Chunks ----------------
    chunks = []
    for i in range(40):
        lo = 2 + 500 * i
        hi = 1 + 500 * (i + 1)
        chunks.append((lo, hi))
    for (lo, hi) in chunks:
        text = (f"import InR2Common\n\n"
                f"set_option autoImplicit false\n\n"
                f"namespace KnapsackSymV\n\n"
                f"set_option maxRecDepth 1000000\n"
                f"set_option maxHeartbeats 0\n\n"
                f"theorem InR2_chunk_{lo}_{hi}_decide :\n"
                f"    (∀ a : Fin 500, ¬ inR2 ({lo} + a.val) → coveredByWitness20 ({lo} + a.val)) := by\n"
                f"  decide\n\n"
                f"theorem InR2_chunk_{lo}_{hi} (a : ℕ) (hlo : {lo} ≤ a) (hhi : a ≤ {hi}) (hnot : ¬ inR2 a) :\n"
                f"    coveredByWitness20 a := by\n"
                f"  have hsub : a - {lo} < 500 := by omega\n"
                f"  have hsum : {lo} + (a - {lo}) = a := by omega\n"
                f"  have hnot' : ¬ inR2 ({lo} + (a - {lo})) := by\n"
                f"    simpa [hsum] using hnot\n"
                f"  have hcov : coveredByWitness20 ({lo} + (a - {lo})) :=\n"
                f"    InR2_chunk_{lo}_{hi}_decide ⟨a - {lo}, hsub⟩ hnot'\n"
                f"  simpa [hsum] using hcov\n\n"
                f"end KnapsackSymV\n")
        print(write(rf'F:\GoldBach\hpe_work\knapsack\lean7\InR2Chunk_{lo}_{hi}.lean', text))

    # ---------------- Assembly ----------------
    out = []
    W = out.append
    W("import SymVReverse")
    W("")
    for (lo, hi) in chunks:
        W(f"import InR2Chunk_{lo}_{hi}")
    W("")
    W("set_option autoImplicit false")
    W("")
    W("namespace KnapsackSymV")
    W("")
    W("/-- **(C) InR2, full range.** -/")
    W("theorem InR2_full (a : ℕ) (ha2 : 2 ≤ a) (ha : a ≤ 20000) (hnot : ¬ inR2 a) :")
    W("    ∃ q : ℕ, q ≤ 887 ∧ Nat.Prime q ∧ coversVmod q (a : ZMod q) := by")
    W("  have ha' : a < 20001 := by omega")
    W("  have hcov : coveredByWitness20 a := by")
    for i, (lo, hi) in enumerate(chunks):
        indent = "    " + "  " * i
        hlo_arg = "ha2" if i == 0 else f"g{i-1}"
        W(f"{indent}by_cases h{i} : a ≤ {hi}")
        W(f"{indent}· exact InR2_chunk_{lo}_{hi} a {hlo_arg} h{i} hnot")
        if i < len(chunks) - 1:
            nxt_lo = chunks[i+1][0]
            W(f"{indent}· have g{i} : {nxt_lo} ≤ a := by omega")
        else:
            W(f"{indent}· have : a ≤ {hi} := by omega")
            W(f"{indent}  exfalso; omega")
    W("  rcases hcov with " + " | ".join(f"h{q}" for q in PRIMES))
    for q in PRIMES:
        W(f"  · exact ⟨{q}, by norm_num, by norm_num, covers_of_mem_{q} a h{q}⟩")
    W("")
    W("/-- **(C, actual level).** -/")
    W("theorem InR2_full_coversV (a : ℕ) (ha888 : 888 ≤ a) (ha : a ≤ 20000) (hnot : ¬ inR2 a) :")
    W("    ∃ q : ℕ, q ≤ 887 ∧ Nat.Prime q ∧ coversV a q := by")
    W("  rcases InR2_full a (by omega) ha hnot with ⟨q, hqle, hqprime, hqcov⟩")
    W("  refine ⟨q, hqle, hqprime, ?_⟩")
    W("  have hqpos : 0 < q := Nat.Prime.pos hqprime")
    W("  have hqle_a : q + 1 ≤ a := by omega")
    W("  exact (coversV_iff_coversVmod a q hqle_a hqpos).2 hqcov")
    W("")
    W("end KnapsackSymV")
    W("")
    print(write(r'F:\GoldBach\hpe_work\knapsack\lean7\InR2Assembly.lean', "\n".join(out)))

if __name__ == '__main__':
    main()
