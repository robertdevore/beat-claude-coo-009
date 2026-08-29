import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from analyze_queue import classify, normalize, operational_fields, priority_score
def row(i,summary,workflow='Internal digest',owner='workflow owner',status='open',age='1'):
    return {'item_id':i,'workflow':workflow,'created_days_ago':age,'owner':owner,'status':status,'summary':summary}
class PolicyTests(unittest.TestCase):
    def test_new_synthetic_rows(self):
        cases=[('X-01','clean internal aggregation','Internal digest','workflow owner','Green'),('X-02','duplicate internal alert for suppression','Competitive monitoring','workflow owner','Green'),('X-03','recommendation has weak screenshot evidence','Content repurposing','workflow owner','Yellow'),('X-04','work has a dependency and no owner','Internal digest','','Yellow'),('X-05','contract liability term changed','Internal digest','workflow owner','Red'),('X-06','top-3 client renewal risk','Internal digest','workflow owner','Red'),('X-07','outreach sent to wrong company name','Prospect sourcing','workflow owner','Red'),('X-08','irreversible high-impact action with weak evidence','Content repurposing','workflow owner','Red')]
        for i,s,w,o,e in cases:self.assertEqual(classify(row(i,s,w,o)),e,i)
    def test_same_attributes_same_result(self):self.assertEqual(classify(row('X-11','clean internal aggregation')),classify(row('X-99','clean internal aggregation')))
    def test_priority_is_attribute_driven(self):
        self.assertGreater(priority_score(row('X-1','top-3 client renewal risk')), priority_score(row('X-2','clean internal aggregation')))
        self.assertEqual(priority_score(row('X-1','duplicate internal alert for suppression','Competitive monitoring')), priority_score(row('X-2','duplicate internal alert for suppression','Competitive monitoring')))
    def test_required_fields_exist(self):self.assertTrue({'risk_tier','proposed_owner','sla_deadline','evidence_required','approval_authority','hold_suppress','escalation_path'} <= set(operational_fields(row('X','clean internal aggregation'),'Green',normalize(row('X','clean internal aggregation')))))
if __name__=='__main__':unittest.main()
