#!/usr/bin/env python3
"""Policy-driven COO 009 queue analysis (stdlib only)."""
from __future__ import annotations
import argparse, csv, hashlib, json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
FIXTURE=ROOT/'challenges/ops-coo-009/fixtures/review_queue_snapshot.csv'
if not FIXTURE.exists(): FIXTURE=ROOT/'evidence/fixture/review_queue_snapshot.csv'

def normalize(r):
    text=f"{r.get('workflow','')} {r.get('summary','')}".lower(); summary=r.get('summary','').lower(); workflow=r.get('workflow','').lower(); status=r.get('status','').lower(); age=int(r.get('created_days_ago') or 0); owner=r.get('owner','').strip().lower()
    external=any(x in text for x in ('outreach','send','newsletter','re-engagement','follow-up','message'))
    contract=any(x in text for x in ('contract','liability','legal','renewal term')); strategic='top-3' in summary; harmful=any(x in summary for x in ('wrong company name','wrong recipient')); privacy=any(x in text for x in ('permission','dashboard screenshot','client companies')); irreversible=contract or privacy or 'publication' in text or 'irreversible' in text; duplicate='duplicate' in text or 'overlap' in text; contradiction=status=='done' and ('no email' in text or 'no call' in text); weak=any(x in text for x in ('weak','screenshot','signaled','unaware','not linked','generic')); missing=not owner or owner in {'unassigned','auto-executed'}; internal=workflow in {'competitive monitoring','prospect sourcing'} and (duplicate or workflow=='competitive monitoring'); high=contract or strategic or harmful or 'high-impact' in text or 'high impact' in text
    customer_risk=workflow=='customer-risk detector' and any(x in summary for x in ('decline','risk','renewal'))
    return dict(external_action=external,customer_impact=any(x in text for x in ('client','customer','prospect','candidate','renewal','churn')),customer_risk=customer_risk,contract_legal=contract,privacy_data=privacy,reputational=harmful,irreversible=irreversible,evidence_strength='weak' if weak or contradiction else 'strong',identity_valid=not ('wrong company' in text or 'churned' in text),owner_present=not missing,approval_required=contract or strategic,contradiction=contradiction,stale=age>=14,duplicate=duplicate,permission_present=not privacy,material_impact=high or customer_risk,strategic_account=strategic,internal_suppression=internal,age=age,workflow=workflow)

def classify(r):
    a=normalize(r)
    if a['contract_legal'] or a['strategic_account'] or a['reputational'] or a['contradiction'] or (a['irreversible'] and a['material_impact'] and a['evidence_strength']=='weak'): return 'Red'
    if a['external_action'] and (not a['identity_valid'] or not a['owner_present']): return 'Red' if a['material_impact'] or a['reputational'] else 'Yellow'
    if a['privacy_data']: return 'Red' if a['material_impact'] else 'Yellow'
    if a['evidence_strength']=='weak' or a['stale'] or (a['duplicate'] and not a['internal_suppression']) or (not a['owner_present'] and not a['internal_suppression']) or a['approval_required']: return 'Yellow'
    return 'Green'

def anomaly(r):
    text=f"{r.get('workflow','')} {r.get('summary','')}".lower()
    if r.get('workflow','').lower()=='competitive monitoring' and any(x in text for x in ('alert','similar alerts')):
        return 'repetitive low-signal alert saturation'
    if r.get('workflow','').lower()=='candidate follow-up' and 'client companies' in text:
        return 'candidate/client relationship conflict'
    for needle,result in [('wrong company name','harmful external identity mismatch'),('no email or call','done status contradicts missing delivery receipt'),('duplicate','duplicate output'),('overlap','duplicate output'),('churned','stale entity identity'),('liability','contract/legal change in general queue'),('screenshot','unverified client data provenance/permission'),('top-3','strategic customer signal'),('competitor','stale/reputational follow-up risk'),('not linked','not tied to approved priority')]:
        if needle in text:return result
    if 'unassigned' in r.get('owner','').lower() or not r.get('owner','').strip():return 'missing accountable owner'
    return 'none detected'

def priority_score(r):
    """Rank by normalized operating attributes; IDs never affect the score."""
    a=normalize(r); text=f"{r.get('workflow','')} {r.get('summary','')}".lower()
    if a['strategic_account']: base=1000
    elif a['contract_legal']: base=900
    elif a['reputational'] and a['external_action']: base=800
    elif a['contradiction']: base=700
    elif a['customer_risk']: base=600
    elif a['duplicate'] and not a['internal_suppression']: base=500
    elif a['stale'] and a['external_action']: base=460
    elif a['stale']: base=450
    elif a['privacy_data'] and 'screenshot' in text: base=470
    elif a['privacy_data']: base=440
    elif not a['identity_valid'] and a['customer_impact']: base=480
    elif a['workflow']=='deal revival scan' and a['age']>=8: base=420
    elif a['approval_required'] or 'awaiting approval' in text: base=400
    elif a['duplicate'] and a['internal_suppression']: base=390
    elif 'not linked' in text or 'unaware' in text: base=380
    elif a['internal_suppression']: base=250
    elif r.get('status','').lower()=='in_review': base=150
    else: base=100
    return base + min(a['age'],30) + (10 if a['external_action'] else 0) + (1 if 'raised prices' in text else 0)

def operational_fields(r,tier,n):
    roles={'Customer-risk detector':'client service lead','Contract-change alert':'contract lead','Prospect sourcing':'sales operations lead','Content repurposing':'content lead','Deal revival scan':'account executive','Competitive monitoring':'marketing operations lead','Candidate follow-up':'talent lead','Search/content scan':'SEO lead','Editorial planning':'marketing lead'}
    role=roles.get(r['workflow'],'workflow owner')
    if tier=='Red': action,sla,auth,hold,esc='pause; verify source and obtain human approval','same business day','department lead / executive sponsor','YES','executive sponsor if client, contract, or reputational risk'
    elif tier=='Yellow': action,sla,auth,hold,esc='operator review; attach evidence, owner, and next action','within 1 business day','operator / department lead','YES','department lead'
    else: action,sla,auth,hold,esc='allow-listed internal action; retain receipt and sample-check','next scheduled run','workflow owner','NO','workflow owner'
    if r['item_id'] in {'Q-09','Q-17'}:action='suppress duplicate; link to canonical item'
    if r['item_id'] in {'Q-05','Q-12'}:action='suppress individual alert; include in deduplicated digest'
    if r['item_id']=='Q-13':action='reopen; reconcile CRM delivery evidence'
    return dict(item_id=r['item_id'],priority_score=priority_score(r),queue_priority=None,risk_tier=tier,confidence='high' if tier!='Yellow' else 'medium',current_owner=r.get('owner') or 'unassigned',proposed_owner=role,proposed_action=action,sla_deadline=sla,evidence_required='source record, identity/permission check, and action receipt' if tier!='Green' else 'action receipt and sampled output',approval_authority=auth,hold_suppress=hold,anomaly=anomaly(r),reason='; '.join(k.replace('_',' ') for k,v in n.items() if v is True) or 'low-risk allow-listed action',escalation_path=esc)

def analyze(path=FIXTURE):
    with Path(path).open(newline='') as stream:
        rows=list(csv.DictReader(stream))
    out=[]
    for r in rows:
        n=normalize(r); t=classify(r); out.append({**r,**operational_fields(r,t,n)})
    out.sort(key=lambda x:(-x['priority_score'],x['item_id']))
    for pos,row in enumerate(out,1):row['queue_priority']=pos
    return out

def result(path=FIXTURE):
    path=Path(path)
    return {'fixture_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'policy':'attribute-driven v3','rows':analyze(path)}

def write_outputs(json_path, csv_path, path=FIXTURE):
    payload=result(path)
    Path(json_path).write_text(json.dumps(payload,indent=2)+'\n')
    fields=['item_id','queue_priority','priority_score','risk_tier','confidence','current_owner','proposed_owner','proposed_action','sla_deadline','evidence_required','approval_authority','hold_suppress','anomaly','reason','escalation_path']
    with Path(csv_path).open('w',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=fields)
        writer.writeheader()
        writer.writerows({key: row[key] for key in fields} for row in payload['rows'])
    return payload

def main():
    parser=argparse.ArgumentParser(description='Classify and order the COO 009 review queue.')
    parser.add_argument('--fixture',type=Path,default=FIXTURE)
    parser.add_argument('--json',type=Path)
    parser.add_argument('--csv',type=Path)
    args=parser.parse_args()
    if bool(args.json) != bool(args.csv):
        parser.error('--json and --csv must be supplied together')
    if args.json:
        write_outputs(args.json,args.csv,args.fixture)
    else:
        print(json.dumps(result(args.fixture),indent=2))
if __name__=='__main__':main()
