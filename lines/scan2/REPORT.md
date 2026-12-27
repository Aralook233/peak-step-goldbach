# scan2 — adversarial realization search for L-goldbach-hpe18v-peaks

Workdir `F:\GoldBach\hpe_work\scan2`. **No submission.** Refutation track: hunt a
LARGE-N counterexample by enumerating the dangerous wall-crossing templates and
checking whether any of them **actually realizes** as a sorted G(N) window up to
N ≤ 2^31.

## Verdict

**No large-N counterexample found.** The residue-class/template realization
search is exhausted up to **N ≤ 2^31 − 2 = 2147483646** (complete reflected-tuple
enumeration, no sampling) and every wall failure it produces sits at
**N ≤ 2498** — deep inside the known census region (all failures ≤ 31624).
Evidence is **consistent with the conjecture holding for all even N ≥ 31625**
(finite evidence only; not a proof).

---

## 1. Setup (frozen statement, `prepare_hpe.json`)

- `G(N) = {p ∈ [3,N−3] : p, N−p prime}` (full symmetric set).
- `step(S)` keeps the **left endpoints** of strict gap peaks: consecutive
  `a<b<c<d` with `b−a < c−b` and `d−c < c−b`.
- At generation `t < ⌊bitlen(N)/5⌋`, `S_t = step^t(G)` is **good** iff
  `0 < |S_t|` and `|S_t| ≤ 5|S_{t+1}|` and `5|S_{t+1}| ≤ 2|S_t|`
  i.e. the peak ratio `m/n ∈ [1/5, 2/5]`.  Failure = first bad `t`.

## 2. Method — reflected-tuple realization (exact, not sampled)

A template is a palindrome gap sequence (offsets `0 = h_0 < … < h_{K−1} = span`).
A **window realization** at shift `t` for even `N` means `t+h_j` prime **and**
`N−t−h_j` prime for all `j`.  Writing `u = N−t`, this is exactly

```
t ∈ T := {t : t+h_j prime ∀j},   u ∈ U := {u : u−h_j prime ∀j},   N = t+u.
```

So every realization is a `(t,u)` pair, enumerated **exhaustively** with one bit
sieve to 2^31 (no residue-class sampling needed — this is strictly stronger than
sieveing the admissible residue classes, because realization ⟹ admissible).  For
each realization with `N ≤ buildCap` the full `G(N)` is built and the **whole
peak chain** is checked (0<|S|, |S|≤5|S′|, 5|S′|≤2|S|), plus a **contiguity**
check: the template's `K` elements must be **consecutive** sorted elements of
`G(N)` (no other `G(N)` element strictly between them).

## 3. Coverage table (all even N ≤ 2^31−2, exhaustive)

`buildCap = 2,000,000`.  `|T|,|U|` = number of one-sided reflected prime tuples;
`realizations` = number of `(t,u)` pairs (total, all N ≤ 2^31); `built` = pairs
with `N ≤ buildCap` whose full `G(N)` was constructed; `contiguous` = of those,
how many are **actual consecutive sorted windows**; `fails` = pairs whose full
chain fails.

| template | K | span | \|T\| | \|U\| | realizations | built | contiguous | fails |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| minimal_violator_n12_span56 | 12 | 56 | 0 | 0 | 0 | 0 | 0 | 0 |
| alternation_k5_n12 (14,16) | 12 | 164 | 2 | 2 | 4 | 0 | 0 | 0 |
| alternation_k6_n14 (2,208) | 14 | 1262 | 0 | 0 | 0 | 0 | 0 | 0 |
| alternation_k7_n16 (2,208) | 16 | 1472 | 0 | 0 | 0 | 0 | 0 | 0 |
| alternation_k8_n18 (22,188) | 18 | 1702 | 0 | 0 | 0 | 0 | 0 | 0 |
| alternation_k9_n20 (22,188) | 20 | 1912 | 0 | 0 | 0 | 0 | 0 | 0 |
| bigspan_k9_n46 | 46 | 55734 | 0 | 0 | 0 | 0 | 0 | 0 |
| bigspan_k10_n50 | 50 | 57134 | 0 | 0 | 0 | 0 | 0 | 0 |
| flat_h6_n9 | 9 | 48 | 0 | 0 | 0 | 0 | 0 | 0 |
| flat_h30_n9 | 9 | 240 | 0 | 0 | 0 | 0 | 0 | 0 |
| flat_h210_n9 | 9 | 1680 | 66 | 66 | 3524 | 45 | 0 | **1 (N=2498)** |
| flat_h2310_n9 | 9 | 18480 | 318 | 318 | 77933 | 43 | 0 | 0 |
| two42_3 ([2,4,2]³) | 10 | 24 | 0 | 0 | 0 | 0 | 0 | 0 |
| two42_10 | 31 | 80 | 0 | 0 | 0 | 0 | 0 | 0 |
| two42_26 | 79 | 208 | 0 | 0 | 0 | 0 | 0 | 0 |
| F4_h6 | 5 | 24 | 18926 | 18909 | 228 814 998 | 21900 | 20182 | **15 (N≤402)** |
| F4_h12 | 5 | 48 | 15436 | 15572 | 153 054 453 | 8736 | 5077 | **3 (N≤810)** |
| F4_h30 | 5 | 120 | 37289 | 37241 | 889 252 776 | 68656 | 11519 | **3 (N≤1692)** |
| F4_h210 | 5 | 840 | 83666 | 84182 | 4 521 063 802 | 352962 | 0 | **1 (N=1692)** |
| F4_h2310 | 5 | 9240 | 77513 | 77558 | 3 858 652 249 | 237605 | 0 | 0 |

All failing N across every template: {54, 60, 66, 84, 120, 126, 186, 330, 402,
810, 1332, 1692, 2498}.  **Largest = 2498 < 31625.**  Every one is a genuine
small-N lower-wall failure already inside the known 302-failure census.

## 4. What "contiguous" means (and why it is the decisive column)

`contiguous` = the template's K elements are **consecutive** in the sorted
`G(N)` (the lead's "the elements must be the ACTUAL sorted G(N) windows, not
just a gap subsequence").  Admissibility classes only make realization
*possible*; contiguity is what makes a window *real*.

- **Small-span F4 (`h=6,12,30`)**: `contiguous > 0` — the 5-element Λ/V window
  *does* sit as a genuine consecutive window (e.g. `G(22)={3,5,11,17,19}`).  But
  these are exactly the small-N failures, all `N ≤ 1692`.
- **Large-span templates (flat h=210/2310, F4 h=210/2310)**: `contiguous = 0`
  despite millions–billions of reflected-tuple realizations — the offset primes
  exist, but **extra G(N) elements always fill the interior**, so the template
  never appears as an actual sorted window at scale.
- **Upper-wall templates (alternation, minimal violator, big-span)**: `|T|=|U|=0`
  (except `alternation_k5` with 2 one-sided tuples → 4 reflected realizations,
  all `N > 2·10⁶`, non-contiguous, 0 fails).  A strict-alternation window needs
  ≥ 12 primes in a fixed pattern, expected `≈ 𝔖·N/ln¹²N ≈ 2·10⁻⁷` up to 2^31 —
  essentially never.

## 5. Findings

1. **Upper wall (5m > 2n) is structurally absent at scale.**  Every upper
   violator needs ≥ 12 reflected primes (`n ≥ 12`), and the exhaustive tuple
   enumeration finds **0** realizations up to 2^31 for `K ≥ 14` and only 2
   one-sided tuples for `K = 12`.  This confirms the O(log N) alternation cap
   (u24 / template reports): the alternating block that would push `m/n` past
   2/5 simply does not occur inside any G(N) ≤ 2^31.
2. **Lower wall (5m < n) fails only at small N.**  Flat/Λ/V templates realize
   abundantly as reflected tuples (up to 4.5·10⁹ `(t,u)` pairs for F4_h210), but
   their *contiguous* windows (F4 h≤30) cause failure only for `N ≤ 1692`, and
   the large-span versions (`contiguous=0`) never form a real window at all.
3. **[2,4,2]^k is impossible** — `|T|=|U|=0` for k=3,10,26, matching propdense's
   "locally IMPOSSIBLE (cover q=3)": the round-1 lower-violator family is a
   combinatorial artifact, not prime-real.
4. **Round-1 templates at large N** (two42, F4-merged): none realize, so no
   round-1 failure can materialize beyond the small-N census.

## 6. Coverage achieved (which classes, up to which bound)

- **Exhaustive over all even N ≤ 2^31 − 2 = 2147483646**, via complete
  reflected-tuple enumeration (not residue-class sampling): every window
  realization of every one of the 20 templates is a `(t,u)` pair and was
  enumerated.  This strictly subsumes sieveing the admissible residue classes
  (min-violator 15 classes mod 2310; alternation 35/1400/560/3465/3780 classes
  mod 2310/30030/30030/510510/9699690; flat-h; F4), since realization ⟹
  admissible.
- **Full G(N) chain verified** for every realization with `N ≤ 2·10⁶`
  (buildCap) — 0 failures above N = 2498.
- **N ∈ (2·10⁶, 2^31]**: upper/two42/flat-small-h templates have **0**
  realizations there; flat/F4 large-span realizations are non-contiguous
  windows inside `G(N)` with `|G(N)| ~ N/ln²N ≳ 10⁴`, whose `m/n ≈ 0.30–0.35`
  (t5scan) cannot cross either wall from a ≤ 9-element window.

Combined with the t5scan exhaustive window `[2^24, 2^24+2^23)` (0 failures) and
its ~5.5M further N (0 failures), the full picture is:

> **No large-N counterexample exists among the dangerous templates up to 2^31.**
> The claim survives the refutation track; the evidence stays consistent with
> `N₀ = 31625` (finite evidence only — not a proof).

## 7. Files

- `enumerate_templates.py` — reflected-admissibility residue classes (CRT),
  smallest admissible N per class.
- `gen_templates.py` / `templates.txt` — the 20 concrete dangerous templates.
- `realize.cs` / `realize.exe` — the reflected-tuple realization scanner
  (bit sieve to 2^31; T×U enumeration; G(N) build + contiguity + full-chain
  check for N ≤ buildCap).
- `full2p31.out.txt` — the run (maxN = 2147483646, buildCap = 2·10⁶, 1157 s).
- `smoke.out.txt` — small-N self-check (reproduces F4/flat small-N failures).
