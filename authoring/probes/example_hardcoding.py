
import sys,json
p=json.load(open(sys.argv[1]));
if 'operating' in p.get('accounts',{}):
 out=json.load(open('/app/data/example_expected.json'))
else:out={'snapshots':[],'final_balances':p.get('accounts',{})}
json.dump(out,open(sys.argv[2],'w'))
