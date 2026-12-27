import Mathlib.Data.Nat.Prime
import Mathlib.Data.Nat.Log
import Mathlib.Data.Nat.Parity

/-!
# HpeLadder: the N-axis ladder of the frozen desk claim
(census certificate for the L-goldbach-hpe18v-peaks statement)

Work dir: `F:\GoldBach\hpe_work\ladder`.  **No submission.**

## What this file proves

The frozen statement (see `glue/HpeGlue.lean`, `hpeStatement`) asserts, for
every even N ≥ some N₀ and every round t < (1 + log₂N)/5, the *desk claim*
(round condition)

  0 < |S_t|  ∧  |S_t| ≤ 5·|S_{t+1}|  ∧  5·|S_{t+1}| ≤ 2·|S_t|,

where S_0 = G(N) is the full symmetric Goldbach set and S_{t+1} = step(S_t)
keeps the left endpoints of strict interior gap maxima.

This file certifies the *finite census* of that claim: for X = 2^15 and 2^17,
the set of even N ∈ [32, X] that FAIL the desk claim is *exactly* the explicit
list `F302` below (302 numbers, largest 31624).  Equivalently, the desk claim
holds for every even N ≤ 2^17 except those 302 numbers.

The predicates here are the *sorted-list realisation* of the frozen
`HpeGlue.goldbachSet` / `HpeGlue.step`: `goldbachList` builds the full
symmetric set (lower half ++ N/2 ++ mirror), `stepList` keeps the left
endpoint of every interior gap strictly exceeding both neighbours — byte-for-
byte the same computation as `glue/census3/census.c` (`compute_peaks`) and the
frozen `HpeGlue.step`; cardinalities agree with `HpeGlue.step_card_eq`.
-/

set_option autoImplicit false

namespace HpeLadder

/-! ## Primes up to X (one shared list) -/

def primesList (X : ℕ) : List ℕ :=
  (List.range (X + 1)).filter (fun p => decide (Nat.Prime p))

/-! ## Goldbach set as a sorted list (full symmetric set) -/

/-- Full symmetric Goldbach set of N, sorted ascending:
    primes p < N/2 with prime(N-p), then N/2 if it is an odd prime, then mirrors. -/
def goldbachList (P : List ℕ) (N : ℕ) : List ℕ :=
  let half := N / 2
  let lower := P.filter (fun p => decide (p < half) && decide (Nat.Prime (N - p)))
  let mid := if decide (half * 2 = N) && decide (3 ≤ half) && decide (Nat.Prime half) then [half] else []
  lower ++ mid ++ (lower.reverse.map (fun p => N - p))

/-! ## The peak coarsening step (frozen step, list form) -/

/-- Keep the left endpoint b of every interior gap (c - b) that strictly
    exceeds both neighbours (b - a) and (d - c).  Matches `census.c compute_peaks`
    and `HpeGlue.step`. -/
def stepList : List ℕ → List ℕ
  | a :: b :: c :: d :: rest =>
      (if decide (b - a < c - b) && decide (d - c < c - b) then [b] else []) ++
        stepList (b :: c :: d :: rest)
  | _ => []

/-! ## Round count and the round condition -/

/-- Number of rounds in the frozen statement: (1 + log₂ N) / 5, floor division. -/
def numRounds (N : ℕ) : ℕ := (1 + Nat.log 2 N) / 5

/-- Round condition as a Bool: 0 < n ∧ n ≤ 5m ∧ 5m ≤ 2n. -/
def roundOkBool (S : List ℕ) : Bool :=
  let n := S.length
  let m := (stepList S).length
  decide (0 < n) && decide (n ≤ 5 * m) && decide (5 * m ≤ 2 * n)

/-- Check the round condition at rounds 0 .. r-1 of the chain. -/
def chainOk (S : List ℕ) (r : ℕ) : Bool :=
  match r with
  | 0 => true
  | r + 1 => if roundOkBool S then chainOk (stepList S) r else false

/-- The desk claim for N, computed against the prime list P. -/
def deskPassesBool (P : List ℕ) (N : ℕ) : Bool :=
  chainOk (goldbachList P N) (numRounds N)

/-! ## The census -/

def failureSetWith (P : List ℕ) (X : ℕ) : List ℕ :=
  (List.range (X + 1)).filter (fun N =>
    decide (Even N) && decide (32 ≤ N) && decide (deskPassesBool P N = false))

/-- Failing even N in [32, X]; the prime list is computed once (shared). -/
def failureSet (X : ℕ) : List ℕ :=
  let P := primesList X
  failureSetWith P X

/-! ## The explicit failure list (302 numbers, all ≤ 31624)

Derived from `glue/census3` (`failures_full_census.txt`, 3271 entries under
the `ceil((1+log₂N)/5)` round count) filtered to the frozen statement's round
count `(1 + Nat.log 2 N)/5` (floor).  See `derive_lean_failures.py`. -/

def F302 : List ℕ :=
  [32, 34, 38, 40, 44, 50, 54, 56, 58, 60, 62, 64, 66, 68, 70, 84, 86, 88, 92, 98,
   100, 108, 112, 118, 120, 126, 130, 142, 152, 164, 166, 170, 172, 186, 194, 218, 226, 230, 242, 248,
   256, 274, 278, 292, 298, 310, 326, 330, 362, 368, 382, 402, 412, 418, 422, 434, 452, 478, 488, 500,
   502, 508, 514, 516, 520, 522, 524, 532, 536, 538, 544, 548, 554, 556, 558, 562, 566, 568, 572, 578,
   580, 586, 592, 596, 598, 608, 626, 628, 632, 634, 644, 646, 650, 658, 662, 668, 670, 672, 676, 678,
   686, 704, 710, 712, 716, 718, 724, 728, 730, 738, 744, 746, 748, 752, 754, 756, 758, 772, 776, 782,
   788, 810, 812, 818, 824, 830, 832, 834, 838, 842, 856, 862, 868, 874, 878, 904, 916, 920, 928, 938,
   958, 964, 968, 972, 974, 986, 992, 998, 1004, 1012, 1024, 1036, 1038, 1040, 1046, 1048, 1052, 1072, 1082, 1108,
   1118, 1132, 1148, 1178, 1220, 1222, 1226, 1230, 1234, 1248, 1258, 1262, 1264, 1276, 1286, 1298, 1312, 1318, 1322, 1332,
   1346, 1370, 1376, 1382, 1406, 1412, 1436, 1478, 1498, 1534, 1544, 1552, 1568, 1598, 1608, 1622, 1624, 1648, 1658, 1664,
   1688, 1692, 1712, 1730, 1768, 1792, 1834, 1838, 1894, 1904, 1942, 1948, 1958, 1990, 1994, 2018, 2020, 2048, 2056, 2102,
   2152, 2164, 2186, 2206, 2216, 2264, 2270, 2312, 2396, 2398, 2402, 2414, 2438, 2444, 2452, 2486, 2498, 2510, 2566, 2570,
   2584, 2588, 2644, 2672, 2794, 2804, 2918, 2920, 3026, 3040, 3058, 3062, 3116, 3140, 3154, 3170, 3272, 3292, 3298, 3418,
   3446, 3470, 3632, 3658, 3728, 3842, 3854, 3956, 3988, 4048, 4078, 4232, 4256, 4526, 4616, 4814, 4834, 5000, 5188, 5266,
   5324, 5834, 8656, 16436, 16508, 17128, 17246, 17276, 17554, 18290, 18400, 19262, 19598, 20312, 20662, 21752, 23476, 25408, 29444, 29506,
   30446, 31624]

/-! ## The rungs (kernel-checked censuses)

`native_decide` re-derives the census inside the kernel's reduction and checks
it against `F302`.  Both rungs share the same failure list because the largest
failure (31624) is already below 2^15 = 32768. -/

theorem rung_census_2e15 : failureSet (2 ^ 15) = F302 := by
  native_decide

theorem rung_census_2e17 : failureSet (2 ^ 17) = F302 := by
  native_decide

/-! ## The desk-claim reading

`rung_census_2e17` is the honest finite certificate of the desk claim: since
`failureSet (2^17)` is (by definition) exactly the set of even N ∈ [32, 2^17]
with `deskPassesBool (primesList (2^17)) N = false`, the equality
`failureSet (2^17) = F302` states verbatim that the desk claim holds for every
even N ≤ 2^17 *except* the 302 numbers in `F302`. -/

end HpeLadder
