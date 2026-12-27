# data/ — canonical data

Small, canonical, human-readable data files referenced by the campaign's headline claims.
Raw exhaustive scan dumps (> 1 MB) are **not** included; they are reproducible from the
scripts in `scripts/` and from the line directories in `lines/`.

| File | Source | Meaning |
|---|---|---|
| `census3_failures_full_census.txt` | `census3/failures_full_census.txt` | The canonical census-3 failure list: all 3271 even `N` that fail at least one round, every one `≤ 1,661,018`. Minimal `N0 = 1,661,020`. |
| `anchors/h23_anchors.rows.txt` | `h23scan/h23_anchors.rows.txt` | H2.3/H2.4 anchor rows (the 2²⁰ anchor window measurements). |
| `anchors/h23_anchors.viols.txt` | `h23scan/h23_anchors.viols.txt` | Anchor violations (empty / 0 violations). |
| `anchors/openalex_anchors.json` | `lit2/openalex_anchors.json` | Literature anchor records from OpenAlex. |
| `anchors/mvbridge_anchors.py` | `mvbridge/anchors.py` | MV-bridge anchor constants (the c·N/log²N comparison). |

## Census-3 headline (engine-certified)

- Even `N ∈ [32, 1e7]` exhaustively checked (clean C census + two independent programs +
  4,000,000 exhaustive certificates + byte-exact regression): **exactly 3271 failing N,
  all ≤ 1,661,018**.
- Minimal `N0 = 1,661,020`; zero failures in `[1,661,020, 1e7]`, probes clean to `1e8`.
- By first failing round `t = 0/1/2/3/4`: `118 / 255 / 1094 / 1785 / 19`.
- By type: lower 3175, upper 96, step-empty 0.

See `docs/FINAL_STATUS.md` §4.1 for the full statement and cross-checks.
