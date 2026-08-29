#!/usr/bin/env python3
"""Deterministic false-Green recovery; synthetic demonstration, not production."""
import json
from pathlib import Path
RECEIPT=Path(__file__).resolve().parents[1]/'evidence/false-green-receipt.json'
def run():
    receipt={'demo':'synthetic false-Green recovery','policy_version':'attribute-driven v3','item_id':'DEMO-01','initial_tier':'Green','candidate_action':'send approved draft','post_action_check':'recipient company mismatch','result':'Red','workflow_state':'frozen','quarantine':'related output batch quarantined','owner_assigned':'sales operations lead','notification':'owner notified','remediation':'correct recipient and issue apology after human approval','incident_receipt':'FG-20260829-001','policy_review':'review v3 identity controls before restart','review_required':'human review before restart'}
    RECEIPT.write_text(json.dumps(receipt,indent=2)+'\n'); return receipt
if __name__=='__main__': print(json.dumps(run(),indent=2))
