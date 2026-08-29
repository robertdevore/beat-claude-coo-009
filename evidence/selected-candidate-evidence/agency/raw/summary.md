# Agency Verified Fix Loop Run

- Run timestamp: 20260829T050034Z
- Demo root: /Users/robertdevore/2026/Kujolang/kujo-repos/kujo-workflows/agency-verified-fix-loop
- Project worktree: /Users/robertdevore/2026/Kujolang/kujo-repos/kujo-workflows/agency-verified-fix-loop/.work/20260829T050034Z/northstar-storefront
- Artifact root: /Users/robertdevore/2026/Kujolang/kujo-repos/kujo-workflows/agency-verified-fix-loop/.runs/20260829T050034Z
- Port: 53817

## Stage Results

| Stage | Status | Exit | Log |
|---|---:|---:|---|
| `preflight-kujo` | pass | 0 | `logs/preflight-kujo.log` |
| `preflight-php` | pass | 0 | `logs/preflight-php.log` |
| `preflight-node` | pass | 0 | `logs/preflight-node.log` |
| `preflight-lens` | pass | 0 | `logs/preflight-lens.log` |
| `prepare-project` | pass | 0 | `logs/prepare-project.log` |
| `render-templates` | pass | 0 | `summary.md` |
| `spec-validate` | pass | 0 | `logs/spec-validate.log` |
| `spec-render` | pass | 0 | `logs/spec-render.log` |
| `spec-export-agent-context` | pass | 0 | `logs/spec-export-agent-context.log` |
| `spec-export-eval` | pass | 0 | `logs/spec-export-eval.log` |
| `scout` | pass | 0 | `logs/scout.log` |
| `scent` | pass | 0 | `logs/scent.log` |
| `prepare-static-agent-pack` | pass | 0 | `logs/prepare-static-agent-pack.log` |
| `packwrite-live-dry-run` | warn | 0 | `summary.md` |
| `runledger-start` | pass | 0 | `logs/runledger-start.log` |
| `php-server` | pass | 0 | `logs/php-server.log` |
| `lens-pre-fix-expected-failure` | expected-fail | 1 | `logs/lens-pre-fix-expected-failure.log` |
| `casefile-pre-fix-lens` | pass | 0 | `logs/casefile-pre-fix-lens.log` |
| `apply-deterministic-fix` | pass | 0 | `logs/apply-deterministic-fix.log` |
| `eval` | pass | 0 | `logs/eval.log` |
| `eval-verify-manifest` | pass | 0 | `logs/eval-verify-manifest.log` |
| `lens-check` | pass | 0 | `logs/lens-check.log` |
| `lens-inspect` | pass | 0 | `logs/lens-inspect.log` |
| `lens-proof` | pass | 0 | `logs/lens-proof.log` |
| `patchbrief-summary` | pass | 0 | `logs/patchbrief-summary.log` |
| `patchbrief-tests` | pass | 0 | `logs/patchbrief-tests.log` |
| `patchbrief-handoff` | pass | 0 | `logs/patchbrief-handoff.log` |
| `changebucket-report` | pass | 0 | `logs/changebucket-report.log` |
| `changebucket-check` | pass | 0 | `logs/changebucket-check.log` |
| `shipcheck-scan` | pass | 0 | `logs/shipcheck-scan.log` |
| `shipcheck-gate` | pass | 0 | `logs/shipcheck-gate.log` |
| `runledger-usage` | pass | 0 | `logs/runledger-usage.log` |
| `runledger-cost` | pass | 0 | `logs/runledger-cost.log` |
| `runledger-finish` | pass | 0 | `logs/runledger-finish.log` |
| `runledger-report` | pass | 0 | `logs/runledger-report.log` |
| `client-handoff` | pass | 0 | `summary.md` |

## Totals

- Passed stages: 34
- Expected failing stages: 1
- Warning stages: 1
- Failed stages: 0

## Important Paths

- Worktree: `/Users/robertdevore/2026/Kujolang/kujo-repos/kujo-workflows/agency-verified-fix-loop/.work/20260829T050034Z/northstar-storefront`
- Run artifacts: `/Users/robertdevore/2026/Kujolang/kujo-repos/kujo-workflows/agency-verified-fix-loop/.runs/20260829T050034Z`
- Client handoff: `/Users/robertdevore/2026/Kujolang/kujo-repos/kujo-workflows/agency-verified-fix-loop/.runs/20260829T050034Z/client/CLIENT_HANDOFF.md`
- Lens proof: `/Users/robertdevore/2026/Kujolang/kujo-repos/kujo-workflows/agency-verified-fix-loop/.runs/20260829T050034Z/lens/proof/walkthrough.html`
- RunLedger ID: `2026-08-29-deterministic-fixture-northstar-mobile-promo-drawer-fix-001`

