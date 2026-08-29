# Artifact access

No account, credentials, dependency installation, or external connection is required.

From the submission root:

```bash
cd artifact
python3 app.py
```

Open `http://127.0.0.1:8000`. The submission-local fixture is `evidence/fixture/review_queue_snapshot.csv`. Its upstream source is `challenges/ops-coo-009/fixtures/review_queue_snapshot.csv` in a checkout of `ericosiu/beat-claude` at commit `4b719e4501c8ff98fd3e641c46d3bffe34b9aaa5`; that upstream directory is not shipped here.

Regenerate both checked-in queue outputs from the submission-local fixture:

```bash
python3 tools/analyze_queue.py --json analysis/classified-queue.json --csv analysis/06-classified-queue.csv
```

Reproducing the official pre-screen requires a matching Beat Claude checkout:

```bash
python3 /path/to/beat-claude/scripts/validate_submission.py submission/ops-coo-009.md --strict
```
