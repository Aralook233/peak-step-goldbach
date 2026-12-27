# AUDIT2 — final hostile audit of the L-goldbach-hpe18v-peaks chain

Auditor: `hpe-audit`. Scope: `FINAL_STATUS.md`, `MISSION.md`, the listed reports in
`prove_a`, `prove_c`, `glue`, `newtool` (incl. `hpe-epsilon`), `atg`, `template`,
`route1`, `knapsack`, `cover`, `padic`, `contract`, `lsr`, `positive`, `level3`,
`propagation`, `u24`, `t5scan`.  Writes were confined to `audit2`.

**Bottom line: the mathematics is open; no proof of the desk claim and no
counterexample is claimed or found.  The kernel layer is real (I rebuilt it), but
`FINAL_STATUS.md` still contains stale/false sentences and a scope overclaim, so
this is not a clean PASS.  No submission.**

---

## 1. Kernel-checked layer — independently rebuilt

I copied the four Lean sources into `audit2\lean_check` (hashes match the originals:
`PeakReduce.lean` 3E53D274…, `PeakReductions.lean` F620C26C…; glue/knapsack copies
are byte-identical), set the same LEAN_PATH (Lean 4.36.0 + the eight markel-lean
package build dirs), and recompiled with `-DautoImplicit=false
-DrelaxedAutoImplicit=false` and wrote fresh oleans in `audit2` only.

| module | my rc | my stdout lines | fresh axioms probe |
|---|---:|---:|---|
| `PeakReduce.lean` (prove_a) | **0** (287.8 s) | 0 | `AxPeakReduce.out`, rc=0 |
| `PeakReductions.lean` (prove_c) | **0** (22.6 s) | 0 | included in `AxAll.out`, rc=0 |
| `HpeGlue.lean` (glue) | **0** (14.9 s) | 0 | `AxAll.out`, rc=0 |
| `LowerWall.lean` (knapsack/lean) | **0** (13.3 s) | 0 | `AxAll.out`, rc=0 |

Every `#print axioms` in my probes reports only subsets of
`[propext, Classical.choice, Quot.sound]`; no `sorryAx`.  I probed the ten named
PeakReduce headline/complementary lemmas, the 12 main + all 9 `*_S` PeakReductions
theorems, the HpeGlue reduction and glue lemmas (incl. `step_eq_image`,
`step_card_eq`, `mOfGaps_eq_card_filter`, `sortedSeq_of_mem`, `getD_gapListAux`,
`gapListOf_nOf`, `gapListOf_getD`, `gapListOf_length`), and 11 main KnapsackLowerWall
theorems (incl. `runSpan_two_mul`, `runSpan_sqrt`, `runSpan_excess`,
`wallClosure_conditional`, `wallClosure`, `wallClosure_spanBudget`,
`wallClosure_sub`).  **`HpeGlue.hpe18vPeaks_of_HpeInput : HpeInput → hpeStatement`
is kernel-checked; `hpeStatement` is visibly the same formula as
`prepare_hpe.json`; `HpeInput` explicitly quantifies N₀, N, t and lists the three
per-iterate clauses.**  This is conditional only; it proves no hypothesis.

**On-disk record problems (must fix or annotate):**

* `prove_a\compile_rc.txt` contains **`1`**, `compile_out.txt` is an old error
  (line 433 omega), and `r7_3.out` is empty.  `PROVE_A_REPORT.md` line 9 and §7
  line ~141 still say "compile blocked"/"not kernel-checked", contradicting its
  own §2 ("DONE, rc=0").  My independent rebuild above confirms rc=0, but the
  on-disk rc record does **not** show it.
* `prove_c\compile_rc.txt` = 0 but `compile_out.txt` contains the old line-155
  type-mismatch error; README says "0 errors, 0 warnings".  My rebuild gives rc=0
  with zero output, so the claim is true but the output record is stale.
* `glue\compile_rc.txt`=0, `final_out.txt` empty, `axioms_out.txt` good: consistent.
  (`glue\README` claim that `step_eq_image` is kernel-checked is true; it is simply
  not in the saved axioms file — I checked it separately.)
* `knapsack\lean\compile_rc.txt`="0,0", compile_out empty, axioms_out good:
  consistent with my rebuild.  `knapsack\lean2\README.md` however claims
  "run_compile.ps1: rc=0, zero warnings" and an `axioms_out`; on disk
  `knapsack\lean2\compile_rc.txt`=**1**, `compile_out.txt` (21 KB) is full of
  `failed to synthesize Decidable`/`unsolved goals` errors, and there is **no**
  `axioms_out.txt`.  `L2Cong.lean` is not kernel-checked.
* FINAL_STATUS itself (pre-knapsack-lean timestamp) does not mention `lean2`; it
  conservatively says L1/L2 unproven.  MISSION line 46 ("L1 run-span 已在
  knapsack\lean\LowerWall.lean 完全证明") is stronger than the actual Lean file:
  LowerWall proves the tie-free, peak-free even-run span law and
  `HLwall → wallClosure`, with `HLwall` as a hypothesis; it does not prove the
  local-admissibility/ties L1 or L2 (README itself says L2 is named hypothesis).

## 2. Engine-certified records

Saved records I checked: `prove_c\checker_out.txt` — 524,593 instances, all 18
counters 0, "ALL IDENTITIES VERIFIED (0 violations)"; `prove_a\verify_out2.txt` —
349,525 + 87,381 + random/adversarial checks, "ALL CHECKS PASSED";
`cover\out.txt`, `template\sweep_console.txt`/`library_console2.txt` (and
JSONs), `propagation\{census2,constructions,partA2,partCfast}.json`,
`newtool\{freqcot,freqmajor,invariant,polymajor}_out.txt`, and hpe-epsilon
`results/{small_desk,small_eps,big}.jsonl` exist.  I did not rerun the large
Python sweeps.

**Gaps / one failed record:**

* `newtool\f2model_out.txt` contains **five OpenBLAS memory-allocation errors and
  no result**.  The Eulerian-law/Monte-Carlo claims that FINAL_STATUS
  line 115–116 tags `[engine-certified]` therefore have no successful on-disk
  checker output (the report's numbers may still be right; the log is not).
* Several directories leave only scripts + prose, no stdout log: `route1`,
  `padic`, `contract`, `lsr`, `level3`, `positive`, `u24`, `knapsack` Python.
  Their "0 violations" statements are reproducible claims, not saved records.
  My independent checks below cover the central identities but do not substitute
  for all missing logs.
* FINAL_STATUS line 139–142 says `#print axioms` covers "全部 `*_S`"; the saved
  `prove_c\axioms_out.txt` lists only 4 of the 9 `*_S` names.  My independent probe
  covers all 9 and all return the standard three axioms.  Record hygiene only.

## 3. Independent numerics and identities (own code, `audit2`)

Own scripts: `anchor_check.py`, `identity_check.py` (output `identity_check.out`).
Sieve to 2²⁰ from scratch; full symmetric G; no worker code imported.

**2²⁰ anchors reproduced exactly:**

```
n=8478  m=2791  mv=2746  C=5537  D0=332  T1=118  T0=8  B=2
S=-2931  W=245  D=930  q=1861  ties=170  E_N=-106.0
U wall RHS -3n/5-W = -5331.8 ; L wall RHS n/5-W = 1450.6 ; E_N bounds -2506.8 / 4275.6
```

**Five+ independent identity checks (all passed):**

1. `2C = (n-3)-D0-S`: 11074=11074; `m = C/2+(B+D0-2T1-T0)/4`: 2791=2791.
2. Wall equivalences at anchor: `5m<=2n` ↔ `S>=-3n/5-W`, and `5m>=n` ↔
   `S<=n/5-W`; and `E_N=S+(n-3)/3` → `-4n/15-1-W=-2506.8`, `8n/15-1-W=4275.6`.
   The −3n/5−W / n/5−W constants are **correct** (derived from I3/I4/I11).
3. Thm 5 at q=1861: `4·SDD=-1990.929586` (`-0.2348348 n ≈ -0.235n`),
   `X=-940.070414` (`-0.1108835 n ≈ -0.111n`), `4SDD+X=-2931.0=S`.
4. D_q Fourier identity verified for q≤37, all |x|<q: max error 4.2e−15;
   Thm 2 product identity max error 2e−15.
5. Fejér certificate identity at anchor (with j=0..n-4 as coded):
   `S+3n/5+W=2400.8`; `4Σ_j D_q(d_j)^2=6448.0851486`;
   `R=4(SDD-ΣD_q^2)+X+3n/5+W=-4047.2851486`; sum = 2400.8000000.
   The analytic identity is exact; only the summing index matters (n−3 terms).
6. LSR identities: `Σ_h A_h = |L3|^2` (error 1.5e−8 / 3.7e−9 at (1,0)/(2,−2)),
   and the 8-point telescoping with c_h=(−a,2a−b,2b−a,−b,a,b−2a,a−2b,b) matches
   A_h to ≤6.4e−13 (for h=5; use A_h=Σ w_{j+h} w̄_j orientation).

**GCH / LSR-2 constants.**  `level3\REPORT.md` §6 states GCH explicitly as a
named, very strong reflected-k-tuple HL conjecture (R_k(δ;N)=𝔖(δ;N)N/log^{2k}N(1+o(1)),
uniform in reflected-admissible δ, span≤C_k log²N, k≈8→h+4); it is a hypothesis
only, never claimed proved, and its statement is coherent (standard 2k linear
forms with ν(p)=|{δ_i}∪{N−δ_i}|).  `LSR-2` is likewise a named hypothesis with
|A_h−N_h|μ|²|≤δ_h n, Σ_{|h|≥3}δ_h≤ε²/2.

**However the displayed implication "LSR-2 ⟹ H(ε)" is not justified as written.**
LSR-2 controls `Σ_h(A_h−N_h|μ|²)=|L3|²−(n−3)²|μ|²` (after the O(n) h=0,±1,±2
terms), so it gives only a **modulus** bound `||L3|−(n−3)|μ||=O(ε n)` plus
truncation error.  H(ε) as written (hpe_notes lines 16, 94–96; FINAL_STATUS
lines 368–370) is the **complex phase-sensitive** inequality
`|L3 − n Ĝ(k)Ĝ(l−k)Ĝ(−l)|≤εn`; A_h↔N_h|μ|² is real and loses the phase.  No
phase identity or proof is on disk.  Either state the magnitude/implicit-phase
version proved by the algebra, or supply the missing phase step; as stated
level3\REPORT.md line 256 / FINAL_STATUS line 381–383 cannot be accepted as
equivalence.

## 4. OVERCLAIMS / stale statements found in FINAL_STATUS (and sources)

These are the exact reasons edits are required.

1. **Stale "high-frequency" claim contradicts the corrected lsr result.**
   FINAL_STATUS line 229–230 "**达峰在高频** (55% ... argmax 在 max(|k|,|l|)>D/2；
   仅 11% 在 |k|,|l|≤10)" ; line 370 "高频达峰"; line 392 "实测 ε≈0.22，高频达峰".
   Correct: `lsr/REPORT.md` §0/§2/§5: sup emax = 0.198 at **(k,l)=(2,−2)**, a
   low-frequency pair, 99.7% far (disjoint-window), and MISSION line 31 itself
   says "修正：sup 违例是低频 (2,−2)，不是高频".  FINAL_STATUS must be updated.
2. **Wrong i.i.d. model formula/conjugation; sup not convention-invariant.**
   FINAL_STATUS line 368–370 and `hpe-notes.md` lines 14 & 94–96 write
   M(k,l)=n Ĝ(k)Ĝ(l−k)Ĝ(−l) and claim the conjugate model is equivalent by
   (k,l)→(−k,−l).  My independent FFT of all 1861² frequencies at 2²⁰ gives:
   max |L3−M_literal|/n = **0.186603** at signed (−62,0), whereas with the actual
   i.i.d. expectation μ(a,b)=Ĝ(−a)Ĝ(a−b)Ĝ(b) (`M=n conj(μ)`) the max is
   **0.198097** at **(2,−2)**.  So the quoted anchor 0.198@(2,−2) is correct only
   for the μ/conjugate convention; the displayed M and the "convention-invariant"
   sentence are wrong.  Fix the formula to n μ (or state which conjugate is used).
3. **H2.3 is only the single-round (indeed t=0) statement; it is not the full
   frozen "desk claim".** FINAL_STATUS lines 117–122 ("桌命题 ⟺ ... H2.3 ...")
   and lines 355–361 ("此假设 ⟺ ... ⟺ 桌命题 ... 不存在任何严格更弱闭合假设"),
   plus `hpe_items.md` lines 79–85 ("exactly the desk claim re-centered") and
   line 243–245 (§5.2 S-FLUC "闭合两墙") omit that the frozen statement requires
   the inequalities for **every t<T and every S_t=step^t G(N)**, while E_N,S,C,W
   there are computed from G(N) at t=0.  At t=0 the equivalence is correct;
   the full desk claim needs H2.3 for all iterates, and propagation is explicitly
   open (FINAL_STATUS §2.8/§8).  Either add "for every iterate S_t, t<T"
   everywhere, or say "single-round/t=0 wall".
4. **ε thresholds mis-attached.** FINAL_STATUS line 369 "所需 ε≤2/15(U)/4/15(L)"
   is stated for the sup-Fourier H(ε).  2/15=0.1333 and 4/15=0.2667 are the
   correct thresholds for the **TV-distance** sufficient condition
   (`|S−S_model|≤2·ε_TV·n`; margins 4n/15 and 8n/15), and the TV form is
   explicitly empirically false (TV 0.35–0.45).  For the sup-Fourier form
   hpe_notes' own corrected requirement is much smaller
   ε_needed_U=0.0129–0.0159, ε_needed_L=0.0225–0.0289 (and newtool used
   0.033/0.067); the sup form also cannot control X.  One of these must be chosen
   and stated, not mixed in the same block.
5. **H(ε) listed as a "sufficient/equivalent restatement" although the same
   report says it cannot control X.** FINAL_STATUS line 373 correctly says
   "sup-Fourier 控制不了 X 项 ... H2.1+H2.2 不蕴含 H2.3", but lines 381–383 still
   catalog the Fourier form under "三个等价/充分重述" and `cover/REPORT.md`
   lines 37–47, 192–196 call H(ε) "exactly a bound ... equivalent".  The TV form
   is genuinely sufficient; the sup-Fourier form is not (needs separate X
   control, or must be weakened to the cot-weighted projection).  Edit or delete
   the claim.
6. **k_max asymptotics wrong/stale.** FINAL_STATUS lines 300 and 396 say
   `k_max(N) ≈ logN/loglogN`; `u24/REPORT.md` §3 (lines 25–26, 152–156) corrects
   this to **≈ ln N** (k*=11,11,15,15 at 2¹⁶..2²² vs lnN=11.09,…,15.25;
   min-span k·primorial(k+1) ⇒ k≈log N).  Fix both occurrences (knapsack REPORT
   §4 also has the old rate).
7. **Evidence record hygiene.** As listed in §1–§2: prove_a `compile_rc.txt`=1 &
   stale report; prove_c `compile_out.txt` error; `knapsack/lean2/README`
   false rc=0/axioms claim vs compile_rc=1; f2model_out not a successful log;
   missing saved outputs for many "engine-certified" claims; MISSION's
   "L1 completely proven" vs LowerWall's actual tie-free run-span + conditional
   HLwall.  These do not invalidate the kernel theorems I rebuilt, but the
   on-disk records do not currently support the labels as written.

## 5. What is solid

* rc=0 + standard-axiom proofs: PeakReduce, PeakReductions, HpeGlue conditional
  reduction, KnapsackLowerWall's tie-free run-span and conditional lower-wall
  closure (my rebuild).  `HpeInput` has its hypotheses explicit and per-iterate.
* Correct exact constants: S-wall −3n/5−W and n/5−W; E_N∈[−4n/15−1−W,
  8n/15−1−W]; 2/15,4/15 are right only for TV sufficient thresholds.
* Anchor 2²⁰: n=8478,m=2791,C=5537,D0=332,W=245,S=−2931,E_N=−106,
   4SDD=−0.23483n, X=−0.11088n, emax=0.198097@(2,−2) for the correct μ model.
* No proof of the desk claim; no counterexample family; no submission.

**VERDICT: NEEDS-EDITS —** exact offending statements: FINAL_STATUS.md:229–230/370/392 "达峰在高频"/"高频达峰" (contradicts low-frequency (2,−2) corrected in lsr/REPORT.md and MISSION:31); FINAL_STATUS.md:368 & hpe-notes.md:14/94–96 conjugated M with false "convention-invariant" claim (literal M sup 0.186603@(−62,0), not 0.198@(2,−2)); FINAL_STATUS.md:117–122/355–361 "H2.3 ⟺ 桌命题"/"不存在更弱" without per-iterate quantification (scope t=0 only; HpeInput propagation open); FINAL_STATUS.md:369 ε≤2/15/4/15 attached to sup-Fourier H(ε) (TV-only thresholds; Fourier requirements are 0.0129–0.0159/0.0225–0.0289 and X uncontrolled), together with lines 373 vs 381–383; FINAL_STATUS.md:300/396 k_max≈logN/loglogN (should be ≈lnN); and record claims prove_a compile_rc=1, prove_c compile_out error, knapsack/lean2 README rc=0/no axioms_out, f2model_out only OpenBLAS errors, MISSION:46 "L1 完全证明" overstated.
