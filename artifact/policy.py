from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
from analyze_queue import classify, normalize, operational_fields
def policy(row):
    n=normalize(row); tier=classify(row)
    return operational_fields(row,tier,n)
