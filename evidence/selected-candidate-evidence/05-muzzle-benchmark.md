# Muzzle benchmark

Every result below is **[Observed]** from a local experiment.

Environment: 2026-08-29 America/Detroit; macOS Darwin x86_64; Kujo `1.0.2`; Muzzle SHA `75c2e1d20ed060b22df01c44d28221cd672a02fa`. Three local Bash fixtures emitted 5,000 success lines, 5,000 failure lines plus a fatal line, and 2,500 lint-like lines. Control was direct captured workflow output; Muzzle was `muzzle run <name>`.

| Case | Control | Muzzle returned | Full log | Exit | Returned-byte reduction |
|---|---:|---:|---:|---:|---:|
| success, 5,000 lines | 230,000 B / 5,000 lines | 352 B / 13 lines | 230,000 B | 0 | **99.85%** |
| failure, 5,000 lines + fatal | 230,032 B / 5,001 lines | 513 B / 18 lines | 230,032 B | 7 | **99.78%** |
| lint-like, 2,500 lines | 110,000 B / 2,500 lines | 336 B / 13 lines | 110,000 B | 0 | **99.69%** |

The failure report preserved exit 7 and `FATAL: expected fixture failure`; all full logs were retrievable. Exact token reduction was not measured. The result supports: “Muzzle materially reduces default agent-facing output while retaining local logs and exit status.” It does not support a dollar-saving claim.

The repository harness `MUZZLE_BENCH_LINES=5000 MUZZLE_BENCH_ITERATIONS=3 .../muzzle/scripts/benchmark.sh` measured startup average 100 ms, 400,000-byte full log, 481-byte JSON summary, 22,659,072-byte peak RSS, and three concurrent runs in 676 ms. This is a local regression signal, not a portable guarantee.

Evidence tier: Tier 4 (measured before/after with a defined method and included raw source records).

Raw evidence: `evidence/selected-candidate-evidence/muzzle-benchmark/raw/`; fixtures: `evidence/selected-candidate-evidence/muzzle-benchmark/fixtures/`.
