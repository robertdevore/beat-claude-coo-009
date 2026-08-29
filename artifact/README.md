# Operating artifact

From this directory run `python3 app.py`, then open `http://127.0.0.1:8000`. The console uses only the Python standard library and requires no account, credentials, dependency installation, or network access.

The console loads `../evidence/fixture/review_queue_snapshot.csv`. Regenerate both canonical outputs from the submission root:

```bash
python3 tools/analyze_queue.py --json analysis/classified-queue.json --csv analysis/06-classified-queue.csv
```

Run all checks from the submission root:

```bash
python3 -m unittest discover -s tools -p 'test_*.py' -v
```

Run the false-Green demonstration with `python3 ../tools/false_green_demo.py`. It writes `../evidence/false-green-receipt.json`, showing Green -> post-action mismatch -> frozen/quarantined -> Red -> owner notification -> remediation receipt and policy review. Q-08 and Q-13 motivate the control but are not the demonstration. The console exposes every row, anomaly, owner, evidence requirement, SLA, authority, and next action in Executive, Operator, Automation, and Exceptions views.
