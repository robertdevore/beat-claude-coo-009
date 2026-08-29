# Muzzle benchmark reproduction

- [Observed] Muzzle commit: `75c2e1d20ed060b22df01c44d28221cd672a02fa`
- [Observed] Environment: macOS Darwin x86_64; Kujo 1.0.2; benchmark date 2026-08-29
- Method: run each local fixture directly as control, then run `muzzle run <name>`; compare returned bytes/lines while checking the retained full log and exit status.
- Exact harness command: `MUZZLE_BENCH_LINES=5000 MUZZLE_BENCH_ITERATIONS=3 <muzzle-repo>/scripts/benchmark.sh`

| Case | Control | Muzzle returned | Retained log / exit | Reduction |
|---|---|---|---|---:|
| Success | [Observed] 230,000 bytes / 5,000 lines | 352 bytes / 13 lines | 230,000 bytes; exit 0 | 99.85% |
| Failure | [Observed] 230,032 bytes / 5,001 lines | 513 bytes / 18 lines | full log; exit 7; fatal line retained | 99.78% |
| Lint-like | [Observed] 110,000 bytes / 2,500 lines | 336 bytes / 13 lines | full log; exit 0 | 99.69% |

The included `muzzle-benchmark/raw/` directory contains the three returned outputs and retained full logs; `muzzle-benchmark/fixtures/` contains the three source fixtures. These are [Observed] returned-byte measurements and qualify as Tier 4 before/after evidence. They are not token measurements; no dollar savings are claimed.
