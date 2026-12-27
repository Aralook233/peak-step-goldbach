# disp2 report — L²-dispersion attack on the almost-all E_N = o(n) via IE cancellation (L-goldbach-hpe18v-peaks)

Workdir `F:\GoldBach\hpe_work\disp2`. **No submission.** Briefings read:
`gtzie/REPORT.md`, `h23mom/REPORT.md`, `rhnote/uniform_h_second_moment.md`,
`lsr/REPORT.md`, `cotscan/REPORT.md`, `atg/REPORT.md`, `u24/REPORT.md`,
`level3/REPORT.md`, `cover/REPORT.md`, `newtool/hpe-epsilon/hpe_notes.md`.
All constants computed with the math engine (values in §9).

## 0. Verdict (up front)

**The L²-dispersion route is a restatement, not a reduction. The core idea —
the CROSS term cancels the IE divergence because "the model main term matches at
leading GTZ level" — fails on two independent counts, each of which is the W2 wall
in a new disguise. The far diagonal Σ_N |U3|² is NOT a GTZ-countable system
(correction to the plan), and the rh uniform second moment is the wrong tool
(between-N shift, not within-N gap). Strongest provable statement = the trivial
Chebyshev density |B(X)| ≪ X; the almost-all theorem is exactly H23-L2 = GCH in
L² form, re-derived through the dispersion identity with explicit constants.**

The four conclusions, in order:

1. **Exact identities delivered (task 1).** The L² identity
   `|L3|² = |U3|² − 2Re(U3·conj(U3−L3)) + |U3−L3|²` is the elementary
   `|a−b|²` identity; the "cancellation" is literally the double-IE expansion
   `|L3|² = Σ_{k,k'≥0} (−1)^{k+k'} T_k conj(T_{k'})` (§2). Both exact per N.

2. **The far diagonal is NOT GTZ-countable (correction).** `U3 = Σ_{4-tuples} ζ^{c·x}`
   has `|U3|² = Σ_{T,T'} ζ^{c·(T−T')}` — a **character-twisted** 16-prime sum.
   GTZ counts *untwisted* prime values of linear forms; it gives only the
   diagonal `T=T'` piece `Σ_N C(n,4) = α∞Πα_p·X⁵/log⁸X` (complexity 3). The
   off-diagonal is `Σ_N Π_{j=1}^4 |F_G(c_j)|²`, whose correction to `n⁴` is the
   **within-N binary correlation** `ρ_N(d) = #{s : s, s+d ∈ G(N)}` at shifts
   `d ~ log²N` — exactly W2 (§3). (The plan's "32-form system" is a miscount:
   the object is 16-prime, and it is not a GTZ form.)

3. **The cross term is the IE divergence, and "leading-order match" is false.**
   `2Re(U3·conj(U3−L3)) = 2Re Σ_{k≥1}(−1)^{k−1} U3 conj(T_k)` is a divergent
   alternating series of finite-complexity terms (complexity `7+k`), each with
   main term `Θ(X^{9+k}/log^{16+2k}X)`. The model `nμ` sits at `X²/log²X`; the
   decoupled object `U3` sits at `X⁵/log⁸X` — a gap of **X³/log⁶X = 1.62×10¹¹**,
   so there is no leading order at which they match. The cancellation demanded is
   a `X²/log⁴X = 2.98×10⁷`-fold resummation of the double-IE down to the
   small-span residue = the joint gap law (GCH) (§4).

4. **The rh uniform second moment does not enter.** `Σ_{n≤X} r(n)r(n+h) =
   𝔖(h)X³/log⁴X(1+O_A(log^{-A}X))` is a **between-N** (shift `h`) level-1
   statement (4 primes, 2 Goldbach pairs at different sums). The obstruction is
   the **within-N** (gap `d`) binary correlation `ρ_N(d)` (reflected 4-prime at
   `d ~ log²N`). These are distinct objects; averaging over N does not convert
   one into the other (§5).

**Bottom line: DEAD as a proof route.** `Σ_N |L3−nμ|² = o(X³/log⁴X)` is H23-L2
(equivalently GCH/S-FLUC in L² form), and the dispersion identity re-derives it
as "the double-IE series cancels to `o(X³/log⁴X)` after model subtraction" — the
same wall atg/h23mom/lsr/level3 reached, now at the level of the averaged
`|L3|²`. The one positive, provable item is the trivial bound + the free
short-range part (h23mom Thm 2), reproduced here.

---

## 1. Setup

N even; `G(N) = {x_1 < … < x_n} = {p ∈ [3,N−3] : p, N−p prime}`, `n = r(N)`.
Gaps `g_i = x_{i+1} − x_i` (palindrome `g_j = g_{n−j}`); second differences
`d_i = g_i − g_{i−1} = x_{i+1} − 2x_i + x_{i−1}` (`i = 2..n−1`, antisymmetric
`d_i = −d_{n−i+1}`); `D = max|d_i|`, `q = 2D+1`, `ζ = e^{2πi/q}`. Windows
`w_j = ζ^{a d_j + b d_{j+1}}` (`j = 2..n−2`), `L3(a,b) = Σ_j w_j`.

Telescoping (exact, hpe_notes §1.1): `a d_j + b d_{j+1} = c·(x_{j−1},x_j,x_{j+1},x_{j+2})`
with `c = (a, b−2a, a−2b, b)`, `Σc_j = 0`. Hence `L3` is a sum over **consecutive
4-windows** of `G(N)` of the monomial `ζ^{c·x}`. Model `M = n μ`, `μ = Ĝ(−a)Ĝ(a−b)Ĝ(b)`,
`Ĝ(t) = (1/n)Σ_{i=1}^{n−1} ζ^{t g_i}`. Defect `D(N) = L3 − nμ`. The desk statistic
is `E_N = S + (n−3)/3`, `S = Σ_{i=2}^{n−2} sign(d_i)sign(d_{i+1})`; target
**almost-all H2.3**: `E_N ≥ −(4n/15 + o(n))` for all but `o(X)` even `N ≤ X`.

## 2. The exact identities (task 1)

**Def.** For a sorted 4-tuple `p = (p1<p2<p3<p4) ∈ G⁴`, let
`m(p) = #{r ∈ G : p1 < r < p4}` (interior G-points, including `p2,p3`).

**Prop 1 (IE, exact — gtzie Prop 1 restated).** `1_{consec}(p) = [m(p)=2]`, and

```
1_{consec}(p) = Σ_{k=0}^{m(p)−2} (−1)^k C(m(p)−2, k).
```

**Def.** `T_k(N) := Σ_{p1<p2<p3<p4} ζ^{c·p} · C(m(p)−2, k)` — equivalently
`T_k = Σ_{p1<p2<p3<p4} Σ_{p1<r1<…<rk<p4} ζ^{c·p} · 1_{p_j, r_i, N−p_j, N−r_i all prime}`
(the `r_i` are unmarked: coefficient 0, no phase). Then

```
L3 = Σ_{k≥0} (−1)^k T_k ,   T_0 = U3 := Σ_{all 4-tuples} ζ^{c·x} ,          (IE)
U3 − L3 =: V = Σ_{k≥1} (−1)^{k−1} T_k = T_1 − T_2 + T_3 − … .                (V)
```

**Prop 2 (L² identity, exact).** `L3 = U3 − V` gives

```
|L3|² = |U3|² − 2Re(U3 · conj(V)) + |V|² ,                                    (★)
```

and, expanding (IE) twice, the **double-IE**:

```
|L3|² = Σ_{k,k'≥0} (−1)^{k+k'} T_k conj(T_{k'}) .                            (★★)
```

The plan's cross term is `2Re(U3·conj(V)) = 2Re Σ_{k≥1}(−1)^{k−1} U3 conj(T_k)`,
and `|V|² = Σ_{k,k'≥1}(−1)^{k+k'} T_k conj(T_{k'})`. So (★) is a *rearrangement*
of the double series (★★): "the cross term cancels the divergence" is identical
to "the double-IE resums correctly".

**Prop 3 (defect, exact).**

```
Σ_N |D(N)|² = Σ_N|L3|² − 2Σ_N Re(L3·nμ̄) + Σ_N n²|μ|²
            = [Σ_N|U3|² − 2Σ_N Re(U3 V̄) + Σ_N|V|²] − 2Σ_N Re(L3·nμ̄) + Σ_N n²|μ|² .
```

## 3. The far diagonal is character-twisted, not GTZ (correction)

The level-1 twisted binary sum is `F_G(t) = Σ_{s∈G(N)} ζ^{t s}` (hpe_notes §1.2).
The *ordered decoupled product* is `Ũ3 := Π_{j=1}^4 F_G(c_j)`, and
`U3 = Ũ3 −` (coincidence corrections) (the corrections are sums over `≤ 3`
distinct elements = level 1–2, strictly lower complexity).

**Prop 4 (far-diagonal decomposition, exact).** With the within-N binary
correlation `ρ_N(d) := #{s : s, s+d ∈ G(N)}` and its Fourier transform
`ρ̂_N(t) := Σ_{d≠0} ρ_N(d) ζ^{t d}`:

```
|F_G(t)|² = Σ_{s,s'} ζ^{t(s−s')} = n + ρ̂_N(t) ,
|Ũ3|²  = Π_{j=1}^4 (n + ρ̂_N(c_j))
       = n⁴ + n³ Σ_j ρ̂_N(c_j) + n² Σ_{j<j'} ρ̂_N(c_j)ρ̂_N(c_{j'})
         + n Σ_{j<j'<j''} ρ̂_N(c_j)ρ̂_N(c_{j'})ρ̂_N(c_{j''}) + Π_j ρ̂_N(c_j) .
```

Consequences:

* **The diagonal `n⁴` is GTZ.** `Σ_N n⁴ = Σ_N r(N)⁴` is the 4th moment of the
  Goldbach function = 4 ordered pairs sharing N = 8 primes in 5 variables,
  complexity 3 (atg T1): `Σ_N C(n,4) = α∞Πα_p·X⁵/log⁸X(1+o(1))`, provable today.
* **The off-diagonal is the W2 wall.** Every correction term contains
  `ρ_N(d) = #{s : s, s+d, N−s, N−s−d prime}` — the **reflected** 4-prime count at
  gap `d` (u24 Lemma 1 / level3 Thm R3). Summed over N and over `d` with the
  character `ζ^{c_j d}` it becomes a **16-prime character-twisted** correlation at
  four frequencies `c_1,c_2,c_3,c_4`. This is precisely level3's object `A_h`
  aggregated: not a single linear system, not level-1.

**Correction to the plan.** The plan calls `Σ_N|U3|²` "a GTZ-countable 32-form
system". It is (i) a 16-prime object (8 elements × 2 mirror primes), not 32-form;
(ii) **character-twisted** — GTZ's Main Theorem applies to `Σ 1_{ψ_i(x) prime}`,
  i.e. the constant character, and gives nothing for the oscillatory weight
  `ζ^{c·(T−T')}`. Only the diagonal (`T=T'`, weight ≡ 1) is GTZ-countable, and it
  is the `n⁴`/`C(n,4)` term. The rest is the open joint-gap content.

**Scale bookkeeping (why the diagonal cannot be separated off).** Trivially
`|U3|² ≤ C(n,4)²`, so `Σ_N|U3|² ≤ Σ_N n⁸ ~ X⁹/log¹⁶X = 8.24×10³⁵` at `2²⁰`.
Bringing this down to the model scale `Σ_N n⁴ ~ X⁵/log⁸X = 9.29×10²⁰` *already
requires* `ρ̂_N(c_j) = o(n)` after averaging — i.e. the level-2 equidistribution of
the within-N gap correlation — and even that only reaches `X⁵/log⁸X`, still
`X²/log⁴X = 2.98×10⁷` above the target `X³/log⁴X`.

## 4. The cross term: where the IE re-enters, and that it does NOT cancel in L²

**Prop 5 (each cross term is finite-complexity).** `U3 conj(T_k)` is a sum over
two 4-tuples and `k` interior points: `8+k` elements = `16+2k` primes, in
`9+k` free variables, complexity `7+k`. For fixed `k` GTZ gives
`Σ_N U3 conj(T_k) = 𝔖'_k · X^{9+k}/log^{16+2k}X (1+o(1))`. Hence

```
2Re Σ_N U3 conj(V) = 2Re Σ_{k≥1} (−1)^{k−1} 𝔖'_k X^{9+k}/log^{16+2k}X ,
|V|²  summed      = Σ_{k,k'≥1} (−1)^{k+k'} 𝔖''_{k,k'} X^{9+k+k'}/log^{16+2k+2k'} .
```

With `z = X/log²X`, the `k`-th cross term has ratio `T_{k+1}/T_k = z/(k+1)` and
the double series peaks at `k ≈ k' ≈ z = 5456`, magnitude `~ 10^4739` (§9), to be
cancelled to `X³/log⁴X ~ 10^13`. This is the gtzie divergent-alternating-series,
**squared**.

**Why "leading-order match" is false (the two gaps).**

```
true window sum (model)      : Σ_N n ~ X²/log²X      = 5.72×10⁹   (scale of nμ)
decoupled all-tuples (U3)    : Σ_N C(n,4) ~ X⁵/log⁸X = 9.29×10²⁰  (scale of T_0)
gap                          : X³/log⁶X              = 1.62×10¹¹  (> the 6.8×10⁹ of atg T6)
```

`nμ` is a data-dependent (empirical-`Ĝ`) object at `X²/log²X` (gtzie §5); `U3 =
T_0` is at `X⁵/log⁸X`. They do not match at any leading order: the model is a
small-span residue at relative depth `log⁶X/X³ = 6.16×10⁻¹²` inside `T_0`'s main
term (gtzie §3). Consequently the cross term `U3 conj(V)` has no "model-matched
leading piece" to cancel against `|U3|²`: the only cancellation available is the
full IE resummation, which is exactly the joint gap law.

**Exact statement of the wall in L² form.**

> **H23-L2 (dispersion form).** For every frequency `(a,b)`,
> `Σ_{even N≤X} |L3(a,b;N) − n(N)μ(a,b;N)|² = o(Σ_N n(N)²) = o(X³/log⁴X)`.

This is equivalent (h23mom Thm 4 + §5) to `Σ_N E_N² = o(X³/log⁴X)` and hence to
almost-all H2.3. Through (★★) it is the statement that the double-IE series
`Σ_{k,k'}(−1)^{k+k'} Σ_N T_k conj T_{k'}` cancels, after the model subtraction, to
`o(X³/log⁴X)` — i.e. to relative accuracy `log⁴X/X² = 3.36×10⁻⁸` of the
diagonal `Σ_N n⁴`. This is GCH, not a consequence of any single-system GTZ
theorem.

## 5. The rh uniform second moment is the wrong tool

rhnote proves `Σ_{n≤X} r(n)r(n+h) = 𝔖(h)X³/log⁴X(1+O_A(log^{-A}X))` uniformly in
`h ≤ X^{1−ε}`. This is a **between-N** statement: it correlates `r(n)` and
`r(n+h)` across *different* Goldbach sums (4 primes, 2 pairs at sums differing by
`h`). The L²-dispersion obstruction is the **within-N** correlation
`ρ_N(d) = #{s : s, s+d ∈ G(N)}` (reflected 4 primes at gap `d` inside a single
N). The two are different: `Σ_N ρ_N(d)` involves the fixed-shift prime count
`#{s ≤ X : s, s+d prime}` (the twin-prime-type object), which only the character
`ζ^{td}` diagonalizes to `|S(t)|²` (a level-1 Vinogradov sum). That diagonalization
works for the *single-frequency* second moment

```
Σ_N |F_G(t)|² = ∫_0^1 |S(α + t/q)|² |S(α)|² dα   (level-1, circle method, provable)
```

but it does **not** extend to the four-frequency product `Σ_N Π_j |F_G(c_j)|²`:
summing over N couples the four frequencies into a 16-prime (level-2/3)
correlation that the shift-`h` moment `Σ r(n)r(n+h)` never sees. So rhnote enters
only where the problem is already level-1; the wall (within-N `ρ_N`) is untouched.

## 6. E_N vs L3: the X-term gap (a second, independent obstruction)

Even granting full L² control of every `L3(a,b)`, the desk statistic does not
follow. The exact identity `S = 4·SDD + X` (hpe_notes Thm 5) writes `S` as a
cot-weighted combination of `L3(a,b)` **plus** the sign·magnitude mixed-moment
term `X = (2/q)Σ[d_i sign(d_{i+1}) + d_{i+1} sign(d_i)] − (4/q²)Σ d_i d_{i+1}`.
`X` is **not** a function of the `L3` window sums (cover §5): it is the "sign·|d|"
correlation, invisible to the Fourier projection. Hence the L²-dispersion of `L3`
controls only the cot-weighted piece `4Δ_cot`, not `ΔX`; the almost-all `E_N = o(n)`
needs `ΔX` separately (hpe_notes §2.4). This is an obstruction of the same depth
(W2) independent of the IE divergence.

## 7. Strongest provable statement and the exact obstruction (task 3)

**Provable today (unconditional):**

1. **Exact identities** (★),(★★),(IE), Prop 4 — §2, §3.
2. **Per-fixed-k GTZ asymptotics.** `T_k = 𝔖_k X^{5+k}/log^{8+2k}X(1+o(1))`,
   `Σ_N U3 conj(T_k) = 𝔖'_k X^{9+k}/log^{16+2k}X(1+o(1))`, `Σ_N C(n,4) =
   α∞Πα_p X⁵/log⁸X(1+o(1))` — all nondegenerate finite-complexity systems
   (GT 2010 / GTZ 2012 / GT 2012).
3. **Trivial second moment.** `Σ_N |L3 − nμ|² ≤ 4 Σ_N n² = 4c₂ X³/log⁴X(1+o(1))`
   (Estermann 1938). With h23mom Thm 4 (`|B(X)| ≤ (225/16)Σ E_N²/n²`) and
   Montgomery–Vaughan (`n ≫ N/log²N` a.a.) this gives the **Chebyshev bound
   |B(X)| ≪ X** — failure density `O(1)`, no better.
4. **Short-range (near) part free.** The overlapping-window part is
   `O(Σ_N n) = O(X²/log²X) = o(X³/log⁴X)` (h23mom Thm 2; combinatorial, no
   Selberg needed).

**Exact obstruction (what would close it, and that it is GCH):**

The almost-all theorem is equivalent to **H23-L2** `Σ_N E_N² = o(X³/log⁴X)`,
equivalently (through (★★)):

> the double-IE series `Σ_{k,k'≥0}(−1)^{k+k'} Σ_N T_k conj(T_{k'})`, after
> subtracting the model `2Re(L3·nμ̄) − n²|μ|²`, cancels to `o(X³/log⁴X)` —
> a `log⁴X/X² = 3.36×10⁻⁸`-relative resummation of a series whose terms peak at
> `~10⁴⁷³⁹`.

This cancellation is exactly the joint gap law: it requires the within-N
reflected correlation `ρ_N(d) = #{s : s,s+d∈G(N)}` for `d ~ log²N` (level-2/3),
which is open unconditionally, not GRH-closable, and not implied by any
fixed-complexity GTZ count or by the rh uniform second moment. Constants in §9.

## 8. Bottom line

1. **Exact reduction delivered.** (★),(★★), Prop 4; each `T_k`, `U3 conj(T_k)`
   is a finite-complexity GTZ system; the far diagonal `Σ_N|U3|²` decomposes
   exactly into a GTZ diagonal (`Σ_N n⁴`) plus the within-N binary correlation
   `ρ_N` (Prop 4).
2. **The plan's premise fails twice.** (i) "far diagonal is GTZ-countable" is
   false — it is character-twisted; only its diagonal is GTZ. (ii) "model main
   term matches at leading GTZ level" is false — `nμ` is at `X²/log²X`, `U3` at
   `X⁵/log⁸X`, gap `X³/log⁶X = 1.62×10¹¹`.
3. **The cross term does not cancel in L².** It is the double-IE divergent series
   (terms `~10⁴⁷³⁹`), and its resummation to `o(X³/log⁴X)` is H23-L2 = GCH. The
   rh uniform second moment is between-N (level-1) and does not touch the
   within-N `ρ_N` (level-2) wall.
4. **E_N needs more than L3.** The X-term (sign·|d| mixed moments) is outside the
   `L3` Fourier projection (cover/hpe_notes), so L² control of all `L3(a,b)` is
   not sufficient for `E_N = o(n)` even before the IE divergence.
5. **Verdict: DEAD (proof route).** The dispersion route re-derives H23-L2 in
   `|L3|²` form; it is a restatement, not a reduction, and its constants coincide
   with atg T6 (`X³/log⁶X`), h23mom (`X³/log⁴X` target), gtzie (IE divergence),
   and lsr/level3 (LSR-2/`ρ_N`). Nothing new is proved; the wall is identical.

## 9. Constants (math engine, X = 2²⁰)

`log X = 13.8629`, `log²X = 192.18`, `log⁴X = 3.6934×10⁴`, `log⁶X = 7.0979×10⁶`,
`log⁸X = 1.3641×10⁹`, `log¹⁶X = 1.8607×10¹⁸`.

| quantity | value at X = 2²⁰ |
|---|---|
| `z = X/log²X` | 5456.18 |
| model / window scale `Σ_N n ~ X²/log²X` | 5.7212×10⁹ |
| target (L²) `Σ_N n² ~ X³/log⁴X` | 3.1216×10¹³ |
| far-diagonal diagonal `Σ_N n⁴ ~ X⁵/log⁸X` | 9.2930×10²⁰ |
| far-diagonal trivial `X⁹/log¹⁶X` | 8.2359×10³⁵ |
| scale gap (U3 vs model) `X³/log⁶X` | 1.6243×10¹¹ |
| cancellation factor (far-diag → target) `X²/log⁴X` | 2.9770×10⁷ |
| relative resummation accuracy `log⁴X/X²` | 3.3588×10⁻⁸ |
| small-span residue depth `log⁶X/X³` | 6.1556×10⁻¹² |
| single-IE max term `~10^2369.6` (gtzie) | k ≈ 5456 |
| double-IE max term `~10^4739.2` | k ≈ k' ≈ 5456 |

## 10. Files

* `REPORT.md` — this report. (Analysis is analytic; all constants computed with
  the math engine. No new numerics were needed — the exact identities (★)/(★★)
  are elementary, and the anchors are quoted from gtzie/h23mom/lsr/level3/atg,
  which are row-exact against the desk.)
