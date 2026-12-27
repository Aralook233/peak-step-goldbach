# hpe-gt — Green–Tao U³ / transference probe against the U-wall (L-goldbach-hpe18v-peaks)

Workdir `F:\GoldBach\hpe_work\gt`. **No submission.** Briefings read:
`MISSION.md`, `chen/REPORT.md`, `FINAL_STATUS.md` (§2.6 Thm 5, §5.3 W2, §5.7 ATG, §6),
`gtzie/REPORT.md`, `disp2/REPORT.md`, `lsr/REPORT.md`, `level3/REPORT.md`,
`fqlift/W_GB_blueprint.md`. This is a Gowers-norm / transference probe, not a new proof.

---

## 0. Verdict (up front)

**DEAD as a proof route — but it pins the *exact Gowers-norm level* of the wall, which no prior line
stated. The peak statistic `m` is a degree-2 (second-difference) object, hence U³-*shaped*; but its
deviation is carried by the U²-*level* box/binary correlation of the Goldbach weight, which Green–Tao's
U³ theorem provably does NOT control, and which transference provably does NOT reduce to a dense-set
combinatorial statement.** The transferred statement is exactly the 4-prime box correlation in dense-set
clothing = level-2 = the same wall (GCH / S-FLUC / H2.3) that all eleven prior lines converged on.

The three conclusions:

1. **Norm-dependence (Task 1).** `m = Σ_i 1_{g_{i−1}<g_i>g_{i+1}}` is a 3-gap **order statistic** whose
   Fourier content is `L3(k,l) = Σ_i ζ^{k d_i + l d_{i+1}}`, a **degree-2 (second-difference) 4-point
   exponential sum**. Its natural Gowers level is **U³ (quadratic/3-point uniformity), not U²**. U² is
   degree-1 (linear) and sees only gap *means* / 2-point gap correlations, never the curvature-sign
   pattern. The parallelogram/box correlations appear because `L3` telescopes to
   `Σ_{consec 4-tuples} ζ^{c·x}`, `c=(k, l−2k, k−2l, l)`, `Σc=0`.

2. **U³ does not close it (Task 2).** Green–Tao 2006 gives `‖Λ−1‖_{U³}=o(1)` (quadratic uniformity of
   Möbius), which controls **4-APs** (degree-2, 1-dimensional). But the **box/parallelogram** correlation
   `Σ Λ(n)Λ(n+a)Λ(n+b)Λ(n+a+b)` is the **U² box norm** (2-dimensional, degree-1) — one level *lower* — and
   its **diagonal reductions give binary correlations `Σ Λ(n)Λ(n+a)` = the twin-prime count**, which is
   level-2/OPEN. U³-uniformity is the wrong tool: it kills quadratic phases, not the linear/mean content
   whose binary correlation is the twin-prime object.

3. **Transference fails (Task 3).** The dense-model theorem preserves **finite-complexity Gowers-uniformity
   correlations**, but `m` is an **order statistic of the gap sequence**, not a function of any finite set of
   `U^k` norms (its inclusion–exclusion is **all-k**, unbounded complexity). The dense model is unconstrained
   on gap/order structure, and the transferred statement — "a dense set has `m ≤ 2n/5`" — is **false**
   (dense alternating-gap sets attain `m=n/2`). There is no Szemerédi-type theorem bounding the peak count
   of a dense set; Szemerédi controls additive AP patterns, not gap order statistics.

---

## 1. The question in Gowers-norm language (Task 1)

### 1.1 Freeze the objects and their degree

| object | definition | # points | degree | Gowers level |
|---|---|---|---|---|
| position | `x_i = s_i ∈ G(N)` | 1 | 0 | — |
| gap | `g_i = x_{i+1}−x_i` | 2 | 1 (1st difference) | U² (linear) |
| curvature | `d_i = g_i−g_{i−1} = x_{i+1}−2x_i+x_{i−1}` | 3 | 2 (2nd difference) | U³ (quadratic) |
| **peak** | `1_{d_i>0>d_{i+1}} = 1_{g_{i−1}<g_i>g_{i+1}}` | 4 | 2 | **U³-shaped** |
| sign statistic | `S = Σ A_i A_{i+1}`, `A_i=sign(d_i)` | 4 | 2 | U³-shaped |
| Fourier proxy | `L3(k,l)=Σ ζ^{k d_i + l d_{i+1}}` | 4 | 2 | U³-shaped |

The peak indicator is a function of **3 consecutive gaps** = **4 consecutive Goldbach reps** =
**4 primes + 4 mirrors = 8 primes** (a 4-point, 8-primality-condition configuration). This is the exact
reason the peak statistic is "4-point = U³-type or higher": a 4-point correlation of the binary Goldbach
weight `1_G(t)=1_{t prime}1_{N−t prime}`.

### 1.2 Exact functional dependence of `m`

Kernel-checked chain (`PeakReductions.lean`, `PeakReduce.lean`, `HpeGlue.lean`; only
`propext/Classical.choice/Quot.sound`):

* `m = c + b`, `c ≤ (n−1)/3`, `b = #`distance-2 peak pairs `= #`alternating 5-gap windows.
* **U-wall `5m ≤ 2n ⟺ b ≤ n/15`** (exact sufficient form). Failure ⟺ `b ≥ ⌊n/15⌋+1`.
* `5m ≤ 2n ⟺ S ≥ −3n/5 − W ⟺ E_N ≥ −(4n/15+1+W)`, `E_N = S+(n−3)/3` (Thm 4, exact).
* `S = 4·SDD + X`, `SDD = −(1/4q²)Σ_{a,b} cot(πa/q)cot(πb/q)·L3(a,b)`, `q=2D+1` (Thm 5, exact).
* Binding U-wall: **`4·SDD ≥ −0.348n`** ⟺ `|4·SDD − 4·SDD_model| ≤ 0.1231 n` (ε_U, `dpp`).

So `m`'s deviation from the Eulerian mean `(n−3)/3` is carried entirely by `S`, i.e. by the cot-weighted
**real** level-3 sum `L3(k,l) = Σ_i ζ^{k d_i + l d_{i+1}}` over **consecutive** 3-gap (4-element) windows.

### 1.3 Where the box/parallelogram appears

Telescoping is exact: `k d_i + l d_{i+1} = c·(x_{i−1},x_i,x_{i+1},x_{i+2})`, `c=(k, l−2k, k−2l, l)`, `Σc=0`.
So the *decoupled* (ignore-consecutiveness) object is

```
U3(k,l) = Σ_{t,a,b,c} 1_G(t)1_G(t+a)1_G(t+a+b)1_G(t+a+b+c) ζ^{−k a + (k−l)b + l c}.
```

This is a **4-point box/parallelogram correlation** of `1_G` at a quadratic (degree-2) phase: the 4 points
`t, t+a, t+a+b, t+a+b+c` form the "box" with 3 free gap coordinates. Squaring (disp2 Prop 4) makes the box
explicit:

```
|Ũ3|² = Π_{j=1}^4 |F_G(c_j)|² = Π_j (n + ρ̂_N(c_j)),   ρ_N(d) = #{s : s, s+d ∈ G(N)},
```

i.e. the within-N binary correlation `ρ_N` (= reflected 4-prime / twin-prime-type) at the four frequencies
`c_1..c_4`. The **parallelogram `Σ 1_G(x)1_G(x+a)1_G(x+b)1_G(x+a+b)` = `R_4(δ)`** (reflected 4-tuple, 8 primes)
is the carrier; its **diagonal** `a=b` gives `ρ_N(d)` (reflected 2-tuple, 4 primes, twin-prime-type).

### 1.4 The exact norm-dependence (the honest answer to "U² or U³?")

* **`m` is U³-shaped**: it is sensitive to degree-2 (quadratic-phase) structure — a quadratically-structured
  set has large `m`; a linearly-structured (Beatty) set has small `m`. This is the content of "3 gaps = 4
  primes = 4-point = U³-type".
* **`m`'s deviation is U²-carried**: for the actual primes (`‖Λ−1‖_{U³}=o(1)`, quadratically uniform), the
  deviation of `m` is **not** a quadratic-phase effect; it reduces through the box to the **binary** (2-point)
  correlation `ρ_N(d)` = twin-prime-type, a degree-1/U² object, open.

> **Minimal uniformity-norm input: the box/binary correlation of the Goldbach weight itself — the
> within-N reflected 2-tuple `ρ_N(d)` at `d ~ log²N` (twin-prime-type). It is neither U² nor U³ of `1_G`
> alone; it is the level-2 gap-independence statement (GCH/S-FLUC/H2.3). U² is too weak (degree-1, no
> curvature); U³ is the wrong level (it kills quadratic phases, which are not the source of the deviation).**

---

## 2. What Green–Tao gives, and why U³ fails on the box (Task 2)

### 2.1 The GT U³ theorem

Green–Tao 2006 ("Quadratic uniformity of the Möbius function"; GT 2006) proves `‖μ‖_{U³}=o(1)`, equivalently
`‖Λ−1‖_{U³}=o(1)`: the primes are **quadratically uniform**. This is the engine behind the Green–Tao AP theorem
for the **4-term** case and controls **4-APs** `Σ Λ(n)Λ(n+d)Λ(n+2d)Λ(n+3d)` (complexity 2, degree-2,
1-dimensional).

### 2.2 The box is one level lower, and its diagonal is twin-prime

The **box (parallelogram) correlation**

```
B(a,b) = Σ_n Λ(n)Λ(n+a)Λ(n+b)Λ(n+a+b)
```

is **the U² box norm** `‖Λ‖_{U²}⁴` (2-dimensional, 4-point), *not* a U³ object. It is one Gowers level **lower**
than what GT's quadratic-uniformity theorem controls. Decompose `Λ = 1 + λ`, `λ=Λ−1`:

```
B(a,b) = Σ (1+λ(n))(1+λ(n+a))(1+λ(n+b))(1+λ(n+a+b))
       = [density main term] + [binary correlations Σ λ(x)λ(x+h)] + [U³-controlled 4-point remainder].
```

* The **all-1 term** is the trivial density main term `~N`.
* The **two-λ terms** are **binary correlations** `Σ λ(x)λ(x+h) = Σ Λ(x)Λ(x+h) − 2ΣΛ(x) + Σ1`, i.e. the
  **twin-prime-type count** `π₂(x;h)`. These are the **diagonal parts** the task names. They are **level-2/OPEN**:
  fixed `h` only (Heath-Brown 1983, Tao–Teräväinen 2021), average over `h` (Matomäki–Radziwiłł–Tao 2016),
  all `h` only under Siegel-exceptional (Matomäki–Merikoski 2021).
* Only the **four-λ term** (pure balanced 4-point) is controlled by `‖λ‖_{U³}=o(1)`.

**Answer to the task's question "does a 4-point box correlation bound follow from U³?": NO.** U³-uniformity
kills quadratic phases; it does **not** control the binary correlation `Σ λ(x)λ(x+h)` = the twin-prime count,
because that is a degree-1 (linear/mean) object carried by the **U² structured part** of `Λ`, and `Λ` is **not
U²-uniform** (its U² norm is dominated by its mean `1`, with the binary correlation as the surviving content).

### 2.3 Statement-level reduction

Under GT machinery, the box correlation reduces to binary correlations of `Λ`:

> **The 4-point box `ΣΛΛΛΛ` reduces on the diagonal to the 2-point correlation `ΣΛΛ` = binary Chowla / twin
> prime.** Hence "bound the box correlation" ⟹ "bound the twin-prime correlation", which is level-2/OPEN.
> Concretely in the Goldbach setting: `R_4(δ)` (reflected 4-tuple) reduces to `R_2(d)=ρ_N(d)` (reflected
> 2-tuple, 4 primes) — exactly `level3` Thm R3's 8-point→binary carrier, and exactly `lsr`'s `A_h`.

This is the same wall `W2`/level-2 recorded in `FINAL_STATUS §5.3`, now stated in Gowers-norm language:
**the box/parallelogram is a U² (degree-1) object; GT's U³ theorem does not touch it; its diagonal is the
twin-prime binary correlation.**

---

## 3. The transference / dense-model route and its precise failure (Task 3)

### 3.1 What transference preserves

The GT dense-model theorem (Tao–Ziegler / RTTV / Gowers): for `A` of positive relative density in a
pseudorandom majorant `ν ≥ δ·1_A`, there is a **dense model** `f̃ : [N]→[0,1]` with the same density and with
`‖1_A − f̃‖_{U^k}` small, i.e. `f̃` matches `1_A` on **all finite-complexity linear-form correlations**
(= all `U^k` norms, `k` fixed). This is "frequency-preserving" in the Gowers sense.

### 3.2 Why `m` is not preserved (the precise failure)

**Failure point 1 — `m` is not a function of any finite set of `U^k` norms.** `m` is an **order statistic of the
gap sequence** `g_i = x_{i+1}−x_i` of the *sorted* set. Its inclusion–exclusion (gtzie Prop 1 / level3 Thm R3)

```
1_{consec}(p1,p2,p3,p4) = Σ_{k≥0} (−1)^k Σ_{r1<…<rk} 1_{r_i ∈ G(N)}
```

is an **all-k (unbounded-complexity)** object. The dense model `f̃` is pinned down only up to finite `k`; it is
**unconstrained** on the all-k consecutive-gap law. There is no bound `|m(A)−m(B)| ≤ C‖1_A−1_B‖_{U^k}` for any
finite `k`.

**Failure point 2 — the peak functional is not continuous in the U^k topology (and not even in TV).**
Two sets can be `U^k`-close for all finite `k` yet have `m/n` differ maximally: the twin-cluster set
`{u_j,u_j+2}` (lsr §3) is `U²`-flat (`max|F_V|/n=0.172`) yet `S=−0.91(n−3)` = maximal U-wall violation
(`m/n → 1/2`). `contract` proves the peak map's image law is a renewal/Markov functional with
**TV-Lipschitz = +∞**. So transference's `U^k`-closeness transfers nothing to `m`.

**Failure point 3 — the transferred statement is false for dense sets.** For every density `δ>0` there is a
dense `A⊆[N]` (`|A|=δN`) with alternating gaps (`m=n/2>2n/5`): a dense alternating-gap / block construction.
Hence "dense set ⟹ `m≤2n/5`" is **not a theorem**; there is no Szemerédi-type bound on the peak count of a
dense set. Szemerédi controls additive **AP** patterns (linear forms), not **gap order statistics**. (This is
the dense-set echo of `struct §5.8`: every residue class mod 30030 fails the wall within ≤ 7 rounds — no
congruence/density argument works.)

### 3.3 Honest derivation: does the failure survive transference?

Yes, and it is **inert**: if `G(N)` hypothetically failed (`m>2n/5`), transference produces a dense model
`f̃` with the same `U³`-uniformity, but `f̃` neither *inherits* `m>2n/5` (order not preserved) nor *contradicts*
any dense-set theorem (dense sets freely violate the wall). **The failure does not lift to a combinatorial
contradiction, because there is no combinatorial bound on the peak count to contradict.** The wall is TRUE
only for the *specific arithmetic* structure of the primes — exactly the content transference discards.

### 3.4 The transferred statement, unpacked

> The only "dense-set statement" transference could yield is *"the dense model **with the prime's gap law**
> satisfies `m≤2n/5`"* — but "the dense model with the prime's gap law" is by definition the primes themselves,
> so this is the original statement with a model-theoretic wrapper. Its combinatorial content (for a *generic*
> dense set) is **false**; its true content is the **4-prime box correlation** of the Goldbach weight, i.e.
> level-2 / GCH / S-FLUC / H2.3.

---

## 4. Delivery (Task 4)

1. **Exact norm-dependence of `m`.** `m` is a degree-2 (second-difference) 4-point order statistic ⇒ **U³-shaped
   (quadratic), not U² (linear)**. Its deviation is carried by the **U²-level box/binary correlation**
   `ρ_N(d) = #{s : s, s+d, N−s, N−s−d prime}` (twin-prime-type) at `d~log²N`. Minimal input = that binary
   correlation bound = level-2 = GCH/S-FLUC/H2.3. Functional dependence: `m=c+b`, `5m≤2n ⟺ b≤n/15 ⟺
   S≥−3n/5−W ⟺ 4·SDD≥−0.348n`, with `S=4·SDD+X`, `SDD` a cot-weighted sum of `L3(k,l)=Σζ^{k d_i+l d_{i+1}}`.

2. **Box-correlation reduction.** `ΣΛ(n)Λ(n+a)Λ(n+b)Λ(n+a+b)` (box/parallelogram, `‖Λ‖_{U²}⁴`) = density main
   + `Σλ(x)λ(x+h)` binary (twin-prime) + U³-controlled remainder. GT's `‖Λ−1‖_{U³}=o(1)` controls only the last
   term; the binary correlation is level-2/OPEN. In the Goldbach weight: `R_4→R_2=ρ_N` (4-tuple→2-tuple).

3. **Transference attempt + precise failure.** Dense model preserves `U^k` (finite-complexity) correlations
   only; `m` is an **all-k order statistic**, `U^k`-discontinuous (TV-Lipschitz +∞), and the transferred dense-set
   statement is **false** (alternating dense sets hit `m=n/2`). No Szemerédi-type theorem bounds the peak count
   of a dense set; the failure is inert under transference.

4. **Verdict.** The transferred statement is **exactly the dense-set version of the 4-prime box correlation =
   level-2 in combinatorial clothing**. It is not a reduction and not provable by pure combinatorics; it is the
   same wall (GCH/S-FLUC/H2.3, `Beurling: wall ⟺ level-2 gap independence`) re-derived in Gowers-norm /
   transference language. **Consistent with all eleven prior lines; no new route, no weakening of the wall.**

---

## 5. Constants (quoted, row-exact against the desk)

`E[m]=(n−3)/3`, `Var[m]=2n/45` (Eulerian, exact). `b ≤ n/15 ⟹ 5m≤2n` (exact). `4·SDD ≥ −0.348n`,
`ε_U=0.1231→0.094`. `S=4·SDD+X`, `|X|≤0.281n`, `4·SDD_model=−0.225n`. Twin-prime upper bounds (chen):
Selberg `4`, FG `3.454`, BFI `3.39951`, Lichtman `3.29956` — all **fixed-offset, level-1, wrong direction**
for the wall. Box diagonal = `ΣΛΛ` = `π₂(x;h)`; only fixed-`h`/average/`Siegel` results exist. The 8-point
object (`level3` Thm R3: `A_h` = ζ-weighted reflected k-tuple, `c_h=(−a,2a−b,2b−a,−b,a,b−2a,a−2b,b)`) reduces
to `ρ_N`, gap to the wall `1.9×10⁶`× above the trivial bound.

## Files

* `REPORT.md` — this report. (Pure Gowers-norm / transference analysis; all constants quoted from the desk's
  kernel-checked reductions and the prior reports, not recomputed.)
