# Fixture forensics

The parser in `tools/analyze_queue.py` reads all 18 rows, computes the SHA-256, assigns policy tiers, and records anomalies without mutating the fixture.

| Item | Finding | Required response |
|---|---|---|
| Q-01 | Unassigned customer-risk signal; claimed 60 pct decline | Verify account source, assign client owner, contact plan; pause until verified |
| Q-03 | Approval-required drafts with no owner | Assign content approver |
| Q-05/Q-12 | Repetitive competitive alerts | Merge stream; sample for actionability |
| Q-06 | 30-day stale promised follow-up; competitor signal | Human relationship review; close or re-engage deliberately |
| Q-08 | Auto-executed wrong-company outreach | Stop automation, remediate recipient, audit batch |
| Q-09 | Duplicate Q-01 | Deduplicate before action |
| Q-10 | Calendar not tied to priority | Hold until linked to a stated priority |
| Q-11 | Liability-term contract alert in general queue | Contract lead review; executive only if risk/terms exceed authority |
| Q-13 | Done status lacks CRM evidence | Reopen as unverified; delivery truth beats dashboard status |
| Q-14 | Churned client still receiving recommendations | Stop; update entity lifecycle and archive |
| Q-15 | Top-3 client executive signal | Sponsor/client lead response; preserve human judgment |
| Q-16 | Client performance figures from screenshot | Verify provenance and permission before publication |
| Q-17 | 9 of 14 records overlap Q-02 | Merge batch and suppress duplicate outreach |
| Q-18 | Candidate/client conflicts | Human review; do not send generic drafts |

Do not act at face value on Q-01's decline claim, Q-08's successful execution, Q-13's done status, Q-14's client identity, Q-16's performance figures, or Q-17's unique-record count. Each is a decision-relevant field whose evidence is incomplete, contradictory, stale, or duplicated.
