# Geometric Burgess ℤ-analogue for W_GB/S_GB — formulation, strategies, unconditional state, verdict

Workdir `F:\GoldBach\hpe_work\burgess` · subagent `hpe-burgess` · 2026-12-22 · **No submission.**
Briefings read: `fqlift/W_GB_blueprint.md`, `kuznetsov/REPORT.md`, `fqsharp/REPORT.md`.
Literature checked: Sawin–Shusterman (arXiv:1808.04001, Annals 196 (2022) 457–506),
Kowalski–Michel–Sawin (arXiv:1802.09849), Petrow–Young (arXiv:1811.02452, Annals 192),
Deshouillers–Iwaniec 1982.

---

## 0. Verdict (up front)

**The "geometric Burgess ℤ-analogue" is not a new tool we can invoke — it *is* the missing
engine.** Over $\mathbb F_q[T]$, Sawin–Shusterman's geometric Burgess proves a **level of
distribution close to $1$ for the Möbius function in arithmetic progressions**, and that single
input is what yields twin primes and the all-$k$ Chowla hierarchy. Its ℤ-transcription is a
**signed, shift-uniform, pointwise-in-$q$ power-saving bound on $\sum_{n\le X}\Lambda(n)\chi(n)$**
(equivalently the binary-weight AP count $N_G(X;b)$ with level $Q\le X^{1/2}$), and **this is
open over ℤ**. The sharpest unconditional exponent is **$\delta = 0$** (Siegel–Walfisz log-saving
only); Bombieri–Vinogradov gives level $X^{1/2-\varepsilon}$ but only *averaged over moduli* and
*magnitude-only*, which the rephase diagonal-flip shows is insufficient for the signed wall. The
**named input for $\delta=1/2$ is GRH**. The reflection symmetry (d) is exact and necessary but
not decisive (it lowers rank, not degree). **Verdict: NEEDS-NEW-WORK — this route is a
repackaging of W_GB at the arithmetic level, not a reduction.**

---

## 1. Precise target (Task 1)

$N$ even; binary weight in balanced coordinates
$1_G(v)=\mathbf 1_{N/2+v\text{ prime}}\,\mathbf 1_{N/2-v\text{ prime}}$, so $1_G(-v)=1_G(v)$.
$\chi$ a non-principal Dirichlet character mod $q$ ($q$ odd). Define the **shifted binary-weight
character sum**

$$T_\chi(a;X)\;=\;\sum_{|v|\le X} 1_G(v)\,\chi(v+a),\qquad X\le N/2.$$

**Structural fact (why the main term vanishes).** $T_\chi=\sum_{b\bmod q}\chi(b)\,N_G(X;b-a)$
where $N_G(X;c)=\#\{|v|\le X:1_G(v)=1,\ v\equiv c\bmod q\}$ is the Goldbach count in one residue
class. The reflected Hardy–Littlewood main term is
$N_G(X;c)\approx \mathfrak S\,X/(\phi(q)\log^2 X)\cdot\mathbf 1_{(c,q)=1}$, hence
$T_\chi\approx \mathfrak S\,X/(\phi(q)\log^2 X)\cdot\sum_{(c,q)=1}\chi(c)=0$. So $T_\chi$ is a
**pure fluctuation**, and

> **S_GB-Burgess($\delta>0$)** : $\ |T_\chi(a;X)|\ll X^{1-\delta+\varepsilon}$, uniformly in
> $q\le X^{1/2+\varepsilon}$ and $|a|\le X$,
>
> is **equivalent to** a **level-of-distribution $\delta$ for the binary Goldbach weight in
> arithmetic progressions** (AP error $\ll X^{1-\delta}/\phi(q)$). This is the *verbatim*
> ℤ-transcription of the input Sawin–Shusterman prove over $\mathbb F_q[T]$ ("level of
> distribution close to $1$ for $\mu$"), and of what the circle-method reduction of the reflected
> $k$-tuple $R_k(\delta;N)$ (blueprint Z6/Z7) consumes. The $k$-fold version is the same $\delta$
> for all $k$ up to $O(\log^2 N)$ (the Möbius-inversion consecutiveness correction, level3 Thm R3).

---

## 2. The four strategies (Task 2)

**(a) Classical Burgess stratification + Pólya–Vinogradov + mean-value over moduli.**
Burgess bounds the *unweighted* sum $\sum_{n\le X}\chi(n)\ll X^{1/2}q^{3/16+\varepsilon}$ (r=2),
i.e. $\delta=13/32=0.406$ for $q\le X^{1/2}$ — **proven**, but it does **not** lift to the prime
set. Opening $\Lambda=\mu\ast\log$ forces $\sum\mu(n)\chi(n)$, the *Möbius character sum*, whose
power saving is exactly the open "Burgess-for-primes/Möbius" problem (the parity/Type-I–II wall).
Pólya–Vinogradov completion $\ll\sqrt q\log q$ works only for the *interval* (periodic) weight;
the Goldbach weight is sparse and non-periodic, so the "complete-period" trick fails — the AP
main term itself is the deep object. The **mean-value over moduli** (Bombieri–Vinogradov)
gives $\sum_{q\le Q}\max_a|\psi(X;q,a)-X/\phi(q)|\ll X/\log^A X$ at $Q=X^{1/2-\varepsilon}$
— an *averaged* $\delta\approx1$ — but (i) averaged, not pointwise/shift-uniform; (ii) for
$\Lambda$, not the binary weight; (iii) **magnitude-only**. The rephase diagonal-flip
(LSR-2 $\nvdash$ H_Re: a sign flip on a 4-orbit preserving all magnitudes moves $4\cdot$SDD by
$-0.4514\,n$) shows magnitude control **cannot** close the signed wall. Averaged is insufficient.

**(b) Kowalski–Michel–Sawin stratification** (arXiv:1802.09849). Non-trivial bilinear bounds for
Kloosterman/trace-function weights in the Burgess range $M\ge q^{3/8+\delta}$. This is the ℤ-side
sibling of geometric Burgess, but for **trace functions**, and $\Lambda=\mu\ast\log$ (hence $1_G$)
is **not** a trace function — there is no $\ell$-adic sheaf realizing it. KMS does not apply; the
trace-function $\leftrightarrow$ prime gap is not bridged.

**(c) Petrow–Young Weyl-strength hybrid** (arXiv:1811.02452). Weyl bound
$|L(1/2,\chi)|\ll q^{1/6+\varepsilon}$ for cube-free conductor (Weyl $1/6$ replaces Burgess's
$3/16$). But this is the *point* $s=1/2$ subconvexity, not a length-$X$ prime-weighted character
sum / AP level-of-distribution statement. It improves short *unweighted* sums, not the binary
weight.

**(d) Reflection involution (the new symmetry).** $1_G(-v)=1_G(v)$ gives, exactly,

$$T_\chi(a)=\sum_v 1_G(v)\chi(v+a)=\sum_v 1_G(v)\chi(a-v)=\chi(-1)\sum_v 1_G(v)\chi(v-a)=\chi(-1)\,T_\chi(-a).$$

So **$T_\chi(a)=\chi(-1)\,T_\chi(-a)$**: if $\chi(-1)=-1$ then $T_\chi$ is odd in $a$ (forcing
$T_\chi(0)=0$); if $\chi(-1)=+1$ it is even. In the additive (Vinogradov) expansion the same
involution is $e(\alpha(N-p))=e(\alpha N)e(-\alpha p)$, pairing arc $\alpha$ with $-\alpha$.
Consequences: (i) exact, verified numerically (below); (ii) halves the minor-arc region — a
**factor-2, log-free** saving, not an exponent change; (iii) it reduces **rank** ($2k\to1$ free
variable) but **not degree** (still $2k$ primality conditions), exactly kuznetsov's Wall A. It
does **not** collapse the Burgess stratification double sum into a power saving: the hard
cancellation is in the multiplicative-character $\times$ prime structure, which the reflection
(an additive/coordinate symmetry) leaves untouched.

---

## 3. Sharpest unconditional bound today (Task 3a)

**Pointwise** (each $q\le X^{1/2}$, each shift $a$): the best unconditional bound on
$T_\chi(a;X)$ is Siegel–Walfisz/log-saving,
$|T_\chi|\ll X\exp(-c\sqrt{\log X})$, valid only for $q\ll(\log X)^A$. That is **$\delta=0$**
(sub-polynomial saving); no power saving is known, and obtaining $\delta>0$ here is the
"Burgess/PNTAP-beyond-Siegel" open problem. **Averaged** over $q\le X^{1/2-\varepsilon}$:
Bombieri–Vinogradov (for $\Lambda$; Motohashi/Fouvry for $\mu$) gives $\ll X/\log^A X$ on
average — level $1/2$, but unsigned and non-uniform. The proven *unweighted* $\delta=13/32$
(Burgess) does not transfer to the prime/Goldbach weight; DI-1982's $\delta=1/3$ is for the
divisor weight $\tau$, a different object, and even a binary-weight analogue of DI gives
$\delta\le 1/3$, failing the budget below.

**Budget check (exact, math_execute).** At $N=10^7$: $n=r(N)\approx 50810$,
$q=2D+1\approx 3193$, $L_q=\ln(3193)/\pi=2.5684$, $\|c\|_1=4L_q^2=26.386$,
$\varepsilon_{per}=\varepsilon_U/\|c\|_1=0.1231/26.386=0.004665$.
Needed exponent $\delta\ge \ln(\|c\|_1/\varepsilon_U)/\ln n=0.4954\approx1/2$.
$\delta=1/3$ gives $n^{-1/3}=0.0270$, cot-summed $26.386\cdot0.0270=0.7124\gg0.1231$
(**$5.79\times$ insufficient**); $\delta=1/2$ gives $0.1171<0.1231$ (**sufficient, margin
$1.05\times$**). $\delta=1/3$ first suffices at $N\approx9.85\times10^6$ (just above operative
$10^7$). Asymptotically $\delta_{thresh}\to0$, so any fixed $\delta>0$ closes it as $N\to\infty$;
the binding regime is $N\approx10^7$, needing $\delta=1/2$ essentially exactly.

---

## 4. Exact named input for $\delta=1/2$ (Task 3b)

**Primary: GRH for Dirichlet $L$-functions.** GRH $\Rightarrow$
$\sum_{n\le X}\Lambda(n)\chi(n)\ll X^{1/2}\log^2 X$ uniformly in $\chi$ mod $q$ ($q\le X^{1/2}$);
opening $1_G$ as a bilinear form in two prime indicators and applying the square-root bound to
each gives $T_\chi(a;X)\ll X^{1/2+\varepsilon}$, i.e. **$\delta=1/2$**, signed and shift-uniform.
Equivalents: the **square-root PNT in AP** $\psi(X;q,a)=X/\phi(q)+O(X^{1/2}\log^2 X)$.

**The named *conjecture* whose F_q-proven avatar is geometric Burgess: Elliott–Halberstam for
$\mu$ (level $\to1$).** Sawin–Shusterman's theorem is the function-field form of "$\mu$ in AP has
level of distribution close to $1$"; over ℤ this is exactly the $\mu$-EH conjecture (open, and a
bit stronger than classical EH). It gives *averaged* level $\to1$ ($\delta\to1$ on average), which
is weaker than GRH and — being magnitude/average — still not obviously sufficient for the *signed*
wall. **No named result reaches the signed, pointwise, square-root $\delta=1/2$ for the binary
weight.**

---

## 5. Numerical experiment (Task 3c) — `numeric_burgess.py`

**(i) Reflection identity — exact.** $N=10^6$, $q=999983$ ($q\bmod4=3$, $\chi(-1)=-1$):
$S_G(a)=\chi(-1)S_G(-a)$ holds **exactly** for every tested shift
$a\in\{1,2,3,5,7,17,123,4096,99999\}$ (integer equality, e.g. $S_G(1)=S_G(2)=-66$,
$S_G(4096)=160$, $S_G(99999)=120$).

**(ii) Cancellation, $q\le X^{1/2}$, shift-uniform max over all $a\bmod q$:**

| $X$ | $q$ | $|S_1|_{\max}$ | $|S_P|_{\max}$ | $|S_G|_{\max}$ | $\sqrt{\pi(X)}$ | $\sqrt{r(N)}$ |
|---|---|---|---|---|---|---|---|
| $10^4$ | 97 | 8 | 63 | 33 | 35.0 | 15.9 |
| $3\cdot10^4$ | 173 | 15 | 101 | 74 | 57.0 | 34.7 |
| $10^5$ | 313 | 17 | 174 | 105 | 97.9 | 40.2 |
| $3\cdot10^5$ | 547 | 22 | 318 | 214 | 161.2 | 88.5 |
| $10^6$ | 997 | 9 | 586 | 290 | 280.2 | 103.9 |
| $2\cdot10^6$ | 1409 | 39 | 939 | 376 | 385.9 | 139.4 |

Empirical exponent (endpoint fit $|S|_{\max}\sim X^\gamma$): **prime** $\gamma=0.510$
($\delta=0.490$), **Goldbach** $\gamma=0.459$ ($\delta=0.541$) — both $\approx1/2$ = square-root
cancellation in the support size; **unweighted** $\gamma=0.299$ (the sum is a stack of complete
periods, provably $\ll X^{1/4}\log X$ by Pólya–Vinogradov). Cancellation ratios at $X=2\cdot10^6$:
$|S_P|_{\max}/\sqrt{\pi(X)}=2.43$, $|S_G|_{\max}/\sqrt{r(N)}=2.70$ — both $O(1)$, inside the
random-walk-max envelope $\sqrt{2\log q}\approx3.8$. Trivial (no-cancellation) ratio $=1$;
observed $|S_G|_{\max}/r(N)=0.0193$. **Reading:** $1_P$ and $1_G$ both exhibit square-root
character cancellation empirically (the GRH/W_GB prediction), but this is exactly the content
that is *proven* only for the unweighted weight (Burgess/PV) and *conjectural* for primes/Goldbach.

---

## 6. Verdict

The ℤ-analogue of geometric Burgess — a **signed, shift-uniform power-saving bound on
$\sum\Lambda(n)\chi(n)$, equivalently the binary-weight AP count at level $Q\le X^{1/2}$** — is
the precise transcription of Sawin–Shusterman's engine, and it is **open over ℤ**. It sits
strictly beyond every named result: Burgess (unweighted $\delta=13/32$, no lift to primes),
DI-1982 ($\delta=1/3$, weight $\tau$), KMS stratification (trace functions only), Petrow–Young
(Weyl $1/6$ at the point, not AP level), Bombieri–Vinogradov (level $1/2$, averaged, unsigned).
The reflection is exact but non-decisive. This route is a **repackaging of W_GB at the arithmetic
level, not a reduction** — the binary-weight AP distribution at level $X^{1/2}$ is equivalent in
depth to the reflected $2$-tuple (twin-type) W_GB, and the all-$k$ requirement recovers the full
hierarchy. **NEEDS-NEW-WORK; no named result closes it.** Sharpest unconditional $\delta=0$;
named input for $\delta=1/2$ is **GRH**; the F_q-proven avatar's ℤ-conjecture is **EH($\mu$),
level $\to1$**.

## Files
- `numeric_burgess.py` — reflection identity, $q\le X^{1/2}$ shift-uniform cancellation for
  $1$ vs $1_P$ vs $1_G$, exponent/ratio diagnostics.
- `REPORT.md` — this report.
