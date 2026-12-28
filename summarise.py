from pathlib import Path
import csv, collections, json
p=Path(__file__).parent
r=list(csv.DictReader((p/'supplementary/S2_assessment_register.csv').open()))
a=[x for x in r if x['unit_type']=='documentary question']
print(json.dumps(dict(total=len(r),documentary=len(a),constructed=len(r)-len(a),dispositions=collections.Counter(x['disposition'] for x in a),coverage=collections.Counter(x['coverage'] for x in a)),indent=2))
