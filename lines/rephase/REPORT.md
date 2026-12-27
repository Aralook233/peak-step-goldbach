# rephase report — the phase gap in LSR-2 ⟹ H(ε) (L-goldbach-hpe18v-peaks)

Workdir `F:\GoldBach\hpe_work\rephase`. **No submission.** Briefings read:
lsr/REPORT.md (LSR-2 + exact decomposition), level3/REPORT.md (magnitude-only caveat),
positive/REPORT.md (S = 4·SDD + X, SDD = −(1/q²)Σ cot cot Re L3), audit2/AUDIT2.md
item 5. Scripts: `rephase.py`, `rephase2.py`, `rephase3.py` (N = 2^20 anchor, all
identities machine-verified to ≤1e−9; full q×q grid via 2D-FFT of the (d_j,d_{j+1})
histogram).

## 0. Verdict (up front)

**The phase gap is REAL and is NOT closable from LSR-2 alone.** LSR-2 controls the
lag autocorrelation `A_h = Σ_j w_{j+h} w̄_j`, which determines `|L3|² = Σ_h A_h` but
**not** `arg L3 = arg Σ_j w_j` (a global phase `w_j → e^{iφ(a,b)} w_j` leaves every
`A_h`, hence LSR-2, and `|L3|`, untouched). The reflection/Hermitian symmetries
only impose the co-cycle `φ(b,a) = −φ(a,b)`, `φ(−b,−a) = φ(a,b)`, which leave `φ`
free on every 4-element orbit. Hence the cot-weighted REAL part (the only L3 datum
the S-wall consumes) is free to range over an **O(n)** interval, and
**LSR-2 ⟹ H_Re(ε) is FALSE**. The sharpest counterexample is the diagonal
sign-flip (moves 4·SDD by 0.451 n) or the orbit-wise phase rotation (moves 4·SDD
over ±1.27 n). The minimal extra input is the cot-weighted real bound itself
(= S-FLUC / H2.3), **not** a finite low-frequency phase set: the cot kernel
`cot(πa/q) ~ q/(πa)` has logarithmic (full) support, so the tail beyond any
K < q is not small.

## 1. What the S-walls actually consume (task 1 — answered)

With `S = 4·SDD + X`, `SDD = Σ_j D_q(d_j)D_q(d_{j+1})` (Thm 5, positive), and the
exact cot transport (verified, diff 1e−10):

> **4·SDD = −(1/q²) Σ_{a,b=1}^{q−1} cot(πa/q) cot(πb/q) · Re L3(a,b)**,
> **X = (2/q)Σ_j[d_j sgn d_{j+1} + d_{j+1} sgn d_j] − (4/q²)Σ_j d_j d_{j+1}**.

So the U-wall `S ≥ −3n/5 − W` consumes **exactly**:

* the **cot-weighted REAL part of L3** — a **low-frequency projection**
  (cot_a ≈ q/(πa) emphasises |a| ≪ q); **only Re L3 enters**, Im L3 cancels
  exactly by `conj L3(a,b) = L3(b,a)` + cot oddness;
* plus the **X term** — a sign·magnitude mixed moment of the d_j, level-1 bounded
  by `|X| ≤ 0.281 n` (span budget), independent of L3's phase.

It does **not** consume Im L3, nor L3 at mid/high frequencies. In particular the
sup-form failure `sup|L3 − (n−3)μ|/n = 0.1866` at **(a,b)=(−62,0)** (correct model)
or `0.1981` at **(2,−2)** (conjugate model `n conj μ`) lives at b=0 / mid-frequency,
**outside the cot-weighted sum** — so the "0.198 wall" is not the S-wall's object.

At 2^20: 4·SDD = −1990.93 = −0.23483 n, X = −940.07 = −0.11088 n, S = −2931.00
(= 4·SDD + X exactly); 4·SDD_model = −1907.30 = −0.22497 n; discrepancy
**4·SDD − model = −83.63 = −0.00986 n** (small: the chain IS model-true on the
cot-weighted projection). Phase/magnitude split of that discrepancy:
phase −0.00281 n, magnitude −0.00705 n.

## 2. Magnitude + symmetries do NOT pin the phase (task 2 — disproved)

**Lemma (phase freedom, exact).** LSR-2 gives only the modulus bound
`||L3(a,b)| − (n−3)|μ(a,b)|| = O(εn)` (from `|L3|² = Σ_h A_h` and
`Σ_{|h|≥3}δ_h ≤ ε²/2`, cf. level3 §5 / AUDIT2). The symmetries
`L3(a,b)=L3(−b,−a)` and `conj L3(a,b)=L3(b,a)` (both re-verified ≤ 8e−12) only
constrain each 4-orbit {(a,b),(−b,−a),(−a,−b),(b,a)} to a single complex number:
**one free modulus (fixed by LSR-2) and one free phase (NOT fixed)**. So a
hypothetical chain with the same moduli but any orbit-consistent phases satisfies
LSR-2 and the symmetries, yet has a different `Σ cot cot Re L3`. ∎

**Consequences (numerical, 2^20):**

* `4·SDD = −(1/q²)Σ cot cot |L3| cos(arg L3)` can be driven to any value in
  **[−M/q², +M/q²]** with `M = Σ|cot cot||L3|`; `M/q² = 1.2686 n` (sharp, actual
  |μ|), and up to `4L_q²(n−3) = 19.64 n` (trivial, |μ|=1). The U-wall needs
  `4·SDD ≥ −(3n/5+W) + |X|_min = −0.348 n`; the phase freedom reaches −1.27 n
  (and −19.6 n at |μ|=1), **violating the wall by ≥2× (up to ~31×)**.
* **Sharpest concrete counterexample — diagonal sign flip.** `L3(a,a)` is exactly
  real (max|Im| = 4e−12) and `μ(a,a)=|Ĝ(a)|² ≥ 0` is real; LSR-2 gives only
  `|L3(a,a)| ≈ (n−3)|Ĝ(a)|²`, **not the sign**. Flipping every diagonal sign
  (orbit-consistent: (a,a) and (−a,−a) together) preserves |L3|, all A_h (LSR-2
  verbatim) and both symmetries, but changes **4·SDD by −0.451 n** (O(n), ≫ εn).
* The phases are empirically **not** aligned at cot-weighted mid-frequencies:
  cot-weighted mean `|arg L3 − arg μ| = 1.106 rad` (yet the *signed* cot sum is
  small, −0.0099 n — a cancellation LSR-2 cannot guarantee).

## 3. Delivered: LSR-2 ⊬ H_Re(ε); minimal extra input (task 3)

**The implication is false.** The sharpest counterexample family is
`L3̃(a,b) = |L3(a,b)| · e^{i θ̃(a,b)}` with `θ̃` any orbit-co-cycle
(`θ̃(b,a)=−θ̃(a,b)`, `θ̃(−b,−a)=θ̃(a,b)`), e.g. `θ̃ = 0/π` aligned with
`sign(cot_a cot_b)` to extremise. This preserves LSR-2 and the symmetries but moves
`Σ cot cot Re L3` (hence 4·SDD, hence S) by O(n).

**Minimal extra input.** Because the cot kernel has logarithmic (full) support —
tail beyond |a|>K has fraction `≈ log(q/K)/(π L_q)`, and to push it below ε=0.015
needs `K > q·exp(−0.015π/(8L_q)) ≈ 0.997 q` — **a finite low-frequency phase set
does NOT suffice**. The minimal input is one of:

* **(aggregate, = S-FLUC/H2.3)** `4·SDD = −(1/q²)Σ cot cot Re L3 ≥ −0.348 n`
  (equivalently `Σ cot cot Re L3 ≤ q²(3n/5+W−|X|_min)`), i.e. **H_Re(ε)** with
  one-sided deficit `≤ 0.123 n` (model −0.225 n ⇒ 4·SDD ≥ −0.348 n). This is
  exactly the content positive §5 identified as H2.3/S-FLUC.
* **(phase form)** `cos(arg L3(a,b)) = cos(arg μ(a,b)) + o(1)` (i.e.
  `arg L3 ≡ ± arg μ (mod 2π)`), hence `Re L3 = (n−3)Re μ + O(εn)`, **at all
  cot-weighted frequencies** (a,b ∈ 1..q−1, effectively all of them), not a finite
  set.

**Completed implication (exact constants).** With the minimal input
`|4·SDD − 4·SDD_model| ≤ ε n` (4·SDD_model = −(n−3)/q² · Σ cot cot Re μ):

> `S = 4·SDD + X ≥ 4·SDD_model − εn − |X| ≥ −3n/5 − W`
> provided `ε ≤ (3n/5 + W − |X|)/n + 4·SDD_model/n = 0.348 − 0.225 = 0.123`,
> with `|X| ≤ (2/q)·2·TV + (4/q²)Σd² = 0.281 n` (level-1, span budget).

At 2^20 the measured 4·SDD = −0.23483 n already satisfies this (margin 1.48× over
−0.348 n); the missing piece is the *proof* that the cot-weighted real part stays
within 0.123 n of its i.i.d. model — i.e. **S-FLUC/H2.3, and nothing weaker**.

## 4. Bottom line

1. **S-walls consume only** `Re L3` on the cot-weighted (low-frequency) projection,
   plus the level-1 X term; not Im L3, not the sup over all frequencies (the
   0.1866@(−62,0) / 0.198@(2,−2) failures are outside the cot sum).
2. **Phase is NOT pinned**: LSR-2 sees only |L3|; symmetries leave one free phase
   per 4-orbit. Counterexample (diagonal sign flip) moves 4·SDD by −0.451 n while
   preserving LSR-2 and all symmetries. **LSR-2 ⟹ H_Re(ε) is FALSE.**
3. **Minimal extra input = S-FLUC/H2.3** (the cot-weighted real bound 4·SDD ≥
   −0.348 n, or the phase-pin `arg L3 ≡ ±arg μ` at all cot-weighted frequencies);
   the completed implication holds with the exact constant ε ≤ 0.123. A finite
   low-frequency phase set is **insufficient** (cot kernel has full logarithmic
   support).

## 5. Files

* `rephase.py` — anchor, exact symmetries (≤8e−12), cot transport identity,
  model comparison, phase/magnitude split, phase-freedom range, cot-tail analysis.
* `rephase2.py` — full-grid sup analysis (correct vs conjugate vs magnitude model).
* `rephase3.py` — diagonal sign-flip counterexample, X, exact closing constants.
* `REPORT.md` — this report.
