# L-goldbach-hpe18v-peaks

**A Goldbach peak-dynamics reduction campaign record. Honest status: OPEN — no proof claimed.**

---
**一个哥德巴赫"峰动力学"归约战役的记录。诚实状态：开放（OPEN）——不声称任何证明。**

## What this is / 这是什么

This repository is the **campaign record** of `L-goldbach-hpe18v-peaks`: a long-running,
multi-agent computational/number-theory effort to prove (or find an unbounded failure
family for) the *frozen statement* — the peak-picking `step` operator applied to the full
antipodal Goldbach set `G(N)`. The campaign **did not prove the statement**. It *did*
machine-check the entire reduction chain, falsify a large menu of candidate routes, and
locate the single minimal missing input that every surviving line points to.

本仓库是 `L-goldbach-hpe18v-peaks` 战役的**记录**：一次长期的、多智能体的计算数论攻关，
目标是证明（或找到无界失败族）**冻结命题**——作用在哥德巴赫全反足集 `G(N)` 上的挑峰算子
`step`。本战役**没有证明该命题**。它做到的是：把整条归约链逐环机检、证伪一大批候选路线、
并把所有存活路线共同指向的那个**唯一最小缺失输入**精确定位出来。

> **⚠️ This is NOT a proof of Goldbach. 这不是哥德巴赫的证明。** The desk claim remains
> open. No submission was made. Read [STATUS.md](STATUS.md) before anything else.
> 桌题仍开放；未做任何提交。请先读 [STATUS.md](STATUS.md)。

## Repository layout / 仓库结构

| Path | Contents |
|---|---|
| `README.md` | This file |
| `STATUS.md` | One-page honest summary (claim open, two walls, N0, Beurling, M2, no-proof) |
| `PUSHING.md` | Step-by-step `git init / commit / push` instructions |
| `LICENSE` | Dual: MIT (code) + CC-BY-4.0 (text/reports/paper) |
| `CITATION.cff` | Citation metadata |
| `paper/` | Bilingual paper — `main_en.tex/.pdf` (EN), `main_cn.tex/.pdf` (CN) + `README.md` |
| `lean/` | All Lean kernel files grouped by source directory + `LEAN_INDEX.md` |
| `lines/` | One subdirectory per attack line (`REPORT.md` + local scripts/data) |
| `data/` | Canonical data — census3 failures file + anchors |
| `scripts/` | The exact-computation (certificate) scripts |
| `docs/` | `MISSION.md`, `FINAL_STATUS.md`, `NEWCOMER_AFTERNOON.md`, `RECORDS_NOTES.md`, `toolforge/DESIGN.md` |

## The one-paragraph status / 一段话状态

The frozen statement is equivalent to two walls — `n/5 ≤ m ≤ 2n/5` per round. The
**lower wall is formalized down to exactly three named inputs** (MV almost-all lower bound
`mv_rep_lower` + two structural gates), with everything else a Lean theorem. The
**upper wall is exactly level-2 gap-independence**, confirmed by a **21-line convergence**
and the Beurling classification (wall ⟺ level-2 gap independence). Exhaustive census gives
**N0 = 1,661,020** (3271 failing N, all ≤ 1,661,018; zero failures above, to 1e8). The
`toolforge/DESIGN.md` **M2-missing-module blueprint** pins the one missing component — an
order-sensitive sieve weight — as *the* level-2 statement itself. **No proof is claimed.**

冻结命题等价于两面墙——逐轮 `n/5 ≤ m ≤ 2n/5`。**下墙已形式化到恰好三个具名输入**
（MV 几乎处处下界 `mv_rep_lower` + 两个结构门），其余全为 Lean 定理。**上墙恰是 level-2
gap 独立**，由**二十一线收敛**与 Beurling 分类（墙 ⟺ level-2 gap 独立）确认。穷举普查给出
**N0 = 1,661,020**（3271 个失败 N 全 ≤ 1,661,018；其上至 1e8 零失败）。`toolforge/DESIGN.md`
的 **M2 缺失模块蓝图**把唯一缺失部件——序敏感筛权——钉死为 level-2 命题本身。**不声称任何证明。**

## Status markers used throughout / 全文状态标记

- `[kernel-checked]` — Lean 4.36.0 kernel, `rc=0`, zero warnings, axioms ⊆
  `{propext, Classical.choice, Quot.sound}` (+ declared named inputs), no `sorry`.
- `[engine-certified]` — deterministic exact computation / exhaustive / DP certificate /
  admissibility engine (0 violations or exact certificate).
- `[numerical]` — finite numerical measurement, **not a proof**.
- `[open]` — unproved hypothesis/theorem.

## Authors / 作者

- **Aralook233** (campaign lead, screen name). The campaign is a multi-agent effort;
  the lead steers and curates, the agents execute and audit. When citing, use
  `CITATION.cff`.

## License / 许可

Dual: **MIT** for code (Lean/Python/C/C#/PowerShell) + **CC-BY-4.0** for text
(reports/notes/paper). See [LICENSE](LICENSE).
