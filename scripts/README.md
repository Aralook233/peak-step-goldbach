# scripts/ — exact-computation (certificate) scripts

This directory holds the **canonical, deterministic exact-computation scripts** behind the
`[engine-certified]` claims. Each is the authoritative entry point for a certificate; the
full line-level source (including these files in their original locations) lives under
`lines/<line>/`.

All of these compute with exact integer / `fractions.Fraction` arithmetic or exhaustive
search — no floating-point "proof" is claimed anywhere. Where a script relies on a large
raw dump, the dump is reproduced by re-running the script, not shipped in this repo.

| Script | Line | Produces / verifies |
|---|---|---|
| `census.c` | census3 | The canonical clean C census of failing `N` (compiles to `census.exe` locally). |
| `route1_verify.py`, `route1_verify2.py` | route1 | Per-term recheck of the desk equivalence (59,969 even N, 0 violations). |
| `reconcile.py`, `reconcile2.py`, `reconcile3.py`, `final_data.py` | route1 | Cross-convention reconciliation of the failure census. |
| `verify_brute.py` | prove_a | Brute-force check of the PeakReduce theorems (349,525 + 87,381 + 500k cases, 0 violations). |
| `verify_reductions_exhaustive.py` | prove_c | Exhaustive check of the U/L exact reductions (524,593 instances, 0 violations). |
| `verify_reductions.py`, `largeN_spotcheck.py` | prove_b | Reduction verification + large-N spot checks. |
| `scan_iter.py`, `probe_large.py` | struct | Exhaustive failure scan ≤ 2e5 and large-N probes. |
| `sifted_30030.py`, `sifted_30030_all.py` | struct | Sifted (mod 30030) class scans. |
| `t5scan.cs` | t5scan | T=5 / T=6 window scanner (≈ 5.05M / 413k examples, 0 failures). |
| `realize.cs`, `enumerate_templates.py`, `gen_templates.py` | scan2 | Template realization search over even N ≤ 2³¹−2. |
| `census.py`, `full_anchor.py`, `crosscheck.py` | waiter | Independent census re-derivation + anchors + cross-checks. |
| `eulerian_census.py`, `cyclic_sifted.py`, `structural.py`, `adversarial.py`, `census_buckets.py` | wild2 | Eulerian-law census, cyclic sifted classes, structural & adversarial scans. |
| `run_experiments.py`, `cnf_attack.py`, `smt_attack.py`, `verify.py`, `unsat_cert.py` | sat | SAT/SMT solver campaigns + UNSAT certificates. |
| `core.py`, `sweep.py`, `frontier2.py`, `library.py` | template | Template synthesis / frontier sweep / library (exact local-admissibility engine). |
| `verify_final.py`, `verify_runcost.py`, `verify_selberg.py`, `verify_split.py` | u24 | Upper-wall Selberg bound + run-cost verification. |
| `_reverify_master.ps1` | (top-level) | Master re-verification driver (Lean recompile + engine re-run). |

> Note: exact-computation scripts also live inside many `lines/<line>/` directories (e.g.
> `padic`, `contract`, `lsr`, `level3`, `positive`, `knapsack`); they are preserved there in
> their original context. The set here is the curated entry-point index, not an exhaustive
> duplicate.
