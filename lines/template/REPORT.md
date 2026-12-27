# hpe-template report: falsification-side template synthesis (plan ④)

Workdir: `F:\GoldBach\hpe_work\template`. **No submission.**

Task: synthesize palindrome positive-even gap sequences that satisfy all known
necessary constraints of a real G(N) (C1–C6, reflection, tie structure, TV,
run-span law s(s+1) ≤ Σg) but cross the S-walls with margin, then decide
embeddability: (a) local congruence/CRT obstructions; (b) explicit realizing N;
(c) counterexample family vs provable combinatorial lemma.

**Headline.** The combinatorial constraints do NOT bind at all: S ranges over
essentially the full interval [−(n−3), n−5], so both walls can be crossed with
**linear margins** (≈0.4n upper, ≈0.8n lower). The decisive structure is
arithmetic. Result: the **lower wall is locally unblocked** (flat-h templates
with h ≡ 0 mod small primes are admissible for every n and realized for
n ≤ 9; every locally admissible template is Dickson-conditional for infinitely
many N — no unconditional counterexample family, but also no local obstruction).
The **upper wall is strongly but not absolutely constrained**: strict
alternation is admissible for every n, but only with d = a+b divisible by all
primes ≤ n/2 (minimal total span grows like k·e^{k/2}, k = n/2−1), which for a
real G(N) caps an alternating run at length ~O(log N). Small-gap high-peak
palindromes (e.g. the n=16 ratio 7/16 = 0.4375 frontier template) are
admissible but unrealized ≤ 2e7 — Dickson-type. Explicit realizations at small
N (G(22), G(26), G(34), G(58), G(90) — all genuine lower-wall failures in the
census) show the patterns are prime-real; the falsification survives locally
and dies only at the prime-k-tuples level, exactly as struct/wild2/prove_b
concluded, now with exact templates and certificates.

---

## 1. Setup, constraints, and the exact local-obstruction engine

Conventions: template = palindrome gap vector g (length n−1, even positive),
offsets s_i = prefix sums (s_1 = 0), elements a_i = r + s_i with free shift
r = a_1 ≥ 3 odd, N = 2r + s_n (so a_i + a_{n+1−i} = N automatically).
S = Σ A_i A_{i+1}, W = 3 − B + 2T1 + T0 (B = A_2 − A_{n−1}; T1/T0 tie-adjacency
counts, defs from dfpeak.py). Walls (newtool Thm 4, re-verified here on real
G(N) with 0 violations):
   upper fail ⟺ 5m > 2n ⟺ S < −3n/5 − W ;   lower fail ⟺ 5m < n ⟺ S > n/5 − W.

Constraints checked per template (core.py `constraint_report`): palindrome,
even positive gaps, C1 (odd elements — automatic), C2, C3/C4 (identities
I3/I4/I11), C5 (parity m ≡ ε mod 2), C6 (every strictly monotone run of s gaps
has run-sum ≥ s(s+1), hence s(s+1) ≤ Σg — automatic for even gaps, and the
√N-law s ≤ √span), G2 (m ≤ TV/4), tie mirror-pairing.  All extreme templates
below pass every check (the constraints never bind).

**Local admissibility engine (exact).** For each prime q: the shift r must
avoid r ≡ −s_i (mod q) for all i, except the exact "pins" r = q − s_i
(element a_i equals the prime q itself, ≤ 1 allowed per q). Free residues per
q are CRT-combined (count Π_q |F_q|, no materialization). If the CRT set is
empty, all pins from all q ≤ 47 are enumerated and value-checked by
deterministic Miller–Rabin (64-bit deterministic). Verdicts:
IMPOSSIBLE (with witness q) / PINNED (exact r found) / ADMISSIBLE (allowed
residue classes + density). An IMPOSSIBLE certificate is **rigorous**: for
every shift r there are ≥ 2 distinct elements ≡ 0 (mod q), both of which would
have to equal q.

## 2. Q1 — feasibility sweep: how far outside the walls

Exhaustive over ALL palindromic even-gap templates, alphabet {2,4,...,10},
n = 4..16 (sweep.py, 586k templates):

| n | Smin | Smax | mmax | maxUpMarg | maxLoMarg |
|---|---|---|---|---|---|
| 8 | −5 | 3 | 3 | −0.80 | 6.40 |
| 10 | −7 | 5 | 4 | 0.00 | 8.00 |
| 12 | −9 | 6 | 5 | 0.80 | 9.60 |
| 14 | −11 | 6 | 6 | 1.60 | 11.20 |
| 16 | −13 | 7 | 7 | 2.40 | 12.80 |

Exact extremes (verified): Smin = −(n−3) for n even (tie-free strict
alternation), −(n−5) for n odd (central tie); Smax = n−5 (Λ/V single-hump,
needs gaps up to 2⌊n/2⌋ — alphabet-limited in the table); mmin = 0 always
(flat gaps). Margin laws: **maxUpMarg = 0.4n − 4 (n even), maxLoMarg = 0.8n** —
both grow linearly, i.e. the walls are crossed with margins ~0.4n / ~0.8n
while satisfying every constraint. First upper violation at n = 12
(5·5 = 25 > 24); lower violation at every n ≥ 4 (m = 0).

## 3. Q2a — upper wall: the alternation characterization (main new structure)

Palindromic strict alternation (a,b,a,b,…,a), n = 2k+2 elements, d = a+b.
Exact local analysis over a,b ≤ 300, n = 8..20 (156,450 cases, 3,279
admissible), verifying the following **q-regime theorem** (all three
directions hold with 0 violations):

  * **q ≤ k+1 : admissible ⟹ q | a or q | d** (rigorous: otherwise {jd} and
    {jd+a}, j = 0..k, both cover Z/qZ, so every shift leaves ≥ 2 distinct
    elements ≡ 0 (mod q), both of which would have to equal q).
  * **k+2 ≤ q ≤ 2k+2 : admissible ⟹ q | a or q | d or a ≡ ±m·d (mod q),
    1 ≤ m ≤ q−k−2** (0 violations on the grid).
  * q ≥ 2k+3 : always admissible (two length-(k+1) APs cannot cover Z/qZ).
  * The converse fails only in the refined "q | a, q ∤ d" regime, where
    admissibility is decided by the pin analysis (k ≤ q−1, or an exact pin
    r = q − jd with j > k − q surviving all other primes) — handled exactly
    by the engine; a coarse sufficient-form check produced 4,486 mismatches
    there, all resolved by the pin logic.

**Minimal span of an admissible n-alternation** (grid-minimized, exact):
46 (n=8), 122 (n=10), 164 (n=12), 1262 (n=14), 1472 (n=16), 1702 (n=18),
1912 (n=20). The jump at n = 14 is Π_{q≤7}q = 210 | a·d; in general
Π_{q≤k+1}q | a·d forces **span ≥ k·d ≥ k·√primorial(k+1) ≈ k·e^{(1/2+o(1))k}**.
A real G(N) has span = N − 2a₁ ≤ N, so a strictly alternating palindrome
block inside G(N) has length n ≤ ~4 log N — the pure-alternation upper
excess is O(log N)-bounded per block for every fixed N. This is the
falsification-side cap: the maximal upper margin 0.4n−4 is combinatorially
available but arithmetically priced at super-exponential span.

Consequences (verified on the grid, exact counts in sweep.out):
  * n = 12, (a,b) = (2,8)/(6,24): IMPOSSIBLE (witness q = 5 or 7);
    (a,b) = (66,84): PINNED r = 7 (N = 830) — the only pin survivor in the grid;
    (a,b) = (42,18): ADMISSIBLE (a ≡ 0 mod 7 frees a residue class) — realized
    at r = 11, N = 364 (12 primes in mirror position).
  * n = 14, (10,200): d = 210 = 2·3·5·7: ADMISSIBLE (q ≤ k+1 = 7 all divide d;
    a ≡ ±m d mod q for q = 11, 13), no hit ≤ 2e7.
  * n = 16, (20,190): ADMISSIBLE (ratio 7/16 = 0.4375).
  * **No absolute cap on n** (d ≡ 0 mod primorial up to k+1 suffices); the cap
    is the span price above.
  * The boundary case n = 10 (m/n = 0.4 exactly on the wall) is freely
    admissible for (a,b) = (2,28) but has **no realization up to r = 1e9**
    (deep search); HL expects the first hit around r ~ 3e9.

Mixed frontier: exhaustive over admissible palindromes (alphabet {2..10}):
max admissible upper margin = 0.4n − 4 with ratio 7/16 = 0.4375 at n = 16
(template (6,10,2,10,2,10,2,4,2,10,2,10,2,10,6)), 8/18 = 0.4444 at n = 18,
9/20 = 0.45 at n = 20, **10/22 = 0.4545 at n = 22** — exactly the census
global max ratio 10/22 (N=2398, t=1); the ratio approaches 1/2 as n grows
(long admissible alternation with huge gaps). Odd n ≤ 15 have **no**
admissible template with m/n ≥ 0.3 (n odd: m even, max m = 2⌊(n−3)/4⌋, and
the max-m templates are all locally impossible).

Real G(N) comparison: the census t=0 records 52/125 = 0.416 (N=4834) and
50/118 = 0.4237 (N=5188) sit inside the admissible frontier; the actual gap
templates of G(4834) and G(5188) are themselves PINNED (a_1 = 3 and a_1 = 17),
i.e. their offset sets cover Z/qZ for every q ≤ 47 and the realization rides on
the single prime exception — the engine independently re-derives them.

## 4. Q2b — lower wall: no local obstruction (falsification survives locally)

  * **Flat-h**: offsets {0, h, 2h, …, (n−1)h}: admissible iff for every prime
    q: q | h or n < q. Hence h = 2·Π_{q≤Q}q is admissible for ALL n (offsets ≡
    {0} mod every q ≤ Q). Realizations (9-term APs, all prime):
    h = 210, n = 9: r = 199, N = 2078 (also r = 564973); h = 2310, n = 9:
    r = 80761, N = 180002; h = 210, n = 5: r = 97021 (N = 194882), r = 300301.
    h = 210, n = 17: IMPOSSIBLE (witness q = 11); h = 2310, n = 17: IMPOSSIBLE
    (q = 13); h = 30, n = 9: IMPOSSIBLE (q = 7).
  * **Λ/V single-hump n = 5** (gaps (a,b,b,a)): admissible mod 3 ⟺ b ≡ 0
    (mod 3) — verified; realized: Λ(2,(2,6)) → r = 3, N = 22, G(22) EXACTLY
    the template, m = 0 (lower fail); Λ(2,(4,6)) → N = 26 EXACT, m = 0;
    V(2,(12,6)) → r = 5, N = 46; Λ(2,(6,12)) → r = 11, N = 58 with
    G(58) = {5,11,17,29,41,47,53}, m = 0 (lower fail); flat h=6, n=5 → r = 5,
    N = 34, G(34) has m = 0 (lower fail). All are genuine census failures.
  * **Λ/V with s ≥ 3** (n ≥ 7): all small-gap versions IMPOSSIBLE (Λ(4,6,8)
    and (6,12,18) killed mod 3 / mod 5; witnesses in library).
  * Lower frontier: the n = 16 admissible best (m = 0, margin 0.8n, template
    (4,6,6,6,2,6,6,4,6,6,2,6,6,6,4)) is PINNED at r = 7, N = 90
    (16 primes in mirror position inside G(90); G(90) itself: n = 18,
    m = 4, ratio 0.2222 — passes, extras re-fill the peaks).

## 5. Embeddability verdicts (task questions a–c)

**(a) Local obstructions — do they rule the templates out?**
For the lower wall: NO (flat-h admissible for all n; realized for n ≤ 9).
For the upper wall: strict alternation is ruled out only in its
small-gap/many-element regime: any (a,b) alternation of length n = 2k+2 needs
Π_{q≤k+1}q | a·d, so small-gap alternation beyond n ≈ 12–14 is provably
impossible (certificates: q = 5 kills n ≥ 8 (2,4); q = 7 kills n = 12 (6,24)
and n ≥ 14 whenever 7 ∤ a·d); large-gap alternation is admissible at every n
but costs span ≥ k·e^{k/2}, i.e. cannot occur in any G(N) beyond length
~4 log N. Every impossible case carries a **provable combinatorial lemma**:
the q-covering argument plus the pin-value analysis are fully deterministic
(the engine enumerates all pins and MR-certifies them; an IMPOSSIBLE verdict
has no loophole for any shift r, including pins at arbitrarily large q, since
any realization with r ∉ CRT-set is a pin at some q ≤ Q).

**(b) Explicit N.** Realized templates (all prime, mirror-closed):
alternation n=12: (42,18) at N=364, (66,84) at N=830 (subset realizations;
G(364): 28→11 ratio 0.3929, G(830): 44→14 ratio 0.3182 — extras wash out the
violation, both pass); Λ/V/flat lower templates at N = 22, 26, 34, 46, 58, 90
(exact G(N) for 22 and 26: m = 0 failures); 9-term APs at N = 2078, 180002,
4719362. The deep search for the on-the-wall n=10 (2,28) alternation found
nothing ≤ 1e9.

**(c) Counterexample family?** No unconditional one: every locally admissible
template embeds for infinitely many N iff a Dickson-type prime-k-tuples
statement holds for its offset set; conversely every wall-crossing template
that fails locally yields a provable impossibility lemma (see §3, §4). The
small-N realizations (22, 26, 34, 58, 90) are finite-size counterexamples
already inside the known 302-failure census — the templates are prime-real,
and the large-N question is exactly the k-tuples wall, matching
struct/wild2/prove_b. New unconditional content: the q-regime alternation
theorem (span ≥ k·√primorial(k+1)), the n=5 mod-3 Λ/V lemma, the flat-h lemma,
and the exhaustive small-n admissible frontier (0.4n−4 upper, 0.8n lower, with
the 0.4375/0.4444 ratio records and the odd-n no-admissible-violator fact).

## 6. Files

* `core.py` — stats/walls (Thm-4 equivalence, 0 violations on real G(N)),
  C1–C6 checks, exact local-admissibility engine (CRT + pins + deterministic
  MR), sieve, G(N), embedding search.
* `sweep.py` / `sweep.out` / `sweep_progress.txt` / `frontier.json` — Q1
  extremes, alternation grid verdicts, Λ/V/flat families, deep search,
  small-n admissible frontier.
* `frontier2.py` / `frontier2.out` / `frontier2_progress.txt` — extended
  frontier n = 18..22; alternation q-regime theorem: necessary directions
  verified with 0 violations on 156,450 grid cases (3,279 admissible);
  min-span growth table.
* `library.py` / `library.json` — the 24-entry template library with
  verdicts, certificates, realizations and G(N) statistics.
* `REPORT.md` — this report.
