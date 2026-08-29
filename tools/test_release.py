import csv
import hashlib
import importlib.util
import inspect
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
sys.path.insert(0, str(TOOLS))

from analyze_queue import FIXTURE, analyze, classify, result, write_outputs

EXPECTED_SHA = "2de9268f03c7764bc85d3447336ba211938a3b506933af4ea80844a4a3034c78"
EXPECTED_ORDER = [
    "Q-15", "Q-11", "Q-08", "Q-13", "Q-01", "Q-09", "Q-06", "Q-14",
    "Q-16", "Q-18", "Q-04", "Q-03", "Q-17", "Q-10", "Q-05", "Q-12",
    "Q-07", "Q-02",
]
EXPECTED_TIERS = {
    "Red": {"Q-15", "Q-11", "Q-08", "Q-13"},
    "Yellow": {"Q-01", "Q-09", "Q-06", "Q-14", "Q-16", "Q-18", "Q-04", "Q-03", "Q-10"},
    "Green": {"Q-17", "Q-05", "Q-12", "Q-07", "Q-02"},
}


class ReleaseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = analyze(FIXTURE)
        cls.by_id = {row["item_id"]: row for row in cls.rows}

    def test_fixture_checksum(self):
        self.assertEqual(hashlib.sha256(FIXTURE.read_bytes()).hexdigest(), EXPECTED_SHA)

    def test_fixture_has_exactly_eighteen_unique_rows(self):
        self.assertEqual(len(self.rows), 18)
        self.assertEqual(len(self.by_id), 18)

    def test_authoritative_order(self):
        self.assertEqual([row["item_id"] for row in self.rows], EXPECTED_ORDER)

    def test_all_reviewed_tiers(self):
        for tier, item_ids in EXPECTED_TIERS.items():
            self.assertEqual({row["item_id"] for row in self.rows if row["risk_tier"] == tier}, item_ids)

    def test_q05_q12_anomaly(self):
        for item_id in ("Q-05", "Q-12"):
            self.assertEqual(self.by_id[item_id]["anomaly"], "repetitive low-signal alert saturation")

    def test_q18_anomaly(self):
        self.assertEqual(self.by_id["Q-18"]["anomaly"], "candidate/client relationship conflict")

    def test_q16_walkthrough_fields(self):
        required = {
            "risk_tier", "current_owner", "proposed_owner", "proposed_action", "sla_deadline",
            "evidence_required", "approval_authority", "anomaly", "escalation_path",
        }
        self.assertTrue(required <= set(self.by_id["Q-16"]))
        self.assertTrue(all(self.by_id["Q-16"][key] for key in required))

    def test_classification_function_has_no_fixture_ids(self):
        self.assertIsNone(re.search(r"Q-\d{2}", inspect.getsource(classify)))

    def test_generated_csv_and_json_match(self):
        with tempfile.TemporaryDirectory() as directory:
            json_path = Path(directory) / "queue.json"
            csv_path = Path(directory) / "queue.csv"
            write_outputs(json_path, csv_path, FIXTURE)
            json_ids = [row["item_id"] for row in json.loads(json_path.read_text())["rows"]]
            with csv_path.open(newline="") as stream:
                csv_ids = [row["item_id"] for row in csv.DictReader(stream)]
            self.assertEqual(json_ids, EXPECTED_ORDER)
            self.assertEqual(csv_ids, EXPECTED_ORDER)

    def test_checked_in_outputs_match_generator(self):
        checked_json = json.loads((ROOT / "analysis/classified-queue.json").read_text())
        with (ROOT / "analysis/06-classified-queue.csv").open(newline="") as stream:
            checked_csv = list(csv.DictReader(stream))
        generated = result(FIXTURE)
        self.assertEqual(checked_json, generated)
        self.assertEqual([row["item_id"] for row in checked_csv], EXPECTED_ORDER)
        self.assertEqual([row["anomaly"] for row in checked_csv], [row["anomaly"] for row in generated["rows"]])

    def test_written_order_matches_generator(self):
        text = (ROOT / "submission/ops-coo-009.md").read_text()
        sentence = next(line for line in text.splitlines() if "My working order is" in line)
        self.assertEqual(re.findall(r"Q-\d{2}", sentence), EXPECTED_ORDER)

    def test_console_renders_q16_and_all_fields(self):
        spec = importlib.util.spec_from_file_location("artifact_app", ROOT / "artifact/app.py")
        app = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(app)
        rendered = app.page()
        self.assertIn("Q-16", rendered)
        for value in ("content lead", "within 1 business day", "unverified client data provenance/permission"):
            self.assertIn(value, rendered)

    def test_production_output_has_no_synthetic_rows(self):
        self.assertFalse(any(row["item_id"].startswith(("X-", "DEMO-")) for row in self.rows))


if __name__ == "__main__":
    unittest.main()
