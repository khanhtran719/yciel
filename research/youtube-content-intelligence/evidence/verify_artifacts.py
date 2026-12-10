"""Research-artifact checks only. Not a production policy or AI validation harness.
The schema evaluator supports only keywords used by this schema, not full Draft2020-12.
"""
from pathlib import Path
import csv,json,re,hashlib,copy,subprocess
from decimal import Decimal
R=Path(__file__).resolve().parents[1]
MASTER=Path('/Users/trankhanh/.codex/attachments/2691fec8-7415-4859-9a69-68528f4600af/Pasted text.txt')
results=[]
def check(name,ok,detail):results.append(dict(check=name,status='PASS' if ok else 'FAIL',detail=detail))
def loadcsv(p):return list(csv.DictReader(p.open()))
required=set(re.findall(r'^- `([^`/]+\.(?:md|csv|json))`',MASTER.read_text(),re.M))
missing=[n for n in sorted(required) if not list(R.rglob(n))]
check('Required named deliverables',not missing,{'required':len(required),'missing':missing})
csvs=list(R.rglob('*.csv'));badcsv=[]
for p in csvs:
 rows=list(csv.reader(p.open()));bad=[i+1 for i,x in enumerate(rows) if len(x)!=len(rows[0])]
 if bad or len(set(rows[0]))!=len(rows[0]):badcsv.append(str(p))
check('CSV column consistency',not badcsv,{'files':len(csvs),'invalid':badcsv})
jsons=list(R.rglob('*.json'));badjson=[]
for p in jsons:
 try:json.loads(p.read_text())
 except Exception as e:badjson.append([str(p),str(e)])
check('JSON syntax',not badjson,{'files':len(jsons),'invalid':badjson})
broken=[];count=0
for p in R.rglob('*.md'):
 text=re.sub(r'```[\s\S]*?```','',p.read_text())
 for target in re.findall(r'\]\(([^\n]+?)\)',text):
  target=target.strip('<>');target=target.split('#')[0]
  if not target or re.match(r'^[a-zA-Z]+:',target):continue
  q=Path(target) if target.startswith('/') else p.parent/target
  count+=1
  if not q.exists():broken.append({'file':str(p.relative_to(R)),'target':target})
check('Local Markdown links',not broken,{'checked':count,'broken':broken,'anchors':'not checked'})
reg=loadcsv(R/'scientific-research/research-source-registry.csv');manifest=loadcsv(R/'evidence/source-retrieval-manifest.csv');by={x['id']:x for x in manifest}
check('Scholarly coverage',len(reg)>=30 and sum(x['review_depth']=='FULL_SECTIONS' for x in reg)>=10,{'candidates':len(reg),'full_sections':sum(x['review_depth']=='FULL_SECTIONS' for x in reg)})
gaps=[]
for x in reg:
 for field in ['bibliography_retrieval_id','fulltext_retrieval_id']:
  key=x[field]
  if key and key not in by:gaps.append([x['source_id'],field,key])
check('Scholarly retrieval mappings',not gaps,gaps)
hashfail=[];missingcache=[]
for m in manifest:
 p=Path(m['cache_path'])
 if not p.exists():missingcache.append(m['id']);continue
 if m['sha256'] and hashlib.sha256(p.read_bytes()).hexdigest()!=m['sha256']:hashfail.append(m['id'])
check('Retrieval cache hashes',not hashfail and not missingcache,{'records':len(manifest),'mismatch':hashfail,'missing':missingcache,'note':'Temporary cache only; hash not truth validation'})
counts={p:len(loadcsv(R/p)) for p in ['competitor-research/feature-comparison-matrix.csv','evaluation-framework/rubric-dimension-matrix.csv','skill-architecture/skill-catalog.csv','experiments/experiment-registry.csv']}
check('Design coverage',list(counts.values())==[12,58,31,14],counts)
exps=loadcsv(R/'experiments/experiment-registry.csv')
check('No invented experiment execution',all(x['actual_runs']=='0' and x['status'] in ['PROPOSED','BLOCKED'] for x in exps),{'experiments':len(exps),'actual_runs':sum(int(x['actual_runs']) for x in exps)})
check('27 core questions',len(re.findall(r'^\|\d+\|',(R/'core-questions-and-traceability.md').read_text(),re.M))==27,'Counted explicit answer rows')
schema=json.loads((R/'report-design/evaluation-result.schema.json').read_text());example=json.loads((R/'report-design/example-evaluation-result.json').read_text())
# Limited independent-of-example structural evaluator; intentionally not claimed as complete standards validation.
def valid(v,s):
 if '$ref' in s:return valid(v,schema['$defs'][s['$ref'].split('/')[-1]])
 typ=s.get('type');types=typ if isinstance(typ,list) else [typ] if typ else []
 matches={'null':v is None,'string':isinstance(v,str),'boolean':isinstance(v,bool),'integer':isinstance(v,int) and not isinstance(v,bool),'number':isinstance(v,(int,float)) and not isinstance(v,bool),'object':isinstance(v,dict),'array':isinstance(v,list)}
 if types and not any(matches[t] for t in types):return False
 if 'const' in s and v!=s['const']:return False
 if 'enum' in s and v not in s['enum']:return False
 if isinstance(v,dict):
  if any(k not in v for k in s.get('required',[])):return False
  props=s.get('properties',{})
  if s.get('additionalProperties') is False and any(k not in props for k in v):return False
  if any(not valid(v[k],ss) for k,ss in props.items() if k in v):return False
 if isinstance(v,list):
  if len(v)<s.get('minItems',0) or len(v)>s.get('maxItems',10**9):return False
  if 'items' in s and any(not valid(x,s['items']) for x in v):return False
 if isinstance(v,str):
  if len(v)<s.get('minLength',0):return False
  if 'pattern' in s and re.search(s['pattern'],v) is None:return False
 if isinstance(v,(int,float)) and not isinstance(v,bool):
  if 'minimum' in s and v<s['minimum']:return False
  if 'maximum' in s and v>s['maximum']:return False
 if any(not valid(v,x) for x in s.get('allOf',[])):return False
 if 'if' in s:
  branch=s.get('then',{}) if valid(v,s['if']) else s.get('else',{})
  if not valid(v,branch):return False
 return True
refs=re.findall(r'"\$ref":\s*"#\/\$defs\/([^"]+)"',json.dumps(schema))
check('Schema local definitions',all(x in schema['$defs'] for x in refs),{'definitions':len(schema['$defs']),'local_refs':len(refs)})
check('Example against used schema keywords',valid(example,schema),'Limited validator: types, refs, object keys, required, enum, const, arrays, ranges, patterns, allOf/if/then/else; not complete Draft2020-12')
mut=[]
x=copy.deepcopy(example);x['predictive_claims_enabled']=True;mut.append(x)
x=copy.deepcopy(example);x['assessments'][0].update(scale='ordinal_1_5',score=6);mut.append(x)
x=copy.deepcopy(example);x['extra']='unsupported';mut.append(x)
x=copy.deepcopy(example);x['decision']['recommendation']='READY_FOR_PRODUCTION';mut.append(x)
x=copy.deepcopy(example);x['validation_results'][0]['status']='EXECUTED';mut.append(x)
check('Schema negative examples',all(not valid(x,schema) for x in mut),{'rejected':sum(not valid(x,schema) for x in mut),'total':len(mut),'scope':'Static schema examples; not EXP execution'})
ids={x['evidence_id'] for x in example['evidence']};permissions={x['permission_id'] for x in example['permissions']}
check('Example evidence and permission refs',all(x['permission_id'] in permissions for x in example['evidence']) and all(e in ids for a in example['assessments']+example['issues'] for e in a['evidence_refs']),'References resolve; legal authority not established by schema')
snap=json.loads((R/'case-studies/narrative-lab-snapshot.json').read_text());scriptfail=[]
for s in snap['scripts']:
 p=Path(s['path'])
 if hashlib.sha256(p.read_bytes()).hexdigest()!=s['sha256']:scriptfail.append(s['id'])
check('Three script hashes',not scriptfail,{'scripts':3,'mismatch':scriptfail})
repo=snap['repo'];gitstatus=subprocess.check_output(['git','-C',repo,'status','--porcelain'],text=True);head=subprocess.check_output(['git','-C',repo,'rev-parse','HEAD'],text=True).strip();branchstatus=subprocess.check_output(['git','-C',repo,'status','--short','--branch'],text=True).strip()
results.append(dict(check='Narrative Lab whole-repository unchanged',status='INCONCLUSIVE',detail={'current_head':head,'current_status':branchstatus,'snapshot_head':snap['head'],'head_unchanged_since_snapshot':head==snap['head'],'note':'Concurrent external work prevents whole-repository unchanged claim. Three selected script hashes are checked separately. This task made no writes to Narrative Lab; no external changes were reverted.'}))
check('Planning arithmetic',Decimal('0.243')*100*Decimal('1.2')==Decimal('29.16') and Decimal('29.16')+500+120==Decimal('649.16') and Decimal('29.16')+1250+480+30==Decimal('1789.16') and 28+80-64-42==2 and 1222-1110==112 and 120+112==232,'Cost scenario and fictional ledger checks only')
results.append(dict(check='Complete Draft2020-12 standards validator',status='NOT_RUN',detail='jsonschema/Ajv unavailable in inspected installed runtimes; no dependency installed. Limited used-keyword validation reported separately.'))
results.append(dict(check='Human/model/performance experiments and independent review',status='NOT_RUN',detail='No participant, repeated model, independent reviewer, API owner outcome or predictive validation'))
out={'date':'2026-12-10','scope':'Research artifacts only','results':results,'failures':sum(x['status']=='FAIL' for x in results),'not_run':sum(x['status']=='NOT_RUN' for x in results)}
(R/'evidence/artifact-verification.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(out,ensure_ascii=False,indent=2))
raise SystemExit(1 if out['failures'] else 0)
