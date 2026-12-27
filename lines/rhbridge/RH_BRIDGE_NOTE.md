# RH ⟹ desk claim 条件桥 — 结论：**桥不闭合**（GRH 不蕴含桌命题）

> 委托方：lead（L-goldbach-hpe18v-peaks）。任务：GRH ⟹ 桌命题 的条件桥 + RH 验证态势监控。
> 结论先行：**GRH（以及被宣告的 Alpöge–Claude RH/GRH 证明，即便完全被接受）不解决桌命题。**
> 两层独立原因：(i) GRH 只给「几乎全部 N」的二元 Goldbach 渐近（例外集 ≪ x^{1/2+ε}），不是「所有 N」；
> (ii) 即便最强形式（对所有 N 的逐点 r(N) 渐近），也只是 level-1 的 2 点计数，**不给出**桌命题所需的
> level-2 gap 联合律（8 点二元相关）。这与 FINAL_STATUS §5.3（「GRH 不闭合 W2」）、§6（H2.3「严格强于短尺度
> GRH」）、§8（「任何等价于逐点 r(N) 渐近的结论 = 只归档不冒充进展」）完全一致。

---

## TASK 1 — 经典条件定理（精确陈述）

**记号。** 偶 N。有序表示计数 `r(N) = |G(N)| = #{p : p, N−p 均为素数}`（G(N) 为 §1 冻结命题的集合）。
加权计数 `R(N) = Σ_{p+p'=N} log p log p'`。奇奇异级数（Hardy–Littlewood）：

    𝔖(N) = 2·C₂ · ∏_{p|N, p>2} (p−1)/(p−2),
    C₂ = ∏_{p>2}(1 − (p−1)⁻²) ≈ 0.6601618…  （孪生素数常数）

对偶 N，`∏_{p|N,p>2}(p−1)/(p−2) ≥ 1`（N=2^k 时取 1），故 **𝔖(N) ≥ 2C₂ ≈ 1.3203236… > 0**。

**定理（Hardy–Littlewood 1923，条件于 GRH / 其「Hypothesis R」）。**
假设对所有 Dirichlet L-函数 L(s,χ)（所有模 q ≥ 1）GRH 成立。则对**所有但 O(x^{1/2+ε}) 个偶 N ≤ x**：

    r(N) = 𝔖(N) · N/log²N · (1 + o(1))，  R(N) = 𝔖(N)·N + O(N^{1/2+ε})。

**关键修正（必须传达给 lead）：经典陈述是「几乎全部 N」，不是「所有 N」。** 例外集
`E(x) = #{偶 n ≤ x : n ≠ p₁+p₂} ≪ x^{1/2+ε}`（GRH 下）。「GRH ⟹ Goldbach」这一口头说法，精确内容
就是这条「几乎全部」定理；GRH **单独**是否蕴含「所有充分大偶 N 皆二素和」，文献中并不标准
（山东大学 mrc.sdu.edu.cn 的论文自称是「首个对所有充分大偶整数的条件证明」，所需假设为
**GRH + 额外谱假设**——这正说明 GRH 单独不给出「所有 N」）。

**无条件对照**：Chudakov 1937 / van der Corput 1938 / Estermann 1938（E(x)=o(x)）；
Montgomery–Vaughan 1975（E(x) ≪ x^{1−δ}）。

**来源**：G. H. Hardy, J. E. Littlewood, *Some problems of 'Partitio Numerorum'. III*, Acta Math.
**44** (1923) 1–70。现代严格表述：R. C. Vaughan, *The Hardy–Littlewood Method* (2nd ed., Cambridge
Tract 125, 1997) §3；H. Montgomery, R. Vaughan, *Multiplicative Number Theory I* (CUP 2006)；
Iwaniec–Kowalski, *Analytic Number Theory* (AMS 2004) §19–20。

**Alpöge–Claude 是否覆盖所需 GRH？是。** 宣告的 Lean 证明覆盖「RH 与 **对所有 Dirichlet L-函数
的 GRH**」（Q 上）。这正是上述条件定理所需的全部 GRH。故「GRH 可引用」这条前提（若证明被接受）成立。

---

## TASK 2 — 桥的逐环推导：**在第二环断裂**

要闭合的链是：`GRH ⟹ [逐点 r(N) 渐近] ⟹ [level-2 gap 独立] ⟹ 桌命题`。第一环（GRH → r(N) 渐近）
是经典定理（且是「几乎全部」版）。**第二环断裂。**

**为什么 r(N) 渐近 ≠ 桌命题所需。**

桌命题单轮断言（= H2.3/S-FLUC/GCH，FINAL_STATUS §2.7/§6）要求控制
`S = Σ_{i=2}^{n−2} A_i A_{i+1}`，`A_i = sign(d_i)`，`d_i = g_i − g_{i−1}`（曲率）。它依赖
**三元连续 gap `(g_{i−1}, g_i, g_{i+1})`** = **4 个连续 G(N) 元素** = 4 个连续 Goldbach 素数
`s_{i−1}, s_i, s_{i+1}, s_{i+2}`（每个 s_j 与 N−s_j 皆素）。

因此 S 是对「4 个连续 Goldbach 素数」的统计。计数某一固定 gap 模式 (g₁,g₂,g₃) 的出现数 =
`#{p : p, p+g₁, p+g₁+g₂, p+g₁+g₂+g₃ ∈ G(N)}` = 8 个素数同时为素（4 个 + 4 个镜面 N−·）——
这是 **8 点二元相关**（level-2/3）。

逐点 `r(N) = |G(N)|` 只是**单镜面对（2 点）计数**，对 gap 结构（内部排序）零信息。GRH 给 2 点，
桌命题要 8 点；**2 点不决定 8 点**。

**任务预设的机制「r(N) 与 r(N±h) 给 level-2 序统计律」是错的**，理由：
- `r(N±h)` 计数的是**另一个数** N±h 的表示，属于**另一个集合** G(N±h)，与 G(N) 的 gap 内部结构
  无干净关系；
- G(N) 的 gap `g_i = s_{i+1} − s_i` 是**相邻元素差**，其联合律需要**连续** Goldbach 素数间的相关，
  而 `{r(N') : N' 邻近 N}` 只给出各 N' 的**总计数**，不含「哪些表示同时出现、如何相邻」；
- 不存在从「各邻近 N 的表示数」到「固定 N 内部 gap 序」的转移原理。

这就是 FINAL_STATUS 的 **W2 墙**（§5.3：level-2/3、O(1) vs log²N；「GRH 不闭合 W2」；「文献中的
短区间结果…都不触及固定 N 的二元表示在 log²N 尺度的内部结构」）。§5.15 Beurling 收官：
**「墙 ⟺ level-2 gap 独立」**，而 level-2 gap 独立正是逐点 r(N) 渐近**不蕴含**的对象。

**结论**：`GRH ⟹ level-2 gap 独立` **不成立**（GRH 不足以推出；它是严格强于 GRH 的输入）。
故 `GRH ⟹ 桌命题` **不成立**。桌命题本身未必假，但它不从 GRH 推出。

**旁证（项目自身已有）**：下界墙（5m≥n）的唯一条件闭合（mvbridge，§5.15）用的是
`mv_rep_lower` = Montgomery–Vaughan **almost-all** 下界 `r(N) ≥ c·N/log²N`（c=1/4，例外集外），
**而非** GRH，且只关**下墙**；上墙（5m≤2n）完全未关（Dickson 级反射 24-素数模式，§5.5）。即便
「almost-all Goldbach」也仅给出非例外集上的下墙，距完整桌命题（每轮、两墙、所有 N）还差两级。

---

## TASK 3 — 裁决 + 监控

**(a) RH 证明（若被接受）是否解决桌命题？否。** 期望的「yes」链 `GRH ⟹ 二元渐近 ⟹ 我们的链`
在第二环断裂：GRH 只给 level-1（2 点计数，且是「几乎全部」版），不给桌命题所需的 level-2 gap
联合律（8 点二元相关 = H2.3/S-FLUC/GCH）。**桌命题的真实输入独立于 RH 证明，仍然开放。**

**(b) 当前社区状态（截至 2026-12-26）：未接受、未否决，处于「机器已过、人类消化中」。**
- 机器验证：**通过**——Lean 内核接受（175,187 文件 / 17.4M 行），四个头牌定理只依赖标准三公理
  `propext / Classical.choice / Quot.sound`，无 sorry/admit（Zenodo 24919599「独立机器检查」；
  24489395「八项发现审计」）。
- 命题认证：2026-11-21 Lean FRO + Mathlib Initiative 联合声明，确认证明的是 Mathlib 自带的
  `RiemannHypothesis`，无偷换定义。
- 但 Clay（2026-12-04）措辞**审慎**：确认「意义重大」，同时强调「从宣告到所需的人类严格理解
  之路必将是艰难的」——**非接受**。100 万美元奖金未颁（Daily Mirror 2026-12-02：「Institute
  unsure…」，对话进行中）。
- **活跃争议**：截至 2026-12-18 已有 **424 人联署**质疑（返朴 2026-12-19），核心指控「混淆数学
  证明与代码」；另有 Zenodo 24789868（12-03）称该 Lean 推导是「**条件定理**」——需警惕是否隐含
  未明言的假设。Science.org 专题「全球理解这场巨型 AI 证明的努力」印证消化过程进行中。
- arXiv：2612.09198（Alpöge–Claude 证明的说明性综述）、2612.07562（「Goldbach–Linnik…under GRH，
  现为 Alpöge–Claude 定理」——已有论文开始**引用**该证明作前提）。

**状态判定：under review / being digested。** 内核证明成立 ≠ 数学界接受其数学内容。不可当作
已确立定理使用。

**(c) 建议。**
- **可做**：把 TASK 1 的条件定理（GRH ⟹ almost-all 二元 Goldbach，含 𝔖(N) 下界 2C₂）写成可引用
  的**背景注记**（本文件已含）。
- **不可做**：不得宣称「桌命题由 RH 证明解决」；不得基于未接受声明提交任何证明；不得把
  「逐点 r(N) 渐近」当成对桌命题的进展（FINAL_STATUS §8 禁回线原文「任何等价于逐点 r(N) 渐近的
  结论——只归档不冒充进展」）。
- **真正该做**（与 §8 一致）：桌命题唯一开放输入仍是 **H2.3/S-FLUC/GCH**（level-2 gap 独立，
  `4·SDD ≥ −0.348n` ⟺ `E_N ≥ −(4n/15+O(W))`）。RH 证明对它**没有帮助**：即便 GRH 免费可用，
  8 点二元相关在 GRH 下依旧不可证（k-tuple 猜想 k≥4 即使在 GRH 下也开）。继续攻 H2.3 本身、
  去 log₂ 因子、传播定理，是唯一直通路线。
