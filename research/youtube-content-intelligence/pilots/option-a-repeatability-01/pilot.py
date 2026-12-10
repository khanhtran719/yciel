"""Bounded research runner. Standard library; not a production evaluator or policy engine."""
import argparse
from collections import Counter
import datetime
import hashlib
import json
import os
from pathlib import Path
import signal
import statistics
import subprocess
import tempfile
import time

ROOT = Path(__file__).resolve().parent
IDS = [f'YT-EXP-{i:03d}' for i in range(1, 4)]
WEIGHTS = dict(zip([f'N{i:02d}' for i in range(1, 11)], [10,10,15,10,15,10,10,10,5,5]))

def now(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def save(path, value):
    with Path(path).open('x', encoding='utf-8') as f:
        json.dump(value, f, ensure_ascii=False, indent=2); f.write('\n')

def read_json(text):
    def pairs(items):
        result={}
        for k,v in items:
            if k in result: raise ValueError('duplicate key: '+k)
            result[k]=v
        return result
    def invalid(x): raise ValueError('non-finite JSON: '+x)
    return json.loads(text, object_pairs_hook=pairs, parse_constant=invalid)

def check_shape(value, spec, loc='$'):
    """Only the vocabulary in output.schema.json; not general JSON Schema conformance."""
    errors=[]; typ=spec.get('type'); types=typ if isinstance(typ,list) else [typ]
    matches={'object':type(value) is dict,'array':type(value) is list,'string':type(value) is str,
             'integer':type(value) is int,'boolean':type(value) is bool,'null':value is None}
    if not any(matches.get(t,False) for t in types): return [loc+':type']
    if 'enum' in spec and value not in spec['enum']: errors.append(loc+':enum')
    if type(value) is dict:
        props=spec['properties']
        if set(value)!=set(spec['required']): errors.append(loc+':keys')
        for k,v in value.items():
            if k in props: errors+=check_shape(v,props[k],loc+'.'+k)
    if type(value) is list:
        if not spec.get('minItems',0)<=len(value)<=spec.get('maxItems',100000): errors.append(loc+':length')
        for i,x in enumerate(value): errors+=check_shape(x,spec['items'],f'{loc}[{i}]')
    if type(value) is str and not value.strip(): errors.append(loc+':empty')
    return errors

def validate_output(obj, script, script_id):
    spec=read_json((ROOT/'output.schema.json').read_text())
    errors=check_shape(obj,spec)
    if errors: return errors
    if obj['script_id']!=script_id: errors.append('script_id mismatch')
    if obj['full_read'] is not True: errors.append('full_read false')
    dims=obj['dimensions']
    if Counter(x['id'] for x in dims)!=Counter(WEIGHTS.keys()): errors.append('dimensions missing/duplicate')
    lines=script.splitlines()
    def evidence(items,loc):
        for e in items:
            a,b=e['start'],e['end']
            if not 1<=a<=b<=len(lines): errors.append(loc+':line range'); continue
            if not e['quote'].strip() or e['quote'] not in '\n'.join(lines[a-1:b]): errors.append(loc+':quote mismatch')
    for d in dims:
        if d['anchor'] is not None and not d['evidence']: errors.append(d['id']+':scored without evidence')
        evidence(d['evidence'],d['id'])
    for group in ['strengths','issues']:
        for i,x in enumerate(obj[group]): evidence(x['evidence'],f'{group}[{i}]')
    return errors

def score(obj):
    coverage=sum(WEIGHTS[d['id']] for d in obj['dimensions'] if d['anchor'] is not None)
    total=sum(WEIGHTS[d['id']]*d['anchor']/100 for d in obj['dimensions'] if d['anchor'] is not None)
    return {'total':total if coverage==100 else None,'coverage':coverage}

def parse_events(raw):
    events=[]; errors=[]; tool_events=[]
    for line in raw.splitlines():
        if not line.strip(): continue
        try:
            e=read_json(line)
            if type(e) is not dict or 'type' not in e: raise ValueError('event shape')
            events.append(e)
        except ValueError: errors.append('malformed event'); continue
        if e['type'].startswith('item.'):
            item=e.get('item',{})
            if item.get('type') not in ['agent_message','reasoning']:
                tool_events.append({'event':e['type'],'item_type':item.get('type')})
        elif e['type'] not in ['thread.started','turn.started','turn.completed']:
            errors.append('unexpected event: '+str(e['type']))
    completed=[x for x in events if x['type']=='turn.completed']
    usage=completed[0].get('usage') if len(completed)==1 else None
    if len(completed)!=1: errors.append('expected one completed turn')
    if type(usage) is not dict or any(type(usage.get(k)) is not int or usage[k]<0 for k in ['input_tokens','cached_input_tokens','output_tokens']):
        errors.append('missing/invalid usage'); usage=None
    if not any(x['type']=='thread.started' for x in events): errors.append('missing thread identity')
    return {'usage':usage,'errors':errors,'tool_events':tool_events,
            'thread_ids':[e.get('thread_id') for e in events if e['type']=='thread.started']}

def capture_process(argv, prompt, dest, timeout, *, monitor_events=False, max_bytes=2000000, cwd=None):
    dest=Path(dest); dest.mkdir(parents=True,exist_ok=False)
    receipt={'argv':argv,'cwd':str(cwd or Path.cwd()),'started_at':now(),'timeout_seconds':timeout,
             'max_output_bytes':max_bytes,'prompt_sha256':hashlib.sha256(prompt.encode()).hexdigest()}
    save(dest/'intent.json',receipt)
    start=time.monotonic(); stop=None; process=None; exit_code=None
    with tempfile.TemporaryFile() as inp, (dest/'stdout.jsonl').open('wb') as out, (dest/'stderr.txt').open('wb') as err:
        inp.write(prompt.encode()); inp.seek(0)
        try:
            process=subprocess.Popen(argv,stdin=inp,stdout=out,stderr=err,cwd=cwd,start_new_session=True)
            while process.poll() is None:
                if time.monotonic()-start>=timeout: stop='TIMEOUT'
                if sum(p.stat().st_size for p in dest.iterdir() if p.is_file())>max_bytes: stop='OUTPUT_LIMIT'
                if monitor_events:
                    raw=(dest/'stdout.jsonl').read_text(errors='replace')
                    if parse_events(raw)['tool_events']: stop='TOOL_EVENT'
                if stop:
                    try: os.killpg(process.pid,signal.SIGTERM)
                    except ProcessLookupError: pass
                    try: process.wait(timeout=2)
                    except subprocess.TimeoutExpired:
                        os.killpg(process.pid,signal.SIGKILL); process.wait(timeout=2)
                    break
                time.sleep(0.05)
            exit_code=process.wait()
        except OSError as e:
            stop='SPAWN_ERROR'; receipt['spawn_error']=str(e)
        except BaseException:
            if process and process.poll() is None:
                os.killpg(process.pid,signal.SIGKILL); process.wait()
            stop='INTERRUPTED'
            raise
        finally:
            receipt.update(finished_at=now(),wall_seconds=round(time.monotonic()-start,3),exit_code=exit_code,
                           stop_reason=stop,outcome='UNKNOWN' if stop else 'COMPLETED')
            save(dest/'process-receipt.json',receipt)
    return receipt

def verify_lock():
    lock=read_json((ROOT/'protocol-lock.json').read_text())
    for rel,digest in lock['files'].items():
        if sha(ROOT/rel)!=digest: raise ValueError('frozen file changed: '+rel)
    return lock

def run(script_id, repeat):
    verify_lock()
    dest=ROOT/'attempts'/f'{script_id}-r{repeat}'
    prompt=(ROOT/'prompts'/f'{script_id}.txt').read_text()
    with tempfile.TemporaryDirectory(prefix='yciel-review-') as working:
        argv=['/Users/trankhanh/.local/bin/codex','exec','--ephemeral','--ignore-user-config','--skip-git-repo-check',
              '--json','--color','never','-s','read-only','-C',working,'-m','gpt-6.1-sol',
              '-c','model_reasoning_effort="high"','-c','web_search="disabled"',
              '--disable','shell_tool','--disable','apps','--disable','browser_use','--disable','computer_use',
              '--output-schema',str(ROOT/'output.schema.json'),'--output-last-message',str(dest/'output.json'),'-']
        receipt=capture_process(argv,prompt,dest,300,monitor_events=True,cwd=working)
    events=parse_events((dest/'stdout.jsonl').read_text(errors='replace'))
    errors=list(events['errors']); output=None
    if receipt['exit_code']!=0 or receipt['stop_reason']: errors.append('process not successful')
    if events['tool_events']: errors.append('tools observed')
    try:
        output=read_json((dest/'output.json').read_text())
        errors+=validate_output(output,(ROOT/'inputs'/script_id/'script.md').read_text(),script_id)
    except (OSError,ValueError) as e: errors.append('output unavailable/invalid: '+type(e).__name__)
    usage=events['usage']
    within=bool(usage and usage['input_tokens']<=80000 and usage['output_tokens']<=12000)
    result={'pilot_id':'YCIEL-A-R01','script_id':script_id,'repeat':repeat,
            'status':'VALID' if not errors else 'INVALID','errors':errors,'usage':usage,
            'continue_ok':not errors and within,'within_usage_threshold':within,
            'requested_model':'gpt-6.1-sol','requested_effort':'high','actual_model':'UNKNOWN','actual_effort':'UNKNOWN',
            'wall_seconds':receipt['wall_seconds'],'event_check':events,'output':output,
            'raw_hashes':{p.name:sha(p) for p in dest.iterdir() if p.is_file()},
            'protocol_lock_sha256':sha(ROOT/'protocol-lock.json')}
    save(dest/'attempt.json',result)
    print(json.dumps({k:result[k] for k in ['script_id','repeat','status','errors','usage','continue_ok','wall_seconds']},ensure_ascii=False),flush=True)
    return result['continue_ok']

def summarize(attempts, script_ids=IDS):
    out={'pilot_id':'YCIEL-A-R01','planned_runs':5*len(script_ids),'actual_attempts':len(attempts),'scripts':{}}
    for sid in script_ids:
        runs=[x for x in attempts if x['script_id']==sid]; valid=[x['output'] for x in runs if x['status']=='VALID']
        totals=[score(x)['total'] for x in valid]; observed=[x for x in totals if x is not None]
        row={'planned':5,'attempts':len(runs),'valid':len(valid),'totals':totals,
             'median_total':statistics.median(observed) if observed else None,
             'range_total':[min(observed),max(observed)] if observed else None,
             'editorial_decisions':dict(Counter(x['editorial_decision'] for x in valid)),'dimensions':{}}
        for dim in WEIGHTS:
            anchors=[next(d['anchor'] for d in x['dimensions'] if d['id']==dim) for x in valid]
            observed=[x for x in anchors if x is not None]
            row['dimensions'][dim]={'counts':dict(Counter('NE' if x is None else str(x) for x in anchors)),
                'median_observed_anchor':statistics.median(observed) if observed else None,
                'range_observed_anchor':[min(observed),max(observed)] if observed else None}
        out['scripts'][sid]=row
    out['complete']=all(x['valid']==5 and x['attempts']==5 for x in out['scripts'].values())
    out['human_review']='NOT_RUN'; out['semantic_issue_agreement']='NOT_RUN'; out['predictive_validity']='NOT_RUN'
    return out

if __name__=='__main__':
    parser=argparse.ArgumentParser(); sub=parser.add_subparsers(dest='cmd',required=True)
    p=sub.add_parser('run'); p.add_argument('script_id',choices=IDS); p.add_argument('repeat',type=int,choices=range(1,6))
    p=sub.add_parser('analyze'); p.add_argument('output_path')
    args=parser.parse_args()
    if args.cmd=='run': raise SystemExit(0 if run(args.script_id,args.repeat) else 2)
    else:
        verify_lock()
        attempts=[read_json(p.read_text()) for p in sorted((ROOT/'attempts').glob('*/attempt.json'))]
        save(args.output_path,summarize(attempts)); print('ANALYSIS_WRITTEN')
