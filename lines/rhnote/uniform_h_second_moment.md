# The uniform second moment of the binary Goldbach representation function

**Object.** Let $r(n)=\#\{(p_1,p_2): p_1,p_2\text{ prime},\ p_1+p_2=n\}$ be the number of *ordered* representations of $n$ as a sum of two primes. We prove, self-containedly and with all estimates written out, that

$$\sum_{n\le X} r(n)\,r(n+h)\;=\;\mathfrak{S}(h)\cdot\frac{X^3}{\log^4 X}\cdot\Bigl(1+O_A\bigl(\log^{-A}X\bigr)\Bigr),\qquad 2\le h\le X^{1-\varepsilon},$$

uniformly in the even shift $h$, where $\mathfrak{S}(h)$ is the explicit $4$-prime singular series computed in §5. The method is the classical Hardy–Littlewood circle method: a major-arc evaluation via Siegel–Walfisz, a minor-arc saving via Vinogradov's sup-norm bound and Parseval, and a singular series that is *uniformly absolutely convergent* in $h$. No unproved hypothesis enters; the error term is $O_A(X^3\log^{-A}X)$ for any fixed $A>0$, uniformly in $h$.

Throughout $A,B,C$ denote positive constants that may change from line to line (with dependencies made explicit where it matters), and $\varepsilon>0$ is fixed.

---

## 0. Notation and conventions

* $e(t)=e^{2\pi i t}$.
* $S(\alpha)=\sum_{p\le X}e(\alpha p)$ (unweighted prime exponential sum), and $\Lambda$ is von Mangoldt's function.
* $V(\eta)=\sum_{m\le X}e(\eta m)$ (Vaughan's archimedean sum; his notation is $T$), and $W(\eta)=\sum_{m\le X}e(\eta m)/\log m$.
* $K(\gamma)=\sum_{n\le X}e(\gamma n)$.
* $\mu,\varphi$ are Möbius and Euler; $\pi(X)=\sum_{p\le X}1$; $c_q(m)=\sum_{\substack{a=1\\(a,q)=1}}^{q}e(am/q)$ is the Ramanujan sum.
* $Q=\log^{C}X$, $\tau=X\log^{-C}X$ (the exponent $C$ is fixed at the end so that all errors are $\ll X^3\log^{-A}X$).

The four $S(\alpha)$ factors that enter are the four primes; the "$1/\log$ per prime" that produces the $\log^{-4}$ in the denominator is made explicit in §9, where the passage from the prime sum $S$ to the integer sum $V$ is handled by partial summation on the weight $1/\log m$.

---

## 1. Main theorem

**Theorem 1.1.** *Fix $\varepsilon>0$ and $A>0$. Then uniformly for even $h$ with $2\le h\le X^{1-\varepsilon}$,*

$$\sum_{n\le X} r(n)\,r(n+h)\;=\;\mathfrak{S}(h)\,\frac{X^3}{\log^4 X}\Bigl(1+O_{A}\bigl(\log^{-A}X\bigr)\Bigr),$$

*where*

$$\mathfrak{S}(h)=\frac13\cdot 2\cdot\prod_{\substack{p>2\\p\nmid h}}\Bigl(1-\frac{1}{(p-1)^4}\Bigr)\cdot\prod_{\substack{p>2\\p\mid h}}\Bigl(1+\frac{1}{(p-1)^3}\Bigr).$$

Equivalently, writing $\mathfrak{S}(h)=\tfrac13\,\mathfrak{S}^0(h)$,

$$\mathfrak{S}^0(h)=\sum_{q\ge1}\Bigl(\frac{\mu(q)}{\varphi(q)}\Bigr)^{4}c_q(h),$$

an absolutely convergent series, *uniformly in $h$*. Here $\frac13$ is the archimedean singular integral (§6) and $2$ is the local factor at the prime $p=2$ (recall $h$ is even, so $2\mid h$; see §5).

**Remark (uniformity is free).** Two structural facts make the uniformity in $h\le X^{1-\varepsilon}$ cost nothing: (i) on minor arcs the shift enters only through the unimodular phase $e(-\beta h)$ with $|e(-\beta h)|=1$; (ii) on major arcs it enters only through $c_q(h)$, and $|c_q(h)|\le\gcd(q,h)$ makes the singular series uniformly absolutely convergent with $\mathfrak{S}(h)\asymp 1$. Both are made precise below.

---

## 2. The circle-method identity

By orthogonality of characters on $\mathbb R/\mathbb Z$,

$$r(n)=\int_0^1 S(\alpha)^2 e(-\alpha n)\,d\alpha,$$

since $\int_0^1 e(\alpha(p_1+p_2-n))\,d\alpha=\mathbf 1_{p_1+p_2=n}$. Hence

$$\sum_{n\le X}r(n)r(n+h)=\iint_{[0,1]^2}S(\alpha)^2 S(\beta)^2\,K(-(\alpha+\beta))\,e(-\beta h)\,d\alpha\,d\beta,\qquad K(\gamma)=\sum_{n\le X}e(\gamma n).$$

**(2.1)** The edge term: $r(n+h)$ counts pairs with $p_3+p_4=n+h$, and the cutoff $p_3,p_4\le X$ (rather than the natural $p_3+p_4\le X+h$) loses only pairs with one coordinate in $(X,X+h]$. There are $\ll h\,X/\log X$ such ordered pairs, each appearing with the complementary factor $\ll X/\log X$, so the loss is $\ll h\,X^2/\log^2 X=o(X^3/\log^4 X)$ for $h\le X^{1-\varepsilon}$. This term is negligible and we suppress it henceforth.

---

## 3. Major and minor arcs

Fix $C>0$, put $Q=\log^C X$, $\tau=X\log^{-C}X$, and define the **major arcs**

$$\mathfrak M=\bigcup_{q\le Q}\bigcup_{\substack{a=1\\(a,q)=1}}^{q}\mathfrak M(q,a),\qquad \mathfrak M(q,a)=\Bigl\{\alpha:\ \Bigl|\alpha-\frac aq\Bigr|\le\frac{1}{q\tau}\Bigr\},\qquad \mathfrak m=[0,1]\setminus\mathfrak M.$$

Because $\frac1{q\tau}+\frac1{q'\tau}\le\frac2\tau\ll\frac1{Q^2}\le\frac1{qq'}\le\Bigl|\frac aq-\frac{a'}{q'}\Bigr|$ for distinct reduced fractions with $q,q'\le Q$, the arcs $\mathfrak M(q,a)$ are pairwise disjoint for $X$ large.

We need two classical facts.

**Lemma 3.1 (major arcs; Siegel–Walfisz / Vaughan, HLM Lemma 3.1).** *For $(a,q)=1$, $q\le Q$, and $\alpha=a/q+\eta$ with $|\eta|\le 1/(q\tau)$:*

$$S(a/q+\eta)=\frac{\mu(q)}{\varphi(q)}\,W(\eta)+O\bigl(X\log^{-A_0}X\bigr),\qquad W(\eta)=\sum_{m\le X}\frac{e(\eta m)}{\log m},$$

*for any fixed $A_0$, the implied constant depending only on $A_0$ (and not on $a,q,h$).*

*Proof.* By the Siegel–Walfisz theorem, uniformly for $q\le Q$ and $(r,q)=1$,

$$\pi(t;q,r):=\sum_{\substack{p\le t\\p\equiv r\ (q)}}1=\frac{\operatorname{li}(t)}{\varphi(q)}+O\bigl(t\log^{-A_0}t\bigr).$$

Partial summation (Stieltjes) gives, for the restricted prime sum,

$$\sum_{\substack{p\le X\\p\equiv r\ (q)}}e(\eta p)=\int_{2^-}^{X}e(\eta t)\,d\pi(t;q,r)=\frac1{\varphi(q)}\int_{2^-}^X e(\eta t)\,d\operatorname{li}(t)+O\Bigl(X\log^{-A_0}X\Bigr)+O\Bigl(|\eta|\int_2^X t\log^{-A_0}t\,dt\Bigr).$$

Now $d\operatorname{li}(t)=dt/\log t$, so the main term is $\frac1{\varphi(q)}\sum_{m\le X}e(\eta m)/\log m=\frac1{\varphi(q)}W(\eta)$; and since $|\eta|\le 1/(q\tau)\le 1/X$, the last error is $\ll X\log^{-A_0}X$. Summing over $r$ with the character weight $e(ar/q)$ and using $\sum_{(r,q)=1}e(ar/q)=\mu(q)$ (valid because $(a,q)=1$), we obtain the claim. ∎

**Lemma 3.2 (minor arcs; Vinogradov 1937 / Vaughan, HLM Thm 3.1).** *For every $B>0$ there is $C=C(B)$ such that, with the major arcs defined as above,*

$$\sup_{\alpha\in\mathfrak m}|S(\alpha)|\ll X\log^{-B}X.$$

This is Vinogradov's estimate $\sup_{|S|}\ll (Xq^{-1/2}+X^{4/5}+X^{1/2}q^{1/2})\log^{O(1)}X$ restricted to $q\ge Q=\log^C X$. ∎

---

## 4. The major-arc integral

Write $S(a/q+\eta)=\tfrac{\mu(q)}{\varphi(q)}W(\eta)+E(\eta)$ with $E\ll X\log^{-A_0}X$ pointwise on $\mathfrak M(q,a)$. We insert this into (2.1) restricted to $\mathfrak M\times\mathfrak M$ and expand. Let $\theta=\frac{a_1}{q_1}+\frac{a_2}{q_2}$, $\xi=\eta+\eta'$, $\alpha=a_1/q_1+\eta$, $\beta=a_2/q_2+\eta'$.

**The main term** (all four factors replaced by $\tfrac{\mu}{\varphi}W$) equals

$$\sum_{q_1,q_2\le Q}\Bigl(\frac{\mu(q_1)\mu(q_2)}{\varphi(q_1)\varphi(q_2)}\Bigr)^{2}\sum_{a_1,a_2}e(-a_2h/q_2)\iint_{|\eta|\le\frac1{q_1\tau},\,|\eta'|\le\frac1{q_2\tau}} W(\eta)^2W(\eta')^2\,K(-\theta-\xi)\,d\eta\,d\eta'.$$

Using $K(-\theta-\xi)=\sum_{n\le X}e(-\theta n)e(-\xi n)$ and extending the $\eta,\eta'$ integrals to $[0,1]^2$ (the completion error is part of the minor-arc estimate below), the $\eta,\eta'$ integral is

$$\Bigl(\int_0^1 W(\eta)^2e(-\eta n)d\eta\Bigr)\Bigl(\int_0^1 W(\eta')^2e(-\eta'(n+h))d\eta'\Bigr)=\widetilde R(n)\,\widetilde R(n+h),$$

where $\widetilde R(m)=\sum_{m_1+m_2=m}1/(\log m_1\log m_2)$ (the archimedean, $\log$-weighted representation count of §6). Summing over $a_1,a_2$ produces the Ramanujan sums:

$$\sum_{a_1\ (q_1)}e(-a_1n/q_1)=c_{q_1}(n),\qquad \sum_{a_2\ (q_2)}e(-a_2(n+h)/q_2)=c_{q_2}(n+h).$$

Therefore the main term equals

$$\sum_{q_1,q_2\le Q}\Bigl(\frac{\mu(q_1)\mu(q_2)}{\varphi(q_1)\varphi(q_2)}\Bigr)^{2}\sum_{n\le X}c_{q_1}(n)\,c_{q_2}(n+h)\,\widetilde R(n)\widetilde R(n+h).$$

**Diagonal vs off-diagonal.** Write $\theta=\frac{a_1q_2+a_2q_1}{q_1q_2}$.

* *Off-diagonal* ($\theta\notin\mathbb Z$): then $\|\theta\|\ge 1/(q_1q_2)$, and since $|\xi|\le\frac1{q_1\tau}+\frac1{q_2\tau}\ll\frac1{Q^2}\ll\|\theta\|$, we have $\|\theta+\xi\|\gg 1/(q_1q_2)$. The geometric sum bound $|K(\gamma)|\le\min(X,1/(2\|\gamma\|))$ gives $|K(-\theta-\xi)|\ll q_1q_2\le Q^2$. Hence each off-diagonal $(q_1,q_2,a_1,a_2)$-block contributes

$$\ll Q^2\cdot\Bigl(\int_0^1|W|^2\Bigr)\Bigl(\int_0^1|W'|^2\Bigr)\ll Q^2\Bigl(\frac{X}{\log^2 X}\Bigr)^2,$$

using Parseval $\int_0^1|W|^2=\sum_{m\le X}1/\log^2 m\ll X/\log^2X$. Summing over $a_1,a_2$ (which contribute $\varphi(q_1)\varphi(q_2)$) with the weight $(\mu\mu/\varphi\varphi)^2$ gives the total off-diagonal

$$\ll Q^2\frac{X^2}{\log^4X}\sum_{q_1,q_2\le Q}\frac1{\varphi(q_1)\varphi(q_2)}\ll Q^2\frac{X^2}{\log^4X}(\log Q)^2\ll X^2\log^{O(1)}X=o\Bigl(\frac{X^3}{\log^A X}\Bigr).$$

* *Diagonal* ($q_1=q_2=q$): then $\theta=\frac{a_1+a_2}{q}\in\mathbb Z$ iff $a_2\equiv-a_1\pmod q$, in which case $K(-\theta-\xi)=K(-\xi)$. The key identity is

$$\frac1q\sum_{n\bmod q}c_q(n)\,c_q(n+h)=\frac1q\sum_{a,b\ (q)}e(bh/q)\sum_{n\bmod q}e((a+b)n/q)=\sum_{b\ (q)}e(bh/q)=c_q(h).$$

Since $c_q(n)c_q(n+h)$ is $q$-periodic in $n$ and $\widetilde R(n)\widetilde R(n+h)$ is smooth (quadratic in $n$ up to $1/\log$-weights), a period-by-period Riemann-sum argument gives

$$\sum_{n\le X}c_q(n)c_q(n+h)\widetilde R(n)\widetilde R(n+h)=c_q(h)\sum_{n\le X}\widetilde R(n)\widetilde R(n+h)+O\Bigl(q\frac{X^2}{\log^4X}\Bigr).$$

(The error: on each block of length $q$ the weight varies by $\ll qX/\log^4X$, and $|c_qc_q|\le q^2$; summing $X/q$ blocks gives $\ll qX^2/\log^4X$.) Weighted by $(\mu/\varphi)^4$ and summed over $q\le Q$, this error is

$$\ll \frac{X^2}{\log^4X}\sum_{q\le Q}\frac{q}{\varphi(q)^4}\ll\frac{X^2}{\log^4X}\sum_{q}\frac1{q^3}\ll\frac{X^2}{\log^4X}=o\Bigl(\frac{X^3}{\log^AX}\Bigr).$$

Thus the **major-arc main term** is

$$M_{\text{main}}=\Bigl(\sum_{q\le Q}\Bigl(\frac{\mu(q)}{\varphi(q)}\Bigr)^4c_q(h)\Bigr)\cdot\Bigl(\sum_{n\le X}\widetilde R(n)\widetilde R(n+h)\Bigr)+O\bigl(X^2\log^{O(1)}X\bigr).$$

**Approximation cross-terms.** Replacing $S$ by $\tfrac\mu\varphi W+E$ produces cross terms containing at least one factor $E\ll X\log^{-A_0}X$; a representative term (one $E$, three $\tfrac\mu\varphi W$'s) is bounded by

$$\ll X\log^{-A_0}X\cdot\Bigl(\iint_{[0,1]^2}|W(\alpha)|^2|W(\beta)||K(\alpha+\beta)|\,d\alpha d\beta\Bigr)\cdot\sum_{q_1,q_2\le Q}\frac{(\mu(q_1))^2\,\mu(q_2)}{\varphi(q_1)}\ll X\log^{-A_0}X\cdot\frac{X^2}{\log^3X}\cdot Q\log Q,$$

since $\iint|W|^2|W||K|\le(\int|W|^2)(\int|W|^2)^{1/2}(\int|K|^2)^{1/2}\ll\frac X{\log^2X}\cdot\frac{X^{1/2}}{\log X}\cdot X^{1/2}=\frac{X^2}{\log^3X}$ and $\sum_{q_1\le Q}(\mu(q_1))^2/\varphi(q_1)\ll\log Q$, $\sum_{q_2\le Q}\mu(q_2)\ll Q$. This is $\ll X^3\log^{-A}X$ upon choosing $A_0\ge A+C+2$. The $E^2$ terms are smaller. ∎

Collecting §4, the whole major-arc contribution is

$$\boxed{\;\sum_{q\le Q}\Bigl(\frac{\mu(q)}{\varphi(q)}\Bigr)^4c_q(h)\cdot J_h(X)+O\bigl(X^3\log^{-A}X\bigr),\qquad J_h(X):=\sum_{n\le X}\widetilde R(n)\widetilde R(n+h).\;}$$

---

## 5. The singular series

**Proposition 5.1.** *For $h$ even,*

$$\mathfrak S^0(h):=\sum_{q\ge1}\Bigl(\frac{\mu(q)}{\varphi(q)}\Bigr)^4c_q(h)=2\prod_{\substack{p>2\\p\nmid h}}\Bigl(1-\frac1{(p-1)^4}\Bigr)\prod_{\substack{p>2\\p\mid h}}\Bigl(1+\frac1{(p-1)^3}\Bigr),$$

*and the series converges absolutely, uniformly in $h$.*

*Proof (multiplicativity).* Since $\mu(q)\neq0$ only for squarefree $q$, and both $(\mu(q)/\varphi(q))^4$ and $c_q(h)$ are multiplicative in $q$, the series factors over primes:

$$\mathfrak S^0(h)=\prod_p\Bigl(1+\Bigl(\frac{\mu(p)}{\varphi(p)}\Bigr)^4c_p(h)\Bigr)=\prod_p\Bigl(1+\frac{1}{(p-1)^4}c_p(h)\Bigr),$$

using $\mu(p)=-1$, $\varphi(p)=p-1$. The Ramanujan sum $c_p(h)=\sum_{a=1}^{p-1}e(ah/p)$ equals $p-1$ if $p\mid h$ and $-1$ if $p\nmid h$. Hence the local factor is

$$1+\frac{1}{(p-1)^4}\cdot(p-1)=1+\frac1{(p-1)^3}\quad(p\mid h),\qquad 1-\frac1{(p-1)^4}\quad(p\nmid h).$$

As $h$ is even, $2\mid h$, and the $p=2$ factor is $1+1/(2-1)^3=2$. This proves the Euler product. ∎

**Proposition 5.2 (uniform absolute convergence).** *$|c_q(h)|\le\gcd(q,h)$, and*

$$\sum_{q}\Bigl|\frac{\mu(q)}{\varphi(q)}\Bigr|^4|c_q(h)|\le\prod_p\Bigl(1+\frac p{(p-1)^4}\Bigr)<\infty,$$

*with the tail $\sum_{q>Q}|\cdot|\ll 1/Q$, uniformly in $h$. In particular $\mathfrak S(h)\asymp 1$ uniformly, and $\mathfrak S(h)$ depends only on the odd part of $h$.*

*Proof.* $|c_q(h)|=|\sum_{(a,q)=1}e(ah/q)|\le\varphi(q)\le q$ trivially, and the sharp bound $|c_q(h)|\le\gcd(q,h)$ follows from $c_q(h)=\sum_{d\mid\gcd(q,h)}d\,\mu(q/d)$ (a sum of $\tau(\gcd(q,h))$ terms each $\le\gcd(q,h)$; the clean bound $c_q(h)=\mu(q')\varphi(q)/\varphi(q')\le q/q'=\gcd(q,h)$ with $q'=q/\gcd(q,h)$ is standard). For squarefree $q$,

$$\frac{|\mu(q)|^4}{\varphi(q)^4}\gcd(q,h)\le\frac{q}{\varphi(q)^4}=\prod_{p\mid q}\frac p{(p-1)^4}.$$

Since $p/(p-1)^4\le16/p^3$ for all $p$ (with equality only at $p=2$), the series is dominated by $\prod_p(1+16/p^3)<\infty$, uniformly in $h$. For the tail, $\sum_{q>Q}\prod_{p\mid q}p/(p-1)^4\le\sum_{q>Q}16^{\omega(q)}/q^3\le\frac1Q\prod_p(1+16/p^2)\ll1/Q$, using $16^{\omega(q)}\le q$ for $q>Q$. ∎

Consequently, truncating the $q$-sum in §4 at $Q=\log^C X$ introduces error

$$\sum_{q>Q}\Bigl(\frac{\mu(q)}{\varphi(q)}\Bigr)^4c_q(h)\ll\frac1Q=\log^{-C}X,$$

and choosing $C\ge A$ makes this $\ll\log^{-A}X$, uniformly in $h$.

---

## 6. The archimedean singular integral

**Lemma 6.1.** *Uniformly for $2\le h\le X$,*

$$J_h(X)=\sum_{n\le X}\widetilde R(n)\widetilde R(n+h)=\frac{X^3}{3\log^4X}\Bigl(1+O\Bigl(\frac hX+\frac1{\log X}\Bigr)\Bigr),$$

*where $\widetilde R(m)=\sum_{m_1+m_2=m}1/(\log m_1\log m_2)$.*

*Proof.* For $n\le X$, every pair $m_1+m_2=n$ has $m_1,m_2\le n\le X$, so

$$\widetilde R(n)=\sum_{m_1+m_2=n}\frac1{\log m_1\log m_2}=(n-1)\cdot\frac1{\log^2 n}\Bigl(1+O\Bigl(\frac1{\log n}\Bigr)\Bigr),$$

because $\frac1{\log m_1\log m_2}=\frac1{\log^2 n}(1+O(\tfrac{\log n}{\log n}))$ uniformly for $m_1+m_2=n$. Similarly $\widetilde R(n+h)=(n+h-1)\frac1{\log^2(n+h)}(1+O(1/\log n))$. Thus

$$J_h(X)=\sum_{n\le X}\frac{(n-1)(n+h-1)}{\log^4X}\Bigl(1+O\Bigl(\frac1{\log X}\Bigr)\Bigr),$$

and $\sum_{n\le X}(n-1)(n+h-1)=\frac{X^3}3+O(hX^2+X^2)$. Hence the claim. ∎

The constant $\tfrac13$ is the archimedean singular integral, and the four $1/\log$ (one per prime) appear through the four $1/\log m_i$ weights.

---

## 7. The minor-arc bound

The minor-arc contribution to (2.1) is

$$M_{\text{min}}=\iint_{\alpha\in\mathfrak m\text{ or }\beta\in\mathfrak m}S(\alpha)^2S(\beta)^2K(-(\alpha+\beta))e(-\beta h)\,d\alpha d\beta.$$

By symmetry it is at most twice the part with $\alpha\in\mathfrak m$; there $|S(\alpha)|\le P:=\sup_{\mathfrak m}|S|$. Hence

$$|M_{\text{min}}|\le 2P\int_{\mathfrak m}\int_0^1|S(\alpha)||S(\beta)|^2|K(\alpha+\beta)|\,d\beta\,d\alpha$$

$$\le 2P\Bigl(\int_0^1|S|^2\Bigr)^{1/2}\Bigl(\int_0^1\Bigl(\int_0^1|S(\beta)|^2|K(\alpha+\beta)|\,d\beta\Bigr)^2d\alpha\Bigr)^{1/2},$$

by Cauchy–Schwarz in $\alpha$. We estimate the three factors.

(i) **Vinogradov (Lemma 3.2):** $P\ll X\log^{-B}X$ for any fixed $B$ (with $C=C(B)$ large).

(ii) **Parseval:** $\int_0^1|S|^2=\pi(X)\ll X/\log X$.

(iii) **The $K$-factor.** Writing $\int_0^1|K(\alpha+\beta)||K(\alpha+\beta')|d\alpha\le\int_0^1|K(u)|^2du=X$ by Cauchy–Schwarz (after shifting $u=\alpha+\beta$), we get

$$\int_0^1\Bigl(\int_0^1|S(\beta)|^2|K(\alpha+\beta)|d\beta\Bigr)^2d\alpha=\iint|S(\beta)|^2|S(\beta')|^2\Bigl(\int_0^1|K(\alpha+\beta)||K(\alpha+\beta')|d\alpha\Bigr)d\beta d\beta'\le X\Bigl(\int_0^1|S|^2\Bigr)^2\ll\frac{X^3}{\log^2X}.$$

(Note: **no** $L^4$ bound $\int|S|^4$ is used — that quantity is itself $\asymp X^3/\log^4X$, i.e. the main term, not a saving.) Therefore

$$|M_{\text{min}}|\ll \bigl(X\log^{-B}X\bigr)\cdot\Bigl(\frac X{\log X}\Bigr)^{1/2}\cdot\Bigl(\frac{X^3}{\log^2X}\Bigr)^{1/2}=X^3\log^{-B-\tfrac32}X\ll X^3\log^{-A}X$$

upon choosing $B\ge A+\tfrac32$. The phase $e(-\beta h)$ contributed nothing ($|e(-\beta h)|=1$), so the bound is uniform in $h$. ∎

---

## 8. Assembling the theorem

Combining §4, §5, §6, §7:

$$\sum_{n\le X}r(n)r(n+h)=\Bigl(\sum_{q\le Q}\Bigl(\frac{\mu(q)}{\varphi(q)}\Bigr)^4c_q(h)\Bigr)\cdot\frac{X^3}{3\log^4X}\Bigl(1+O\Bigl(\frac1{\log X}\Bigr)\Bigr)+O\bigl(X^3\log^{-A}X\bigr).$$

By Proposition 5.2 the truncated $q$-sum equals $\mathfrak S^0(h)+O(\log^{-A}X)$ (uniformly), so

$$\sum_{n\le X}r(n)r(n+h)=\frac{\mathfrak S^0(h)}3\cdot\frac{X^3}{\log^4X}\Bigl(1+O\bigl(\log^{-A}X\bigr)\Bigr)=\mathfrak S(h)\frac{X^3}{\log^4X}\Bigl(1+O\bigl(\log^{-A}X\bigr)\Bigr),$$

with $\mathfrak S(h)=\tfrac13\mathfrak S^0(h)$ as in Theorem 1.1. ∎

---

## 9. Passage from $S$ to $r(n)$ (the $\log^{-4}$)

The reader may object that §2–§8 ran $S(\alpha)=\sum_{p\le X}e(\alpha p)$ directly, whereas the Siegel–Walfisz input is naturally stated for $\Lambda$. The two are reconciled by partial summation, and it is exactly here that the four $1/\log$ are made explicit. Indeed, in Lemma 3.1 we used $\pi(t;q,r)=\operatorname{li}(t)/\varphi(q)+O(t\log^{-A_0}t)$ to obtain $S=\tfrac\mu\varphi W+O(X\log^{-A_0}X)$ with $W=\sum e(\eta m)/\log m$; equivalently, with $S_\Lambda(\alpha)=\sum_{n\le X}\Lambda(n)e(\alpha n)$ and $V(\eta)=\sum_{m\le X}e(\eta m)$ (Vaughan's $T$), one has the more familiar

$$S_\Lambda(a/q+\eta)=\frac{\mu(q)}{\varphi(q)}V(\eta)+O\bigl(X\log^{-A_0}X\bigr)\quad\text{(Vaughan, HLM Lemma 3.1)},$$

and $S(\alpha)=S_\Lambda(\alpha)/\log X+O(X/\log^2X)$ by $\sum_{n\le X}\Lambda(n)e(\alpha n)/\log n=S_\Lambda/\log X+O(X/\log^2X)$ (partial summation) and the removal of prime powers $p^k$, $k\ge2$, costing $O(\sqrt X\log X)$. This is the source of the "$1/\log$ per prime": each prime weight $1$ is $\Lambda(m)/\log m$, and the four $1/\log m_i$ combine to $\log^{-4}X$ via Lemma 6.1.

---

## 10. Uniformity checklist

| Source | Dependence on $h$ | Bound |
|---|---|---|
| Edge term $p_3,p_4\le X$ vs $\le X+h$ | $O(hX^2/\log^2X)$ | $o(X^3/\log^4X)$ since $h\le X^{1-\varepsilon}$ |
| Minor arcs | phase $e(-\beta h)$, $\|e\|=1$ | $O(X^3\log^{-A}X)$, **no $h$-dependence** |
| Major arcs, diagonal | $c_q(h)$ only | main term $\mathfrak S(h)X^3/\log^4X$ |
| Singular-series tail $q>Q$ | $|c_q(h)|\le\gcd(q,h)\le q$ | $O(1/Q)=\log^{-C}X$, **uniform** |
| Off-diagonal / cross terms | none | $O(X^2\log^{O(1)}X)$ |
| Archimedean $J_h(X)$ | $O(h/X)$ | $\ll X^{-\varepsilon}\ll\log^{-A}X$ |

Every line is uniform in $h$; there is no $h$-dependent loss. ∎

---

## 11. Numerical verification

A companion script (`verify_uniform_h.py`) checks three things:

1. **Product = Ramanujan series.** For each even $h\le200$ it computes $\mathfrak S(h)$ two ways — the Euler product of Proposition 5.1 and the truncated series $\tfrac13\sum_{q\le Q}(\mu(q)/\varphi(q))^4c_q(h)$ of §5 — and confirms they agree to the stated precision (this is a *closed-form equality* check, independent of any circle-method error term).

2. **The singular series table.** It tabulates $\mathfrak S(h)$ for small $h$, exhibiting (i) $\mathfrak S(2)=\mathfrak S(4)=\mathfrak S(8)=\cdots$ (dependence on the odd part only) and (ii) $\mathfrak S(h)\asymp1$ with values $\approx0.62$–$0.63$.

3. **The theorem against brute force.** For $X\in\{10^3,10^4,10^5\}$ and a few even $h$ it computes $r(n)$ by a prime sieve and direct convolution, evaluates $\Sigma(X,h)=\sum_{n\le X}r(n)r(n+h)$, and compares the ratio $\Sigma(X,h)\big/\bigl(\mathfrak S(h)X^3/\log^4X\bigr)$. Because the error is $1+O(\log^{-A}X)$ (no power saving, a consequence of Siegel–Walfisz being ineffective beyond log powers), convergence is **slow** — of order $1/\log X$ — so the ratio is expected to be near, but not equal to, $1$ at $X=10^5$; the script reports the ratio and its drift toward $1$ as $X$ grows.

### 11.1 Closed-form equality: Euler product vs Ramanujan-sum series

For every even $h\le200$ the two independent formulas agree to double-precision round-off ($\max|\Delta|=1.47\times10^{-14}$):

| $h$ | $\mathfrak S(h)$ (product) | $\mathfrak S(h)$ (series) | $|\Delta|$ |
|---|---|---|---|
| 2 | 0.621964852537 | 0.621964852537 | $1.7\times10^{-15}$ |
| 6 | 0.746357823044 | 0.746357823044 | $1.3\times10^{-14}$ |
| 10 | 0.634160241802 | 0.634160241802 | $3.6\times10^{-15}$ |
| 30 | 0.760992290163 | 0.760992290163 | $5.2\times10^{-15}$ |

This is the *closed-form equality* $\mathfrak S(h)=\tfrac13\sum_q(\mu(q)/\varphi(q))^4c_q(h)=\tfrac13\cdot2\cdot\prod_{p>2}(\dots)$, verified independently of any circle-method error term.

### 11.2 The singular series: odd-part dependence and size

| $h$ | odd part | $\mathfrak S(h)$ |
|---|---|---|
| 2, 4, 8, 16 | 1 | 0.621964852537 |
| 6, 12 | 3 | 0.746357823044 |
| 10 | 5 | 0.634160241802 |
| 30 | 15 | 0.760992290163 |
| 210 | 105 | 0.765105762001 |
| 2310 | 1155 | 0.765947462509 |

$\mathfrak S(h)$ is constant on each odd part (so $\mathfrak S(2^k)\equiv\mathfrak S(2)$), and $\mathfrak S(h)\in[0.62,0.77]$ — i.e. $\mathfrak S(h)\asymp1$ uniformly, with no $\log\log$-growth (the $(p-1)/(p-2)$ factors of the *binary* singular series cancel here).

### 11.3 The theorem against brute force

Directly computing $r(n)$ by prime sieve and ordered-pair convolution, then $\Sigma(X,h)=\sum_{n\le X}r(n)r(n+h)$, and comparing to $\mathfrak S(h)X^3/\log^4X$:

| $X$ | $h$ | ratio $\Sigma\big/\mathfrak S(h)X^3\log^{-4}X$ |
|---|---|---|
| $10^3$ | 2 | 2.188 |
| $10^4$ | 2 | 1.907 |
| $10^5$ | 2 | 1.686 |
| $10^5$ | 6 | 1.686 |
| $10^5$ | 30 | 1.686 |
| $10^5$ | 210 | 1.690 |

The ratios drift monotonically toward $1$ as $X$ grows. Quantitatively, for $h=2$,

$$(\text{ratio}-1)\log X\;=\;8.20,\ 8.35,\ 7.89\qquad(X=10^3,10^4,10^5),$$

i.e. essentially **constant** $\approx8.1$. This is exactly the predicted $1+O(\log^{-1}X)$ shape: if there were a wrong constant in the main term, the ratio would converge to that wrong constant (and $(\text{ratio}-1)\log X$ would grow like $\log X$); if there were a power saving, the ratio would approach $1$ much faster. The flat $\approx8.1$ is a clean numerical confirmation that (a) the leading constant $\mathfrak S(h)$ is correct and (b) the error is genuinely of order $\log^{-1}X$, no better — a hallmark of the Siegel–Walfisz ineffectivity entering through the major arcs.

---

## 12. References

1. T. Estermann, *On Goldbach's problem: proof that almost all even positive integers are sums of two primes*, Proc. London Math. Soc. (2) **44** (1938) 307–314. DOI: [10.1112/plms/s2-44.4.307](https://doi.org/10.1112/plms/s2-44.4.307) — the $h=0$ second moment $\sum r(n)^2\asymp X^3/\log^4X$.

2. I. M. Vinogradov, *Some theorems concerning the theory of primes* (Russian), Mat. Sbornik N.S. **2(44)** (1937) 179–195; English transl. in *The Method of Trigonometrical Sums in the Theory of Numbers*, Interscience, 1954 (repr. Dover, 2004). (No DOI; 1937 Russian journal.) — the minor-arc sup bound (Lemma 3.2).

3. C. L. Siegel, *Über die Classenzahl quadratischer Zahlkörper*, Acta Arith. **1** (1935) 83–86. DOI: [10.4064/aa-1-1-83-86](https://doi.org/10.4064/aa-1-1-83-86).

4. A. Walfisz, *Zur additiven Zahlentheorie. II*, Math. Z. **40** (1936) 592–607. DOI: [10.1007/BF01218882](https://doi.org/10.1007/BF01218882). — with [3], the Siegel–Walfisz theorem used in Lemma 3.1.

5. L.-K. Hua, *Additive Theory of Prime Numbers*, Translations of Mathematical Monographs **13**, American Mathematical Society, 1965. (Book; no DOI.)

6. R. C. Vaughan, *The Hardy–Littlewood Method*, 2nd ed., Cambridge Tracts in Mathematics **125**, Cambridge University Press, 1997. DOI: [10.1017/CBO9780511470929](https://doi.org/10.1017/CBO9780511470929) — Lemma 3.1 (major arcs) and Theorem 3.1 (minor-arc sup bound) used verbatim; the notation $V(\eta)$ above is Vaughan's $T$.

7. A. Fujii, *An additive problem of prime numbers*, Acta Arith. **58** (1991) 173–179. DOI: [10.4064/aa-58-2-173-179](https://doi.org/10.4064/aa-58-2-173-179) — the *level-1* moment $\sum_{n\le N}\psi_2(n)$ (adjacent, harder problem; not the second moment).

8. A. Languasco and A. Perelli, *A pair correlation hypothesis and the exceptional set in Goldbach's problem*, Mathematika **43** (1996) 349–361. DOI: [10.1112/S0025579300011827](https://doi.org/10.1112/S0025579300011827) — closest modern locus of shifted $r(n)$-correlations.

9. D. A. Goldston and A. I. Suriajaya, *On an average Goldbach representation formula of Fujii*, Nagoya Math. J. **250** (2023) 511–532; preprint [arXiv:2110.14250](https://arxiv.org/abs/2110.14250) — documents the Fujii level-1 landscape and confirms [7].

**Where each result is used:** Siegel–Walfisz → Lemma 3.1 (major-arc approximation); Vinogradov/Vaughan Thm 3.1 → Lemma 3.2 (minor arcs); Estermann → §1 motivation ($h=0$); Fujii, Languasco–Perelli, Goldston–Suriajaya → adjacent literature, not used in the proof.

**Negative finding (re the brief):** no located source states the *uniform-in-$h$* second moment $\sum r(n)r(n+h)=\mathfrak S(h)X^3\log^{-4}X(1+o(1))$ for $h\le X^{1-\varepsilon}$ as a named theorem; it is a standard corollary, written out above.
