# Risk decision tree

The policy is attribute-driven, not item-ID-driven. Normalize each row into external action, customer impact, contract/legal impact, privacy/data impact, reputational impact, reversibility, evidence strength, identity validity, owner presence, approval requirement, contradiction, age, duplicate state, permission, material impact, strategic-account sensitivity, and internal-suppression status.

1. Contract/legal, strategic-account, reputational, contradictory-delivery, or irreversible high-impact/weak-evidence attributes produce Red.
2. External action with invalid identity or no accountable owner produces Red when material/reputational and Yellow otherwise; privacy/data risk is Red when material and Yellow otherwise.
3. Weak evidence, stale age, unresolved duplicate, missing accountable owner, or approval requirement produces Yellow.
4. A reversible, low-impact, identity-valid, evidence-backed allow-listed action produces Green.

Green has a coherent owner rule: per-item human ownership is required for external/business actions. Internal suppression, deduplication, or digest aggregation may be Green under the workflow owner and must still produce a receipt. This is why Q-05/Q-12 may remain Green while their current alert mechanism is merged.

False Green path: detect complaint, bounce, wrong entity, missing receipt, or post-action sample failure; stop the workflow, quarantine related outputs, reopen the item as Red, notify owner, remediate the recipient/client, record an incident receipt, and review the policy version before restart. The deterministic demonstration is `tools/false_green_demo.py`, producing `evidence/false-green-receipt.json` under policy version `attribute-driven v3`. Green never means “unreviewable.”
