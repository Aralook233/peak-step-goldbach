# MISSION — long-term purpose (kept so we don't forget)

## 破门攻击原则（用户指令 v2，务实版）
鼓励（不是必须）在破门 brief 里提全新方法/低概率高方差思路；**黑猫白猫，能抓老鼠就是好猫**——只看结果不看风格；已归档路线除非仍是最优工具，否则不重炒。

## 破门待开队列（按顺序）
1. **hpe-burgess（几何 Burgess 的 ℤ 类比，未做过）**：对二元 Goldbach 权重（p,N−p 同素）的模 q 特征和，做分层/平均化的 Burgess 型界（Kowalski–Michel–Sawin 分层、Petrow–Young 风格），uniform q 到 N^{1/2±}，目标把 S_GB 的 δ 从 DI 的 1/3 推向 1/2。参考：Sawin–Shusterman 1808.04001（几何 Burgess）、KMS stratification、Iwaniec–Kowalski ch.12、经典 Burgess。
2. 三元主项二次利用（hpe-prime 已判 120×/3700× 失败；若 vcsc 给出 tie 分解可重开）。
3. 逐-N 加权圆法（把 rh 的 uniform-h 二阶矩按 N 加权后与反射折叠做 dispersion）。

## 长期目的
建立一套**可复用的“局部 gap / 几何”工具链**，把逐点 Goldbach 间隙规律
变成一条条**可独立证伪的假设**，逐个击破；即使 hpe-peaks 攻不下，
也要把这条归约链完整留下：

step（挑尖）
→ 弯曲度变号 d_i>0>d_{i+1}
→ tie 恒等式 M=m+W
→ CorU / CorL（失败 ⇒ 刚性素数配置）
→ U/L 精确等价（b≤n/15；E≤n/5−6）
→ T3/T4 符号自相关 S 夹逼（5m≤2n ⟺ S≥−3n/5−W 等）
→ T5 cot 权和
→ 最终墙：E_N=S+(n−3)/3 ≥ −(4n/15+O(W))；sup 版 H(ε) 已被证伪
→ 配料单 H2.1–H2.4（每条单独测/单独攻/单独证伪）

## 当前任务
L-goldbach-hpe18v-peaks（goldbach 台）。lease 114284。cap 3 agents。
证明原题，或找到无界失败族。

## 当前线路
- B 线 hpe-t5scan：T=6 反例猎手（已完成 2^29 低端窗口、2p、stride256，均 0 失败）
- H 线 hpe-hedge：H(ε) 单项化配料单 H2.1–H2.4 + 数值 ε 测量
- ④ 线 hpe-template：越墙回文 gap 模板合成与可嵌入性判定
- Lean：PeakReduce.lean（2处真错误已修，待环境恢复编译）；PeakReductions.lean（首编诊断，Python 52万实例 0 违反）

## 最新突破（2026-12-20 夜）
- **裂缝探测（hpe-crack，2026-12-27）**：无裂缝。修正：ρ_N(d) 总质量 = n(n−1)/2=Θ(n²)（l2prob 记 n−1 错，混了连续 gap 剖面）。`b=2n/15(1+o(1))=2.05×n/15` 逐 N 成立 ⟹ b≤n/15 在均值上假、无稀疏集、B(X)=Θ(X²/log²X)。窗=6 连续元素=12 素数=6 射线星；丢连续性→六阶矩不可达，保连续性→level-2 本人。**墙靠 c 的松弛活（c≈n/5、松弛 2n/15 吸 b 过量）**——联合交换陈述 m=n/3。
- **level-2 工具蓝图（hpe-toolforge，2026-12-27）**：三模块设计 M1 输入过滤器（存在）/M3 算术求值器（形状存在）/**M2 序敏感权重（缺失=锤头）**。精确规格：`W≥1_{交替窗}、ΣW≤n/15+o(n)、ΣW=Σκ(δ)R_k(δ;N) 序盲系数`——两要求被 hook/gt/level3/gpy/chen/delta/kiln 七 no-go 证明**互斥**。缺口精确 = 7.5× 收紧（n/2→n/15，中夹交换值 2n/15）。**终审：M2 就是 level-2 证明本人；其 level-1 零件不可能性已结构性钉死。** 蓝图文件 toolforge\DESIGN.md。
- **格-势-熵三重奏（hpe-fusion1，2026-12-27）**：精确约化 `格类(Q) ⟺ 自由类(Q\{3})×3`（模 3 覆盖自动满足）。**rl 两处纠错**：自由 {3,5} G=4 为 4/15（非 0）、G=6 为 2/3（非 1/4）——势仅在 G=4 恰打平墙。格类阈值 {3}→12/{3,5}→12/{3,5,7}→18（×3 精确）。6ℤ 不降符号熵（格类 H2 略高）。格类可容全交替速率 9/15/13.1 ≪ μ，**墙在格类不倒**。
- **钩锁（hpe-hook，2026-12-27）**：回文偶 gap 链的**完整线性不变格 = 恰 8 条恒等式 L1–L8**（穷举 n≤14 零违例；nullity 自 n=8 稳定）。新恒等式 **L3: M1=M1p（ΣdᵢAᵢ₊₁=ΣAᵢdᵢ₊₁）** ⟹ `S = 4·SDD+(4/q)M1−(4/q²)dd`（q-free 精确）。**完备性定理：S 对一切值级不变量线性不可约**——span/TV/Σd²/Σg²/maxgap/二次量/lag-2 全在格向量中系数为 0；最锐见证 n=8：(12,6,8,2,8,6,12) vs (12,6,4,10,4,6,12)，16 个值级量全同但 S=−5 vs −1。**史上最锐 sign-blind 定理**（route1 ThmB/E 锐化）。载体=符号序本人。
- **M1 线纠错 + 两层分裂（hpe-m1，2026-12-27）**：M1 不是墙承重对象——墙对 M1 的要求是 ≥ −1.07…−1.57·TV（在平凡界 −TV 之下，免费放电）；**承重仍是 4·SDD（纯符号，19.3n 缺口全在它）**。combo3 的“M1 新靶”是诱饵（把经验值 −0.51 当成了墙要求）。**新发现（两层分裂）**：小层（|d|≤μ，29% TV）≈交换 −1/3；大层（>μ，71%）−0.578…−0.612 扛全部异常；T=4μ 顶部 8% 加深到 −0.74——“大 gap 孤立反相关峰”= 比墙更细更硬的符号×幅值联合律（墙不需要它，但它是新经验定律）。
- **level-2 小题（hpe-l2prob，2026-12-27）**：修正——b 是 Θ(n)=2n/15+o(n)（非 o(n)；0.0278 是 10-gap 窗对象）；强小题 = E_N=o(n) ⟺ b=2n/15+o(n)；ρ_N 不等价于 b（交替=额外不可约结构）。三等价形式：m≤2n/5 ⟺ E_N≥−(4n/15+1+W) ⟺ m=c+b,c≤(n−1)/3,b≤n/15。文献：固定 N 纤维仅小 gap 方向（Tsuda 2024/Akeno 2025），序/峰结构零先例。**交换模型逐层精确匹配**（峰 1/3、距2对 2/15、4-gap 5/12、10-gap 0.0278，与 N mod3 无关）；E_N/n=−0.063→−0.0125→−0.0050 压向 0。四路正面判死；平凡界 n/2 松 3.75×。
- **概率论视角（hpe-prob，2026-12-27）**：**Doob 分解 E_N=M_n+A_n**——M_n=O(√n) 无条件（Azuma 白送），**墙=A_n=o(n) ⟺ p_t→1/2 ⟺ level-2**。确定性筛 = φ(P) 态确定性置换、自相关 C(τ)→1（零混合、无再生，再生攻击不可达）；Hawkins 链 C(τ≥2)=0。双极限：全周期收敛是 x→∞ 极限，Goldbach 链是 P_x≈e^{√N}≫N 的初段（固定 x 收敛到 −1/3−δ(x)）。镜像精修：N≢0 mod3 ⟹ 全 gap≡0 mod6 除 ≤2 例外（当且仅当 3∈G(N)）。“镜像=唯一载体”为假——载体三层 = O(1) 镜像 + level-1 格 + level-2 近原点二元相关。正面检验族可证界 −0.667n，缺 2.5×=level-2。
- **L1+L2 装配完成（hpe-l12lean，夜班）**：`HLwallSqrt2.lean`（194 行）rc=0——`lowerWall_5m_ge_n : ∀ even N ≥ mvN₀, r N ≤ 5·m` 公理清单 = [propext, Classical.choice, mv_rep_lower, AtMostTwoTallPeaks, FlatBound, Quot.sound]。**L 墙 = 恰好三个具名输入**（MV 定理 + 两结构性门，各有 vcert/L2Cong/L2Sep 引用背书）；InR2 只钉锐常数、装配不需；L2 分隔器被 m≤2 门取代。**下墙全内核化收官。**
- **MV stage 2（hpe-mvlean2，夜班）**：初等半边**完全入核且零反射公理**——C₂≥13/20、𝔖(N)≥13/10（24 素数表 + norm_num，无 native_decide；公理仅标准三件）；三条深输入精确陈述归档（Siegel–Walfisz 节省/大筛均值/零密度 + circle_method_main_term 打包）；**mv_circleMethod_lower 导出**（r(N)≥¼N/log²N 例外集外，原则性替代 mv_rep_lower）。**L 墙形式化终态：初等桥全内核 + 3 深输入点名（mathlib 均无）。**
- **kiln（hpe-kiln，夜班，队列收官）**：算子形式化忠实（merge 规则/符号翻转阈值/轮周期）；**阶梯是暂态**——全周期轮 S/φ(P) 精确收敛 −1/3（x=3→−1, 5→−1/2, 7→−5/12, 11→−47/120, 13→−269/720, …→−1/3），stage3 注入的 −2/3 被 5+ 阶段均化；**墙 = 初段（非全周期）偏差**——E_N 由近原点轮序 + 镜像支配（实测 −0.007n，17× 大于全周期收敛误差 δ≈1.4/(x logx)）。**墙为何是 level-2 的最干净表述：确定性筛相对 iid 的“初段偏差” = mod-3/6 两点 gap 同余 = level-2 carrier。** 耦合误差 Θ(n)，不转移。
- **lift（hpe-lift，夜班）**：常数抬升非路关闭——三种嵌入全部精确失败（常数不可约；base-q 数字非环同态毁配对；稀疏插值不可约性与序互斥）；反向无转移界（q→∞ 极限抹除 ℤ 结构；转移界=GCH 本人）。F_q 定理唯一 ℤ 侧内容 = 证据性（常数 1/5,2/5,4/15,8/15 可转移、组合层共享）。
- **delta（hpe-delta，夜班）**：box→binary 归约获 divisor-sum 语言新证；平行四边形“加法关系”是同义反复（零节省）；**精确节省 = 降 2 素条件（log²N / 反射 log⁴N），省下的对象 = twin 二元相关 = level-2 本人**。关键不对称：ternary 已知、binary OPEN——box 唯一障碍就是 binary 项。
- **revmath（hpe-revmath，夜班）**：墙 = **Π₁**（Δ⁰₀ 谓词 φ(N) 的 ∀N 封装；原题 Σ₂ 因 ∃N₀）；level-1 不足、level-2 承重；集合论 GCH 无关（算术语句绝对）；**独立性 ⟹ 真（Π₁ 引理），但独立性不可建立**——P-H/Kirby–Paris 机制需快速增长见证函数，墙无（r_t~n/3^t 几何衰减、总工 O(n)）。**结论：墙是解析开放问题，非证明论独立性现象。**
- **uncertainty（hpe-uncertainty，夜班）**：FUP 对墙**空转**——四重障碍：porosity=0/厚度=1（走廊尺度）、输出=Parseval level-1（差一个 log）、方向反（只给上界）、镜像只经矩连通（L²=level-1、L⁴⁺=圆法=level-2、中间无）。精确恒等式与孔隙计算入册。线关闭。
- **coversys（hpe-coversys，夜班）**：**覆盖障碍原则性不存在**——关键初等定理：`k_q<q ∀素数 q ⟹ 无任何有限类系（任意模、含合数）覆盖 ℤ`（合数类⊆素数单击类；互素素数模留正密度）。**cover-free ⟺ 可容；covered ⟺ 不可容**。最锐 U 坏词全部 cover-free（显式放置 s0=5395097 + 奇异级数 56751.8>0）；(2,10,4,10)^j 族全在单模 q 被杀（level-1 pin）。Erdős–Selfridge 纠错：奇异覆盖问题 OPEN（非定理）；Hough 2015 是最小模有界（方向相反）。**单侧新工具原则上不可能，覆盖线关闭。**
- **GPY（hpe-gpy，夜班）**：**结构性死**——反射 4 元组需 `M₄ > 6/θ` 但 `M₄ ≤ M₁₀₅ ≈ 4.6 < 6`，**对一切 θ≤1（含全 Elliott–Halberstam）不可能**；探测 4 素数需 k≳e⁶(EH)/e¹²(BV)。反射零节省（BV 斜率盲）；固定 N 严格更难。**下界方向被 Maynard 判据（已证元定理）杀死，非缺猜想。**
- **ATP（hpe-atp，夜班）**：z3+cvc5 机证 L1–L6 全过（均值恒等式、交替回归、period-sum、S_free 下界、跨度闭式、级联）；**符号级桥被锐化证伪**：`R ≤ n(a−1)/a` 锐，负均值只逼出**定长 4** 的交替段（非增长）；反例 (2,4,2,4,6,4,6,4)^k（mean=−1/6、段长恒 4）。唯一无条件 →∞ 机制仍是 2P/φ(P)≈8.31 对数界。**开放桥定稿：负均值 ⟹ 长变值交替段（gap 值级）= level-2 carrier。**
- **perfectoid（hpe-perfectoid，夜班）**：p-adic 路判死——sign ⊥ v_p 精确平衡（反射给跨类对消）；unit 部分纯噪声；**关键修正：模 3 阶梯是松弛链性质，真实链 N≢0 mod3 ⟹ gap 全 ≡0 mod6（零交替）、N≡0 mod3 ⟹ 混 44/28/28**；Ostrowski 否定（墙是阿基米德序，p-adic 逆极限只读低位，perfectoid 无转移）。mod-3 阶梯是唯一序敏感局部事实 = level-2 carrier。
- **OT（hpe-ot，夜班）**：**真实链非严格二阶交换**——W1 慢衰减后平台（~0.005–0.012，α<1/2 决定性）；持久偏置 m/n=0.33044±0.00040（比 1/3 低 7.3σ）；tie-free 峰占比 0.3376–0.3428（**高于 1/3 的正 level-2/mod-3 信号**，被 ~2% tie 稀释）。距对抗模板远 60–250×。**墙的重述 = 度量目标“证 W1^{(k)}≤f(n)→0”**；最小可证界 = 无 level-1 界（确认预期）。锚点 S=−2931 逐字一致。
- **Bethe（hpe-bethe，夜班）**：不可积（无坐标 BA/TQ 关系；可容=全局覆盖回避需指数态）。**序参量精确公式 `m(mmax) = −1/3 + 1/(3mmax²) → −1/3`（墙-好）**；h=0 无相变（交替相被熵压制，h_c≈0.68 有界远离 0）；可容不改典型值。**关键合成**：−2/3 是指数稀有的大偏差对象（挡住势/LP 证书），但**不使典型链坏**——LP 障碍与系综平均兼容。墙的真 = “真实链典型”陈述；证典型性 = level-2。
- **Lasserre（hpe-lasserre，夜班）**：跨度密度闭式 = **level-0 LP 证书**（常数 SOS 权 {1,2} 的显式 Putinar 证书，机检可证，锐——稀疏 [2,4] 交替取到）；**可容界对低层不可见**（LP 与 level-1 SDP 全停在 2n+2⌊2n/5⌋，对 {3,5,7} 的缺口随 n 增长 18→38→56）；原因 = 反射可容是**全局 n 次析取路径约束**，层级需 Ω(n) 级。**结论：跨度定理的机检复证 + 墙的又一确认。**
- **势函数搜索（hpe-rl，夜班）**：ε*(Gmax,Q) 精确曲线——Q={3,5}：0→1/4(Gmax=6)→2/3(Gmax≥8，见证 (2,8,2,8,4,6) 速率 5)。U 墙证需要 ε≤4/15 ⟹ **Q={3,5} 在 Gmax≤6 认证墙、≥8 破**。修正：−2/3 由**一切交替符号词**取到（非仅常交替）；可容条件 = 基周期和 Δ'≡0 mod primorial(Q)+每 q 某类 ≤1；**真实阈值=6 非 primorial/2+1=16（旧高估）**；障碍强度 = primorial(Q)（CRT），非 P/φ(P)。真实 G(N) 结论不变（Q~N ⟹ 密度 0）；开放桥 = “负均值 ⟹ 长交替符号段”。
- **SAT 线新定理（hpe-sat，夜班）**：三求解器一致（z3/CDCL/穷举）。**新闭式定理**：`span ≥ 2n+2⌊2n/5⌋`（锐，每峰 gap≥4）⟹ 松弛类在 span 密度上开放；z3 unsat_core 证明约束绑定集 = 模 3 反射可容（模 5/7 子句闲置）。**新结构**：U 坏词最小跨度率**亚 primorial 慢增**（~2.8→6），极值 = 变交替（有限状态 mean-payoff 对象，异于 S_free）——待后续精确化。级联真常数第三次机器确认（m'≤⌊(m−2)/2⌋ 锐、[2,10,4,10]^j）。贴墙词奇偶敏感（奇 n 中心接缝 [v,v] 逼全模 3 覆盖）。
- **GT 线判死 + 新精度（hpe-gt，夜班）**：m 是 U³ 形状但 **U² 对角承载**——box 关联 B(a,b) 分解后主项落在孪生型二元相关 ρ_N（level-2）上，U³ 只控剩余项；转递失败（稠密模型只保有限复杂度关联，m 是全阶序统计、且稠密集版的陈述本身为假）。**最小输入 = 帧内反射二元相关本人。** 与 11 条旧线一致。
- **Chen 线判死（hpe-chen，夜班）**：孪生上界常数链已归档（Selberg 4 → FG 3.454 → BFI 3.39951 → Wu 3.4 → **Lichtman 2024 = 3.29956**）；但三处破绽：A 4 素数星座不编码峰条件；B m 是 Θ(n) 序统计，固定偏移筛求和恢复的是 n 非 N/log⁴N；C **方向反**——U 墙需要小 gap 数下界（孪生猜想方向），上界机器正好反向。最乐观读法差墙常数 ~4×。**结论：Chen/switch 是 level-1 机制，够不到连续 gap 序；U 墙唯一关闭路径仍是 b≤n/15 = H2.3/level-2。**
- **pintz 纠错（hpe-pintz）**：Pintz θ=0.72（例外集，无条件，非 0.879=Lu 旧值）；Mikawa 偶哥猜 gap ≪ N^{7/72}；Pintz–Althöfer 2026 条件 7/12；**RH 下偶哥猜 gap ≪ log²N**（与实测 5.1log²N 吻合）。类别错误：这些全是“像”的界；**固定 N 纤维 G(N) 的 maxgap 无无条件上界**（=哥猜）。走廊界路线不存在。
- **17 线总队列（已挂 Harness 原生 goal-0f5fc9de，armed）**：在跑 sat/tda/mvlean/weaku；待办 pintz（短区间→走廊界）、chen（权重法单侧计数）、gt-transference、rl-势搜索、lasserre-SDP、bethe-可积、OT 距离、ATP-hammer、perfectoid、covering-系统、GPY-Goldbach-小gap、Bourgain-Dyatlov、Hooley-Δ。
- **Beurling 分类定理（hpe-beurling，收官）**：parity-Beuerling+PNT 类上，**墙 ⟺ level-2 gap 独立**。(A) 充分：E[m]=(n−3)/3、Var=2n/45 精确（Eulerian），Chebyshev ⟹ 5m=5n/3±O(n^{3/4})∈[n,2n] 双墙余量 n/3。(B) 必要：显式 planted 系统（PNT+反射+可容全齐）E_N/n=−0.5 破上墙（span-56 词）。**不对称**：下墙由跨度律 L1+L2 单独护住（E≤log₂(span)√(2span)=o(n)），level-2 仅为上墙（反交替）承重。**srefl 终审判错**：(a) S_refl≈2.403log²Q 是独立启发值非界，超 Selberg 常数 1/(4Π₂)=0.379 达 2e^{2γ}=6.34×，会把真实哥猜自己禁掉；(b) 反射=集合约束，不触序。srate 正确（松弛类开放）。**终局：墙=level-2 假设本人，双向分类成立，战役收口。**
- **S(Q) 增长律判定（hpe-srate，决定性）**：**S_free(Q) = 2P/φ(P) 精确**（双证；{3}→3、{5}→5/2、{7}→7/3、{3,5,7}→35/8、{3..97}→8.311357、{3..199}→9.625136）；**S_neg = S_free（全 primorial 集）**，机制=**模 3 交错**（3∈Q 且 r₃≠0 ⟹ 偶剩余 mod6={0,2} ⟹ gap 交错 ≡2,4 mod6 ⟹ mean<0，miss-1 词 mean 全负 ↗0⁻）。S(n)=Θ(log n) ≪ μ(n)=Θ(log²n)（比值 n=100→0.60、2^20→0.31），log² 模型证伪。**判决：松弛类在真实密度开放；CRT 阻塞不是 E_N=o(n) 机制；E_N=o(n) 需要 level-2/k-tuple（GCH/H2.3）——墙从有限状态新方向再次确认。** 自动机线净产：有界 gap 定理 + S_free=2P/φ(P) 精确律 + 新等价形式（E_N=o(n) ⟺ 真实 G(N) 不含低跨度率可容负均值词 ⟺ 实现障碍）。
- **常交错桥证伪（hpe-constalt）**：`w*=(2,4,8,6,10)`（Δ=30、mean=−4/15、模{3,5}全长度可容、无(a,b,a)）+ 提升引理（乘素数 r 白加 mod r 可容）⟹ 快速率桥死。修正：altlemma min-rate 表（tie 允许时速率被砍；{3,5,7}见证模5非无限可容）；pump 计数引理×2（偏移全偶 ⟹ 下界 2P/φ(P)≈e^γ log Q，Q=97=8.311）。S(Q)：{3}=3、{5}=10/3、{7}=28/11、{3,5}=15/4、{3,7}=3.5。**决定性算题：S(n) 增长律 log vs log²**——log ⟹ 松弛类在真实密度开放（需实现层=k-tuple）；≥log² ⟹ E_N=o(n) 无条件落地。hpe-srate 进行中。
- **泵定理（hpe-pump）**：Lemma A（可容 ⟺ 某剩余类 ≤1 次）+ 计数引理 `m ≤ (φ+|Q|−1)/(1−Gmax·φ/P)`（当 P/φ(P)>Gmax）⟹ **有界 gap 松弛类关门：可容(全q≤n) ⟹ mean(w)≥0**（Mertens：P/φ(P)~e^γ log Q→∞）。缺口：Q₀≈exp(0.5615·Gmax) 天文大、log 增长慢——实用桥仍需“负均值⟹长常交替段”（速率 primorial(Q)/2）。Thue–Morse 非周期交替词存在（brief 的连续周期段还原为假）。min-rate：Q={3}→3、{3,5}→5、{3,5,7}→105/17≈6.18，下界 P/φ(P)。
- **普查交叉核对（lead，round-0 墙版）**：149 个 round-0 失败（最大 13238；上墙 17、下墙 110），与 3271 全轮普查（最大 1,661,018）之差 = round-1/2/3/4 首败与 W/约定差异——**与两套独立程序一致**，无新发现。
- **D 律检查（lead，census3 复核）**：`D/(lnN·lnlnN)²` 逐八度 **→1（0.413→1.008）**（2^16→2^30）——D ≈ (lnN·lnlnN)²（比值收敛到 1，非 ω），magnitude 层 `D=ω(log²N)` 经验上极稳。
- **D 增长律（lead，census3 复核）**：`D/(lnN·lnlnN)²` 逐八度 **→1（0.413→1.008）**（2^16→2^30），D ≈ (lnN·lnlnN)² 远在 log²N 上；`hpe-dlower` 两次随 app 崩溃丢失，lead 已亲写 dlower\REPORT.md（反射 Rankin 下界定理 + 到不了 ω(log²N) 的不可能性注记 + 数据表）。magnitude 层 = D=ω(log²N)，证明侧 open。
- **D≈maxgap（lead，cotscan 50.2万行统计）**：D/maxgap 均值 0.944（N>2^25 为 0.970）——最大二阶差几乎总由最大 gap 对邻 gap 实现 ⇒ `D=ω(log²N) ⟸ maxgap(G(N))=ω(log²N)`。但反射 Rankin 只给 maxgap ≫ logN·logloglogN（Rankin 需 primorial(y)≤N，y≈logN，L≪log²N；要 L=log²N 需 P≫N 不可能）⇒ **D=ω(log²N) 不能由 Rankin 型构造到达，是真正的 level-2 波动陈述**。
- **反射 Rankin 镜像引理（lead 提出并小例验证）**：素数自由区间 A=[a,a+L] 经镜像 ⟹ G(N) 在 A∪(N−A) 无元素 ⟹ gap ≥ L（N≥2(a+L)）。小例 N=60、A=[24,28]（L=4）：G(60) 在 A∪B 0 命中、gap 23→29=6≥4 ✓。⇒ max gap(G(N)) ≫ logN·logloglogN 无条件（Rankin 构造），hpe-dlower 保底产出。
- **anticone 前提数值预检（lead）**：`TV/(nD)` 衰减：2^16→2^24 为 0.231/0.175/0.125/0.122/0.094；**扩展到 2^25–2^27：0.0928/0.0739/0.0749**（继续缓慢趋 0；rmsD/D 增大=尾分布相对变重）。反集中陈述数据上成立，等 anticone 证明/障碍。
- **L² 色散判死（hpe-disp2）**：|L3|² 交叉项=双 IE 级数，两个前提皆假：|U3|² 的非对角是**字符扭转 16 素数**（非 32 形式 GTZ 可数）；模型主项在深度 6.2e-12 的小跨度残差内、交叉项无模型对齐主件。Σ_N|L3−nμ|²=o(X³/log⁴X) ⟺ H23-L2 ⟺ GCH（L² 形式）。**且 L3 只控 cot 权 SDD 片，X 项在 L3 投影之外**——即使全 L² 控 L3 也不给 E_N=o(n)。⇒ X 项反集中（anticone 线）是必要且独立的第二片。
- **InR2_full 内核化（hpe-inr2b）**：`∀a, 2≤a≤20000, ¬inR2 a → ∃q≤887, Nat.Prime q ∧ coversVmod q (a:ZMod q)` rc=0、零警告、标准三公理（40 块 Fin 500 decide + 191/211/887 三个大素数的显式见证 interval_cases 策略）。下界墙 Lean 至此只剩：InR2 的 20000+ 段（引擎认证）与 MV almost-all 解析比较。
- **Burgess ℤ 类比定位（hpe-burgess）**：目标=带符号 shift-uniform 的 `ΣΛ(n)χ(n)` 幂次节省 = 二元权重 AP level Q≤X^{1/2}（Sawin–Shusterman “μ 的 level→1”的逐字 ℤ 译版）；主项对非主特征为零；反射给精确 `T_χ(a)=χ(−1)T_χ(−a)`（秩降不降度，只省 2 倍 log）；经典 Burgess（13/32 不带权）升不到素数、KMS 只对迹函数、Petrow–Young 是点子凸性、BV 是无符号平均；数值：1_G 与 1_P 都坐在支撑平方根（δ≈0.54/0.49，GRH 预言、未加权才被 PV 证明）。≡ W_GB 的 level-of-distribution 化身，非归约。NEEDS-NEW-WORK。
- **VCSC 验真+恒等式（hpe-vcsc）**：精确恒等式 `E_N = D0/3 − 2δ`，`δ=C−C_exch`，`C_exch=(2/3)(n−3−D0)`；两墙 ⟺ δ 双侧窗：`U ⟺ δ≤2n/15+(1+W+D0/3)/2`、`L ⟺ δ≥−4n/15+(1+W+D0/3)/2`；经验 δ≈+0.30·D0（非1/3非0，tie 抬高拐角数）；δ 不由 tie 统计决定（无 tie 证书）——δ 即 level-2 符号相关（第六种等价形式）。
- **H2.3_Fq 论文完稿（hpe-fq-writeup）**：main.tex 1048 行（arXiv 风格、8 节、组合层自含重证 + GWX/SS 引擎 + 误差预算 + Theorem A 双 regime + q=3 数值 + 开放问题）；未编译（本机无 pdflatex）；作者占位。
- **反射可容障碍闭式（hpe-refadm）**：ν(p)≤2k ⇒ 仅 p≤2k 可阻碍；p=2 与 p|N / p∤N 的 ρ_p 闭式（surjection 计数 + c=N/2 固定点条件，与暴力 p≤97 全对上）；σ_k：k=2/3/4 平均 0.139/0.034/0.0074；mod-3 发现精确重现。
- **谱路线定位（hpe-kuznetsov）**：归约精确（反射把秩 2k→1、度仍 2k）；两堵墙：Kuznetsov/DI 是**双线性**（ℚ 上无 all-k 谱大筛=那是 F_q 的 Chowla 引擎）；二元权重非自守。闭合标量 S_GB = δ_GB=1/2−ε 的位移卷积界（uniform h≤N^{1/2}、全 k≤O(log²N)）——不存在、深度等价于 W_GB/GCH；价值=把无限族 {R_k} 重装成一个标量指数 δ_GB 的可证伪猜想。预算：1e7 处需 δ≥0.495≈1/2；DI 的 1/3 差 5.8×（1e10 后才够）。新小发现：反射 k=2 的 mod-3 障碍（N≡0 mod3 封 h≡±1 mod3 ⇒ 𝔖₂=0、R₂=0）。
- **W_GB 蓝图（hpe-fqlift）**：F_q 引擎→ℤ 转录完成（12 步：组合全证、算术 Z4–Z10）；**W_GB ≡ GCH**（定义级，δ>0、k≤⌊C log²N/2⌋+4、预算 ε_U=0.1231、每频 ε_per≈0.006）；蕴含格 W_GB→S-FLUC⟺H2.3⟺H(C)⟺H_Re(ε≤0.1231)（严格），LSR-2/H(ε)sup/level-1/TV 全部不充分。**新野生方向“Spectral Weil transfer”**：用 Kuznetsov 迹公式 / Deshouillers–Iwaniec 谱大筛攻二元权重 1_{N/2±v prime} 的 k 折位移卷积——谱方法此前任何线都没用过；字典“F_q 的 Weil II ↔ ℚ 的 Kuznetsov”，目标把 GCH 换成一个标量子凸性/谱大筛估计。
- **密度门控传播证伪（hpe-propdense）**：无条件反例族 `[2,4,2]^k`（合并全平 m'=0，n/log₂(span)→∞，无 primorial 需求）——任何 C 都不行；可容真数据 G(8656)（n/log₂span=13.31）round-0 过、round-1 下侧挂。primorial 故事只约束平合并子族（F4/F46 边界 1.39–1.5），不约束一般 round-1 失败。传播门彻底关闭：**逐轮条款不可省，第0轮 H2.3 + 密度也推不出全链**。
- **H2.3_Fq 组装完成（hpe-fqpaper）**：单轮 t=0 的 H2.3_Fq 在 GWX（q>10²⁰⁰，δ=1/24）与 SS（q=p^k>685090p²，all-k Chowla Thm1.3 恰好是所需输入）两个 regime **今天可证**；GWX 只有 2 点（k≥3 需组装）。**完整冻结命题（全部 t 轮）在两个世界都未证：传播问题在 F_q[t] 逐字重现**（step 同一映射、ℤ witness 逐字转移、S_t 无不可约刻画）——**传播定理是两世界的共同缺口**。修正：n₀≈0.66（非 0.07；‖c‖₁ 里丢了 (ln q)²）。
- **干净二阶矩 uniform-h 可证（hpe-rh）**：`Σ_{n≤X} r(n)r(n+h) = 𝔖(h)·X³/log⁴X·(1+O_A(log^{-A}X))` 对偶 h≤X^{1−ε} 一致——标准圆法（Vinogradov 次弧 sup + SW 主弧 + Parseval）今天就能证，零新输入；**𝔖(h)≍1 一致**（二元奇异级数的 (p−1)/(p−2) 增长在相关里相消——uniformity 免费的根因）；`𝔖(h)=(1/3)·2·∏_{p>2,p∤h}(1−1/(p−1)⁴)·∏_{p>2,p|h}(1+1/(p−1)³)`。文献未定位到逐字版（folklore）；修正：Fujii 1991 是 level-1 矩不是二阶矩；Hua L⁴ 不是节省（它就是主项）。可作为 3–4 页 note 写下。
- **W2 技术探针（hpe-w2）**：近端不可攻。层级账：`Σ r(n)r(n+h)` 是 4 素数方程（复杂度 2 = U³，比 ΛΛ 高一整级；二元权重=求和固定 N 是 level-1 内容，对相关则真需 U³）；MPPTW 2610.09567 固定系统、参数是区间长度不是位移 h、3/5 指数不转移；复杂度1 的全 h 也只在 Siegel 条件下（MM 2112.11412）。**可证最强**：(a) 固定 h 的 4 素数渐近（经典，肯定）；(b) 干净对象 `Σ r(n)r(n+h)=𝔖(h)X³/log⁴X` 的 uniform-in-h（h≤X^{1−ε}）**未写下的定理、但经典 Vinogradov/Hua 圆法或可及**（单位相位次弧 + 乘性 𝔖(h)）——这是新的可攻点；(c) A_h 自身平凡界差 1.9e6。
- **最弱 Montgomery 条件定理（hpe-dpp）**：`H_Re(ε): |4·SDD−4·SDD_model| ≤ εn`，`ε ≤ ε_U=0.1231` ⟹ H2.3(U)（L 侧只需 ε≤0.677 非绑定）；**是等价不是归约**：H2.3 ⟺ H(C)（C+D0/2∈[2n/5−3/2+W/2, 4n/5−3/2+W/2]）⟺ cot 权实 level-3 界。**每个真更弱的 Montgomery 假设都被证伪**：LSR-2 只给模长（对角符号翻转 −0.4514n 保模长保对称）；sup-Fourier 假（0.198>0.1231）；全对律 TV 假（0.35–0.45≫0.133，只有其符号投影=H(C) 有用）；gap 二阶矩 sign-blind。经验：锚点 discr=−0.00986n、边距 1.48×；h23scan 0 违例、TV≤0.0127。
- **A 路 GTZ-IE 判死（hpe-gtz-ie）**：自由变量 IE 是对 ATG 的正确细化（每个固定 k 的 T_k=𝔖_k·X^{5+k}/log^{8+2k}X 无条件 GTZ 可证，N 自由变量使二元墙消失）——但级数 `Σ(−1)^k z^k/k!·X⁵/log⁸X`（z=X/log²X=5456）**发散交替**，最大项 10^2369.6，需 2370 位相消才落到 5.7×10⁹；形式重求和 e^{−z}≠X²/log²X——答案是相对深度 6×10⁻¹² 的次主导小跨度修正；需要 uniform-in-s GTZ + 次项隔离，且即便都有，相消本身就是联合 gap 律。同墙新面孔（W2）。
- **命名假设内核化（hpe-nh-lean，SymV.lean rc=0）**：C_q 律对 q∈{3,5,7,11,13,17} **完全证明**（模块层 ⟺，`decide` 内核计算）：`coversVmod q a ↔ a∈C_q`；前向桥 coversV_of_coversVmod；AtMostTwoTallPeaks/tieTwo_cover_mod3 重推导；InR2 有界版（a≤2000，q≤59）。两处修正：任务简报的偏移公式是谷形（错），正确对象是**全对称 tie-free V**（左半 k(k+1)、右半镜像、span 4(a+1)²−2）；"a≤20000 用 q≤29"为假（见证素数可达 887）。未形式化：反向桥（actual⟹saturated 的周期约化）。下界墙 Lean 至此只剩反向桥 + InR2 大 a + MV almost-all 比较。
- **√2 下界墙闭合内核化（hpe-lwall2）**：LowerWallSqrt2.lean rc=0、标准三公理：twoPeak_span_convex（(2ℓ+L)²≤4·span）、twoPeak_E_sqrt、E ≤ Nat.sqrt(4·span)−16+C₀（−16 sharp，Nat.sqrt 形式折 −15+C₀）；wallClosure_sqrt2：`5·Nat.sqrt(4·span)+(5C₀+30) ≤ n → n ≤ 5·m` 及其 span≤N 变体。命名假设（数论输入，如实声明）：InR2（残余集 R₂ 19 元精确有限集）、AtMostTwoTallPeaks（m≤2）、FlatBound。组合+条件层至此全部内核化。
- **E 界锐常数修正为 √2（hpe-h1sharp）**：目标 `E ≤ √(2·span)−10` **为假**——残余两峰中间 tie-free V（a∈R₂={598,2035,…}，可容）给 E=2380 vs √(2·span)=1694（a=5740 差 +6710，线性增长）。**锐界 `E ≤ √2·√(2·span) + O(log span)`**，极端值 = 两峰中间 V（E=4a−12, span=4(a+1)²−2, E/√(2span)→√2, 加性 −16 sharp）。Lean 内核已证：`(2ℓ+L)² ≤ 4·span`（ResidualSharp.lean rc=0）。后果：下界墙闭合阈值改 `5√2·√(2N)+30 ≤ n`，N₀ 1.4e6→2.8e6（仍条件关闭）。logstrip 的“−10.000”只扫了单调/单峰族，漏了残余 V 形。
- **V-death 闭式证书半放电（hpe-vcert）**：内核化 TieFreeVCert.lean（rc=0）：`tieFreeV_cover_mod3`（臂 a≡2 mod 3 ⇒ {0,2,2a(a+2)}=Z/3Z，替换逐例见证）、`tieTwo_cover_mod3`（三峰族统一 q=3，24389/24389）。**一般“均匀覆盖所有 (a,b)”为假**：见证素数随 C_q 剩余律变化（C_3={2}, C_5={1,2,4}, C_7={1,4,6}, C_11={1,2,3,6,7,8,10},…；a=3 仅 q=11）；残余集：单峰 V 臂 11 个 (a,b)、两峰 3 个、大 a 中间 tie-free V 19 个（≈0.1%，a≥598）。⇒ H1 作为统一陈述为假；真实内容 = mod3 闭式 + C_q 律 + 三峰 q=3，残余集为补集。下界墙 E ≤ √(2span)−10 需残余感知版 H1（残余形状的跨度定价）。
- **文献盯梢（hpe-lit，2020–2026）**：无新路线。最近工作= Akeno 2508.02769（almost-all 最小 gap ≤0.765 均值）、Akeno 2606.29559（almost-all level 1/6）、Salmensuu/Bauer/Nguyen（N/q 平均）、MRSTZ 2007.15644、MSTT 2204.03754、MPPTW 2610.09567（幂长区间、固定复杂度、x 平均）——全是 almost-all/平均/固定 k，距 GCH（全 N、增长偏移、增长 k）仍远；Siegel 条件族（MM 2112.11412 等）无无条件。结论：墙仍在 FINAL_STATUS §6。
- **D 界传播上侧也判死（hpe-propupper）**：真实数据反例 G(650)（D₀=24,D₁=42,D₂=36，max=1.0012·log²(650)：任意 C≥1.0012 下假设全轮成立、结论挂）；G(2398) 边距6。普查 N≤2e5：round-1 上侧失败且 round-0 上侧成立的恰 9 个 {650,874,1230,1286,2270,2398,3658,4526,4814}，全 ≤4814；4814<N≤2e5 及 2^16..2^20 无。原因：round-1 距离2峰对是**合并**交替，cover 的 run-cost 不适用；合并交替不逼大 D；这些模板反射可容性把 N 锁在小剩余类（q=3/5），无法升到大 N。D 界只能杀平高原可容族（D₁~N）。
- **V-death 修正并内核化（hpe-vdeath）**：REPORT 字面 H1 为假（无峰“碗”[2m,2m−2,…,4,2,4,…,2m] 局部可容）；**正确形式**（被 ≥1 个峰包围的 V run 不可容）已形式化：centralTieValley_cover_mod3（新）、doubleTieValley mod5、flatThree mod3 重导出，VDeath.lean rc=0、标准三公理；剩 2 个命名假设（TieFreeVDeath/MultiPeakVDeath，见证随臂长变化、部分是 pin 非 cover）。
- **log₂ 因子移除（hpe-logstrip）**：锐界 **E ≤ √(2·span) − 10 + O(log span)**（−10 精确且 sharp：单峰 k=7^t 每 t 都取到 E=√(2span)−10）。机制：V-death（H1：可容回文偶模板无 V 谷 run；中间 run 必 V 形被杀）⇒ E 载体 ≤4 而非 ≤log₂(span)；凸性引理 L-conv 已在 LogStrip.lean 内核证明（singlePeak_span_convex、singlePeak_E_sqrt，rc=0）。剩余：一般 V-death (H1) 的 Lean 化（两个命名证书已在 L2Cong）。
- **全局输入传播也判死（hpe-propglobal）**：F4(k)=[h+2,h,h−2,h]^k·[h+2]·mirror, h=primorial(8k+2)：round-0 全过且 **D₀=2（最小可能）**、D₁=0，round-1 m'=0 ⇒ S-lower' 必挂——D 界对下侧完全无力。修正前设：F4/F46 的 D₀=2 小（巨大 D 只在 round1 的 F46 出现）；合并 gap 的跨度由峰高（max gap）控制，不由 D 控制。S-upper' 侧：小 D 无可容反例（穷举+40万随机 0 失败）——D 界或可保上侧传播（下侧已死）。
- **相位步判明（hpe-rephase）**：S 墙只消费 cot 权低频**实部** Re L3（Im 精确相消）；相位在每 4-轨道上自由（LSR-2 只锁模长）；对角符号翻转反例改变 4·SDD 达 −0.451n（O(n)≫εn）；cot 核对数支撑 ⟹ 有限低频相位集不够。最小输入 = **H2.3/S-FLUC 本身**（4·SDD ≥ −0.348n）或全 cot 频率的相位钉死。补全蕴含：|4·SDD−4·SDD_model|≤εn、ε≤0.1231 ⟹ S≥−3n/5−W；实测 4·SDD=−0.23483n 已满足（余量1.48×）。
- **LSR-2 直攻（hpe-level3）**：A_h 望远镜化为 8 标记元素/16 素数的反射 k-tuple 符号和（系数 c_h=(−a,2a−b,2b−a,−b,a,b−2a,a−2b,b)）；最优无条件界 Σδ_h≤2n−22+60/n vs 需 2/225（差 1.9e6）；LSR-2 严格强于最小 H(ε) 且经验上在所需 ε 处为假（但 H(ε) 本身仍是充分最小形式）；命名假设 **GCH**：R_k(δ;N)=𝔖(δ;N)·N/log^{2k}N·(1+o(1)) 对可容 δ（span≤C_k log²N）一致成立，k≤h+4。GCH ⟹ 主项 N_h|μ|²(1+o(1)) + 8 点累积量界 ⟹ Σδ_h≤ε²/2。GCH 是“Goldbach 链 k-tuples”的自然形式，强于固定 k HL、不 GRH 可关、不判死。
- **Fejér 正性证书（hpe-positive）**：精确恒等式 `S+(3/5)n+W = (1/q²)Σ_j |Σ_a cot(πa/q)ζ^{a d_j}|² + R(q)`（真·平方和），但 cot 核非 PSD、符号带负号进入；level-1 界给 S ≥ −19.91n vs 需 −0.63n（亏缺 19.28n）；关闭当且仅当 `4·SDD ≥ −0.348n` = H2.3 低频版。sin² 界 sign-blind 空转 2.5e4×。证书把最小缺失定理改写成了平方和形式（仍=H2.3）。
- **长短程分解判明（hpe-lsr）**：|L3|²=Σ_h A_h；近程 O(rn) 且实测小、远程是**二元相关**（非 level-1）。argmax (2,−2) 低频非对称、99.7% 来自远（|h|≥40 占 99%），r 优化退化。level-1 路线**判死**（反例：对径孪生簇 {u_j,u_j+2} 等分布但 S=−0.91(n−3) 违 U 墙）。所需输入精确化为 LSR-2：∀(a,b),∀|h|≥3: |A_h−N_h|μ|²|≤δ_h n，Σδ_h≤ε²/2——即均匀全位移二元相关 = H2.3/W2，GRH 不闭。修正：sup 违例是低频 (2,−2)，不是高频。
- **TV 收缩判死（hpe-contract）**：峰映射的像不是 iid 而是马尔可夫（renewal 块律 B，ρ=Σμ(a)F(a)²）；TV-Lipschitz = **+∞**（P vs 周期4 cyclic-sum Q：输入 d 对律 TV=0、像律 Δ=0.2651；混合 (1−ε)P+εQ 输入冻结、像以 ε 速率移动）。原因：round-1 像对律是 round-0 (t+2) 块律的泛函，对律只控 3 块。round-0 E_N 有界**不蕴含**任何 t≥1 的 S 窗（F46 族 S-upper' 亏缺 Θ(n/10) 无界；round-2 塌缩）。iid 模型每轮同常数成立（秩对称）——glue 的逐轮设计被证实为必需。
- **2-adic 分层判明（hpe-padic）**：符号是阿基米德的（MSB 高位），2-adic 对称是低位——`x mod 2^k` 不定 sign(x)，两者永不交汇；逐层反射给出**新定理 N_b^+=N_b^−**（每个 MSB 层平衡）与 S≡−1_{d_k≠0} mod2，但 −n/3 不从反射+奇性涌现；每层缺欠 D_{b,b'} 就是 level-3 等分布按 dyadic 尺度的重述（R_padic=E_N 精确）。同墙、新分解。
- **U 墙筛法+MV 判死（hpe-u24）**：均匀反射 12 素数 Selberg 上界**已自含证明**（W(h;N) ≪ 𝔖(h;N)·N·(log(2h₅+3)/logN)¹²/log¹²N，均匀性免费）；但 run 组织救不了偏移和：可证 b ≲ 4.57N/log²N vs 所需 0.264N/log²N（差 ~17–1940 倍）；MV almost-all 只给 |失败| ≪ X logX，无次线性例外界——输入与“每个非例外 N 都失败”相容。修正三条：半线失败集 {644,1658,4834,5188}（prove_b 漏了 644/1658）；almost-all 常数 C₂=0.66016（非1.32，因子57→114）；反射版可容性给违例 N 的具体模 2310 剩余类。缺口=level-3。
- **传播定理不存在（hpe-propagation）**：局部可容不救 step 像；真实普查 N≤2e4：375 第0轮合格、352 第1轮挂（U'@16600, L'@672, S-upper'@2270, S-lower'@672）；无限可容反例族 F4(k)（n≡2 mod8 处 L' 必挂）、F46（n=466 处 U' 单独挂）。n'=m；round-0 U ⟹ L' 在 30≤n≤74 无条件挂。HpeInput t≥1 条款逐轮必需；传播需全局输入（D(N)≤C log²N 或交替轮界）。
- **H2.3/H2.4 证据扫（hpe-h23scan）**：精确窗口 [1e7,1e7+2^20) 524,288 个 + 采样 12,177 个到 2.1e9：**0 违例**；sup|E_N/n|=0.0254；余量随 N 变宽（U 18.3×/L 162×）；D/(lnN·lnlnN)² 全程 sup=1.772（H2.4 C=8 存活，余量4.5×，无加速漂移）；严格 log² 常数修正为 C≈16（旧表 6.77 是采样伪影）。
- **下界墙（5m≥n）条件关闭**（hpe-knapsack）：局部同余 + 跨度背包 ⇒ E ≤ √(2(N−6))(1+o(1))（sharp：单峰 k=7^t 取到）；N≥1.4e6 后 √(2N) < n/5−6（需 r(N)≥5√(2N)+30，MV almost-all 下界覆盖非例外集）。条件：L1 run-span（可容 run 最小跨度 ℓ²/2+O(ℓ)，V 形取到）、L2 separator（≥2 runs ⟹ R≤(½+o(1))logN/loglogN）。多 flat 块 mod 3 死亡；V 谷 mod 5 不可容；flat E=O(logN)。
- **上界墙（5m≤2n）不关**：最小可容违例 n=12, gaps [2,10,2,10,2,4,2,10,2,10,2], span56, S=−9, 5m−2n=+1，对每个 N≥62 都存在组合模板；亏缺 ∈[1, k_max(N)−4]。关闭需排除反射 24-素数 (2,10) 模式 = Dickson 级。
- **覆盖证书（hpe-cover）**：run-cost 引理（交替 run 2k+2 段：q|d ∀q≤k+1）⇒ C ≤ (n−2−D0)·2k*/(2k*+1)，k* 由 (k+1)primorial(k+1)≤N−6 定；覆盖只关上 N≤29 的上界；残余 R_U/R_L 都是 Θ(n)，**需要 level-3 逐点联合律**（H(ε) 精确常数 ε≤2/15 (U)、4/15 (L)；等价 H(C)、E_N、TV 形式），比 r(N) 渐近严格更强。
- **条件归约模块（hpe-glue）**：hpe18vPeaks_of_HpeInput : HpeInput→hpeStatement 已内核化；HpeInput 需要**每轮** (i)非空 (ii)15b≤n (iii)5E+30≤n；U/L 在一步 step 下不自动传播（有 witness），传播定理是独立开放项（hpe-propagation 正在攻“局部可容序列上是否传播”）。

## Lean 机检状态（2026-12-20 更新）
- PeakReduce.lean（prove_a，707行）：rc=0、零警告；公理只有 propext/Classical.choice/Quot.sound。
- PeakReductions.lean（prove_c，~1040行）：rc=0、零警告；U1–U6/L1–L4 + ℚ 形式 + *_S 版本全过；公理同上。
- 组合层（tie 恒等式、CorU/CorL、U/L 精确等价、跨度/单调引理）已全部内核化。
- 下界墙链（knapsack\lean*）：LowerWall（L1+wallClosure）、L2Cong（mod3/mod5 死亡）、L2Sep（R≤log₂span）、LogStrip（L-conv + E+10≤√(2span)）、h1sharp\ResidualSharp（(2ℓ+L)²≤4span）、LowerWallSqrt2（√2 闭合 + InR2/AtMostTwoTallPeaks/FlatBound 命名假设）、SymV（C_q 律 ⟺ 模块层 + 前向桥 + InR2≤2000）、SymVReverse（反向桥 + 实际层 ⟺ + coversV_decidable，q≤a）——全 rc=0、标准三公理。
- 剩余形式化外：InR2 的 2000–20000 段（引擎认证）、MV almost-all 解析比较（解析侧）。
- 待办：传播定理（已判：逐轮必需）；H2.3 直攻。

## 四条长期路线（按此顺序回访）
① 组合充分条件：回文正偶 gap 序列的 S 极值/重排界；把纯组合不够的那句写成“真实 G(N) 额外满足的事实”（合金配方）。
② 单项化配料单：H2.1 扭转 level-1 和（q=2D+1）、H2.2 连续窗口相关（位移~log²N）、H2.3 S 波动 E_N≥−(4n/15+O(W))、H2.4 D(N)≤C log²N；逐条测主项/误差/相关（锚点 988.1、εmax 0.21–0.24），标 provable/false/open。
③ 反证式 ATG 双证书：假设越墙 ⇒ 构造张量/指数和 ⇒ 两条路径给同一几何量上下界 ⇒ 矛盾；大概率只能得到 almost-all 定理。
④ 模板证伪：合成满足 C1–C6/tie/反射/TV 但越墙的回文模板，检验“p 与 N−p 同素”能否排除；可无穷嵌入⇒证伪；全不可嵌入⇒可证障碍引理。

## 否决线（别绕回来）
- 任何结论若逐字等价于逐点 r(N) 渐近 = 回到同硬度 → 归档，不冒充进展。
- 不提交未验证证明；有限数值不算证明。

## 归档位置
F:\GoldBach\hpe_work\ 下：compute/ struct/ lit/ audit/ t5scan/ wild2/ newtool/ prove_a/ prove_b/ prove_c/ template/
FINAL_STATUS.md（旧版）；newtool/hpe-epsilon/hpe_notes.md、hpe_items.md（配料单）。
