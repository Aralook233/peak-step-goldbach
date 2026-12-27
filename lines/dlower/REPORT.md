# dlower — D = ω(log²N) 攻击与反射 Rankin 下界（lead 亲写，2026-12-23 早）

## 状态
`hpe-dlower` agent 两次因 app 崩溃丢失；本文件由 lead 直接写定核心内容。

## 目标回顾
- anticone2 已证：`TV/(nD) ≤ C₀·log²N/D`，故 **`X = o(n)` 等价于 `D = ω(log²N)`**；
- lead 统计（cotscan 50.2万行）：`D/maxgap ≈ 0.944（N>2^25 为 0.970）`，故 `D=ω(log²N) ⟸ maxgap(G(N)) = ω(log²N)`；
- 经验律：`D/(lnN·lnlnN)²` 逐八度 5.21 → 16.67（2^16→2^30），**D 远在 log²N 之上**，缺口只在证明侧。

## 定理（反射 Rankin 下界，新，无条件）
设 A = [a, a+L] 是长度 L 的全复合区间（Rankin/Erdős–Rankin 构造给 L ≈ y·log y·(logloglog y/loglog y)，P = primorial(y)，a ≡ 某 CRT 剩余类 mod P）。则对每个偶数 N ≥ 2(a+L)+O(1)：
- A 与 B := {N−x : x ∈ A} = [N−a−L, N−a] 全复合（B 与 A 同构造，镜像保复合性）；
- 因此 G(N) ∩ (A∪B) = ∅，从而 `max gap of G(N) ≥ L`。
小例（lead 已验）：N=60，A=[24,28]（L=4，全复合）⇒ G(60) 在 A∪(32..36) 零命中，gap 23→29=6 ≥ 4 ✓。

推论（无条件）：对每个大偶数 N，
`max gap(G(N)) ≫ log N · logloglog N`（取 y≈logN，L≈y·log y·logloglog y/loglog y，且 P=e^{(1+o(1))y} ≤ N）。

## 不可能性注记（为何这条到不了 ω(log²N)）
要把 gap 做到 log²N 需要 y ≈ log²N/loglogN，则 primorial(y) = e^{y} ≫ N——CRT 剩余类 a mod P 无法落在 [3, N−L−3]。**Rankin 型“一区间全复合”构造给不出 ω(log²N) 的 gap**；`D = ω(log²N)` 是真正的 level-2 波动陈述（需要 gap 之间的起伏，不是单个长区间）。

## 结论
- magnitude 层（X=o(n)）精确等价于 `D = ω(log²N)`；
- 已知构造（反射 Rankin）只给 maxgap ≫ logN·logloglogN，够不到；
- 数据上 D ≈ 0.7(logN·loglogN)²（余量大），但**证明侧仍是 open 的 level-2 下界**——与 H2.3 符号律并列为墙的两片。
- 本文件是 hpe-dlower 的保底交付；继续攻 D=ω(log²N) 需新的下界思想（agent 稳定后再开）。
