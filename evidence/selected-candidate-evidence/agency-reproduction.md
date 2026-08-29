# Agency Verified Fix Loop evidence and reproduction

- Workflow commit: `5cb48b5c2b0a47a3406d0fd9542acdc4da4f1370`
- Run ID: `2026-08-29-deterministic-fixture-northstar-mobile-promo-drawer-fix-001`
- Exact command: `PORT=0 bash scripts/run-loop.sh`
- Scope: deterministic local PHP/JS/CSS fixture; scripted fix; no live provider/client workload.

The included `raw/` records contain the run summary, stage logs, Eval summary, RunLedger record, Lens report, ShipCheck gate, PatchBrief handoff, and client handoff. Result: [Observed] 34 passing stages, 1 expected pre-fix failure, 1 warning, and 0 failed; Eval passed 6/6 checks. This supports an inspectable local workflow demonstration, not a production or client-impact claim.
