# What breaks it

| Failure mode | Detection | Response | Owner |
|---|---|---|---|
| Bad or stale identity/entity data | Entity reconciliation and post-action sampling | Stop, quarantine affected output, correct identity, reopen Red if external harm occurred | Workflow owner + department lead |
| Missing CRM, delivery, or contract truth | Required receipt absent or source systems disagree | Block closure, reconcile source of truth, attach evidence | Accountable operator |
| Confidence miscalibration or harmful Green | Sampled outcome fails acceptance criteria | Freeze further actions, quarantine, escalate Red, remediate, issue incident receipt, review policy version | Technical partner + department lead |
| Duplicate detectors/rows | Stable entity key and canonical-item comparison | Suppress duplicate, link canonical item, measure detector precision | Workflow owner |
| Policy drift or rubber-stamped Yellow | Version/result replay and approval-quality audit | Roll back policy, retrain reviewers, tighten acceptance evidence | COO + technical partner |
| Red queue explosion or executive bypass | Red volume/age threshold and authority audit | Incident triage; delegate bounded authority without bypassing reserved decisions | COO + sponsor |
| Missing feedback or metric gaming | Receipt/outcome mismatch and sampled source review | Stop optimizing the proxy; restore outcome measure | COO + functional lead |

The console is a local synthetic demonstration, not a production integration or universal sandbox guarantee.
