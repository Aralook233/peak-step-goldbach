# Bourgain–Dyatlov FUP probe → the Goldbach wall (E_N = o(n) for real G(N))

Line: hpe-uncertainty. Probe, no submission. Date 2026-12-27.

## Verdict (short)

**FUP is vacuous for the wall.** G(N) has porosity 0 / thickness 1 at every scale
coarser than the mean gap log²N/N; corridors live at scales ≫ log²N/N. Hence the
porosity parameter ν = 0, the FUP gain β(ν) = 0, and the FUP output degenerates to
the Parseval/L² bound r(N) ≤ π(N) ~ N/log N — exactly the level-1 content every prior
line showed insufficient. Additionally the direction is wrong: porosity/entropy/sieving
bound a sieved set's density from ABOVE, while the wall needs a lower-bound / order-statistic
statement at the log²N scale. Consistent with pintz (fixed-N corridor upper bounds = Goldbach)
and Rankin-mirror (D = ω(log²N) needs P ≫ N). Wall stays level-2.

---

## 1. Exact identities (mirror factorization)

N even. Goldbach set  G(N) = { p prime : p ≤ N, N−p prime },  r(N) = #G(N).
Chain = discrete measure μ = Σ_{s∈G(N)} δ_s. Prime exponential sum T(α) = Σ_{p≤N} e(αp).

**Identity I (pointwise product = cross-correlation):**
  1_{G(N)}(s) = 1_P(s)·1_P(N−s)
  ⟹  S_N(α) = Σ_s 1_P(s)1_P(N−s) e(αs) = Σ_{p+q=N, p,q prime} e(αp).
S_N(α) is the diagonal slice p+q=N of the prime-set/its-mirror correlation.

**Identity II (square → N-th coefficient — the genuine factorization):**
  T(α)² = Σ_{p,q} e(α(p+q)) = Σ_{n≤2N} r(n) e(αn),  r(n)=#{p+q=n}
  ⟹  r(N) = ∫₀¹ T(α)² e(−αN) dα   (Fourier inversion).
The Goldbach count is the N-th Fourier coefficient of T²; the mirror is the e(−αN) factor
and T(−α)=conj(T(α)).

**Identity III (Parseval of the chain):**
  ∫₀¹ |S_N(α)|² dα = r(N).

**What transfers.** From II + Cauchy–Schwarz:  r(N) ≤ ∫|T|² = π(N) = (1+o(1)) N/log N.
This is the Parseval/L² bound — level-1, one log short of the wall scale. The truth is the
Hardy–Littlewood main term r(N) ~ 𝔖(N)·N/log²N (𝔖 = 2C₂∏_{p|N,p>2}(p−1)/(p−2), C₂≈0.66016).
Beating Parseval to N/log²N requires the L⁴ moment (additive energy of primes) = circle method
= level-2. **No uncertainty principle bridges L² to L⁴ for a non-porous set.** The only channel
T → r(N) is through moments: L² gives level-1, L⁴⁺ gives level-2 (circle method), nothing in between.

## 2. Porosity / thickness of G(N) — exact computation

Mean gap of G(N):  δ̄ = N/r(N) ≈ log²N/𝔖(N) ≍ log²N.

At normalized scale δ (physical length δN), the maximal empty sub-interval (hole) inside a
length-δN interval has length ≈ log²N (the mean gap), valid for δN ≥ log²N. Hence

  porosity(δ) = log²N / (δN)   for  δ ≥ log²N/N,
  thickness(δ) = 1 − porosity(δ) → 1  as δ·N/log²N → ∞.

Numbers (N = 2³⁰, log N = 20.79, log²N = 432.4, density 1/log²N = 0.00231):
- δ = log²N/N  (mean-gap scale): porosity = 1 (holes of full size — trivially, the mean gap).
- δ = log³N/N: porosity = 1/log N = 0.048 → 0.
- δ = log⁴N/N: porosity = 1/log²N = 0.0023 → 0.

So porosity is positive ONLY at scale ≤ log²N/N and decays like 1/log N, 1/log²N, … at coarser
scales. Corridors (long empty runs ≫ log²N) live at scales δ ≫ log²N/N, where porosity = o(1)
and thickness = 1 − o(1). **G(N) is a "thick at density 1/log²N" set, not a fractal: porosity
dimension = 1 (full), no self-similar holes at any macroscopically meaningful scale.**

## 3. FUP applied — vacuous (why the hypothesis fails)

Bourgain–Dyatlov (GAFA 2017), Dyatlov–Zahl (GAFA 2016), Dyatlov–Jin (2017): for ν-porous sets
X,Y, supp f ⊂ (δ-nbhd X), supp f̂ ⊂ (δ⁻¹-nbhd Y) ⟹ ||f||₂ gains β(ν)>0, with β(ν)→0 as ν→0.

To bound a corridor (empty interval I of length L, or peak count), one sets f = chain restricted
to I and needs G(N) porous (ν>0). We computed ν = 0 at every corridor scale. Hence β = 0 and FUP
returns the trivial Parseval inequality ||f||₂² ≤ density·|I| — i.e. r(N) ≤ π(N) (Bound-1). The
hypothesis of the theorem is simply false for the Goldbach set in the wall's regime. Structural,
not a gap in technique.

## 4. Periodic entropy (Dyatlov) / sieving

Periodic entropy h(E) (spread under x ↦ qx mod 1, averaged over q). ν-porous ⟹ entropy gap
h(E)<1; FUP gain β bounded below by the gap. Sieving = the set avoids residues mod p.

For G(N): at each prime p it removes residues s≡0, s≡N (mod p) — 2/p of density (1/p if p|N).
Surviving density ∏_{p≤√N}(1−2/p) ≈ C₂/log²N. The removed log-mass is
  Σ_{p≤√N} 2/p ≈ 2(log log N + M) = 2(3.03 + 0.26) = 6.59 at N=2³⁰ — SUB-logarithmic
  (log log N = 3.03 ≪ log N = 20.79).
A porosity gap ν>0 requires a positive proportion removed at EVERY dyadic scale, i.e.
Σ_p 2/p must diverge like log(scale), not log log. It doesn't. Hence the entropy of G(N)
saturates to full at every scale q ≫ log²N (the mean-gap scale); the only gap is ~log log N,
which vanishes relative to log N and cannot be converted into a gain at corridor scale.

**Does a sieved-set entropy bound exist, and what would it give?** Yes — the trivial one:
density ≤ 1/log²N is itself the entropy bound (upper-bound sieve, Brun/Selberg), giving
r(N) ≪ N/log²N·𝔖(N). That is the OPPOSITE direction: the wall needs the count bounded AWAY
from zero (lower bound / order statistic of gaps), and porosity/entropy/sieving only upper-bound
density. **An upper bound on how dense a sieved set can be cannot force density from below.**

**Counterfactual (most optimistic):** even if the sieve yielded porosity ν ~ c/log log N (it does
not — porosity needs per-scale positive proportions), FUP gives β ~ poly(ν) = poly(1/log log N),
a sub-polynomial (logarithmic) corridor-length saving — far short of the log²N scale, and still
in the wrong direction.

## 5. Conclusion

FUP is a non-tool for E_N = o(n):
1. Hypothesis false: porosity = 0, thickness = 1 at all corridor scales (δ ≫ log²N/N).
2. Output degenerates to Parseval (level-1, r(N) ≤ N/log N — one log short).
3. Direction wrong: upper-bound only; wall needs lower-bound / order-statistic (level-2).
4. Mirror factorization: T → r(N) only via moments; L² = level-1, L⁴⁺ = circle method = level-2,
   nothing in between that an uncertainty principle can supply.

Wall remains level-2 (order statistic of gaps / singular series / circle method). No new tool.
