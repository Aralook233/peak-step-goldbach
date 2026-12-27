# -*- coding: utf-8 -*-
"""Generate explicit-witness proofs of `coversVmod q (r : ZMod q)` for large primes.

For each target residue t, find the first family (up/down/mirup/mirdown) and index
that hits t, and emit a `decide`-discharged line.  The dispatch is
`intro t; rw [← ZMod.natCast_zmod_val t]; interval_cases t.val <;> ...`.
"""
import sys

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
        assert found is not None, f"no witness for t={t} q={q} r={r}"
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

def gen_lemma(r, q):
    ls = witness_lines(r, q)
    body = "\n".join(ls)
    return f"""lemma coversVmod_{q}_{r} : coversVmod {q} ({r} : ZMod {q}) := by
  intro t
  rw [← ZMod.natCast_zmod_val t]
  have htval : t.val < {q} := ZMod.val_lt t
  interval_cases t.val
{body}
"""

if __name__ == '__main__':
    # generate for the three large primes
    for (r, q) in [(39, 191), (93, 211), (522, 887)]:
        print(gen_lemma(r, q))
