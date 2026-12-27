# Pintz short-interval Goldbach — literature + corridor-bound audit

Subagent: hpe-pintz · date: 2026-12-26 · workdir F:\GoldBach\hpe_work\pintz
Campaign: L-goldbach-hpe18v-peaks. Question: "best unconditional bound on maxgap(G(N)) via Goldbach density at scale X^θ".

---

## 0. TL;DR (the three findings that matter)

1. **Pintz's θ is 0.72, not 0.879.** The campaign's "θ ≈ 0.879" is Lu Wenchao (2010), *superseded* by Pintz 2018 (`E(X) < X^{0.72}`, unconditional). Conditional refinements now reach 7/12 (Pintz–Althöfer 2026).
2. **Category error in the corridor bound.** Every Pintz/Mikawa/Harman-type theorem bounds the *even-Goldbach-number sequence* `{2m : 2m = p+q}` — the set of **even n** that are sums of two primes. It does **not** bound `G(N) = {p < N : N−p prime}` for a *fixed* even N. Those are different objects.
3. **`maxgap(G(N))` (fixed N) has NO nontrivial unconditional upper bound.** For a fixed even N we cannot even prove `r(N) > 0` (that is Goldbach itself). So the campaign's "corridor bound `maxgap(G(N)) ≤ C·N^{θ+o(1)}`" is **not a theorem** — the derivation does not close.

---

## 1. The literature (with citations)

### 1.1 Pintz's theorems — the headline
- **J. Pintz, *A new explicit formula in the additive theory of primes with applications II. The exceptional set in Goldbach's problem*, arXiv:1804.09084 (2018).**
  Statement (Thm 1 / eq. (1.9)): **`E(X) < X^{0.72}`** for sufficiently large X (ineffective constant), where `E(X) = # {even n ≤ X : n is not a sum of two primes}`. *Unconditional.* Uses the explicit major-arc formula from Part I.
- **J. Pintz, *…I. The explicit formula for the Goldbach and Generalized Twin Prime problems*, arXiv:1804.05561 (2018).** The major-arc machinery Part II depends on.
- **J. Pintz & I. Althöfer, *The Goldbach exceptional set: an exponent 7/12 and conditional refinement*, arXiv:2610.15559 (2026).**
  `E(X) ≪_ε X^{7/12+ε}` **conditional** on a common zero-free half-plane `Re s > θ₀` (θ₀ < 1) for all Dirichlet L-functions (the abstract claims this input is "supplied" by the "uniform 7/8 theorem" of an OpenAI mathematics release). Conditional, not unconditional.

### 1.2 The chain that "θ ≈ 0.879" comes from (exceptional set E(X))
| Result | Exponent | Year |
|---|---|---|
| Montgomery–Vaughan, Acta Arith. 27 | `X^{1−δ}` (δ>0) | 1975 |
| Chen–Pan / Li Hongze | `X^{0.921}`, then `X^{0.914}` | 1980s/2000 |
| **Lu Wenchao**, *Exceptional set of Goldbach number*, J. Number Theory 130 | `X^{0.879}` | 2010 |
| **Pintz**, arXiv:1804.09084 | **`X^{0.72}`** | 2018 |
| **Pintz–Althöfer**, arXiv:2610.15559 | `X^{7/12+ε}` (*conditional*) | 2026 |

So "0.879" is two steps behind the current unconditional record (0.72).

### 1.3 Short-interval / gap results (the *even*-Goldbach object)
These are what actually yield "corridor" bounds — but for **even** Goldbach numbers, not `G(N)`:
- **H. Mikawa, *On the intervals between consecutive numbers that are sums of two primes*, Tsukuba J. Math. 17 (1993) 443–453.**
  `g_{n+1} − g_n ≪ g_n^{7/72+ε}` **in all cases**, unconditional (zero-density method). Equivalently: every interval `[X, X + C_ε X^{7/72+ε}]` contains an (even) Goldbach number. `7/72 ≈ 0.097`.
- Perelli–Pintz (1993) and Mikawa (1992): Goldbach numbers in short intervals at density exponents `7/36` and `7/48`.
- D. Goldston, *Linnik's theorem on Goldbach numbers in short intervals*, Glasgow Math. J. 32 (1990).
- Languasco–Zaccagnini (arXiv:1606.00869, Proc. AMS 2017); Languasco–Pintz, *Some results on Goldbach's problem*; A. Languasco, *A singular series average and Goldbach numbers in short intervals*, Acta Arith.
- L. Grimmelt, *Goldbach Numbers in Short Intervals — A Nonnegative Model Approach*, arXiv:1910.05187 (2019), improving Harman: almost all even integers in `[x, x+H]` are Goldbach for `H > X^{7/120+ε}`.
- K. Matomäki & J. Merikoski, *Siegel zeros, twin primes, Goldbach's conjecture, and primes in short intervals*, arXiv:2112.11412 (2021) — `Σ Λ(n)Λ(±n+h)` uniform in `h = O(X)` under Siegel zeros; the Siegel-conditional family (no unconditional transfer).
- Under **RH**: `g_{k+1} − g_k ≪ (log g_k)^2` (Goldbach gaps ~ log²; this is the *conditional* analogue of the campaign's empirical `5.1 log²N`).

### 1.4 The prime-gap fact that DOES bear on G(N)
- **R.C. Baker, G. Harman, J. Pintz, *The difference between consecutive primes II*, Proc. LMS 83(3) (2001) 532–562:** `p_{n+1} − p_n ≪ p_n^{0.525}` (still the record).
  This bounds the gaps of the full prime sequence. It does **not** bound gaps of `G(N)`, because `G(N)` is a *subset* of the primes — its gaps can be larger (it skips primes).

---

## 2. The corridor theorem (correct statement)

**Definition.** `E(X)` = number of even n ≤ X not expressible as p+q. The even Goldbach numbers are `g_1 < g_2 < …`.

**Corridor theorem (even-Goldbach object).**
- *(Unconditional, Mikawa 1993)* `g_{n+1} − g_n ≪ g_n^{7/72+ε}`; every interval `[X, X + C_ε X^{7/72+ε}]` contains a Goldbach number.
- *(Unconditional, weaker for gaps, Pintz 2018)* `E(X) < X^{0.72}` ⟹ a gap of size G contributes G/2 exceptions ⟹ `g_{n+1} − g_n ≪ X^{0.72}`; every interval `[X, X + 2X^{0.72}]` contains a Goldbach number.
- *(Conditional, Pintz–Althöfer 2026)* `E(X) ≪ X^{7/12+ε}` under a common zero-free half-plane.

**What it does NOT say.** It says nothing about the set `G(N) = {p < N : N−p prime}` for a fixed even N. `G(N)` is a set of **primes** (one fiber of the map `(p,q) ↦ p+q` over the single value N); the even-Goldbach sequence is the **image** of that map (the set of even values with nonempty fiber). Density of the image (few empty fibers) does not control the internal gap structure of one nonempty fiber.

---

## 3. Application to the wall quantities (fixed-N G(N))

Notation (fixed even N): `n = |G(N)| = r(N)`, gaps `g_i`, `D = max|g_i − g_{i−1}|`, `maxgap = max g_i`, `TV = Σ|g_i − g_{i−1}|`.

- **`D ≤ 2·maxgap`** — *combinatorial identity*, true for any gap sequence: `|g_i − g_{i−1}| ≤ g_i + g_{i−1} ≤ 2·maxgap`. It needs no number theory. So `D ≤ 2·maxgap ≤ 2C·N^θ` **only if** `maxgap ≤ C·N^θ` were true — and it isn't (no such bound for fixed-N G(N)).
- **`TV/(n·D) ≤ 1`** — *combinatorial identity*: `TV = Σ|g_i − g_{i−1}| ≤ (n−2)·D`. Always ≤ 1. The corridor bound adds nothing; the empirical decay `TV/(nD) → 0` (0.23 → 0.09) is the campaign's anti-concentration/anticone phenomenon, which is *finer* than any gap bound and is not implied by it.
- **X-term growth** — needs the exact definition (it sits "outside the L3 projection" per MISSION L48). Any X-term that is a polynomial in the gap sequence is controlled by `maxgap`, hence empirically `(log N)^{O(1)}` (via `maxgap ≈ 5.1 log²N`) with **no unconditional bound available**. Pintz's θ does not bound it.
- **Consistency check.** `maxgap ≈ 5.1 log²N` and `D ≈ (lnN·lnlnN)²` are both `N^{o(1)}`, so they are vacuously consistent with any `N^θ` bound — but there is **no proven upper bound on the fixed-N object** to be consistent with. The honest "record gap" is:
  - even-Goldbach gaps: proven `≪ N^{0.097}` (Mikawa) unconditionally / `≪ log²N` under RH, vs conjectural `log²N`;
  - fixed-N `G(N)` gaps: **proven: nothing** (Goldbach open), conjectural `≈ 5.1 log²N`.

---

## 4. Bottom line for the campaign

1. If the campaign wants a real "corridor → maxgap" theorem, it must bound the **fixed-N** representation set `G(N)`, i.e. prove "every interval `[a, a + H]` contains a prime p with N−p prime" for fixed even N. For H = N that is literally Goldbach for N; for H = N^θ it is a Goldbach-in-short-intervals statement for a *fixed* N, strictly harder than anything Pintz/Mikawa prove (those hold for *almost all* N / for the image, not one fiber).
2. The Pintz input is real and valuable, but as a **bound on the even-Goldbach-number gaps** (`≪ N^{0.097}` Mikawa, `≪ N^{0.72}` Pintz, `7/12` conditional), not on `G(N)`. It can serve as an upper bound on the campaign's *lower-bound* mirror-construction (Rankin prime-free intervals → `G(N)` gaps) only in the sense of calibrating scale, not as a matching upper bound.
3. The wall quantities `D ≤ 2·maxgap` and `TV/(nD) ≤ 1` are pure combinatorics; the non-trivial content (`maxgap = O(log²N)`, `D ≈ (lnN lnlnN)²`) is genuinely open and **not** reachable from short-interval Goldbach literature.

### Verdict
`maxgap(G(N)) ≤ C·N^{θ+o(1)}` **does not follow from Pintz** (θ = 0.72) or from any current unconditional short-interval Goldbach result. Best unconditional "density scale" available — for the *wrong object* (even Goldbach numbers) — is θ = 7/72 ≈ 0.097 (Mikawa 1993) for gaps, θ = 0.72 (Pintz 2018) for the exceptional set, θ = 7/12+ε conditional (Pintz–Althöfer 2026). The fixed-N `G(N)` gap has no unconditional bound.
