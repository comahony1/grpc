import json, hashlib, pathlib, sys
ROOT=pathlib.Path(__file__).resolve().parents[1]
def validate(scope):
 s=json.loads((scope/'state.json').read_text()); wf=json.loads((ROOT/'workflows'/ (s['workflow']+'.json')).read_text()); assert s['version']==wf['version']
 cur=wf['initial']; rev=0; approvals={}
 for line in (scope/'history.jsonl').read_text().splitlines():
  if not line.strip(): continue
  e=json.loads(line); rev+=1; assert e['revision']==rev and e['from']==cur
  candidates=[t for t in wf['transitions'] if t['source']==cur and t['target']==e['to']]; assert candidates, e
  t=candidates[0]; a=t.get('approval') or t.get('artifact')
  if a:
   assert e['artifact']==a and (scope/a).is_file(); assert len(e['sha256'])==64
  if t.get('approval'): approvals[a]=e['sha256']
  cur=e['to']
 assert s['current']==cur and s['revision']==rev
 for a,h in approvals.items(): assert hashlib.sha256((scope/a).read_bytes()).hexdigest()==h, f'Approved artifact changed: {a}'
 if s['workflow']=='feature' and rev: assert s['baseline'], 'Missing baseline'
for p in [ROOT/'product', *ROOT.glob('features/*'), *ROOT.glob('changes/*')]:
 if (p/'state.json').exists(): validate(p)
print('Structural workflow validation passed; human identity and test results not verified.')
