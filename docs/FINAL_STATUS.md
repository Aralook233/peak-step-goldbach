# L-goldbach-hpe18v-peaks — 最终综合研究笔记（新版，覆盖旧版）

> 综合对象：MISSION.md、newtool/REPORT.md、newtool/hpe-epsilon/{hpe_notes,hpe_items}.md、
> atg/REPORT.md、template/REPORT.md、route1/REPORT.md、knapsack/REPORT.md、cover/REPORT.md、
> glue/README.md、prove_a/PROVE_A_REPORT.md、prove_c/README.md、prove_b/REPORT.md、
> t5scan/REPORT_t5scan.md、struct/REPORT.md、wild2/WILD2_REPORT.md。
> lsr/REPORT.md、level3/REPORT.md、positive/REPORT.md、rephase/REPORT.md、padic/REPORT.md、
> contract/REPORT.md、offgrid/RESULT.md、u24/REPORT.md、propagation/REPORT.md、
> knapsack/lean/{README.md,LowerWall.lean}、knapsack/lean2/{README.md,L2Cong.lean}、
> knapsack/lean3/{README.md,L2Sep.lean}、audit2/AUDIT2.md。
> 本文只做综合，不做新数学；不提交任何证明。
> 标记约定：**[kernel-checked]** = Lean 4.36.0 内核编译通过（rc=0）；
> **[engine-certified]** = 确定性精确计算/穷举/DP 证书/局部可容引擎判决（0 violations 或精确证书）；
> **[numerical]** = 有限数值测量（非证明）；**[open]** = 未被证明的假设/定理。

---

## 0. 状态总览

**OPEN。** 无证明、无无界失败族、无提交。归约链已完整成型并逐环机检；两面墙收敛到同一个
**最小缺失定理（第 6 节）**；下界墙条件性闭合（MV 桥：`mv_rep_lower` + `HLwallSqrt2` ⟹ 5m≥n，
§5.15）；上界墙精确亏缺定位在反射 24-素数模式（Dickson 级）。收官 Beurling 分类：**墙 ⟺ level-2
gap 独立**（§5.15）。全部计算证据（census3 穷举 ≤ 1e7、T=5/T=6
窗口共约 550 万例）0 失败，3271 个失败 N 全部 ≤ 1,661,018。

**统一底线（2026-12-21 夜后，全部独立线收敛）**：每一条独立攻击线——② hedge（H2.1–H2.4 配料单）、
③ atg（DEAD）、④ template/knapsack/cover（模板证伪）、① route1（组合充分条件）、padic（2-adic 分层）、
contract（TV 收缩）、lsr + level3（长短程分解 + LSR-2 直攻）、positive（Fejér 平方和证书）、
rephase（相位缺口）、offgrid（交换性启发式）——都落在**同一个最小开放输入**上：**H2.3/S-FLUC**
（聚合 cot 权实部界 **4·SDD ≥ −0.348n** 对所有大 N；等价 E_N ≥ −(4n/15+O(W))；等价命名假设 **GCH**）。
且**没有任何更弱的陈述能闭合任何一面墙**（§6；rephase 以对角符号翻转证 LSR-2 ⊬ H_Re，positive/padic/
contract/lsr/level3 各自独立复现同一结论）。下界墙现有**可证装配 E ≤ log₂(span)·√(2·span)**（L2Sep.lean，
rc=0），距 HLwallSqrt2 的 E ≤ √(4·span)−16 差一个 log₂(span) 因子（§3.4/§5.5）。

---

## 1. 冻结命题（frozen statement，逐字，来自 prepare_hpe.json / glue/HpeGlue.lean）

[kernel-checked: HpeGlue.lean 中 `hpeStatement` 即此命题的逐字副本]

> **存在 N₀ ≥ 32，使对所有偶 N ≥ N₀**：令 k = 1 + ⌊log₂ N⌋，
> G(N) = { p ∈ [3, N−3] : p 与 N−p 均为素数 }，
> 对有限集合 S = {s₁ < … < sₙ} 定义
> step(S) = { s_i : i ∈ [2, n−2], g_i > g_{i−1} 且 g_i > g_{i+1} }，其中 g_i = s_{i+1} − s_i。
> 则对所有 t < k/5，以 S_t = stepᵗ G(N)：
> **0 < |S_t|，  |S_t| ≤ 5|S_{t+1}|，  5|S_{t+1}| ≤ 2|S_t|。**

记 n = |S|、m = |step S|，则单轮断言即 **n/5 ≤ m ≤ 2n/5**（外加非空）。
等价推论（[engine-certified]，wild2 §8 / 旧版 FINAL_STATUS）：本命题蕴含
r(N) ≥ c·N^{0.2643856…}（α = log₂(5/2)/5）对所有大偶 N —— 即蕴含强 Goldbach。

---

## 2. 完整归约链（全部精确定理与常数）

记：G(N) 全反足集（|G| = n = r(N) 两取向），gap g_i = s_{i+1} − s_i（全偶），
**曲率 d_i = g_i − g_{i−1}**（i = 2..n−1），A_i = sign(d_i)，
m = #严格峰 = #{i : d_i > 0 > d_{i+1}}（曲率下降穿越数），
m_v = #谷，C = m + m_v = #转向点，**S = Σ_{i=2}^{n−2} A_i A_{i+1}**（符号自相关），
B = A₂ − A_{n−1}，T1/T0 = tie 邻接计数，**W = 3 − B + 2T1 + T0 = O(1 + #ties)**。

### 2.1 step → 曲率穿越（起点）
m = #{i ∈ [2,n−2] : d_i > 0 > d_{i+1}}。[kernel-checked: HpeGlue.lean
`step_eq_image`（step 的保留元素恰为严格峰 gap 的左端点）、`step_card_eq`（|step S| = m）]

### 2.2 tie 恒等式 M = m + W
规范 tie-break（向左端打破）后严格峰数 M 满足 **M = m + W**（W = 左升 tie-run 数），且
m ≤ M ≤ m + T、W ≤ T、Wb ≤ T、Wb ≤ W + 1。[kernel-checked: PeakReduce.lean
`tiebreak_peak_identity`, `peaks_le_tiebreak`, `tiebreak_le_peaks_add_ties`,
`leftRiseRuns_le_ties`, `weakMaxRuns_le_ties`, `weakMaxRuns_le_leftRise_plus_one`；
在真实数据上 70,763 个轮实例 0 violations —— engine-certified, wild2 §4/struct §7]
注：WILD2 §4 原述「任意扰动 M = m + W」不成立（任一 tie-run 可在任意扰动下获得多个严格峰）；
精确版本只对规范 tie-break 成立 [kernel-checked: PROVE_A_REPORT §5.2 修正]。

### 2.3 CorU / CorL（失败 ⇒ 刚性素数构型）
- **CorU**: 5m > 2n ⟹ 存在距离 2 的两个峰（b ≥ 1），即 5-gap 严格交替窗口
  g_{j−1}<g_j>g_{j+1}<g_{j+2}>g_{j+3}（t=0 时 12 个素数镜面交错位）。
  证法：峰两两距离 ≥ 3 ⟹ 3m ≤ n < 5m/2，矛盾。[kernel-checked: `corU`, `corU_distance_two_peaks`]
- **CorL**: n ≥ 30 且 5m < n ⟹ 存在 ≥ 4 个连续非峰内部 gap 的 run（6 连续元素 = t=0 时
  12 素数）；run 形状 = 平顶丘/谷（含 tie，即镜面 3-AP，6 素数）或 tie-free 单 V/单调
  （凸/凹素数 run，≥ 8 素数）。证法：n−3−m 个非峰位分入 ≤ m+1 个 run，全 ≤ 3 则
  n ≤ 4m+6 与 5m < n（n ≥ 30）矛盾。[kernel-checked: `corL`, `corL_run_shape`, `tieFree_vshape`；
  0 violations on 74 lower-fail instances n≥30, engine-certified]
- 辅助 span 律：单调 run 的 s 个正偶 gap 有 span ≥ s(s+1)，故 s ≤ ⌊√span⌋ ≤ √N。
  [kernel-checked: `monotone_even_run_span`, `monotone_run_sqrt_bound`；
  穷举 87,381 序列 0 violations]

### 2.4 U/L 精确等价（b ≤ n/15、E ≤ n/5 − 6）
峰集按邻接 i ~ i+2 分成分量：c 分量，b = #距离-2 峰对 = #交替 5-gap 窗口；
非峰 run 长 ℓ_k，R 个 run，**E = Σ(ℓ_k−3)₊**，lam = Σ_{ℓ≤2}(3−ℓ)。
- 上侧：m = c + b；c ≤ (n−4)/3 + 1 ≤ (n−1)/3；**5m > 2n ⟺ b > 2n/5 − c**；
  **5m > 2n ⟹ b ≥ ⌊n/15⌋+1**；**b ≤ n/15 ⟹ 5m ≤ 2n**（精确充分形式）。
- 下侧：**n − 3 − m = 3R + E − lam**（精确恒等式）；R ≤ m+1 ⟹ E ≥ n − 4m − 6；
  **5m < n ⟺ 3R + E − lam > 4n/5 − 3**；**E ≤ n/5 − 6 ⟹ 5m ≥ n**（精确充分形式）；
  **5m < n ⟹ E > n/5 − 6**（精确必要形式；互为逆否：E ≥ n−4m−6 ≥ n/5 − 26/5）。
[kernel-checked: PeakReductions.lean `upper_m_eq_c_add_b`, `upper_c_bound`,
`upper_equiv_z`, `upper_equiv_rat`, `upper_sufficient`, `upper_failure`, `corU`,
`lower_identity`, `lower_equiv_z`, `lower_equiv_rat`, `lower_sufficient`, `lower_failure`
及全部 `*_S` 版本；Python 穷举 524,593 实例 0 violations]

### 2.5 Thm 4：界 ⟺ 转向数 ⟺ 符号自相关（T3/T4 S-界）
恒等式（exact，含 ties）：I3: 2(m−m_v) = B + D0 − 2T1 − T0；I4: m = C/2 + (B+D0−2T1−T0)/4；
I11: 2C = (n−3) − D0 − S（S = (n−3) − 2C − D0）。由此 [engine-certified: 所有 N ≤ 60000
及 59,969 个偶 N ≤ 120000，0 violations]：

> **5m ≤ 2n ⟺ S ≥ −3n/5 − W ⟺ C + D0/2 ≤ 4n/5 − 3/2 + W/2**（U 墙）
> **5m ≥ n  ⟺ S ≤  n/5 − W ⟺ C + D0/2 ≥ 2n/5 − 3/2 + W/2**（L 墙）

以 S 为中心：**E_N := S + (n−3)/3 = (4/3)(n−3) − 2C − D0**（atg T3，exact），全局
Σ_{N≤X} E_N = (4/3)Σ(n(N)−3) − 2Σ C(N) − Σ D0(N)；atg T4: Σ_N m(N) = (1/2)Σ_N C(N)
+ (1/4)Σ_N(B+D0−2T1−T0)。模型值 S = −n/3（余量 0.267n / 0.533n）[numerical]。
失败实例恰好贴在墙上：4834: S = −84 < −76（纯交替）；5188: S = −83 < −71.8；
4078: S = −26 > −26.8（W = 47 tie 密集）[numerical]。

### 2.6 Thm 5：cot 权和（精确坍缩到 level-3 指数和）
核恒等式（Thm 1，exact）：D_q(x) := (1/2q)Σ_{a=1}^{q−1} cot(πa/q)·sin(2πax/q)
**= sign(x)/2 − x/q**（|x| < q；对所有 q ≤ 37 穷举 0 violations）。
Thm 2（DFT 坍缩）：[1/2+x/q+D_q(x)][1/2−y/q−D_q(y)] = (1+sign x)(1−sign y)/4 恰与 q 无关。
Thm 5（对任意 q 精确）：**S = 4·SDD + X**，SDD = Σ_i D_q(d_i)D_q(d_{i+1})，
X = (2/q)Σ[d_i sign(d_{i+1}) + d_{i+1} sign(d_i)] − (4/q²)Σ d_i d_{i+1}，
且 **SDD = −(1/4q²)Σ_{a,b=1}^{q−1} cot(πa/q)cot(πb/q)·L3(a,b)**，
L3(k,l) = Σ_i ζ_q^{k d_i + l d_{i+1}}（连续 3-gap = 4 元素窗口指数和）。
在 q = N/2+1 有 |S − 4ΣDD| ≤ 4N/q + 2N²/q² ≤ 16 —— 但该模下 L3 ≈ n 恒成立，坍缩为空
（Thm 2）；在信息模 **q_obs = 2D+1**（D = max|d_i|）恒等式仍精确，但 **X = O(n) 项**
（实测 X/n ≈ −0.18 @1e5；模型 X_model/n ≈ −0.147）[numerical]。
[engine-certified: N = 1e5、2^20 处差 2.2 / 3.8 ≤ 16；cot 重构恒等式误差 3e−13]

### 2.7 最终墙（Eulerian 中心化形式）
可交换律的 Eulerian 中心化 S_model = −(n−3)/3 是**精确的**（符号可交换性，无数论输入）
[kernel-checked 于模型层；E[m] = (n−3)/3, Var[m] = 2n/45 精确律 + MC，engine-certified]。
桌命题的**单轮（t=0）断言** ⟺ [exact，route1 逐项复验 59,969 个 N，0 violations]：

> **H2.3（操作性墙，单轮/t=0 形式）：E_N := S + (n−3)/3 ≥ −(4n/15 + 1 + W) 且 E_N ≤ 8n/15 − 1 − W。**

（此处 E_N, S, C, W 均由 t=0 的 G(N) 计算；完整冻结命题（§1）还要求同一不等式对**每一轮
S_t = stepᵗ G(N)（所有 t < k/5）**逐轮成立——即 HpeInput 的逐轮条款，其传播未证（open，
§3.3/§8）。分解（精确，identity-verified 0 violations）：E_N = 4Δ_cot + ΔX，Δ_cot = SDD − SDD_model，
ΔX = X − X_model（每 N 可精确计算）。—— 此即全链终点；sup 版 H(ε) 已被证伪（第 5.1 节）。

---

## 3. Lean 内核机检状态

### 3.1 PeakReduce.lean（prove_a，组合核心）
- **rc = 0、零警告**（Lean 4.36.0，lead 的直调配方：`lean -DautoImplicit=false
  -DrelaxedAutoImplicit=false`；glue 目录存有 SHA256 校验的逐字节副本，同一配方 rc=0）。
- `#print axioms`：五个头牌定理（tiebreak_peak_identity、corL、corU、tieFree_vshape、
  monotone_run_sqrt_bound）全部只依赖 **[propext, Classical.choice, Quot.sound]** ——
  Mathlib 三元基础公理，无 `sorryAx`，全文件 0 处 sorry/admit/axiom。[kernel-checked]
- 独立 Python 暴力验证：349,525（{0,1,2,3}, n≤9）+ 87,381（偶字母表, s≤8）+ 200k 随机
  + 300k 对抗：**0 violations**；corL 的 n ≥ 30 阈值实际在 21 处才 sharp（|S| ≥ 23）。
  [engine-certified]

### 3.2 PeakReductions.lean（prove_c，U/L 精确归约）
- **rc = 0、零警告**（同配方，两种入口均复现）。`#print axioms` 覆盖
  upper_m_eq_c_add_b, upper_c_bound, upper_equiv_z/rat, upper_sufficient, upper_failure,
  corU, lower_identity, lower_equiv_z/rat, lower_sufficient, lower_failure 及全部 `*_S`：
  每项只依赖 **[propext, Classical.choice, Quot.sound]**，无 `sorryAx`。[kernel-checked]
- 精确性要点：b > 2n/5 − c ⟺ 5b > 2n − 5c（ℤ 形避免 ℕ 截断）；b ≤ n/15 ⟺ 15b ≤ n；
  失败形 b ≥ ⌊n/15⌋+1 经 n < 15b；E ≤ n/5 − 6 ⟺ 5E+30 ≤ n；下侧用 lam ≤ 3R、R ≤ m+1
  得 I7 E ≥ n−4m−6；ℤ 桥（lower_bridge）处理 n ≤ m+2 角例。[kernel-checked]

### 3.3 HpeGlue.lean（glue，条件归约 HpeInput → 原题）
- **rc = 0、零警告**。定理 `hpe18vPeaks_of_HpeInput : HpeInput → hpeStatement`，
  全文件无 sorry/admit/axiom；`#print axioms` 覆盖 hpe18vPeaks_of_HpeInput、
  step_card_eq、mOfGaps_eq_card_filter、sortedSeq_of_mem 等：
  只依赖 **[propext, Classical.choice, Quot.sound]**。[kernel-checked]
- 粘合引理：sortedSeq 严格单调/双射、gapListOf 访问、gapPeakIdx、
  **mOfGaps_eq_card_filter**（峰数 = 过滤器基数）、**step_eq_image**、
  **step_card_eq**。每轮用 PeakReductions 的 `upper_sufficient`
  （15b ≤ n → 5|S_{t+1}| ≤ 2|S_t|）与 `lower_sufficient`
  （5E+30 ≤ n → |S_t| ≤ 5|S_{t+1}|）。[kernel-checked]
- **HpeInput 的三个条款（对某 N₀ ≥ 32、所有偶 N ≥ N₀、所有 t < (1+log₂N)/5）**：
  (1) 0 < |S_t|；(2) 15·b(S_t) ≤ |S_t|；(3) 5·E(S_t) + 30 ≤ |S_t|。
  t = 0 时 (1) = 大偶 Goldbach，(2)(3) = 两张桌界本身；D(N) ≤ C log²N 输入**不需要**。
- **逐轮条款是必要的，传播未证（open）**：U/L 条件不在一轮 step 下传播。见证序列
  [2,4,2,2,12,2,…]（n = 31, m = 10, b = 0, E = 0，round-0 条件全过）其 step gaps 为
  [8,16,8,16,8,16,8,8,8]（n' = 10, m' = 3, b' = 2），round 1 上侧失败（15·2 = 30 ≰ 10）。
  随机扫描 200,000 条偶 gap 表：603 条 round-0 有效但 round-1 失败。[engine-certified]
  任何只约束 G(N) 的输入都不能证 t 范围，除非先证真正的传播定理——这是研究而非粘合；
  未来传播定理可替换 t > 0 的条款 2–3 而不动此文件。

### 3.4 knapsack 系列 Lean（下界墙条件链：LowerWall + L2Cong + L2Sep）
- **LowerWall.lean（knapsack/lean）**：rc = 0、零警告；L1 run-span 引理（tie-free + peak-free
  偶 gap run：s² + 2s ≤ 2·span，V 形取到；`runSpan_*`）与条件闭合 `wallClosure`
  （5√(2·span)+30 ≤ n → n ≤ 5m）内核化；`HLwallSqrt2` = E ≤ √(4·span)−16+C₀ 为命名假设（R ≥ 2 论证
  记录在 docstring，非本文件形式化）。[kernel-checked]
- **L2Cong.lean（knapsack/lean2）**：rc = 0、零警告（compile_rc.txt = 0、compile_out 空、
  axioms_out 齐备）；(A) 三平块（共同 gap h、3|h）mod 3 覆盖 Z/3Z → 局部不可容（死亡）；
  (B) tie-谷 V（等臂 u=v=m、全回文、n=4m+1）mod 5 覆盖 Z/5Z → 不可容；(C) 组装 `L2_cong`：
  局部可容（q=3,5）⟹ 至多两个同 gap 平块、无 tie-谷 V。每项只依赖
  [propext, Classical.choice, Quot.sound]，无 sorryAx。[kernel-checked]
- **L2Sep.lean（knapsack/lean3，hpe-l2sep 完成）**：rc = 0、零警告（compile_rc.txt = 0、
  axioms_out 齐备）；primorial 分离子界内核化：`arith_prog_cover` / `flatChain_cover`
  （多块覆盖推广）、`separatorFlatPricing`（Σq_r·ℓ_r ≤ span，correction 0）、
  `sepBound_R_le_log2`（**R ≤ log₂ span**，经 PrimorialExponential 2^R ≤ primorial(2R) +
  Chebyshev theta_ge）、装配 `sepAssemble_HLwall`（**E ≤ log₂(span)·√(2·span)**）。距 HLwallSqrt2 的
  E ≤ √(4·span)−16 差**一个 log₂(span) 因子**（去 log₂ 需更锐 per-run 定价 + P(2R) 精化）。[kernel-checked]

---

## 4. 计算记录

### 4.1 失败普查（canonical：3271 个失败 N，全部 ≤ 1,661,018；census3 定版）
- 穷举全部偶 N ∈ [32, 1e7]（定版清洁 C 普查 census3 + 两套独立程序：struct/scan_iter.py ≤ 2e5
  与 compute ≤ 1e7、4,000,000 穷举证书；t5scan 回归 [32,50000] 逐字节复现）：**恰 3271 个偶 N
  至少一轮失败，全部 ≤ 1,661,018**；数据一致的最小 N₀ = **1,661,020**；[1,661,020, 1e7] 内
  0 失败，探针至 1e8 干净。[engine-certified]
- 按首个失败轮 t = 0/1/2/3/4：**118 / 255 / 1094 / 1785 / 19**；按类型：lower 3175、upper 96、
  step-empty 0（struct 命名）。最后失败：t=0 → 5188，t=1 → 8656，t=2 → 31624，t=3 → 300196，
  t=4 → 1,661,018（链 13182→4385→1384→429→135→55）。
  全局最差 ratio：1/18（N=488, t=0）与 10/22 = 0.4545（N=2398, t=1）。
  31624 的 t=2 失败恰是 tie 假象（gap 尾 …546,594,594,552；随机 tie-break 后 M=9 通过）。
  [engine-certified + numerical]
- 约定差异说明：t=0-only 全集中 [64, 2e5] 为 90 lower + 17 upper（全部 N ≤ 5188, n ≤ 125，
  route1）；半集 n ≥ 30 为 13 lower + 2 upper（最大 4078；upper 4834/5188，prove_b）；
  hpe-epsilon 计为 77 lower + 21 upper（n ≤ 126，最大 N=4834, n=126, m=52）。三者一致，
  仅全集/半集、轮范围与 n 过滤不同。[engine-certified]
- 与 Eulerian 模型对比：n ≤ 50000 预测 28.5 个 t=0 失败，实测 118（4.15×）；桶内超额
  15–83× 集中于 n = 20..160，n > 130 归零——超额恰由两个确定性退化解释（镜面配对 +
  整数 tie；tie 密度 ~ 1/log²N）[numerical, wild2 §3]。

### 4.2 T=5 窗口（N ∈ [2^24, 2^29)，最深 t=4）
| 扫描 | 范围 | 例数 | 失败 |
|---|---|---|---|
| 穷举 c0..c7 | [2^24, 2^24+2^23) 全偶 | 4,194,304 | **0** |
| twop | N=2p, p∈[2^23,2^24) | 513,708 | **0** |
| stride 64 / 65 | 全八度 | 131,072 + 129,056 | **0** |
| lcg 80k | [2^24,2^29) 均匀 | 80,000 | **0** |
| powers | N=2^k, 2^k±2, k=24..29 | 18 | **0** |

共约 **505 万例，0 失败**。[engine-certified]
t=4 记录：min(5m−n) = **440** @16911184（n=945, m=277）；min(2n−5m) = **246**
@18313418（n=1003, m=352）；min up/n = 0.4371；min lo/n = 0.2453；max m/n = 0.3510。
所有最小值集中在 [2^24, 2^25) 低端。N=2p 类 |S₄| 均值 1360 vs ~2000（少 1/3），
lo 余量最紧（0.2477）但距 2/5 边界仍远。[numerical]
log-log 拟合：min(5m−n) ~ N^0.908、min(2n−5m) ~ N^0.906、|S₄| ~ N^0.885 ≈ N/ln²N；
归一化余量随 N 缓增（斜率 +0.020/+0.024 每 e 倍）。[numerical]

### 4.3 T=6 窗口（N ∈ [2^29, 2^30) 前端，最深 t=5）
穷举 [2^29, 2^29+2^18) 全偶 262,144 例 + twop 6,786 + twops256 52,977 + stride 256/257
（32,768 + 32,641）+ lcg 20,000 + lcg 6,000 + powers 6 ≈ **413,300 例，0 失败**。[engine-certified]
t=5 记录：min(5m−n) = **3594** @537189386（n=6681, m=2055）；min(2n−5m) = **2260**
@537377468（n=6605, m=2190）；min up/n = 0.5379；min lo/n = 0.3396；max m/n = 0.3322。
t=5 比 t=4 **更安全**（归一化 0.538/0.340 vs 0.437/0.245）。逐代 lo 余量
t=1..5：0.398, 0.369, 0.304, **0.245（t=4 最紧）**, 0.340。[numerical]

### 4.4 大 N 采样与结构类
- 507 个采样 N ∈ (2e5, 1e7]：0 失败；N ≤ 2e5 精确全查。[engine-certified]
- 对抗类（wild2 §7）：所有 N ≡ 11440 / 3432 / 8176 (mod 30030) 于 [31626, 2e7)
  （1995 个 N，0 失败）；30×3 个同余类 + N=2p 采样于 [2^24, 1e8)（150 N，0 失败）；
  全奇素数集上 step 动力学 N=2^26、2^28 全轮通过（留驻比 ~0.320 固定点）。[numerical]
- 2^20 实数据（全集中）：n=8478, m/n=0.3292, C/n=0.6531, S/n=−0.3457, b/n=0.1366,
  E/n=0.059, ties/n=0.0201 —— 与可交换模型逐级吻合（E[b]/n = 0.1315 vs 2/15 = 0.1333）。[numerical]

---

## 5. 墙分析

### 5.1 墙 H(ε)（sup 形式）—— 已被证伪
**原陈述**：sup_{|k|,|l|≤2D+1} |L3(k,l) − n Ĝ(k)Ĝ(l−k)Ĝ(−l)| ≤ εn（ε ≤ 0.033 关 U，
≤ 0.067 关 L）。实测 sup-ε = 0.218 (1e5), 0.212 (1e6), 0.198 (2^20), 0.211 (2^21),
0.221 (2^23), 0.211 (1e7), 0.233 (9699690), 0.237 (9979200)：**平台 0.21–0.24**，最小
0.141，小 N 尖峰 0.70。**达峰在低频 (2,−2)**（sup emax = 0.198 @(2,−2)，99.7% 来自不相交远窗口；
见 lsr/REPORT.md §2/§5）—— 系统性偏差而非 1/√n 涨落（emax·√n 增长），来源是链的 lag-1
gap 依赖。REPORT.md 的「ratios 1.000」验证是在真空模 q = N/2+1 下做的。[numerical: falsified]
TV 形式同样失败：TV(经验对律, i.i.d.-经验律模型) = 0.35–0.45 ≫ 0.133。[numerical: falsified]
低频率区（cot 权归约实际消耗的区域）模型正确：|L2(1)|/n = 0.75–0.94 = 模型预测
n|Ĝ(1)|² @q_obs；(1,0) 频差 1.6%。[numerical]

### 5.2 操作性墙 H2.3 —— 实测余量 5.2× / 19×
E_N/n = −0.063 (1e5), −0.002 (1e6), −0.013 (2^20), −0.021 (2^21), −0.007 (2^23),
+0.003 (1e7), −0.006 (9699690), +0.028 (2e5)；507 个大样本范围 [−0.0511, +0.0278] vs
容许窗口 [−0.2667−o(1), +0.5333−o(1)]：**余量 5.2×（上）/ 19×（下）**。[numerical]
分解 E_N = 4Δ_cot + ΔX：@1e5 两件各 ≈ ±0.03n（4Δ_cot/n = −0.030, ΔX/n = −0.033，
X/n = −0.180, X_model/n = −0.147，直接求和交叉核对）；N ≥ 1e6 两件 ≤ 1.6%。两件相消的
结构正是链对模型的回声；朴素 TV 界（2·TV·n ~ 1.1n @1e5）高估实际传输代价 17×。[numerical]
S-FLUC（hpe_notes §5 命名，单轮/t=0 形式）：∀大偶 N, |E_N| ≤ (4/15−δ)·n（固定 δ>0）——由 Thm 4 恰好
闭合两墙的**单轮断言**；它严格弱于（已失败的）H(ε)，严格强于短尺度 GRH，且恰是桌命题的**单轮断言**减去 Eulerian
中心化：**没有更弱的陈述能闭合桌命题的单轮断言**（第 6 节定理）。完整冻结命题（§1）还需逐轮 S_t 的传播（open）。[open]

### 5.3 level-1 vs level-2/3 尺度缺口（W1 / W2）
- **解耦锚点 988.1**：在 q = N/2+1，|F_G(1)F_G(−2)F_G(1)| / |L2(1)| = 8.375×10⁶/8476.0
  = **988.1** @2^20（1e5: 268 → 1e7: 22495，随 N 增长）——丢掉连续性（唯一能退到 level-1
  圆法的动作）即损失 ≈ n/8.6 的内容；在信息模 q_obs 该比值无规律（0.01–205）。[numerical]
- **W1（level-1，56× 主项/误差）**：T(a) = Σ_{p+q=N} ζ^{ap} 的主项 = r(N)·c_q(a)/φ(q)·(1+o(1))
  —— 逐点 r(N) 的精确入口；误差实测 ≈ 2.8/√n 衰减但高出主项尺度 n/φ(q) **≈ 56×** @2^20
  （实测 |T−主项|/n = 0.0348 vs n/φ(q) = 4.56）。可证界只有 |T(a)| ≤ π(N)（Cauchy–Schwarz）
  ；GRH 给 ≪ q·N^{1/2+ε}（Hardy–Littlewood 1923，q ≤ N^{1/4−ε} 闭 level-1）。
  无条件小弧损失因子 q·logN ≈ 2.6×10⁴ @2^20。SW/BV/MV 均不适用（q-平均/素数侧）。[open]
- **W2（level-2/3，O(1) vs log²N）**：窗口和是 3–4 连续元素相关，位移 ≈ 平均 gap ≈
  0.64·log²N（@2^20）。最近严格代理 Σ_{n≤X} Λ(n)Λ(n+h)：仅在 Siegel 例外世界对所有
  h = O(X) 有渐近（Matomäki–Merikoski, arXiv:2112.11412）；无条件仅固定 h（Heath-Brown
  1983；Tao–Teräväinen 2021）。文献中的短区间结果（Chirre–Valås Hagen arXiv:2512.23534：
  RH ⇒ 每个 (x, x+123log²x] 含偶二素和；Halupczok arXiv:1212.4406：三元短区间 θ=0.933）
  都不触及固定 N 的二元表示在 log²N 尺度的内部结构；**GRH 不闭合 W2**。[open]
- H2.1 表（主/误拆分）：1e5: q=625, 主 3.24, 误 0.0596, 平凡界 5.92；1e6: q=1381, 7.83,
  0.0271, 7.27；2^20: q=1861, 4.56, 0.0348, 9.68；2^23: q=2881, 17.99, 0.0315, 11.32；
  1e7: q=3085, 31.50, 0.0103, 8.56；9699690: q=733, 339.3, 0.0055, 2.60。[numerical]
- 有界频率支撑不能闭合：截断 cot 大函数 P_K 在 K=256 时 U 界仍 5285 vs 目标 2n/5=3391
  （亏 −1893）；精确误差律 eps_K ≈ 1/2 − (1/π)Si(2πK/q_obs) 外推要求 **K ≈ 470 ≈ D/2**；
  L 侧 minorant 平台 ≈237 vs 目标 1696。[numerical]

### 5.4 局部可容性结果（engine: ADMISSIBLE / PINNED / IMPOSSIBLE，精确证书）
- **交替 q-regime 定理**（156,450 网格例，3,279 可容，三方向 0 violations）：
  q ≤ k+1：可容 ⟹ q | a 或 q | d；k+2 ≤ q ≤ 2k+2：q | a 或 q | d 或 a ≡ ±m·d (mod q)
  （1 ≤ m ≤ q−k−2）；q ≥ 2k+3：恒可容。最小 span 表：46 (n=8), 122 (10), 164 (12),
  1262 (14), 1472 (16), 1702 (18), 1912 (20)；Π_{q≤k+1}q | a·d ⟹ span ≥
  k·√primorial(k+1) ≈ k·e^{(1/2+o(1))k} —— 真实 G(N) 内交替块长 ≲ 4 log N。[engine-certified]
- **flat-h 引理**：offsets {0,h,…,(n−1)h} 可容 ⟺ ∀q: q|h 或 n<q；h = 2·Π_{q≤Q}q 对所有 n
  可容。实现：h=210 n=9 于 r=199（N=2078）、h=2310 n=9 于 r=80761（N=180002）；
  h=210 n=17 IMPOSSIBLE（证 q=11）；h=2310 n=17 IMPOSSIBLE（q=13）。[engine-certified]
- **PINNED 实例**：n=12 (66,84) PINNED r=7（N=830）；n=12 (42,18) ADMISSIBLE 实现于
  r=11（N=364）；G(4834)、G(5188) 的 gap 模板本身是 PINNED（a₁=3、17）——引擎独立复现
  普查最坏例。边界 n=10 (2,28) 可容但 r ≤ 1e9 无实现（HL 期望首中 ~3e9）。[engine-certified]

### 5.5 knapsack：下界墙条件性关闭；上界墙精确亏缺
- **多块同余死亡**：r ≥ 3 个等距块（平块 h=6,30 / V 链 / 窗口链 / 单调链）被最小
  ∤σ 的素数杀死（平块证 q=3：块类 {0},{2},{1} ≡ Z/3Z）；分离子需 σ ≡ 0 mod q（∀q ≤ 2r）
  ⟹ 分离子 span ≥ P(2r) − O(块 span)。[engine-certified]
- **E-knapsack**：纯平块 E_flat(2^20) = **17**（O(log N)，非 Θ(N)）；tie-V 全不可容
  （mod 5，QR 平移差恰 −1/2）；存活 E 载体 = 单 V/单峰族 k = 7^t（t=1..4 全 ADMISSIBLE，
  E = n−10, span = 2k², 5m=5<n）。**E_max(N) = √(2N)·(1+o(1))**（exact 扫描：
  2^16: 352; 2^18: 714; 2^20: **1438**; 2^22: 2886；shape unimodal k=√(N/2)）。[engine-certified]
- **L 墙条件定理（修订）**：设 (L1) run-span 引理（每可容非峰 run 长 ℓ ⟹ span ≥ ℓ²/2+O(ℓ)，
  V 形取到；LowerWall.lean 已内核化）与 (L2) separator 引理（R ≥ 2 runs ⟹ 分离子
  span ≥ P(2R)−O(Rℓ²)；L2Sep.lean 已内核化 **R ≤ log₂ span**——注意 knapsack REPORT 旧述
  「R ≤ (½+o(1))·logN/loglogN」是 ω-转写笔误，锐可证有限形为 **R ≤ log₂ span**）。
  **可证装配（L2Sep `sepAssemble_HLwall`）：E ≤ log₂(span)·√(2·span)**；距 HLwallSqrt2 的
  E ≤ √(4·span)−16 仍差**一个 log₂(span) 因子**，去除须用更锐的 per-run 定价
  （Σq_r·ℓ_r ≤ span，correction 0）+ P(2R) 精化（R ≥ 2 时 Cauchy 引入额外 log）。经验靶
  E_max(N) = √(2N)(1+o(1))（2^16..2^22: 352/714/1438/2886）仍是锐目标；配合 almost-all
  Goldbach 渐近（Chudakov–Estermann–van der Corput / Montgomery–Vaughan，例外集 ≪ X^{1−δ}，
  需 r(N) ≥ 5√(2N)+30）：去 log₂ 后 **5m ≥ n 对所有 N ≥ N₀ ≈ 1.4×10⁶ 的非例外偶 N 成立**，
  余量 n/5−6−√(2N) ≥ 0.264·N/log²N − √(2N) − 6 − o(·) → ∞。L1 + L2（同余死亡 + 分离子）已
  内核化；去 log₂ 的锐形（R ≥ 2）未证。[kernel-checked + open]
- **U 墙不关闭，精确亏缺**：最小可容违例 n=12，gaps **[2,10,2,10,2,4,2,10,2,10,2]**，
  span **56**，S = −9 < −3n/5−W = −8.2，m=5, b=4, c=1：**5m−2n = +1**，对每个
  N ≥ 62 可容（n ≤ 13 全穷举最小）。纯交替违例：k=5..9 span 164, 1262, 1472, 1702, 1912，
  5m−2n = k−4；k_max(N) = max{k : minspan(k) ≤ N−6} ≈ ln N；亏缺
  5m−2n ∈ [1, k_max(N)−4]。b ≤ n/15 在数据上为假（b/n = 0.137 > 0.067 @2^20：真实 b 质量
  来自形状变化的窗口，q-regime 定价不可见）。关闭 U 需排除这些反射 24-素数模式
  = **Dickson 级**。[engine-certified + open]

### 5.6 cover：covering + span 证书残差 Θ(n)
- 覆盖事实（exact）：对每个素数 q，G(N) 中 ≡ 0 (mod q) 者至多一个（必为 q 本身；
  “第二 pin” N−q ≡ 0 (mod q) 强制 N = 2q，此时 N−q = q 是同一元素）。[engine-certified]
- U 证书（Lemma U1，严格）：交替 run 长 2k ⟹ span ≥ (k+1)·primorial(k+1)
  （q ≤ k+1 全整除 d；q = k+2 仅在 q|N 时可 pin）⟹ **C ≤ (n−2−D0)·2k*/(2k*+1)**，
  k*(N) = max{k : (k+1)·primorial(k+1) ≤ N−6}。闭合需 2k*/(2k*+1) ≤ 4/5 ⟺ k* ≤ 2
  ⟺ N ≤ 29：**covering-only 定理：5m ≤ 2n 对所有偶 N ≤ 29**。残差
  R_U = 0.103n (2^16) → 0.144n (2^22) → **n/5 − D0**。[kernel/engine-certified + numerical]
- L 证书（Lemma L1，span-only）：C ≥ (n−1)²/(N−5−n) − 1 − T，仅当 n ≥ 0.4N 时闭合——
  对真实 G(N) 从不成立；残差 R_L = 2n/5 − n²/N + O(1) → **2n/5**。[engine-certified]
- 对手方（可容，q ≤ 47 engine-verified）：k=9 交替环（n=46, C=39, S=−35 vs 墙 −28.6）
  对每个偶 N ≥ **55,740** 可容违例 U；k=10 于 N ≥ 57,136；Λ-hump（n=30, C=7, S=13,
  span 2,738）对每个偶 N ≥ **2,744** 可容违例 L。同环密度核算：m ≥ 2 同环需
  cyc ≡ 0 mod primorial(2m(2k+4)) ⟹ 每族 n ≤ (ln N)/2，达不到 cN/log²N。**结论：covering
  + span + 稠密同余模型在 N ≈ 55,740 起被证明无法取证；残差必须来自联合 gap 律**。[engine-certified]
- 剩余所需（等价形式）：**H(C): |C − 2(n−3−D0)/3| ≤ 2n/15 − O(W)（U）/ 4n/15 − O(W)（L）**，
  即转向数落在可交换值 2n/3 的 ±0.133n / ±0.267n 内。[open]

### 5.7 ATG（route ③）量化否决
- 可证部分：T1 Σ_{N≤X} C(n,4) = α∞·Π_p α_p · X⁵/log⁸X·(1+o(1))（GT 2010，复杂度 ≤ 3；
  GI(s)/MN(s) 由 GTZ 2012/GT 2012 补全；β_p = p⁵(p−2)³/(p−1)⁶, p > 4）；T2 Σ r(N)² ~
  c₂X³/log⁴X。**全程不用逐点 r(N)**。[kernel/文献级：engine-certified]
- T5：窗口和 = 顺序统计量（最近邻统计），非有限复杂度系统；T6 尺度缺口：
  **X³/log⁶X ≈ 6.8×10⁹ @2^20**（全局；per-N n³/24 = 2.54×10¹⁰）；12-素数对偶证书
  **15X⁴/log¹⁰X ≈ 6.9×10¹³**；最优上界筛 C(N) ≲ 80.16·N/log²N（C₈ = 2⁸·8! = 10,321,920）
  = **64.5× 目标** @2^20，且对 N 平坦。固定偏移 = 无限复杂度系统（GT 2010 Def 1.5/
  Lemma 1.6，编码二元问题如孪生素数）；稀释展开需反射 k-tuple HL, k ≈ 12–30, span ≤
  c·log²N 均匀，误差 o(N/logᵏN)。[engine-certified 常数；文献级]
- 矛盾力 = 0：平凡界 −(n−3) ≤ S ≤ n−3 与失败密度 ρ ≤ 2(n−3)/(8n/5−3+W) → 1.25、
  ρ ≤ 5/3 相容——**任意 ρ ∈ [0,1] 与一切可证事实相容**。almost-all 端点
  E_N ≥ −(4n/15+o(n)) 等价于全局 Σ_N(C + D0/2) ≤ (4/5+o(1))Σ_N n(N)，无任何已知技术
  给出 < 1.0 的常数（最优筛 51.6·n per N 比平凡界还差）。**route ③ = 全局 H2.3 的
  重述，非归约。DEAD。** [engine-certified]

### 5.8 结构层否决（struct / wild2）
- 无纯组合单轮/多轮引理：lift 链 5→12→26→54→110→222 每轮比值 > 2/5；膨胀链
  61110→6110→610→60→5 全 < 1/5。[engine-certified]
- 稠密同余模型：mod 30030 **全部 15015 个偶类在某轮 ≤ 7 违约**（cyclic 精确分析；
  t=0 比值域 [0.23458, 0.39472]；P=30/210/2310 在 t=0 即违约）。⟹ 任何同余论证双向无效；
  命题只能由 G(N) 的稀疏性/素性承载。[engine-certified]
- tie-break 对称化路线被精确阻断：上传输（M ≤ 2n/5 ⟹ m ≤ 2n/5）为真但空（n ≥ 100 最坏
  M/n = 0.4237 @5188, W=0 —— 纯交替）；下传输需要 W ≤ 2n/15，W = 镜面 3-AP 计数，
  6-素数事件，Dickson 级。[kernel-checked + numerical]

### 5.9 rephase：相位缺口（LSR-2 ⊬ H_Re；闭合蕴含 ε≤0.1231）
S = 4·SDD + X（Thm 5）中，S 墙只消费 cot 权**低频实部** Re L3：4·SDD = −(1/q²)Σ_{a,b}
cot(πa/q)cot(πb/q)·Re L3(a,b)，Im L3 精确相消（conj L3(a,b)=L3(b,a) + cot 奇性）；X 是
level-1 界（|X| ≤ 0.281n，span 预算）。sup 形式失败（0.1866@(−62,0)/0.1981@(2,−2)）在
cot 权和之外，**不是 S 墙的对象**。[engine-certified：2^20 恒等式 ≤1e−9]
- **相位自由引理（exact）**：LSR-2 只给模界 ||L3|−(n−3)|μ|| = O(εn)（|L3|²=Σ_h A_h）；反射/共轭
  对称只约束每个 4-轨道 {(a,b),(−b,−a),(−a,−b),(b,a)} 到单个复数的**一个自由模 + 一个自由相位**。
  对角符号翻转（L3(a,a) 恰为实）保持 |L3|、所有 A_h（LSR-2 逐字）、两条对称，却把 4·SDD 移动
  **−0.451n**（O(n) ≫ εn）。⟹ **LSR-2 ⊬ H_Re(ε) 为假**。[engine-certified]
- cot 核对数（全）支撑：超出 |a|>K 的尾 ≈ log(q/K)/(π L_q)，压到 ε=0.015 需 K>0.997q ⟹
  **有限低频相位集不足**。[numerical]
- **最小额外输入 = S-FLUC/H2.3**（聚合形式 4·SDD ≥ −0.348n）或相位钉死 arg L3 ≡ ±arg μ（mod 2π）
  于所有 cot 权频率。[open]
- **闭合蕴含（精确常数）**：|4·SDD − 4·SDD_model| ≤ εn、ε ≤ 0.1231 ⟹ S = 4·SDD + X ≥
  4·SDD_model − εn − |X| ≥ −3n/5 − W（ε ≤ 0.348−0.2249 = 0.1231，用 |X| ≤ 0.281n）。
  实测 4·SDD = −0.23483n（≥ −0.348n，**余量 1.48×**），4·SDD_model = −0.22497n，偏差 −0.00986n
  （相位 −0.00281n + 模 −0.00705n）。[numerical + engine-certified]

### 5.10 offgrid：交换性启发式 + 被驳回的「TRUE/N0=4080」裁决
盲跑（offgrid/RESULT.md，未读任何文件/文献、纯 numpy）宣称「命题 TRUE、N0=4080」，但犯两个
算术错误，裁决**被驳回**：
1. **「5m ≤ 2n 自动成立」为假**：严格峰两两不相邻只给 m ≤ (n−2)/2 ⟹ 5m ≤ 2.5n−5，对 n ≥ 11
   **不**闭合上墙；真实上墙失败存在（412、644、1658、4834、5188）。[engine-certified：与 §4.1 普查一致]
2. **「N0=4080」为假**：桌命题含两面墙；全普查 3271 个失败 N 全部 ≤ 1,661,018（下墙记录 5188、
   最后失败 1,661,018）。盲跑只测了下墙（n ≤ 5m），其 110 个失败 ≤ 4078 与该约定一致。[engine-certified]
**Salvage（仍有效且新）**：连续 gap 的**交换性** P(中间最大)≈P(最小)≈P(既非)≈1/3（N=1e8 实测
0.33035/0.32616/0.34350），位置均匀；轮稳定 r_t ∈ [0.31,0.34] 直至死亡 ≈ log₃ n ≫ 所需轮
(1+log₂N)/5（N=1e8 需 5.4 轮、活 12 轮）。m = #{三连续 gap 中间最大}（4 点序统计量），把命题
化归为「gap 序的 prime k-tuples 强形式」——与 lsr/level3/padic 的同一墙 W2 一致。[numerical heuristic]

---

## 6. 精确最小缺失定理（EXACT minimal missing theorem）

所有形式按 N 精确等价或为严格充分条件；这是**全部路线共同收敛的同一面墙**。

**主形式（操作性假设，H2.3 = S-FLUC，单轮/t=0 形式）** [open]
> 对所有充分大的偶 N：**E_N := S + (n−3)/3 满足 −(4n/15 + 1 + W) ≤ E_N ≤ 8n/15 − 1 − W**，
> 即 S 落在 Eulerian 涨落窗口 |S + (n−3)/3| ≤ 4n/15 + O(W)。
> 由 Thm 4，此假设 ⟺ (U 墙 ∧ L 墙) ⟺ 桌命题的**单轮（t=0）断言**，逐项逐常数等价；且 **不存在任何严格更弱的
> 闭合假设**（route1 Thm E(ii)：若 X ⟹ 桌命题，则 H2.3 ⟹ X 且 X ⟹ H2.3，均对单轮断言而言）。Eulerian 中心化
> S_model = −(n−3)/3 是精确的（符号可交换性）。实测 |E_N| ≤ 0.0511n ≪ 0.2667n：
> 余量 **5.2×（U）/ 19×（L）**。[numerical]
> **注意（作用域）：以上 H2.3 只是单轮/t=0 的墙；完整冻结命题（§1）要求同一不等式对每一轮
> S_t = stepᵗ G(N)（所有 t < k/5）逐轮成立（HpeInput 逐轮条款），其传播未证（open）。**

**转折数形式（H(C)）** [精确等价：T3/I11]
> **|C − 2(n−3−D0)/3| ≤ 2n/15 − O(W)**（U）且 **≤ 4n/15 − O(W)**（L）：
> 转向数 C 落在可交换值 2n/3 的 ±0.133n / ±0.267n 内。

**Fourier 形式（level-3 逐点联合 gap 律，q = 2D+1）** [sup 形式已数值证伪；低频率投影正确]
> **|Σ_i ζ^{k d_i + l d_{i+1}} − n μ(k,l)| ≤ εn**，μ(k,l) = Ĝ(−k)Ĝ(k−l)Ĝ(l)，Ĝ(t) = (1/n)Σ_j ζ^{t g_j}，
> ζ = e^{2πi/q}，q = 2D+1，D = max|d_i| ~ c·log²N。所需 ε ≤ 0.0129–0.0159（U）/ 0.0225–0.0289（L）。
> 状态：作为 sup 形式在 ε = 0.033/0.067 处**实测为假**（0.21–0.24，低频 (2,−2) 达峰）；
> cot 路线实际需求更尖：eps_needed_U = 0.0129–0.0159、eps_needed_L = 0.0225–0.0289
> @N≈1e7（= (4n/15)/(4L_q²n)，L_q = (1/2q)Σ|cot(πa/q)| = 2.1–2.4），实测超出 14–18×。
> 且 sup-Fourier 控制不了 X 项（sign·magnitude 混合矩）—— **H2.1 + H2.2 不蕴含 H2.3**。
> 归约真正消耗的是低频率/cot 加权投影（实测 1–3% 吻合）。[numerical]
> 注（约定修正）：正确模型期望是 n·μ（μ 如上）。旧式 n Ĝ(k)Ĝ(l−k)Ĝ(−l) 是 n·μ 的共轭 n·μ̄，
> 其 sup = 0.1866n @(−62,0)；而 n·μ 的 sup = 0.1981n @(2,−2)。sup 并不在 (k,l)→(−k,−l) 下约定不变。

**TV 形式（对律同质化，严格充分但实测为假）**
> 经验对律 (d_i, d_{i+1}) 与可交换律的 TV 距离 ≤ **2/15 = 0.1333**（U）/ **4/15 = 0.2667**（L）
> ⟹ |S − S_model| ≤ 2·ε_TV·n ⟹ 桌命题的单轮断言。实测 TV = 0.35–0.45 ≫ 0.133：**对律确实远离
> 可交换，只有其符号投影吻合**。[numerical: falsified]

**结论**：精确最小缺失定理 = H2.3（S-涨落窗，单轮/t=0 形式）。其**精确等价**重述是 H(C)
（转向数形式）；**严格充分（但实测为假）**的重述是 TV 形式；**sup-Fourier H(ε) 形式既非等价也非充分**
（已数值证伪，且控制不了 X 项）。它严格介于可证层（level-1 小弧，Thm 5 的 O(1) 部分）与
不可证层（固定 k HL）之间；比 GRH 短尺度强，比失败了的 H(ε) 弱。**没有比它更弱的陈述能闭合桌命题的
单轮断言（定理），没有比它强的陈述是必需的。**

夜场七条线（padic、contract、lsr、level3、positive、rephase、offgrid）各自独立复现同一收敛点：
padic（R_padic = E_N，同墙新分解）、contract（round-0 不传播，逐轮条款必需）、lsr（墙 = 全位移
二元相关，level-1 判死）、level3（A_h = 8 点二元权相关 ⟹ GCH）、positive（平方和证书关闭 ⟺
4·SDD ≥ −0.348n）、rephase（相位缺口 ⟹ 最小输入 = S-FLUC，LSR-2 ⊬ H_Re）、offgrid（交换性 ⟹
gap 序 k-tuples 强形式）。即 **H2.3/S-FLUC/GCH 是全部独立线的唯一公共开放输入，没有更弱者**。

---

## 7. 四条路线状态表

| 路线 | 交付 | 判定 | 状态 |
|---|---|---|---|
| ① 组合充分条件（route1） | Lemma 1 回文对半（S = 2S_half − 1_{d_k≠0}）；Thm A：S 域 = [−(n−3), n−5]（交替/单峰精确极值）；Thm B 重符号（S_alt = −(n−3)+D0, S_uni = n−5−D0+2·1_{d_k=0}，在 2^20 数据自 |d| 上实现 −8143/+8141 vs 墙 −5332/+1451）；Thm C 混合矩；Thm D gap 值阈值全在数据上为假（10²–10⁴×）；**Thm E：墙即最弱充分条件，H2.3 ⟺ 桌命题的单轮断言逐项等价，任何族中不存在更弱者（定理）** | 结案：充分条件就是 H2.3 本身；「多余的那句话」= 重中心化后的墙不等式对 | open |
| ② 配料单（hpe-hedge/hpe_items） | H2.1 扭曲 level-1 和（q=2D+1）主项 r(N)·c_q(a)/φ(q)：误差 ≈ 2.8/√n，高出主项尺度 56×；[open，GRH 足够，SW/BV/MV 不足] · H2.2 连续 3-4 窗口相关（位移 ~log²N）：sup 形式 [E，证伪于 ε=0.033，实测 ε≈0.22，低频 (2,−2) 达峰] · H2.3 S 涨落 [open，操作性假设，余量 5.2×/19×] · H2.4 D(N) ≤ C log²N [open，实测 D ≈ (lnN·lnlnN)²（比值 →1，0.413→1.008），C=8~10] | 操作性假设定位完成；两机制 + 一正则 + 一桥逐条可单独测/单独攻/单独证伪 | open |
| ③ ATG 双证书（atg） | T1/T2 线性方程组计数可证但高出窗口尺度 X³/log⁶X ≈ 6.8×10⁹（2^20）；12-素数对偶证书 15X⁴/log¹⁰X ≈ 6.9×10¹³；最优上界筛 64.5× 目标；固定偏移 = 无限复杂度（二进制）系统；矛盾力为零（任意失败密度 ρ ∈ [0,1] 相容）；almost-all 端点 = 全局 H2.3 | **DEAD**；不再分配轮次；内容已归档为 W2/H2.3 的平均形式重述 | 关闭 |
| ④ 模板证伪（template/knapsack/cover） | 局部可容引擎（ADMISSIBLE/PINNED/IMPOSSIBLE 精确证书）；交替 q-regime 定理（span ≥ k·√primorial(k+1)，块长 ≲ 4logN）；flat-h 引理 + 实现（N=2078, 180002）；**L 墙条件性关闭**：可证 E ≤ log₂(span)·√(2·span)（R ≤ log₂ span 已内核化；距锐靶 √(2N)(1+o(1)) 差一个 log₂ 因子）→ 去 log₂ 后 ≤ n/5−6 对 N ≥ 1.4×10⁶（L1+L2+MV almost-all）；**U 墙精确亏缺**：5m−2n = +1（span 56, N≥62）… k_max(N)−4，Dickson 级；covering 证书 U 只到 N ≤ 29，残差 Θ(n)（R_U → n/5−D0, R_L → 2n/5）；稠密同余模型所有类 mod 30030 于 ≤7 轮违约 | 证伪侧完全测绘；L 侧有条件性定理（L1/L2 已内核化；去 log₂ 未证）；U 侧卡在反射 24-素数模式；covering+span 无出路 | L: open（条件性）· U: open（Dickson 级） |

（k_max(N) ≈ ln N；2/15 = 0.1333 为 b 的模型值；现实 b/n = 0.137。）

---

## 8. 未来会话建议（下一步，2026-12-21 夜后修订）

（死路线已删除：route ③ atg（DEAD）、有界频率支撑、sign-blind/幅度-blind 统计量、稠密同余模型
论证——统一保留在末尾「禁回路线」。）

1. **证 H2.3/S-FLUC（最小缺失定理本身）**：聚合 cot 权实部界 **4·SDD ≥ −0.348n**（等价
   E_N ≥ −(4n/15+O(W))，等价命名假设 GCH）。rephase 已证闭合蕴含 |4·SDD−4·SDD_model|≤εn、
   ε≤0.1231 ⟹ S≥−3n/5−W（实测 4·SDD=−0.23483n，余量 1.48×）；所需即证 cot 权实部离 i.i.d.
   模型 ≤ 0.1231n——这正是 S-FLUC，没有更弱者（§6）。U 侧仍卡反射 24-素数模式（Dickson 级）。[open]
2. **去 log₂ 因子（primorial 分离子精化）**：L2Sep.lean 已内核化 **R ≤ log₂ span** 与装配
   **E ≤ log₂(span)·√(2·span)**；剩下去掉 log₂(span) 因子以达 HLwallSqrt2 的 E ≤ √(4·span)−16
   （更锐 per-run 定价 Σq_r·ℓ_r ≤ span + P(2R) 精化；经验靶 E_max(N)=√(2N)(1+o(1))）。[kernel]
3. **per-N H2.3 证伪扫描**：继续 > 1e7 采样；逐件跟踪 4Δ_cot / ΔX 与 4·SDD 距 −0.348n 的余量
   是否随 N 单调增宽；判定 D(N) 的 (logN·loglogN)² 律是否漂移（C≈8 vs 16）。[numerical]
4. **传播定理（在全局输入下）**：HpeInput 逐轮条款需传播；单独 t=0 不传播（contract：F46 族
   Θ(n/10) 无界亏缺、G(2270) round-1 S-upper 失败、TV-Lipschitz=+∞）。传播需全局输入
   （D(N)≤C log²N 或交替轮界）——在该全局输入下攻 t>0 传播，而非 t=0-only。[open]
5. **文献盯梢**：固定 h / 短区间二元 Goldbach 进展（Chirre–Valås Hagen 2512.23534、
   Halupczok 1212.4406、Matomäki–Merikoski 2112.11412、Tao–Teräväinen 2021）；任何超越
   2-point Λ-相关的 8-point 二元权相关结果会直接改变 W2/GCH 状态。[open]

**禁回路线（否决线）**：route ③（atg，DEAD）、有界频率支撑（闭合需 K ≈ D/2 ≈ 470，非 O(1)）、
sign-blind/幅度-blind 统计量（route1 Thm B/C）、稠密同余模型论证（所有类 mod 30030 ≤7 轮
违约，双向无效）、任何等价于逐点 r(N) 渐近的结论（只归档不冒充进展）、未验证证明不提交、
有限数值不算证明（MISSION 否决线）。

---

## 9. 源文件清单（本笔记的输入）

`MISSION.md` · `newtool/REPORT.md` · `newtool/hpe-epsilon/{hpe_notes,hpe_items}.md` ·
`atg/REPORT.md` · `template/REPORT.md` · `route1/REPORT.md` · `knapsack/REPORT.md` ·
`cover/REPORT.md` · `glue/README.md`（+`HpeGlue.lean`）· `prove_a/PROVE_A_REPORT.md`
（+`PeakReduce.lean`）· `prove_c/README.md`（+`PeakReductions.lean`）· `prove_b/REPORT.md` ·
`t5scan/REPORT_t5scan.md` · `struct/REPORT.md` · `wild2/WILD2_REPORT.md`。
夜场线：`lsr/REPORT.md` · `level3/REPORT.md` · `positive/REPORT.md` · `rephase/REPORT.md` ·
`padic/REPORT.md` · `contract/REPORT.md` · `offgrid/RESULT.md` · `u24/REPORT.md` ·
`propagation/REPORT.md` · `audit2/AUDIT2.md` · `knapsack/lean/{README.md,LowerWall.lean}` ·
`knapsack/lean2/{README.md,L2Cong.lean}` · `knapsack/lean3/{README.md,L2Sep.lean}`。
关键数值脚本：dfpeak.py, freqmajor.py, freqcot.py, polymajor.py, invariant.py, f2model.py,
globalmath.py（newtool）；hpe_epsilon.py, hpe_items.py（hpe-epsilon）；verify_brute.py（prove_a）；
verify_reductions_exhaustive.py（prove_c）；verify_reductions.py, largeN_spotcheck.py（prove_b）；
route1_verify.py 等（route1）；knapsack.py, run_final.py（knapsack）；certify.py（cover）；
core.py + sweep.py + frontier2.py + library.py（template）；t5scan.cs（t5scan）；scan_iter.py 等（struct）；
cyclic_sifted.py, eulerian_census.py, structural.py, adversarial.py（wild2）。

## §5.11 X 项反射恒等式（hpe-xterm，2026-12-21 夜）

`S = 4·SDD + X`，`X = (2/q)M − (4/q²)P`，`q=2D+1`。精确恒等式（2^20 与失败普查 4834/5188/4078 全验证，0 违例）：

- I0 望远镜：`Σ d_i = 0`。
- I1 能量：`P = Σ d_p d_{p+1} = Σd² − (d_2²+d_{n−1}²)/2 − (1/2)Σ(d_{p+1}−d_p)²`；反射后再塌成 `P = Σd² − d_2² − (1/2)Σ(d_{p+1}−d_p)²`（sign-blind 精确整数恒等式）。
- I3 反射塌缩：`M1 = Σ d_p sgn(d_{p+1}) = M2 = Σ d_{p+1} sgn(d_p)`，故 `M = 2M1`。
- I5：`M1 = TV − |d_2| − 2Σ_turn|d_p| − Σ_tie|d_p|`。
- 减半（I2/I4，奇偶修正）：中心对 `d_k d_{k+1} = −d_k²`（n 偶）或 0（n 奇，N/2 素自对径 ⇒ d_center=0）。

简化 `X = (4/q)Σ d_p sgn(d_{p+1}) − (4/q²)[Σd² − d_2² − (1/2)Σ(d_{p+1}−d_p)²]`；2^20：`(4/q)M1=−0.1267n`、`(4/q²)P=−0.0158n`、`X=−0.1109n` ✓。**结论**：反射+偶性对 X 只给出 M→2M1 塌缩 + P 的能量表达 + 减半；墙不因此可证（|X|≤(4/q)TV+(4/q²)Σd² 与旧界相同，亏缺 19.28n 不变）。缺失输入仍是 (d_p,d_{p+1}) 的 level-3 联合律 = H2.3/S-FLUC。

## §夜班收尾（2026-12-21 23:30）

十四条夜线全部收口。唯一开放输入（十一条独立线共同指向）：**H2.3/S-FLUC** —— 对每个大偶数 N：`4·SDD ≥ −0.348n`（cot 权实 level-3 上界）⟺ `E_N ≥ −(4n/15+O(W))` ⟺ 命名假设 GCH。组合层全部内核化；下界墙锐界 `E ≤ √(4·span)−16`（HLwallSqrt2 已证）；上界墙缺口 Dickson 级；传播/收缩/相位/2-adic/正性/覆盖/背包/ATG 全部定位归档。

## §5.12 GTZ-IE 平均路线（hpe-gtz-ie，2026-12-22 早）

对 `Σ_{even N≤X}(连续4窗口和)` 的包含-排除 + GTZ 攻击：

- **每块砖（固定 k，无条件定理）**：第 k 个 IE 项是 d=5+k 变量、t=8+2k 形式、复杂度 s=3+k 的线性素数系统（N 是自由变量 ⇒ p_j 与 N−p_j 不仿射相关，二元墙消失）；非退化、局部可解（ν₂=1）、排序约束=凸体 ⇒
  `T_k = 𝔖_k·X^{5+k}/log^{8+2k}X·(1+o(1))` 由 GT 2010（凸体稀释版）+ GTZ 2012（Gowers U^{s+1} 逆猜想）直接给出，**不需要任何逐点 r(N)**。
- **墙砌不成（死因）**：IE 级数 `Σ(−1)^k z^k/k!·X⁵/log⁸X`（z=X/log²X≈5456 @2^20）发散交替，最大项 ~10^2369.6，需 2370 位相消才落到 5.7×10⁹；形式重求和 e^{−z}≠X²/log²X——答案是相对深度 6×10⁻¹² 的次主导小跨度修正。缺口：uniform-in-s GTZ（不存在）+ 次项幂次节省（GTZ 只有 o(1)）。
- 定性：GTZ-IE 是 W2 的又一张脸；正资产 = “每个固定 k 的 T_k 无条件可证”与自由变量 IE 的精确形式。

## 破门三路（2026-12-22 早）
A 路 GTZ-IE（DEAD，如上）；B 路 hpe-fq（函数域 H2.3 类比 + 转移原理，进行中）；C 路 hpe-h23-moments（二阶矩：短程免费可证、长程 = H23-L2 = LSR-2 对 N 平均，进行中→已结）。替补 hpe-dpp：最弱 Montgomery 型假设 ⟹ H2.3 的条件定理（进行中）。

## §5.13 函数域转移原理（hpe-fq，2026-12-22 早）——本轮最漂亮的正面定理

**H2.3_Fq 可证，常数全同**：q 奇、N∈F_q[t] 度 n（对称约定 lc(N)=2），G(N)={A monic 不可约 : N−A 不可约}，按 base-q 值序排、gap=differenze，则对充分大 n：`5m≥R` 与 `5m≤2R` 同时成立（E_N∈[−(4R/15+O(W)), 8R/15−O(W)] ⟺ 4·SDD≥−0.348R）。常数 1/5、2/5、4/15、8/15 与 ℤ 原样。

**转移不对称（核心洞察）**：
- 组合层（step↔peaks↔CorU/CorL↔U/L↔Thm4/5）纯有限集+Fourier，逐字免费转移；
- **算术层在 F_q[t] 是定理**：Weil/Deligne 平方根消去 + Bender–Pollack（0912.1702 Thm1.1/1.3）给 8 不可约相关的主项 q^{n−1}/n(n−1) + 指数小相对误差 n²q^{−n/2} ⇒ S 围绕可交换模型 −(R−3)/3 集中，两墙闭合。⟹ **映射回 ℤ 所需的唯一非组合输入 = 把 Weil 平方根消去换成 G(N) 的 8-素数/log²N 连续 gap 相关控制 = GCH 本身**（再次同墙，但现在有了“该输入长什么样”的精确原型）。
- **ℤ 的“易”步反而断裂**：F_q[t] 无与 A↦N−A 相容的反序对合（无回文、无 Σd_i=0、无双取向加倍）；偶 gap 仅在 q=3 且 c_0≠0 时存续（全部同常数项 ⟹ 全 gap 被 3 整除）。即：ℤ 免费拿对称，算术是墙；F_q[t] 免费拿算术，对称反而没有。

**数值**（q=3 全 N 穷举）：S/R→−1/3、m/R→1/3 确定性收敛（模型达成，非假设）；L 墙失败 100→115→58→3→0；U 墙失败仅 2（小 R，m/R=0.406≈3.4σ，恰合 Var=2(R+1)/45 的高斯尾）；D=8 最坏 0.477@R=44 = 纯交替且全 gap 被 3 整除（ℤ Dickson 级模式的 q=3 孪生）。障碍：Bender–Pollack 的 n! 型误差 ⇒ 渐近需 q 相对 n 大；固定小 q 的锐渐近是剩余技术输入（非根本墙）。

**§5.13 修正（hpe-fqsharp，2026-12-22 晚）**：上午“算术层在 F_q[t] 免费”**只在 q≫n（且 q 相对 n 超指数大）时成立**。固定小 q 不免费：Deligne 的平方根消去在固定 q 下常数超多项式增长（Chebotarev 覆盖的 genus ~n!/2^{n²}），Bender–Pollack 明确说固定 q “seemingly very hard/open”。**可证现状**：(i) Gou–Wang–Xu 2611.18825 Thm1.5/1.6：q>10²⁰⁰ 时 Goldbach/prime-pairs 主项 + O(q^{23n/24})（δ=1/24）；(ii) Sawin–Shusterman 1808.04001（Annals 2022）：q=p^k 且 q>685090·p²（最小 3¹⁵≈1.4·10⁷；素域从不覆盖）；(iii) 小 q∈{3,…,10²⁰⁰}：**开**，正是 ℤ 二元 Goldbach 的函数域镜像。⇒ 转移原理的真实内容修正为：**两个世界的墙是同一堵（二元相关）**，F_q[t] 只在巨大 q 的另一个 regime 里把它证掉。误差预算：墙闭合需 ε < 4/(15‖c‖₁) ≈ 0.2667/‖c‖₁；任何 δ>0 配合 n≥n₀=ln(15‖c‖₁/4)/(δ ln q) 即可（GWX 下 n₀≈0.07 平凡满足）。

## §5.14 第三日收束（2026-12-23 早）
- **scan2（反例轨到顶）**：20 个危险模板对全部偶 N≤2^31−2 **穷举**，0 个大 N 实现/失败；命中全是 ≤2498 的小 N（已知普查区）。N0=1,661,020 存续。
- **cotscan（墙真身饱和）**：`4·SDD/n → −1/3`（headroom 1.044× 收敛）；E_N/n→0（墙只需 ≥−0.267，渐近宽裕 27%）；唯一“违例”@81062 是小 N 假警报（常数过紧，真墙成立）。
- **inr2b（InR2 内核化）**：`InR2_full`（a≤20000）rc=0、零警告、标准三公理（40 块 Fin 500 decide + 大素数显式见证）。下界墙 Lean 只剩 InR2 的 20000+ 段与 MV 比较。
- **anticone2（magnitude 层归约）**：`TV/(nD) ≤ C₀·log²N/D` 无条件；`TV/(nD)=o(1) ⟺ D=ω(log²N)`；经验 TV/(nD)=0.231→0.075（2^16→2^27）、D/(lnN·lnlnN)² 逐八度 **→1（0.413→1.008）**。**X=o(n) ⟺ D=ω(log²N)**；此陈述 level-2、性质为下界型，与 H2.3 并列为墙的两片。
- **disp2（L² 色散判死）**：交叉项=双 IE，两前提皆假；Σ_N|L3−nμ|²=o(X³/log⁴X) ⟺ H23-L2 ⟺ GCH；且 L3 控不到 X 项。
- **dlower（lead 亲写）**：反射 Rankin 下界 `max gap(G(N)) ≫ logN·logloglogN`（无条件，镜像保复合、小例验证）；Rankin 型构造到不了 ω(log²N)（primorial≤N 约束）。
- **vcsc（δ 窗）**：`E_N = D0/3 − 2δ`，墙 ⟺ δ∈[−4n/15+(1+W+D0/3)/2, 2n/15+(1+W+D0/3)/2]；δ≈+0.30D0 经验；δ 不由 tie 统计决定。
- **墙的最终两片**：sign 层 `S ≥ −(3/5)n−W`（=H2.3/GCH，十一条线同指）与 magnitude 层 `D=ω(log²N)`（X=o(n) 的充要）；后者数据余量大、证明侧 open 且非 Rankin 可及。

## §5.15 有限状态 / Beurling 收官（automaton / srate / srefl / beurling，engine-certified，非 kernel-checked）

> 本节内容来自 automaton/srate/srefl/beurling/mvbridge 各 REPORT，全部为**精确算术
> （Python `fractions.Fraction`）/ engine-certified / 构造**，**不是** Lean 内核证明
> （仅 HpeAutomaton.lean 的 alternation-return / weight / mean / CRT 四个引理 Lean 化）。

- **automaton（宽松类，min/max 平均环）**：`min-mean = −2/3`（严格交错，任意 Gmax≥4 取到）、
  `max-mean → 4/3`（单调锯齿 2,4,…,2k,…,2）；`mean(w)=4/3−2R/n`（负 ⟺ 转向分数 R/n>2/3 ⟺
  交错主导）；周期和定理（q∤Δ ⟹ 每剩余 ≥2×，ℓ=2 常交错 #(≡0)=3）；CRT 障碍
  （primorial(Q)|Δ ⟹ 跨度率 ≥ primorial(Q)/ℓ ⟹ 密度 0）。常交错 min-span
  **20/122/152/1262**（n=8/10/12/14；a=2, d=prim(k+1)）——与一般交替 q-regime 表
  **46/122/164/1262** 是**两个不同对象**（n=10,14 一致，n=8,12 不同）。[engine-certified：精确算术]
- **srate（精确跨度率定律）**：**S_free(Q) = 2P/φ(P) 精确**（下界 + 可达，Mertens
  S_free ~ e^γ·log Q）：{3}→3、{5}→5/2、{7}→7/3、{3,5,7}→35/8、{3..97}→**8.311357**、
  {3..199}→**9.625136**；全 primorial 集上 **S_neg = S_free**（模 3 交错：3∈Q 且 r₃≠0 ⟹
  偶剩余 mod 6={0,2} ⟹ gap 交错 ≡2,4 mod 6 ⟹ mean<0）。S(n)=Θ(log n) ≪ μ(n)=Θ(log²n)
  （比值 0.60@n=100 → 0.31@n=2^20）⟹ **CRT 阻塞不是 E_N=o(n) 机制，宽松类真密度开放**。
  [engine-certified]
- **srefl（终审判错）**：S_refl ≈ 2.403 log²Q 是**独立启发值非界**，超 Selberg 常数
  1/(4Π₂)=0.379 达 2e^{2γ}=6.34×；反射=集合约束（与序无关），不触序。[engine-certified / numerical]
- **Beurling 分类（收官）**：parity-Beurling+PNT 类上，**墙 ⟺ level-2 gap 独立**（双向）。
  Thm A 充分：E[m]=(n−3)/3、**Var=2n/45** 精确（Eulerian），Chebyshev ⟹
  5m=5n/3±O(n^{3/4})∈[n,2n] 余量 n/3。Thm B 必要：planted CRT 系统（PNT+反射+可容全齐）
  **E_N/n=−0.5**（span-56 词）破上墙。不对称：下墙由跨度律 L1+L2 单独护住（E ≤ √(4·span)−16），
  level-2 仅为上墙（反交替）承重。[engine-certified + 构造]
- **MV 桥（下墙最后一道桥，mvbridge，kernel-checked）**：`lowerWall_mv`：**5m≥n** 条件于
  **恰两个命名输入**——组合假设 `HLwallSqrt2`（E ≤ √(4·span)−16+C₀，L1+L2+结构内容，C₀=7）
  + 唯一解析输入 `mv_rep_lower`（MV almost-all 下界 r(N)≥c·N/log²N，c=1/4，例外集外）；
  公理 `[propext, Classical.choice, mv_rep_lower, Quot.sound]`。比较 c·N/log²N ≥ 5√(4N)+5C₀+30
  对所有 **N≥10¹⁴** 成立（安全；尖锐半线预算交叉 ≈10⁷；早先有序计数阈值 2.8×10⁶ 是错的）。
  [kernel-checked，加一个命名输入]

## §5.16 队列结算（二十一线收敛，L-goldbach-hpe18v-peaks queue settlement）

> 结算对象：sat / lasserre / rl / bethe / ot / atp / revmath / coversys / gpy / pintz /
> delta / uncertainty / perfectoid / lift / kiln / gt / chen / tda / weaku / mvlean /
> rhbridge 共 **21 条线**。净额 = **7 项硬交付 + 2 项软发现 + 1 项内核机检解析支撑 +
> 11 项结构性死**。所有常数逐字引自各线 REPORT；不提交。已整合进 `paper/main_en.tex` /
> `main_cn.tex` 新 §8、`paper/README.md` 诚实账。

### 新正面结果（10 条）

1. **sat**：三求解器一致（z3 / CDCL-pysat / 精确穷举）。**新闭式定理**：U 坏回文偶 gap 字
   `span ≥ 2n + 2⌊2n/5⌋`（锐，稀疏 [2,4]-交错取到）。z3 `unsat_core`（Q={3,5,7}、N≡1 mod 3、
   span≤55）绑定集 = 模 3 反射可容 + 峰/U 坏结构 + 跨度界（模 5/7 条款闲置）。U 坏极值 =
   变交错，亚 primorial 跨度率（~2.8→6，|Q|≤4），异于平均故事 S_free。[engine-certified]
2. **lasserre**：跨度密度界 = **level-0 LP / level-1 Putinar 证书，常数权 {1,2}**（有限机检证明）；
   LP/SDP 精确复现 32/44/56/66/78。反射可容界（{3,5,7}→56/82/112）对低层**不可见**（缺口
   18→38→56 随 n 增长）：可容是全局度 n 析取路径约束，需 level Ω(n)。[engine-certified]
3. **rl**：ε*(Gmax,Q) 精确曲线（{3}:0→2/3；{3,5}:0→1/4→2/3）。**阈值修正：真 6 非 primorial/2+1=16**
   （旧高估只给 2-gap 交错跨度定价）；−2/3 由**每个**交错符号字取到（非仅常交错）；见证
   (2,8,2,8,4,6)（Δ=30、mean −2/3、跨度率 5）。真障碍 = CRT 约束 Δ≡0 mod primorial(Q)。[engine-certified]
4. **bethe**：不可积（无坐标 BA/TQ）；**序参量精确 m(mmax) = −1/3 + 1/(3mmax²) → −1/3**（tie 修正
   1/(3mmax²)）；h=0 无相变（h_c≈0.68 远离 0）；−2/3 是 ~(2/π)ⁿ 指数稀有的大偏差对象（挡 LP/势
   证书但不使典型链坏）。[engine-certified]
5. **ot**：真实链**非严格可交换**：m/n=0.33044±0.00040（7.3σ 低于 1/3）；tie-free 峰占比
   0.3376–0.3428（**高于 1/3 的正 mod-3 / level-2 信号**，被 ~2% tie 稀释）；W1 平台 0.005(k=2)/
   0.0065(k=3)/0.010(k=4)/0.012(k=5)；α≈0.28–0.37 全范围、大 n 平台 α≈0.1；对抗模板远 60–250×。
   锚点 S=−2931 @2^20 与 cotscan 逐字一致。[numerical，精确]
6. **atp**：z3+cvc5 机证 L1–L6（mean 恒等式、交错返回、周期和、S_free=2P/φ(P)、跨度闭式、级联）。
   **锐符号桥证伪：R ≤ n(a−1)/a**（精确，n≤22 0 违例）⟹ R>2n/3 ⟹ a≥4，**强制段长 = 常数 4**
   （非增长）；反例 (2,4,2,4,6,4,6,4)（+−++−+−−，R/n=3/4，mean −1/6，段长 4）。[z3+cvc5 机证]
7. **revmath**：墙 = **Π₁**（Δ⁰₀ 谓词 ∀N 封装；原题 Σ₂ 因 ∃N₀）；level-1 不足、level-2 承重；
   GCH 无关（算术语句绝对）；独立性 ⟹ 真（Π₁ 引理）但**独立性不可建立**（P-H/Kirby–Paris 需快速
   增长见证，墙无：r_t~n/3^t、总工 O(n)）。墙 = 解析开放问题，非证明论独立性现象。[分类]
8. **coversys**：**k_q<q ∀素数 q ⟹ 无有限类系（任意模、含合数）覆盖 ℤ** ⟹ **cover-free ⟺ 可容；
   covered ⟺ 不可容**（覆盖障碍塌缩到 level-1 可容，单侧新工具原则上不可能）。最锐 U 坏词
   [2,10,2,10,2,4,2,10,2,10,2] cover-free（s₀=5395097、𝔖=56751.8>0）；(2,10,4,10)^j 被 q=3 杀
   （level-1 pin）。Erdős–Selfridge 纠错：奇覆盖问题 OPEN；Hough 2015 最小模有界（≤616,000
   BBMBT）。[初等证明]
9. **kiln**：忠实算子形式化（merge 规则/符号翻转阈值/轮周期）。**轮轨迹 S/φ(P)：3→−1、5→−1/2、
   7→−5/12、11→−47/120、13→−269/720、…→−1/3**（全周期极限；stage-3 阶梯是暂态，逐级增量
   −2/3,+1/2,+1/12,+1/40,+13/720,… 和 +2/3）。**墙 = 初段偏差**：真实链 E_N/n≈−0.007 = 17×
   全周期收敛误差 δ≈1.4/(x log x)。**最干净墙陈述：墙 = 确定性筛相对 iid 的初段偏差，载体 =
   mod-3/6 两点 gap 同余 = level-2 carrier。** 耦合误差 Θ(n)，非 o(n)。[engine-certified]
10. **mvlean**（MV 奇异级数 stage 1）：**内核机检 rc=0**：Weierstrass ∏(1−aᵢ)≥1−∑aᵢ + 有限表
    ∏_{3≤p≤1000}(1−1/(p−1)²)≥33/50（native_decide）+ 尾 ≤1/999 ⟹ C₂≥33/50·(1−1/999)≈0.65934>13/20
    ⟹ **𝔖(N) ≥ 2C₂ ≥ 13/10**（偶 N≥4）。公理 = propext/Classical.choice/Quot.sound + 一份
    native_decide 反射证书。剩三个深输入（Siegel–Walfisz 节省、Dirichlet 均值/大筛、零密度）。[kernel-checked]

### 结构性死（11 条，每条独立确认墙 = level-2）

1. **gpy**：反射 4 元组需 M₄>6/θ，但 M₄≤M₁₀₅≈4.6<6 ⟹ **对一切 θ≤1（含全 EH）不可能**；4 素数需
   k≳e⁶（EH）/e¹²（BV）；反射零节省（θ=1/2 BV 斜率盲）；固定 N 去平均。下界方向死。
2. **chen**：孪生上界链 Selberg 4 → FG 3.454 → BFI 3.39951 → Wu 3.4 → **Lichtman 2024 = 3.29956**；
   三破绽（4 素数不编码峰条件；m 是 Θ(n) 序统计；**方向反**——上界机器反向）；最乐观读法差 ~4×。
3. **gt**：m 是 U³ 形但 **U² 承载**（box 对角 = 孪生二元相关 ρ_N）；GT U³ 控 4-AP 不控 U² box；
   转移失败（全 k 序统计、TV-Lipschitz +∞、稠密集陈述本身为假 m=n/2）。最小输入 = 帧内二元相关。
4. **delta**：box→binary 干净重证（Λ=μ∗log + CRT）；平行四边形关系是**同义反复**（零相消），内容 =
   平衡 Σc=0（U² 一级）；省下对象 = 孪生二元相关 = 墙；三元已知/二元开放不对称。
5. **perfectoid**：Ostrowski 障碍；sign ⊥ v_p **精确**（反射无不动点对合）；**模 3 阶梯是自由链
   性质非真实链性质**（真实链 N≢0 mod3 ⟹ gap 全 ≡0 mod6 零交错；N≡0 mod3 ⟹ 混 44/28/28 + ~30%
   部分交错）；阶梯 = 唯一序敏感局部事实 = level-2 carrier。
6. **uncertainty**：FUP 空转（孔隙 0/厚度 1；输出 = Parseval level-1 差 log；方向反；镜面只经矩，
   L²=level-1、L⁴⁺=圆法=level-2、中间无）——四重障碍。
7. **lift**：三种嵌入精确失败（常数=单位非不可约；base-q 数字非环同态；稀疏插值不可约性毁序）；
   无反向转移界（q→∞ 抹 ℤ 结构；转移界 = GCH）。F_q 定理唯一 ℤ 侧内容 = 证据性。
8. **tda**：忠实重编码（m = #有限 0 维 sublevel 条；E_N=(4/3)(n−3)−2C−D0_tie；墙 = 基数界
   n/5≤#条≤2n/5）；**稳定性不转移**（基数非 bottleneck 连续；G(N) vs G(N+2) 不同域；step 是抽取）。
9. **weaku**：级联 m'≤m/5 为假；**锐一步界 m'≤⌊(m−2)/2⌋**（2.5× 大）；变交错 U 坏→U 坏
   （m'/n'→1/2）；141,772 扫 → 308 可容 → **157（≈51%）像非 L 坏**；最干净见证 span 84 模 {3,5,7,11}
   可容 N=210。U 墙不归约到 L 墙。
10. **pintz**：类别错误。θ=0.72（Pintz 2018，非 0.879=Lu）；Mikawa 7/72；Pintz–Althöfer 7/12 条件；
    RH ⟹ 偶哥猜 gap ≪ log²N。但这些界的是**偶哥猜数序列（像）**非固定 N 纤维 G(N)；maxgap(G(N))
    无无条件上界（=哥猜）。走廊界路线不存在。
11. **rhbridge**：GRH 不闭合桌命题：(i) GRH 只给 almost-all（例外集 ≪ x^{1/2+ε}）非 all-N；
    (ii) 最强形式也是 level-1 的 2 点计数，桌命题需 level-2 的 8 点 gap 联合律——**2 点 ≠ 8 点**。
    Alpöge–Claude RH/GRH 证明（若被接受）也无助：k-元组 k≥4 在 GRH 下仍开。

### 净额与最后表述

**7 项硬交付** = SAT span 界 + Lasserre Putinar 证书 + rl ε* 曲线（阈值 6）+ Bethe 序参量 +
ATP L1–L6 + R≤n(a−1)/a + coversys cover-free⟺可容 + kiln 轮轨迹。**最后表述（kiln 陈述）**：墙 =
确定性筛相对 iid 的初段偏差，载体 = mod-3/6 两点 gap 同余；等价于 GCH/H2.3/S-FLUC，现从 21 个
独立方向确认。与 §5.15 Beurling 分类（墙 ⟺ level-2 gap 独立）逐字一致。

## §5.17 形式化完成（hpe-mvlean2 + hpe-l12lean，2026-12-27）

> 本节的最后两块里程碑：MV 奇异级数 stage 2（初等半边零反射公理内核化）与 L1+L2 装配
> （HLwallSqrt2 最终链）。常数逐字引自 `mvlean/STAGE2.md` 与 `l12lean/HLwallSqrt2.lean` 头注释。
> 不提交。本节取代 §5.16 的 mvlean 条目（stage 1）与 §5.15 的「恰两个命名输入」表述。

### MV stage 2（hpe-mvlean2）——初等半边完全内核化、零反射公理

- **`C₂ ≥ 13/20` 已证**（`MVSingularSeries.C2_ge_13_20`）：无限孪生积
  `C₂ = ∏'_{p>2}(1 − 1/(p−1)²) ≥ 13/20`，经 `Multipliable` / `HasProd` /
  `le_hasProd_of_le_prod` 把 stage-1 有限积界提升到极限。
- **`𝔖(N) ≥ 13/10` 已证**（`MVSingularSeries.singSeries_ge_13_10`）：偶 `N ≥ 4`，
  `𝔖(N) = 2C₂·∏_{p|N,p>2}(p−1)/(p−2) ≥ 13/10 = 1.3`。
- **零反射公理**：有限表 `∏_{3≤p≤100} ≥ 33/50` 改由显式 **24 素数表 [3..97]** 上的 `norm_num`
  干净重证（分点 100 而非 stage-1 的 native_decide 表 1000），故初等半边公理**恰为**
  `[propext, Classical.choice, Quot.sound]`，**无 native_decide 反射公理**。
- **三条深输入点名**（`siegel_walfisz`、`dirichlet_poly_mean_value`、`zero_density` + 辅助
  `dirichlet_zero_count`），打包为单个 `circle_method_main_term`（清晰标注的公理），导出
  **`mv_circleMethod_lower`**：`r(N) ≥ ¼·N/log²N`（例外集外），由圆法主项 + 初等 stage-1/2 各件。
  `mv_circleMethod_lower` 公理 = `[propext, Classical.choice, circle_method_main_term, Quot.sound]`。
- **rc=0、零警告**（三文件 MVSingularSeries / MVSingularSeriesInfinite / MVSingularSeriesLower）。
- **`mv_rep_lower` 原则上可替代**：由 `𝔖(N) ≥ 13/10 > 4·(1/4)` + 圆法主项（Siegel–Walfisz 节省 +
  Dirichlet 均值/大筛 + 零密度的推论），`mv_circleMethod_lower` 现**导出** `r(N) ≥ ¼·N/log²N`，
  故 `mv_rep_lower` 可由三条精确引用的深输入 + 内核初等桥替代（深输入本身仍开放，mathlib
  4.36.0 皆无）。

### L1+L2 装配（hpe-l12lean）——lowerWall_5m_ge_n 是 Lean 定理

- **依赖图**：`PeakReductions` / `LowerWall` / `LogStrip` / `ResidualSharp` → `LowerWallSqrt2` →
  `MVBridge` → `l12lean` 装配（HLwallSqrt2.lean）。
- **`singlePeak_E_le_sqrt4_sub16`（新、初等）**：单峰情形的 √(4·span) 形式，
  `(ℓ₀−3)+(ℓ₁−3) ≤ √(4·span) − 16 + C₀`（C₀≥6），由 `singlePeak_E_sqrt` + `√(2·span) ≤ √(4·span)`。
- **`HLwallSqrt2_assembly`（装配，已证）**：在 `AtMostTwoTallPeaks`（两峰 ∨ 单峰）与 `FlatBound`
  （平情形）下，每条 gap 列表满足 `HLwallSqrt2`（`E ≤ √(4·span) − 16 + C₀`，C₀≥7）。
- **`lowerWall_5m_ge_n`（最终链，已证）**：对所有偶 `N ≥ mvN₀`（MV 例外集外），
  `r N ≤ 5·m(goldbachChain N)`。**干净公理清单**：
  `[propext, Classical.choice, mv_rep_lower, AtMostTwoTallPeaks, FlatBound, Quot.sound]`。
- **诚实账——恰好三个命名输入**：L 墙形式化在**恰好三个具名输入**层面**完成**——MV 定理
  （`mv_rep_lower`）+ 两个结构门（`AtMostTwoTallPeaks` m≤2 门，由 `vcert.tieTwo_cover_mod3` +
  `L2Cong` 多块同余死亡放电；`FlatBound` 平 run 界，经 `L2Sep.flatLemma_dvd` 吸收进加性常数 7）。
  **`InR2` 只钉锐常数 −16，装配不需要它**（安全 C₀=7）。`mv_rep_lower` 原则上可被三条深输入 +
  内核初等桥替代（见上）。比较 `c·N/log²N ≥ 5√(4N) + 5C₀ + 30` 对所有 `N ≥ 10¹⁴` 成立（安全）。

### 净账

L 墙形式化终态：**初等桥全内核（零反射公理）+ 3 深输入点名（mathlib 均无）**；下墙 `5m ≥ n`
在恰好三个具名输入下是内核定理 `lowerWall_5m_ge_n`，其唯一解析输入 `mv_rep_lower` 原则上可被
三条深输入 + 内核初等桥替代。§5.16 的 mvlean 条目（stage 1，native_decide 反射证书）被本节
stage 2 取代；§5.15 的「恰两个命名输入」（HLwallSqrt2 + mv_rep_lower）被本节「恰三个命名输入」
（mv_rep_lower + 两结构门）取代，因 HLwallSqrt2 现已是装配定理而非黑箱假设。
