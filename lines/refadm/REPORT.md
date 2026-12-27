# Reflected-admissibility obstructions — full characterization (k=2,3,4)

Workdir `F:\GoldBach\hpe_work\refadm`. Scripts: `refadm.py` (brute-force tables),
`closedform.py` (closed-form verification + σ_k). **No submission.**

## 0. Setup (matches kuznetsov/REPORT.md)

For even N, binary weight `1_G`, reflected k-tuple offsets `δ_0=0 < δ_1 < … < δ_{k−1}`.
Local count at prime p:

```
ν(p) = |{δ_0,…,δ_{k−1}} ∪ {N−δ_0,…,N−δ_{k−1}}|  (mod p).
```

δ is **reflected-admissible** ⟺ ν(p) < p ∀p. **Obstruction** = ν(p) = p (full cover of ℤ/p).

Offset tuple = (δ_1,…,δ_{k−1}) ∈ (ℤ/p)^{k−1} (δ_0=0 fixed); there are p^{k−1} classes.

## 1. Key structural fact (the whole game)

**ν(p) ≤ 2k always** (≤ k distinct δ_i, ≤ k distinct N−δ_i). Hence:

> **ν(p)=p requires p ≤ 2k.** Obstructions live ONLY on primes p ≤ 2k:
> k=2 → p∈{2,3};  k=3 → p∈{2,3,5};  k=4 → p∈{2,3,5,7}.  All p > 2k are automatically admissible.

This collapses "primes p ≤ 97" to a finite table; for p>2k the answer is uniformly "no obstruction".

## 2. FULL obstruction table (brute force, exact)

**k=2** (offset δ_1; p^{1}=p classes):
| p | N mod p | #obstructed | obstructing δ_1 (mod p) |
|---|---|---|---|
| 2 | 0 | 1 | {1} |
| 2 | 1 | 2 | {0,1} (all) |
| 3 | 0 | 2 | {1,2} |
| 3 | 1 | 1 | {2} |
| 3 | 2 | 1 | {1} |

**k=3** (offsets δ_1,δ_2; p² classes):
| p | N mod p | #obstructed | obstructing (δ_1,δ_2) |
|---|---|---|---|
| 2 | 0 | 3 | (0,1),(1,0),(1,1) |
| 2 | 1 | 4 | all 4 |
| 3 | 0 | 8 | all except (0,0) |
| 3 | 1 | 5 | δ_2=2 or (δ_1,δ_2)∈{(2,0),(2,1)} — see closed form |
| 3 | 2 | 5 | symmetric to N=1 |
| 5 | 0 | 8 | (δ_1,δ_2)∈{1,4}×{2,3} ∪ {2,3}×{1,4} |
| 5 | 1..4 | 4 each | (δ_1,δ_2)∈{c,−c}×… — see closed form |

**k=4** (offsets δ_1,δ_2,δ_3; p³ classes):
| p | N mod p | #obstructed | obstructing triples |
|---|---|---|---|
| 2 | 0 | 7 | all except (0,0,0) |
| 2 | 1 | 8 | all 8 |
| 3 | 0 | 26 | all except (0,0,0) |
| 3 | 1,2 | 19 each | δ≡N/2 present & pairs hit |
| 5 | 0 | 72 | hit both pairs {1,4},{2,3} |
| 5 | 1..4 | 42 each | — |
| 7 | 0 | 48 | hit all 3 pairs {1,6},{2,5},{3,4} |
| 7 | 1..6 | 24 each | — |

## 3. Closed forms (verified == brute force for every p≤97, k=2,3,4)

Let D = {δ_0=0, δ_1,…,δ_{k−1}}, reflection r(x)=N−x; obstruction ⟺ D ∪ r(D) = ℤ/p.

**(a) p = 2.**
- N≡0 (even N): ρ₂ = 2^{k−1} − 1.  (r=id; obstruct ⟺ some δ_i ≡ 1.)
- N≡1 (odd N):  ρ₂ = 2^{k−1}.   ({0,1} both in S always.)

**(b) p | N (N≡0 mod p), p odd.** Then r(x)=−x, the involution has only fixed point 0,
so non-zero residues split into q=(p−1)/2 pairs {x,−x}; obstruction ⟺ D hits every pair.

```
ρ_p(N≡0) = Σ_{t=0}^{(p−1)/2} (−1)^t · C((p−1)/2, t) · (p − 2t)^{k−1}.
```
Non-zero only when k−1 ≥ (p−1)/2, i.e. **p ≤ 2k−1** (so p=2k never obstructs when p|N:
0 is a fixed point, forcing |D∪r(D)| ≤ 2k−1).

**(c) p ∤ N, p odd.** r(x)=N−x has fixed point c=N/2 (mod p), and (p−3)/2 free pairs
{0,N} (auto-hit) plus the remaining m=(p−3)/2 pairs {x,N−x}. Obstruction ⟺ c∈D **and**
D hits all m free pairs. Count is uniform in N (independent of which non-zero residue):

```
ρ_p(N≠0) = Σ_{t=0}^{(p−3)/2} (−1)^t · C((p−3)/2, t) · [ (p−2t)^{k−1} − (p−1−2t)^{k−1} ].
```
Non-zero only when **p ≤ 2k**.

**mod-3 finding reproduces exactly.** k=2, p=3, N≡0: ρ=Σ_{t=0}^1 (−1)^t C(1,t)(3−2t)^1
= 3−1 = 2, i.e. δ_1 ∈ {1,2} ≡ {±1} mod 3 are the obstructed classes; δ_1≡0 admissible.
This is precisely "N≡0 mod 3 blocks h≡±1 mod 3 ⟹ 𝔖₂=0, R₂=0". ✓

**(d) Density as p→∞.** ρ_p = 0 for p > 2k, so ρ_p/p^{k−1} → 0 and the admissible
density is a **finite** product:

```
σ_k = Π_{p ≤ 2k} (1 − ρ_p / p^{k−1}).
```

## 4. ρ_p summary and σ_k numerics

| k | primes | ρ_p(N≡0) | ρ_p(N≠0) | ρ̄_p (avg over N) |
|---|---|---|---|---|
| 2 | 2 | 1 | 2 | 3/2 |
| 2 | 3 | 2 | 1 | 4/3 |
| 3 | 2 | 3 | 4 | 7/2 |
| 3 | 3 | 8 | 5 | 6 |
| 3 | 5 | 8 | 4 | 24/5 |
| 4 | 2 | 7 | 8 | 15/2 |
| 4 | 3 | 26 | 19 | 64/3 |
| 4 | 5 | 72 | 42 | 48 |
| 4 | 7 | 48 | 24 | 192/7 |

σ_k (three canonical N-scenarios):

| k | σ_k(N≡0 mod 2·3·5·7) | σ_k(N even, p∤N odd) | σ_k (avg over N) |
|---|---|---|---|
| 2 | 1/6 ≈ 0.1667 | 1/3 ≈ 0.3333 | 5/36 ≈ 0.1389 |
| 3 | 17/900 ≈ 0.01889 | 7/75 ≈ 0.09333 | 101/3000 ≈ 0.03367 |
| 4 | 3127/1852200 ≈ 0.001688 | 26477/1157625 ≈ 0.02287 | 413083/55566000 ≈ 0.007434 |

Average obstructed density 1−σ̄_k: k=2 → 0.8611, k=3 → 0.9663, k=4 → 0.9926.

## 5. Interpretation notes

- The reflection makes the obstruction **N-dependent** (through p | N vs p ∤ N), the signature
  the report flags as "new vs the un-reflected 2k-prime series". Closed form shows this N-fold
  collapses to a single bit per odd prime: only **p | N vs p ∤ N** matters (the count is uniform
  over the p−1 non-zero classes).
- For p ∤ N, obstruction also needs the fixed point c = N/2 ∈ D (one δ_i ≡ N·2^{-1}), which is
  an extra genuinely-N-dependent condition absent in the un-reflected case.
- σ_k here is the "probability a random offset tuple is reflected-admissible", NOT the singular
  series 𝔖_k itself (which weights local factors by (1−ν(p)/p)(1−1/p)^{−2k} and depends on the
  full ν(p), not just the 0/1 obstruction). The two agree on *where* they vanish (σ_k=0 ⟺ some
  ν(p)=p ⟺ 𝔖_k=0) but not on magnitude.
- Even-N Goldbach uses N≡0 mod 2 always, so ρ₂=2^{k−1}−1 is the physically relevant p=2 factor.
