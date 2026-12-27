# Constant-lifting contradiction probe — verdict: closed as a non-route

Workdir: F:\GoldBach\hpe_work\lift  (subagent hpe-lift, 2026-12-27)
Inputs: MISSION.md (H2.3_Fq PROVEN q>10²⁰⁰ GWX / q=p^k>685090p² SS; ℤ transfer failed at
primality — integer chains embed in F_q[t] only as constants = units ≠ irreducibles);
fqpaper2\main.tex (Theorem A, Hypothesis hyp:corr, exact constants/regimes);
fq\REPORT.md + fqsharp\REPORT.md (transfer principle + the small-q void).

## 0. The idea under probe

Suppose a ℤ counterexample family exists: infinitely many even N with a wall-failing
Goldbach chain G(N)={p: p, N−p prime}, gaps g_i, peaks m, and either 5m>2R (U-fail) or
5m<R (L-fail). The "constant-lifting contradiction" idea: transport such a chain into
F_q[t] and force a violation of the PROVEN F_q theorem (Theorem A) at small q.

**Verdict up front: impossible.** Every candidate embedding fails on at least one of the
three structures that a transport must preserve. No ℤ counterexample family can leak into
the F_q world, because there is no channel between them.

## 1. The F_q theorem's hypotheses (what a transport must trigger)

Theorem A (main.tex) asserts, for q odd with EITHER q>10²⁰⁰ (GWX, δ=1/24) OR
q=p^k>685090·p² (SS, all-k Chowla), and for all n≥n₀(q) (n₀<3 in GWX) and all N∈F_q[t]
of degree n with lc(N)=2:

    5m ≥ R  (L-wall)   and   5m ≤ 2R  (U-wall),

where R=|G(N)|, G(N)={A monic irreducible, deg A=n : N−A irreducible}, ordered by value
v(A)=Σ a_i q^i (degree-then-lex), gaps g_i=v(A_{i+1})−v(A_i), m=#strict peaks.

The regime bound is load-bearing: for q≤10²⁰⁰ the theorem is **void** (Open Problem
op:smallq; the fixed-small-q binary-Goldbach / k≥2 correlation with power-saving error is
open and is the function-field mirror of ℤ binary Goldbach). A contradiction requires
producing, for some q **in the proven regime**, a genuine wall-failing G(N′).

## 2. The transport requirement: three structures, one map

For a map Φ from ℤ-prime-chains to F_q[t]-irreducible-chains to manufacture a
counterexample to Theorem A, Φ must simultaneously preserve:

  (i)  primality ↔ irreducibility   (so Φ(G(N)) ⊆ G(N′) for some N′),
  (ii) integer order ↔ value order  (so the gap/peak order statistic — the wall — survives),
  (iii) the Goldbach involution p↦N−p ↔ A↦N−A (so the *pairing* structure of G(N) survives).

No map preserves all three. Each of the three candidate embeddings preserves at most one.
This "no commutative square" is the whole story; details per candidate below.

## 3. Candidate A — constant coefficients (ℤ → F_q via reduction mod q)

Map p ↦ p̄ ∈ F_q (a constant polynomial).

**Precise failure — three independent breaks:**

1. **Constants are units, not irreducibles.** F_q[t] is a Euclidean domain (PID/UFD). Its
   units are exactly F_q^× (the nonzero constants). An irreducible is, by definition, a
   nonzero NON-unit p with p=ab ⟹ a or b a unit. Every element of degree 0 is either 0 or a
   unit, hence never irreducible. So p̄ is never an irreducible of F_q[t]. (This is the
   sentence already in MISSION.md — "integer chains embed as constants, which are units not
   irreducibles" — stated here with the exact reason.)
2. **Degree mismatch.** G(N′) requires deg A = deg N′ = n ≥ 3 (binary Goldbach content).
   A constant has degree 0 ≠ n. Even containment fails.
3. **Primality is annihilated by mod-q.** ℤ → F_q is a ring homomorphism (surjective); it
   sends every prime p∤q to a *unit* (an element of F_q^×) and p|q to 0. The entire
   primality structure collapses to "unit or zero" — no irreducibility information survives.
   The image of {p: p, N−p prime} is a multiset of units with zero/undefined gaps; the wall
   cannot even be articulated.

Verdict A: **fails at irreducibility** (units), at degree (0≠n), and at primality (mod-q
annihilation). Produces no non-degenerate chain. No contradiction.

## 4. Candidate B — base-q digit polynomials (ℤ → F_q[t], p=Σa_i q^i ↦ Σa_i t^i)

Map p=Σ_{i≤n} a_i q^i (0≤a_i<q) to P(t)=Σ a_i t^i. This is a bijection between
[0,q^{n+1}) and polynomials of degree ≤n, and v(P)=P(q)=Σa_i q^i, so **v is exactly the
integer digit value** — i.e. this map DOES preserve order (structure (ii)). That is the one
thing it gets right, and it is the trap: order-preservation is necessary but far from
sufficient.

**Precise failure — the other two structures break, plus a scale mismatch:**

1. **Not a ring homomorphism (carries break the Goldbach relation).** ℤ addition has
   carries; F_q[t] addition is carry-free digit-wise addition mod q. Hence the identity
   N = p + (N−p) over ℤ does NOT lift to P + (N−p)̂ = N̂ as a polynomial identity unless the
   digit expansions of p and N−p sum to N's expansion digit-wise with no carries — which
   fails generically. The transported set does not satisfy A + (N−A) = N′, so it is not
   G(N′) even as a set. Structure (iii) is destroyed.
2. **Irreducibility is not preserved.** There is no relation between "p prime in ℤ" and
   "digit-expansion of p irreducible in F_q[t]". A prime's digit-polynomial is essentially a
   random polynomial (irreducible with probability ~1/n, not 1), and an irreducible
   polynomial's value v(P)=Σa_i q^i is an essentially arbitrary integer (e.g. v(t^n+1)=q^n+1,
   generically composite). Structure (i) is destroyed. The digit map carries {p prime} to a
   set that is generically disjoint from any G(N′).
3. **The F_q "gap" is a different statistic.** Even granting (1)(2), the value-gap sequence
   of G(N′) is the spacing between values of MONIC IRREDUCIBLE degree-n polynomials, which
   live on scale q·n² (≈q^{n-1}/n² irreducibles spread over [q^n,q^{n+1})), NOT on scale
   log N. The ℤ gap/curvature/peak statistic (primes spaced ~log N, Dickson-level
   obstructions) is a wholly different object. The order statistic of the ℤ prime set does
   not become the order statistic of an F_q irreducible set; it becomes the order statistic
   of a set of digit-polynomials that is not G(N′).
4. **Scale mismatch: any q satisfying the hypothesis trivializes the object.** The theorem
   needs q>10²⁰⁰ (GWX). The digit embedding of a ℤ counterexample at size N gives
   deg N̂ = ⌊log_q N⌋+1 ≈ log N / (200 ln 10) ≈ log N / 460. For the ℤ family to have R→∞
   elements one needs N→∞, but at q>10²⁰⁰ the degree n ≈ log N/460 stays far below R ≈
   N/log²N, and far below the value-space needed to hold R distinct gaps. Conversely, any
   small q (where deg N̂ ≈ log N/log q is large enough) lands in q≤10²⁰⁰ — exactly the void
   regime where Theorem A does not apply. Either way there is nothing to contradict.

Verdict B: **fails at additivity (carries), at irreducibility (not preserved), and on a
scale mismatch** (large-q ⟹ degenerate degree; small-q ⟹ theorem void). The one thing it
preserves (order) is applied to a set that is not G(N′). No contradiction.

## 5. Candidate C — sparse interpolation (ℤ primes → scattered-exponent irreducibles)

Idea: interpolate the ℤ prime values p_1<…<p_R as evaluations of a sparse polynomial
P(t)=Σ_j t^{e_j}, hoping P is irreducible and its value-order "reproduces" the ℤ gap list.

**Precise failure:**

1. **No functorial map.** There is no homomorphism, nor any structure-preserving injection,
   from (ℤ primes with integer order + involution p↦N−p) into (F_q[t] irreducibles with
   value order + involution A↦N−A). Sparse interpolation produces SOME irreducible
   polynomials with SOME value-order statistic, but there is no control linking that
   statistic to the ℤ wall-failure: the exponents/coefficients needed to "encode" the ℤ gaps
   are themselves a non-injective, non-structure-preserving image of the ℤ gaps.
2. **Irreducibility-forcing sparsity erases the order statistic.** To force P irreducible
   (Eisenstein/Perron-type criteria over F_q[t]), the top exponent must dominate, i.e. P is
   lacunary with v(P) ≈ q^n + (low-order terms). Then all such P live in a tiny interval
   [q^n, q^n+O(q^{n−1})] and the consecutive value-gaps are governed by the low-order
   coefficient vectors — a pure F_q-coefficient structure carrying no ℤ information. The
   wall statement 5m vs 2R is a statement about a SPECIFIC ordered list; interpolation maps
   the ℤ list to an F_q list whose gap statistic is unrelated. Structure (ii) is destroyed
   precisely because structure (i) was forced.
3. **Scattered exponents ⟹ meaningless order statistic** (the task's own phrase, confirmed):
   the exponents where irreducibility can be guaranteed are exactly the "scattered" ones
   where consecutive-value order carries no ℤ gap/curvature content. There is no interpolation
   basis in which (a) P is provably irreducible, (b) the value order reproduces the ℤ prime
   order, and (c) the involution A↦N−A matches p↦N−p — the three desiderata are mutually
   exclusive under interpolation.

Verdict C: **fails at structure (ii) vs (i)** — irreducible sparse polynomials exist, but the
sparsity that guarantees irreducibility is exactly what erases the order statistic. No
contradiction.

## 6. The reverse direction — do the F_q constants constrain ℤ? (No)

Task (3): could the proven F_q constants (q>10²⁰⁰, q>685090p²) imply a ℤ-side "transfer
lower bound" on how bad a ℤ chain can be?

**Answer: no.** Precise reasons:

1. **The constants are field-size thresholds, a parameter ℤ does not possess.** q>10²⁰⁰ and
   q>685090p² are exactly where the geometric machinery (Deligne RH / geometric Burgess /
   ratios of L-functions) yields power-saving in q that beats the combinatorial error budget.
   They measure how large the FIELD must be for the genus/degree of the relevant cover
   (super-exponential in n) to be dominated. ℤ has no such parameter.
2. **ℤ is the degenerate (q=1 / constant-field) limit — the opposite of the proven regime.**
   The function-field analogy places ℤ at the "small constant field" end; the proven F_q
   results live at the LARGE-q end, where "degree" is the natural size and the value order
   collapses to degree-then-lex. The q→∞ limit ERASES ℤ structure (primes, carries, prime-gap
   order); it does not limit to it. Hence nothing proven at large q descends to q=1.
3. **A "transfer lower bound" would BE GCH, which is open.** The transfer principle (fq
   REPORT) extracts the ℤ-side arithmetic kernel: the F_q theorem becomes a ℤ theorem iff the
   level-3 consecutive-gap correlation (GCH / H2.3 / S-FLUC) is controlled over ℤ. The F_q
   result is the statement "this correlation is a THEOREM in the large-q function-field world
   and an open CONJECTURE in the integer world". If the F_q theorem implied any quantitative
   ℤ bound (e.g. "no ℤ chain can fail the U-wall"), then — because the combinatorial reduction
   Thm 4/5 is a kernel-checked ring-independent theorem — that bound would prove GCH over ℤ.
   GCH is open; hence the F_q theorem implies no such bound. The one-way implication is
   already known and goes ℤ(GCH) ⟹ full transfer, never the reverse.
4. **The only ℤ-side content of the F_q theorem is evidential, not quantitative.** It pins
   down that the constants 1/5, 2/5, 4/15, 8/15 transfer verbatim and that the combinatorial
   layer is shared — plausibility evidence FOR the ℤ statement. It yields no constraint on
   the ℤ gap process, because the mechanism that makes the F_q correlation a theorem
   (Frobenius/étale cohomology, exact functional equations) has no ℤ analogue at the needed
   level (its ℤ analogue is exactly GCH / EH-type level of distribution, which is the wall).

## 7. Verdict

**Constant-lifting is closed as a non-route.** The three candidate embeddings — constant
coefficients, base-q digit polynomials, sparse interpolation — each fail on at least one of
the three structures a transport must preserve:

| map | (i) primality↔irreducibility | (ii) order↔value-order | (iii) p↦N−p ↔ A↦N−A |
|---|---|---|---|
| constant (mod q) | ✗ units/zero, never irreducible | ✗ collapsed to one field | ✗ |
| base-q digits | ✗ generic failure | ✓ (v=digit value) | ✗ carries break additivity |
| sparse interpolation | ~ (forcible, uncontrolled) | ✗ sparsity erases order | ✗ |

No candidate produces a NON-degenerate F_q[t] irreducible chain whose wall-failure
contradicts GWX/SS; the proven-ness of Theorem A already entails that no wall-failing G(N′)
exists in the proven regime, and the (doomed) constant-lifting idea is the attempt to
construct one from ℤ — an attempt with no transport channel. The reverse direction carries
no constraint back to ℤ (the constants are field-size thresholds in the large-q limit;
ℤ is the degenerate q=1 limit; a transfer lower bound would be GCH itself, which is open).
This is the honest expected answer, now with each failure documented.

No submission.
