import json, unittest
from pathlib import Path
from false_green_demo import run
class FalseGreenTests(unittest.TestCase):
    def test_recovery_receipt(self):
        r=run()
        self.assertEqual(r['initial_tier'],'Green'); self.assertEqual(r['result'],'Red'); self.assertEqual(r['workflow_state'],'frozen'); self.assertEqual(r['quarantine'],'related output batch quarantined'); self.assertTrue(r['incident_receipt'])
        self.assertEqual(json.loads((Path(__file__).resolve().parents[1]/'evidence/false-green-receipt.json').read_text())['policy_version'],'attribute-driven v3')
        self.assertTrue(r['policy_review'])
if __name__=='__main__':unittest.main()
