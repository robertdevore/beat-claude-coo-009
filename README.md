# COO 009 final submission packet

Start with `SUBMISSION_MANIFEST.md`. Upload `submission/ops-coo-009.pdf` as the written answer and publish/link this repository as the operating artifact and evidence packet. The Markdown source is `submission/ops-coo-009.md`.

The artifact is dependency-free. From `artifact/`, run `python3 app.py` and open `http://127.0.0.1:8000`. The exact fixture is `evidence/fixture/review_queue_snapshot.csv`; its SHA-256 and public source state are recorded in `analysis/00-challenge-snapshot.md`.

Run the included checks:

```bash
python3 -m unittest discover -s tools -p 'test_*.py' -v
```

No license grant is included. Choose a license before public reuse beyond review access.
