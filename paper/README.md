# L-goldbach-hpe18v-peaks — 论文汇编（paper bundle）

本目录是 L-goldbach-hpe18v-peaks 战线的**论文汇编**，把 `F:\GoldBach\hpe_work` 下全部
研究笔记（`FINAL_STATUS.md`、`MISSION.md`、`automaton/REPORT.md`、`fqpaper2/main.tex`、
`refadm/REPORT.md`、`vcsc/REPORT.md`、`rephase/REPORT.md`、`dpp/REPORT.md` 等）综合成一份
中英双语论文。**只做汇编，不做新数学；不提交任何证明。**

## 文件清单

| 文件 | 内容 | 编译 |
|---|---|---|
| `main_en.tex` | 英文论文（arXiv 风格，pdflatex） | `pdflatex main_en.tex`（跑两次） |
| `main_en.pdf` | 英文 PDF（18 页） | — |
| `main_cn.tex` | 中文论文（ctex + xelatex） | `xelatex main_cn.tex`（跑两次） |
| `main_cn.pdf` | 中文 PDF（19 页） | — |
| `README.md` | 本文件 | — |

MiKTeX 自动安装已开启；英文用 `pdflatex`，中文用 `xelatex`，均以
`-interaction=nonstopmode` 编译并各跑两次以解决交叉引用。

## 论文结构（中英一致）

1. **引言与冻结命题** — `G(N)` 全反足集、gap/曲率/峰、`step` 算子、冻结命题
   （`0<|S_t|`、`|S_t|≤5|S_{t+1}|`、`5|S_{t+1}|≤2|S_t|`，`t<k/5`）、状态标记约定。
2. **归约链** — step⟺曲率变号；tie 恒等式 `M=m+W`；CorU/CorL；U/L 等价
   （`b≤n/15`、`E≤n/5−6`）；S-墙（`5m≤2n⟺S≥−3n/5−W`、`5m≥n⟺S≤n/5−W`）；余切坍缩
   `S=4·SDD+X`；E_N 墙与 `δ=D0/6−E_N/2`。
3. **唯一墙的六个等价形式** — 操作形式 H2.3；转向数 H(C)；余切权实 H_Re
   （`4·SDD≥−0.348n`，`ε_U=0.1231`）；δ-窗口；sup-Fourier（被证伪）；TV（严格充分、为假）。
4. **负结构定理** — LSR-2 不足（对角符号翻转 −0.4514n）；sup-H 证伪（0.198@(2,−2)）；TV 假
   （0.35–0.45）；sign-blind 不可能；传播不可能（逐轮条款必要）；ATG/IE 发散；谱/Burgess 重装。
5. **函数域原型** — H2.3_Fq 在 GWX（q>10^200）/ SS（q=p^k>685090p²）下是定理；小 q 开放
   （二元 Goldbach 镜像）；传播逐字重现。
6. **有限状态工具** — 宽松类自动机；min/max 平均环 −2/3 / →4/3；周期和定理（一般机制，
   常交错为 ℓ=2 特例）；CRT 障碍（`primorial(Q)|Δ ⟹ 跨度率 ≥ primorial(Q)/ℓ`）；覆盖事实搜索 +
   小 Q 反例；引理 A + 计数引理（有界 gap 闭合：对所有 q≤n 覆盖可容 ⟹ mean(w)≥0）；精确跨度率定律
   `S_free(Q)=2P/φ(P)`（对数增长、可达，全素数阶乘集上 S_neg=S_free 经模 3 交错）；真密度开放判定
   （`S(n)=Θ(log n)≪μ(n)=Θ(log²n)`）+ 实现障碍（唯一开放输入）；**§7.8 Beurling 分类（收官）：墙 ⟺
   level-2 gap 独立 + srefl 终审判错**。
7. **二十一线收敛（队列结算，§8）** — 十条新正面 + 十一条结构性死 = 七项硬交付 + 两项软发现 +
   一项内核机检解析支撑。硬交付：SAT `span≥2n+2⌊2n/5⌋`（锐、z3 unsat_core）；Lasserre level-0/1
   Putinar 证书（权 {1,2}）；rl ε* 曲线 + 阈值修正（真 6 非 16）；Bethe
   `m(mmax)=−1/3+1/(3mmax²)`；ATP L1–L6 + `R≤n(a−1)/a`（强制段长 4）；coversys
   cover-free⟺可容；kiln 轮轨迹 −1→−1/2→−5/12→−47/120→−269/720→−1/3。软发现：OT
   `m/n=0.33044±0.00040`（7.3σ）+ tie-free 峰占比 0.3376–0.3428 + W1 平台 0.005–0.012；revmath Π₁
   分类。解析支撑：mvlean `𝔖(N)≥2C₂≥13/10`（内核机检）。结构性死：gpy（M₄>6/θ 对一切 θ≤1 不可能；
   k≳e⁶/e¹²）、chen（方向反；Lichtman 3.29956）、gt（U³ 形 U² 载）、delta（box→binary 干净重证）、
   perfectoid（Ostrowski；模 3 阶梯是自由链性质）、uncertainty（FUP 空转、4 障碍）、lift（3 嵌入失败）、
   tda（忠实重编码、稳定性不转移）、weaku（级联证伪；m'≤⌊(m−2)/2⌋ 锐；51%）、pintz（类别错误；
   θ=0.72/7^{7/72}/7/12）、rhbridge（GRH 不闭合；almost-all ≠ all-N、2 点 ≠ 8 点）。**最后表述 = kiln
   陈述：墙 = 确定性筛相对 iid 的初段偏差，载体 = mod-3/6 两点 gap 同余。**
8. **计算证据** — 3271 失败 ≤1,661,018（census3 定版，N₀=1,661,020）；1e7 窗口 0 违例；T=5/6 窗口 0 失败；2.1e9 抽样；
   2^31 模板搜索；余量。
9. **讨论与开放问题** — GCH/S-FLUC、Dickson 级、逐轮传播、去 log₂、实现障碍、Beurling 分类（收官）。

## 诚实账目（proven / open / conditional / numerical）

### 已证（kernel-checked，Lean 4.36.0，rc=0、零警告、公理仅 propext/Classical.choice/Quot.sound、0 sorry）

- 组合层全部：step_eq_image / step_card_eq；tie 恒等式及五个不等式（PeakReduce.lean）；
  CorU/CorL + corL_run_shape + tieFree_vshape + monotone_run_sqrt_bound；U/L 精确归约
  （PeakReductions.lean 全 12 定理）；S-墙（Thm 4 恒等式 I3/I4/I11）；条件归约
  `hpe18vPeaks_of_HpeInput`（HpeGlue.lean）。
- 下界墙条件链：LowerWall（L1 run-span）、L2Cong（mod3/mod5 死亡）、L2Sep
  （R≤log₂span、`E≤log₂(span)·√(2·span)`）、LogStrip（L-conv）、ResidualSharp
  （`(2ℓ+L)²≤4·span`）、LowerWallSqrt2（`E≤√(4·span)−16`）、SymV（C_q 律 ⟺ 模块层）。
- automaton 层（Lean-ready、精确算术）：min/max 平均环 −2/3 / →4/3（Karp）；
  `mean(w)=4/3−2R/n`；周期和定理（`q∤Δ ⟹ n≥2qℓ` 处每剩余 ≥2×，含 ℓ=2 常交错返回
  `#(≡0)=3`）；CRT 障碍（`primorial(Q)|Δ ⟹ 跨度率 ≥ primorial(Q)/ℓ`）；引理 A（可容 ⟺ 某剩余命中
  ≤1）；计数引理 + 主定理（不存在对 n→∞ 时所有 q≤n 覆盖可容的无限有界 gap 字，阈值
  `Q0≈exp(0.5615·Gmax)`，Mertens `P/φ(P)~e^γ·log Q`）；**精确跨度率定律 `S_free(Q)=2P/φ(P)`
  （下界 + 可达，Mertens `S_free~e^γ·log Q`）**；非周期泵送（平均收益极限环）归约（负平均 + 可容 ⟹
  q|Δ 的周期可容环）；单峰/单调密度→0。

### 条件性（conditional：已内核化或精确、但依赖命名数论输入）

- **下界墙**：MV 桥（`mv_rep_lower` + `HLwallSqrt2`）⇒ `5m≥n` 对非例外偶 `N≥N₀≈10¹⁴`
  （安全；半线 ≈10⁷）。锐形去 log₂（`E≤√(4·span)−16`）未证。
- **上墙**：covering+span 证书仅到 `N≤29`；残差 Θ(n)（R_U→n/5−D0，R_L→2n/5），需 level-3。
- **函数域**：H2.3_Fq 在 GWX（需组装 k≥3 相关）/ SS（输入完整）下可证；小 q 开放。

### 开放（open，最小缺失定理，十一条线共同收敛）

- **H2.3 / S-FLUC / GCH**（单轮/t=0）：`4·SDD≥−0.348n ⟺ E_N≥−(4n/15+O(W)) ⟺ H(C) ⟺ δ-窗口`。
  精确常数 `ε_U=0.1231`（下墙只需 0.677，非绑定）。**无更弱者能闭合**（route1 Thm E）。
- **上墙 Dickson 级**：排除反射 24-素数 (2,10)-交错；最小违例 n=12、span 56、5m−2n=+1。
- **逐轮传播**：HpeInput 逐轮条款必要；t=0-only 不传播（见证、F46 族、G(8656)、TV-Lipschitz=+∞）。
- **幅值侧**：`D=ω(log²N)`（⟺ X=o(n)），数据稳健、非 Rankin 可及。
- **实现障碍（宽松类在真密度下开放）**：精确跨度率定律 `S_free(Q)=2P/φ(P)=2∏q/(q−1)`（可达、
  对数增长 `~e^γ·log Q`；表 `{3}→3`、`{3,5,7}→35/8`、`{3..97}→8.311357`、`{3..199}→9.625136`）；
  全素数阶乘集上 `S_neg=S_free`（模 3 交错：`3∈Q, r₃≠0 ⟹ 偶剩余 mod 6={0,2} ⟹ gap 交错 ≡2,4 mod 6
  ⟹ mean<0`；miss-1 字均值全负、↗0⁻）。因 `S(n)=Θ(log n)≪μ(n)=Θ(log²n)`（比值 0.60@n=100、
  0.31@n=2²⁰），**CRT 障碍不是 E_N=o(n) 机制，宽松类在真密度下开放**。等价：
  `E_N=o(n) ⟺ 真 G(N) 不含低跨度率可容负平均字 ⟺ 实现障碍 = level-2（k-元组相关）输入 GCH/H2.3`。
  （注：固定小 Q 下存在反例 `(2,4,2,10,2,10)` 跨度率 5、模 {3,5} 恒可容；但全素数阶乘集上
  `S_neg=S_free`，3 是强制交错的素数。）

### 收官（capstone，Beurling 分类）

- **Beurling 分类定理**（parity-Beurling + PNT 类）：**墙 ⟺ level-2 gap 独立**（双向）。
  - **Thm A（充分，Cramér 见证系统）**：`E[m]=(n−3)/3`、`Var=2n/45` 精确（Eulerian），
    Chebyshev ⟹ `5m=5n/3±O(n^{3/4})∈[n,2n]`，双墙余量 n/3。
  - **Thm B（必要，planted CRT 系统）**：PNT + 反射 + 可容全齐，但 `E_N/n=−0.5`（span-56 词
    `[2,10,2,10,2,4,2,10,2,10,2]`，n=12，5m−2n=+1）违上墙。
  - **不对称**：下墙由跨度律 L1+L2 单独护住（`E≤log₂(span)√(2span)=o(n)`）；level-2 仅为上墙
    （反交替）承重。
- **srefl 终审判错**：`S_refl≈2.403log²Q` 是独立启发值非界，超 Selberg 常数 `1/(4Π₂)=0.379` 达
  `2e^{2γ}=6.34×`，会把真实哥猜自己禁掉；反射=集合约束（与序无关），不触序。srate 正确（松弛类
  开放）。**终局：墙 = level-2 假设本人，双向分类成立，战役收口。**

### 队列结算（queue settlement，§8 二十一线收敛）

**净额：7 硬交付 + 2 软发现 + 1 内核机检解析支撑 + 11 结构性死 = 21 线。**

**七项硬交付（闭式 / 机检新定理）：**
- **sat**：`span ≥ 2n + 2⌊2n/5⌋`（锐，稀疏 [2,4]-交错取到；z3 `unsat_core` 绑定集 = 模 3 反射可容 +
  峰/U 坏结构 + 跨度界）。三求解器（z3 / CDCL-pysat / 穷举）一致。
- **lasserre**：level-0 LP / level-1 Putinar 证书，常数权 {1,2}（有限机检证明）；反射可容界
  （{3,5,7}→56/82/112）对低层不可见（全局度 n 析取路径约束，需 level Ω(n)）。
- **rl**：ε*(Gmax,Q) 精确曲线；**阈值修正 真 6 非 16**（旧高估只给 2-gap 交错跨度定价）；−2/3 由
  每个交错符号字取到；见证 (2,8,2,8,4,6) 跨度率 5。
- **bethe**：序参量 `m(mmax) = −1/3 + 1/(3mmax²) → −1/3`（精确，tie 修正 1/(3mmax²)）；h=0 无相变
  （h_c≈0.68）；−2/3 是指数稀有 (~(2/π)ⁿ) 大偏差对象。
- **atp**：z3+cvc5 机证 L1–L6；**锐符号桥证伪 `R ≤ n(a−1)/a`，强制段长 = 常数 4**（反例
  (2,4,2,4,6,4,6,4)，R/n=3/4，mean −1/6）。
- **coversys**：`k_q<q ∀素数 q ⟹ 无有限类系（任意模）覆盖 ℤ`；**cover-free ⟺ 可容**；最锐 U 坏词
  cover-free（s₀=5395097，𝔖=56751.8）。
- **kiln**：算子形式化 + 轮轨迹 `S/φ(P): −1→−1/2→−5/12→−47/120→−269/720→−1/3`；**墙 = 初段偏差**
  （E_N/n≈−0.007 = 17× 全周期收敛误差 δ≈1.4/(x log x)）。

**两项软发现：** ot（真实链非严格可交换：m/n=0.33044±0.00040，7.3σ 低于 1/3；tie-free 峰占比
0.3376–0.3428 高于 1/3 = 正 mod-3 信号；W1 平台 0.005–0.012）；revmath（墙 = Π₁，独立性⟹真但独立性
不可建立——墙是解析开放问题非证明论独立性现象）。

**一项内核机检解析支撑：** mvlean（`𝔖(N) ≥ 2C₂ ≥ 13/10`，rc=0；Weierstrass + ∏_{3≤p≤1000} ≥ 33/50
+ 尾 ≤1/999）。

**十一项结构性死（每条独立确认墙 = level-2）：**
- gpy（M₄>6/θ 对一切 θ≤1 含全 EH 不可能，M₄≤M₁₀₅≈4.6；k≳e⁶/e¹²）；chen（方向反；Lichtman 3.29956 链
  Selberg 4→FG 3.454→BFI 3.39951→Wu 3.4→3.29956）；gt（U³ 形 U² 载；转移失败）；delta（box→binary 干净
  重证；平行四边形=同义反复；省下对象=孪生二元相关）；perfectoid（Ostrowski；模 3 阶梯是自由链性质，
  真实链 N≢0 mod3 ⟹ gap 全 ≡0 mod6）；uncertainty（FUP 空转、4 障碍）；lift（3 嵌入精确失败；无反向
  转移界）；tda（忠实重编码 m=#0 维条；稳定性不转移）；weaku（级联证伪 m'≤⌊(m−2)/2⌋ 锐；51% 可容 U 坏
  词像非 L 坏）；pintz（类别错误；θ=0.72/7^{7/72}/7/12，固定 N 纤维无无条件上界）；rhbridge（GRH 不闭合：
  almost-all ≠ all-N、2 点 ≠ 8 点）。

**最后表述（kiln 陈述）：** 墙 = 确定性筛相对 iid 的初段偏差，载体 = mod-3/6 两点 gap 同余 = level-2
载体；等价于 GCH/H2.3/S-FLUC，现从二十一个独立方向确认。

### 数值（numerical，非证明）

- **失败普查**：偶 N∈[32,1e7] 穷举（census3 定版 + 两套独立程序 + 4M 证书 + t5scan 回归）⇒ **恰 3271 个失败，
  全 ≤1,661,018**；最小 N₀=1,661,020；[1,661,020,1e7] 内 0 失败、探针至 1e8 干净。按轮 118/255/1094/1785/19；
  按型 下 3175 / 上 96 / step 空 0。
- **T=5 窗口**：约 5.05M 例 0 失败；min(5m−n)=440、min(2n−5m)=246。
- **T=6 窗口**：约 413,300 例 0 失败；min(5m−n)=3594、min(2n−5m)=2260。
- **1e7 窗口 + 抽样至 2.1e9**：524,288 连续 N + 12,177 抽样 0 违例；sup|E_N/n|=0.0254。
- **2^31 模板搜索**：20 个危险模板对全部偶 N≤2^31−2 穷举，0 个大 N 实现。
- **余量**：E_N 5.2×（上）/19×（下）；4·SDD 1.48×；转向律 10.5×–21×。
- **锚点（2^20）**：n=8478、m/n=0.3292、C/n=0.6531、S/n=−0.3457、b/n=0.1366（模型 2/15=0.1333）。

## 精确常数核对表（源：MISSION + 子报告；FINAL_STATUS §5.15 已回填）

| 常数 | 值 | 出处 |
|---|---|---|
| ε_U（cot 闭合常数） | **0.1231**（→0.094 一致） | rephase/dpp |
| 下墙 E_N 下界 | **−(4n/15 + O(W))** | FINAL_STATUS §6 |
| 下墙 E 上界（锐） | **√(4·span) − 16**（−16 尖锐） | LowerWallSqrt2.lean |
| automaton 最小平均环 | **−2/3**（最大 →4/3） | automaton REPORT §2 |
| primorial 跨度 | **20 / 122 / 152 / 1262**（n=8/10/12/14） | automaton REPORT §4 |
| cot 墙 | 4·SDD ≥ **−0.348n** | positive/rephase |
| 对角符号翻转 | **−0.4514n** | rephase/dpp |
| TV 阈值 / 实测 | 2/15=0.1333 / **0.35–0.45** | dpp |
| 精确跨度率定律 | **S_free(Q)=2P/φ(P)**（可达、~e^γ·log Q） | srate |
| S_free 值 | **{3}→3 / {3,5,7}→35/8 / {3..97}→8.311357 / {3..199}→9.625136** | srate |
| S_neg=S_free | 全素数阶乘集（模 3 交错；均值 −2/3,−1/6,…,↗0⁻） | srate |
| Beurling Thm A | E[m]=(n−3)/3、Var=2n/45 精确，Chebyshev 余量 n/3 | MISSION hpe-beurling |
| Beurling Thm B | planted CRT 系统 E_N/n=−0.5（span-56 词） | MISSION hpe-beurling |
| srefl 终审判错 | S_refl≈2.403log²Q 超 Selberg 常数 1/(4Π₂)=0.379 达 2e^{2γ}=6.34× | srefl / hpe-beurling |
| SAT 跨度定理 | span ≥ 2n+2⌊2n/5⌋（锐；z3 unsat_core） | sat |
| Lasserre 证书 | level-0/1 Putinar，权 {1,2}；{3,5,7} 缺口 18→38→56 | lasserre |
| rl 阈值修正 | 真 6（非 primorial/2+1=16）；ε*={3}:0→2/3、{3,5}:0→1/4→2/3 | rl |
| Bethe 序参量 | m(mmax)=−1/3+1/(3mmax²)→−1/3；h_c≈0.68 | bethe |
| OT 测量 | m/n=0.33044±0.00040（7.3σ）；tie-free 0.3376–0.3428；W1 0.005–0.012 | ot |
| ATP 桥证伪 | R≤n(a−1)/a 锐；强制段长=常数 4 | atp |
| revmath | 墙=Π₁；独立性⟹真但不可建立 | revmath |
| coversys | cover-free ⟺ 可容；s₀=5395097、𝔖=56751.8 | coversys |
| kiln 轮轨迹 | S/φ(P): −1→−1/2→−5/12→−47/120→−269/720→−1/3；δ≈1.4/(x log x) | kiln |
| mvlean | 𝔖(N)≥2C₂≥13/10（rc=0） | mvlean |
| gpy | M₄>6/θ 对一切 θ≤1 不可能；k≳e⁶/e¹² | gpy |
| chen 链 | Lichtman 3.29956（Selberg 4→FG 3.454→BFI 3.39951→Wu 3.4） | chen |
| weaku 级联 | m'≤⌊(m−2)/2⌋ 锐；51% 可容 U 坏词像非 L 坏 | weaku / sat |
| pintz | θ=0.72（非 0.879）；7^{7/72}/7/12；RH⟹gap≪log²N | pintz |

## 否决线（本汇编遵守）

- 不提交未验证证明；有限数值不算证明；不把逐点 r(N) 渐近的等价物冒充进展。
- 不编造任何报告之外的新结果/作者/标识符。作者占位。
