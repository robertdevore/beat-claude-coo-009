# Decision log

| Decision | Alternative | Reason | Reversal trigger |
|---|---|---|---|
| Freeze unsafe external automation first | Review everything sequentially | Limits compounding harm | Validation proves controls and rollback |
| Evidence gates outrank dashboard status | Trust current tier/status | Q-13 demonstrates false closure | Source-of-truth audit passes |
| Merge Q-05/Q-12 and Q-02/Q-17 | Keep all workflows | Duplicate outputs consume attention | Distinct outcome data proves separation |
| KILL standalone editorial recommendation generator | Keep it | Q-10 is disconnected from approved priorities; regenerate only from priorities | A priority-linked workflow with a named owner replaces it |

New rows are policy-evaluated by normalized attributes, not identifiers: `tools/test_policy.py` covers X-01 through X-08, and `tools/test_false_green.py` covers the Green-to-Red recovery receipt.
| Sponsor sees Red only | Sponsor approves every exception | Protects scarce executive time | Red volume exceeds weekly capacity |
| Use stdlib local console | Build a platform | Reviewer needs inspectable proof quickly | Real integration requirements emerge |
