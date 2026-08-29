# Ops COO 009

Brief version: 2026-07  
Fixture checksum: `2de9268f03c7764bc85d3447336ba211938a3b506933af4ea80844a4a3034c78`

## Written answer

### 1. First 48 Hours

[Assumed] In the first 48 hours, I would stop unsafe external sends and contract-changing actions, preserve the queue, and run the deterministic parser. My working order is Q-15, Q-11, Q-08, Q-13, Q-01, Q-09, Q-06, Q-14, Q-16, Q-18, Q-04, Q-03, Q-17, Q-10, Q-05, Q-12, Q-07, Q-02. This is an evidence-and-harm order, not an instruction to execute every item.

[Observed] I would not act at face value on Q-08’s successful send, Q-13’s Done status, Q-01’s decline claim, Q-14’s client identity, Q-16’s dashboard figures, or Q-17’s unique-record count. They require recipient/entity, CRM, account, provenance, permission, or deduplication checks. Within the first working block, I would assign owners to Q-15/Q-01, Q-11, Q-08, and Q-13; suppress Q-09/Q-17; and put Q-14/Q-16/Q-18 behind a human evidence gate. By the end of Day 1, each Yellow has an owner, next action, evidence requirement, and deadline. By Day 2, the sponsor sees only Red exceptions.

The sponsor session is for decisions, not status: priorities; risk appetite; authority boundaries for client, contract, pricing, hiring, and publication decisions; exceptional accounts; reserved decisions; and the first kill/merge decision. The output is a signed authority matrix and escalation SLA.

[Observed] Evidence: [`analysis/06-classified-queue.csv`](../analysis/06-classified-queue.csv).

### 2. Risk System

Green means allow-listed, reversible, low-impact work with valid identity, strong evidence, and a receipt; external/business actions also require accountable per-item ownership. Internal suppression, deduplication, and digest aggregation may run Green under a workflow owner. Yellow means an operator must resolve missing evidence, ownership, dependency, or priority before action. Red means pause and escalate to the accountable lead or sponsor for customer, contract, privacy, reputational, irreversible, contradictory, or materially uncertain decisions. High impact plus weak evidence is urgent investigation, not permission to act.

[Observed] Decision tree and all row classifications are in [`analysis/05-risk-decision-tree.md`](../analysis/05-risk-decision-tree.md) and the executable console in [`artifact/`](../artifact/). A false Green stops the workflow, quarantines related outputs, reopens the item as Red, notifies the owner, remediates the affected party, and records an incident receipt. Q-08 and Q-13 are dangerous states the policy catches; the actual Green → failure → freeze/quarantine → Red demonstration is DEMO-01 from `tools/false_green_demo.py`.

[Observed] Reproduction commands:
$ python3 tools/analyze_queue.py --json analysis/classified-queue.json --csv analysis/06-classified-queue.csv
$ python3 tools/test_policy.py
$ python3 tools/false_green_demo.py

### 3. Automation Portfolio

| Workflow | Decision | Reason / success measure |
|---|---|---|
| Search/content scan | IMPROVE | Tie recommendations to active client priorities; measure accepted recommendations with delivery receipts |
| Prospect sourcing | MERGE | Merge duplicate batches such as [Observed] Q-02/Q-17; validate company identity before any send |
| Content repurposing | IMPROVE | Named approver, rights/provenance check, and publish receipt |
| Deal/customer revival | KEEP | Useful only with owner, age SLA, and logged follow-up |
| Competitive monitoring | MERGE | Replace individual Q-05/Q-12-style alerts with one deduplicated digest |
| Customer-risk detector | KEEP | Hard human gate; escalation quality and closed-loop response matter more than alert volume |
| Editorial planning | KILL | Retire the standalone recommendation generator; regenerate only from approved priorities |
| Candidate/partner follow-up | KEEP | Human gate prevents generic or client-conflicted outreach such as Q-18 |

The portfolio scorecard is outcome, owner, evidence quality, false-positive rate, review time, and reversal cost. A workflow that creates attention without a closed-loop outcome is retired.

[Observed] Evidence: [`analysis/09-decision-log.md`](../analysis/09-decision-log.md) and `analysis/06-classified-queue.csv`.

### 4. Operating Edge

I build evidence-gated operating systems: contract the work, bound authority, execute, evaluate, retain receipts, and hand off. In a TeamUpdraft fixed cohort, [Observed] 37/42 cards were Done at the final checkpoint (88.1%); that is progression inside the operating record, not a causal uplift claim. The cadence made owners, blockers, dependencies, review stages, and next actions visible. Evidence: `evidence/selected-candidate-evidence/teamupdraft-sprint-reconstruction-sanitized.md` and `teamupdraft-cadence-evidence.md` (Tier 3).

My personal before/after example is Muzzle’s local benchmark. [Observed] A noisy success run went from 230,000 bytes/5,000 lines captured directly to 352 returned bytes/13 lines, while the full 230,000-byte log and exit status were retained: 99.85% fewer returned bytes. These are returned bytes, not measured tokens; no exact dollar savings are claimed. The same philosophy extends in my Agency Verified Fix Loop: contract, scoped execution, deterministic evaluation, receipts, and handoff, with [Observed] 34 stages passed, 1 expected pre-fix failure, 1 warning, and 0 failed. Evidence: `evidence/selected-candidate-evidence/muzzle-reproduction.md` and `muzzle-benchmark/raw/` (Tier 4); `agency-reproduction.md` and `agency/raw/` (Tier 3).

I validate recommendations outside my expertise by requiring a domain owner to define acceptance criteria, testing against independent source data, comparing a sample to known outcomes, and recording disagreement and rollback. When AI handles production, the COO/GM owns the portfolio, authority boundaries, unit economics, evidence quality, exception load, and closed-loop outcomes. AI can produce candidates and drafts; humans own intent, relationships, permissions, irreversible risk, and personnel judgment.

I am strongest at diagnosing ambiguity, prioritizing, and installing structure that makes follow-through visible. At TeamUpdraft I inherited a loose sprint rhythm; I changed it to a weekly shared state with small work, explicit owners, blockers, dependencies, review stages, and next actions. Resistance was handled by coaching and strengths-based delegation, then checking the next sprint record—not by adding meetings. Process stuck because the delivery record required the state it described: blocked work was surfaced early, dependencies were reviewed with product/design/QA/leadership, and completion needed evidence. Feedback that I overcommitted and delegated too little changed my working method: I now assign decision rights and checkpoints before work starts and use a technical partner to review the graph.

[Observed] Evidence: [`analysis/07-evidence-log.md`](../analysis/07-evidence-log.md), `evidence/selected-candidate-evidence/agency-eval-summary.json`, and `evidence/selected-candidate-evidence/muzzle-failure-returned.txt`.

## Operating artifact

[Observed] The no-login local console ingests the current fixture, exposes the policy, shows all 18 rows, highlights anomalies, and demonstrates false-Green handling. See [`artifact/README.md`](../artifact/README.md) and `evidence/selected-candidate-evidence/agency-eval-summary.json`.

$ python3 artifact/app.py

## Evidence log

[Observed] See [`analysis/07-evidence-log.md`](../analysis/07-evidence-log.md) and `evidence/fixture/review_queue_snapshot.csv` for claim-level labels, evidence tiers, paths, reproducibility, and limitations; the linked evidence files are the reviewable source record. The source-label check requires the upstream validator: `python3 /path/to/beat-claude/scripts/validate_submission.py submission/ops-coo-009.md --strict`.

## Number source labels

All material numbers use `[Observed]`, `[Benchmarked]`, `[Estimated]`, or `[Assumed]` labels. The queue count, checksum, Muzzle experiment, and Agency Loop run are [Observed] from the included records; the TeamUpdraft figures are [Observed] as stated above.

[Observed] Source file: `evidence/fixture/review_queue_snapshot.csv`.

## AI usage disclosure

I directed the objectives and evidence boundaries. ChatGPT reconstructed and independently reviewed supplied evidence; Codex performed repository inspection, implementation, testing, PDF rendering, and packaging. I personally reviewed and approved the final classifications, operating choices, wording, and cited evidence. See [`AI_USAGE.md`](../AI_USAGE.md).

## Failure handling / What breaks it

False identity matches, stale timestamps, missing delivery truth, excessive permissions, duplicate detectors, and uncalibrated confidence can break the system. Detect via source reconciliation, missing receipts, and post-action sampling; stop, quarantine, reopen Red, remediate, and log the incident. See [`WHAT_BREAKS.md`](../WHAT_BREAKS.md).

## What stays human

Client-risk interpretation, contract acceptance, publication permission, apologies/outreach, candidate/client conflicts, irreversible actions, and people decisions stay human. See [`WHAT_STAYS_HUMAN.md`](../WHAT_STAYS_HUMAN.md).

## Artifact access

From `artifact/`, run `python3 app.py`; open `http://127.0.0.1:8000`. No account or external service is required. See [`ARTIFACT_ACCESS.md`](../ARTIFACT_ACCESS.md).
