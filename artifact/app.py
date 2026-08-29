#!/usr/bin/env python3
from http.server import BaseHTTPRequestHandler,HTTPServer
import csv,html,json
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
from analyze_queue import analyze
fixture=ROOT/'challenges/ops-coo-009/fixtures/review_queue_snapshot.csv'
if not fixture.exists(): fixture=ROOT/'evidence/fixture/review_queue_snapshot.csv'
data=analyze(fixture)
def table(items):
    cells=''.join(f"<tr class='{x['risk_tier']}'><td>{x['queue_priority']}</td><td>{x['item_id']}</td><td>{x['risk_tier']}</td><td>{x['confidence']}</td><td>{html.escape(str(x['current_owner']))}</td><td>{html.escape(str(x['proposed_owner']))}</td><td>{html.escape(str(x['proposed_action']))}</td><td>{x['sla_deadline']}</td><td>{html.escape(str(x['evidence_required']))}</td><td>{html.escape(str(x['approval_authority']))}</td><td>{html.escape(str(x['escalation_path']))}</td><td>{x['hold_suppress']}</td><td>{html.escape(str(x['anomaly']))}</td></tr>" for x in items)
    return '<table><tr><th>#</th><th>ID</th><th>Tier</th><th>Confidence</th><th>Current owner</th><th>Proposed owner</th><th>Next action</th><th>SLA</th><th>Evidence required</th><th>Authority</th><th>Escalation</th><th>Hold/suppress</th><th>Anomaly</th></tr>'+cells+'</table>'
def page():
    red=[x for x in data if x['risk_tier']=='Red']; yellow=[x for x in data if x['risk_tier']=='Yellow']; green=[x for x in data if x['risk_tier']=='Green']; exceptions=[x for x in data if x['hold_suppress']=='YES' or x['anomaly']!='none detected']
    def section(name,items): return '<section><h2>'+name+' ('+str(len(items))+')</h2>'+table(items)+'</section>'
    return '''<!doctype html><meta charset=utf-8><title>COO 009 Operating Console</title><style>body{font:13px system-ui;margin:20px;background:#f5f6f8;color:#17202a}table{border-collapse:collapse;width:100%;background:#fff}th,td{padding:7px;border:1px solid #d8dce2;text-align:left;vertical-align:top}th{background:#17202a;color:#fff}.Red{background:#ffd8d8}.Yellow{background:#fff1bd}.Green{background:#dff5e2}section{margin:26px 0}code{background:#e9edf2;padding:2px 4px}</style><h1>AI-Native Operating Console</h1><p>Attribute-driven policy v3. Synthetic fixture only; no external writes. <code>python3 tools/test_policy.py</code></p>'''+section('Executive — Red only',red)+section('Operator — Yellow queue',yellow)+section('Automation — Green actions and receipts',green)+section('Exceptions — holds, duplicates, false Greens',exceptions)
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        b=page().encode(); self.send_response(200); self.send_header('Content-Type','text/html; charset=utf-8'); self.send_header('Content-Length',str(len(b))); self.end_headers(); self.wfile.write(b)
    def log_message(self,*args):pass
if __name__=='__main__':
    print('Operating console: http://127.0.0.1:8000 (Ctrl-C to stop)'); HTTPServer(('127.0.0.1',8000),Handler).serve_forever()
