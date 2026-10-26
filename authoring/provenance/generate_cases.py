from pathlib import Path
import json, importlib.util, random, itertools
root=Path(__file__).resolve().parents[2]

def load(name,path):
 s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
ref=load('duplex_ref',root/'solution/reference_duplex.py')
ind=load('duplex_independent',root/'tests/checker.py')

def put(id,gen,src,dst,amount):return {'kind':'put','id':id,'gen':gen,'from':src,'to':dst,'amount':amount}
def void(id,gen):return {'kind':'void','id':id,'gen':gen}
def fence(need):return {'kind':'fence','need':need}

def case(seed,extras):
 rng=random.Random(seed)
 accounts={name:rng.randrange(-200,500) for name in ['a','b','c','d','e']}
 a=[put('base',0,'a','b',5), fence(4), put('lost',0,'b','c',4), fence(7),
    put('late',1,'a','c',1),put('base',2,'b','a',5),put('revision',2,'a','b',11),
    put('revision',1,'a','b',8),put('voided',0,'a','c',3),void('voided',0),
    put('conflict',3,'b','c',13),put('dup',0,'c','a',2),put('dup',0,'c','a',2)]
 b=[put('base',0,'a','b',5), fence(5), put('lost',0,'b','c',4), fence(6),
    put('late',1,'a','c',1),put('base',2,'b','a',5),put('revision',2,'a','b',11),
    put('revision',1,'a','b',8),put('voided',0,'a','c',3),put('voided',0,'a','c',3),
    put('conflict',3,'b','a',13),put('dup',0,'c','a',2),put('dup',0,'c','a',2)]
 names=[f'txn_{j:03d}' for j in range(max(4,extras//3+1))]
 for j in range(extras):
  lane=(a,b)[rng.randrange(2)]
  chosen=rng.choice(names);gen=rng.randrange(4);op=rng.randrange(10)
  if op==0:lane.append(void(chosen,gen))
  elif op==1:lane.append(fence(-1))
  else:
   src,dst=rng.sample(list(accounts),2)
   lane.append(put(chosen,gen,src,dst,rng.randrange(1,1500)))
  # Occasionally paired puts, then a late older generation on only one lane.
  if op in (2,3) and rng.random()<.38:
   other=b if lane is a else a
   other.append(dict(lane[-1]))
 # Fill fence needs after both lengths known. Leave base initial mutual-fence cascade intact.
 for lane,other in ((a,b),(b,a)):
  for row in lane[13:]:
   if row['kind']=='fence':
    row['need']=rng.choice([0,len(other),rng.randrange(len(other)+1)])
 cuts=[[0,0],[1,1],[5,5],[13,13],[len(a),len(b)],
       [len(a),rng.randrange(len(b)+1)],[rng.randrange(len(a)+1),len(b)],
       [len(a),len(b)],[10,10],[2,2],[13,13]]
 for _ in range(6+extras//8):cuts.append([rng.randrange(len(a)+1),rng.randrange(len(b)+1)])
 rng.shuffle(cuts)
 return {'accounts':accounts,'lanes':{'left':a,'right':b},'cuts':cuts}

cases=root/'tests/cases';goldens=root/'tests/goldens';cases.mkdir(exist_ok=True,parents=True);goldens.mkdir(exist_ok=True,parents=True)
extras=[0,1,2,3,5,8,10,14,18,23,28,35,45,60,75,92,114,140,180,280]
for i,n in enumerate(extras):
 x=case(seed=118001+31*i, extras=n)
 got=ref.recover(x); expect=ind.expected(x)
 assert got==expect,(i,got,expect)
 (cases/f'case_{i:02d}.json').write_text(json.dumps(x,sort_keys=True,separators=(',',':'))+'\n')
 (goldens/f'case_{i:02d}.json').write_text(json.dumps(expect,sort_keys=True,separators=(',',':'))+'\n')
# Public example deliberately omits the interacting test corpus.
example={'accounts':{'operating':100,'reserve':-3,'fees':0},
 'lanes':{'left':[put('rent',0,'operating','reserve',15),put('rent',1,'operating','fees',3),void('rent',1),put('water',0,'reserve','fees',7)],
          'right':[put('rent',0,'operating','reserve',15),put('rent',1,'operating','fees',3),put('water',0,'reserve','fees',7)]},
 'cuts':[[0,0],[1,1],[2,2],[3,2],[4,3]]}
(root/'environment/app/data').mkdir(parents=True,exist_ok=True)
(root/'environment/app/data/example.json').write_text(json.dumps(example,sort_keys=True,indent=2)+'\n')
(root/'environment/app/data/example_expected.json').write_text(json.dumps(ref.recover(example),sort_keys=True,indent=2)+'\n')
# Differential check against structurally independent brute force stable-pair enumeration.
rng=random.Random(982377)
tested=0
for _ in range(1000):
 n=rng.randrange(8);m=rng.randrange(8)
 a=[rng.choice([put('x',rng.randrange(3),'a','b',3),void('x',rng.randrange(3)),fence(rng.randrange(m+1))]) for _ in range(n)]
 b=[rng.choice([put('x',rng.randrange(3),'a','b',3),void('x',rng.randrange(3)),fence(rng.randrange(n+1))]) for _ in range(m)]
 cut=[rng.randrange(n+1),rng.randrange(m+1)]
 p={'accounts':{'a':7,'b':2},'lanes':{'left':a,'right':b},'cuts':[cut]}
 expected=ind.expected(p)
 actual=ref.recover(p)
 if expected!=actual:raise AssertionError((p,expected,actual))
 feasible=[]
 for x in range(cut[0]+1):
  for y in range(cut[1]+1):
   if all(t['need']<=y for t in a[:x] if t['kind']=='fence') and all(t['need']<=x for t in b[:y] if t['kind']=='fence'):
    feasible.append((x,y))
 aa,bb=actual['snapshots'][0]['frontier']
 assert all(aa>=x and bb>=y for x,y in feasible),(p,feasible,actual)
 tested+=1
# Max bound test 6000 per lane x 40 cuts x 1500 unique pairs; include deep nontrivial fences and revisions.
a=[];b=[]
for i in range(6000):
 name=f'wide_{i%500:03d}'; gen=(i//500)%3
 for lane in (a,b):
  if i%17==0: lane.append(fence(i))
  elif i%23==0:lane.append(void(name,gen))
  else:lane.append(put(name,gen,'a','b',i+1))
wide={'accounts':{'a':10**12,'b':-10**11},'lanes':{'left':a,'right':b},'cuts':[[6000-i*73,6000-i*97] for i in range(40)]}
(root/'authoring/provenance').mkdir(parents=True,exist_ok=True)
(root/'authoring/provenance/independent_differential_summary.json').write_text(json.dumps({'randomized_cases':tested,'brute_force_frontier_checks':tested,'fixed_sealed_cases':len(extras),'large_dimensions':[len(a),len(b),len(wide['cuts'])],'generator_seed':982377},indent=2)+'\n')
print('cases',len(extras),'differential',tested,'wide dims',len(a),len(b))
import time
start=time.perf_counter();z=ref.recover(wide);elapsed=time.perf_counter()-start
print('wide reference runtime sec',round(elapsed,4),'last frontier',z['snapshots'][-1]['frontier'])
(root/'authoring/provenance/worst_case_timings.json').write_text(json.dumps({'last_run_seconds':elapsed,'case_count':40,'left_records':6000,'right_records':6000,'distinct_names':500,'distinct_pairs':1500},indent=2)+'\n')
