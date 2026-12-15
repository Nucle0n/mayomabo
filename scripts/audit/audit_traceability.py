import re, json, argparse
from pathlib import Path
from collections import Counter

def main():
 p=argparse.ArgumentParser(); p.add_argument('--root',type=Path,default=Path('.')); p.add_argument('--format',choices=('summary','full'),default='summary'); p.add_argument('--output',type=Path,help='Output path relative to root, or absolute'); a=p.parse_args()
 if a.output is None: a.output=Path('docs/audits/01-10-04/traceability-audit.json' if a.format=='summary' else 'tmp/audits/traceability-audit-full.json')
 base=a.root/'docs/specifications/functional'; records={}; issues=[]; groups=Counter(); definitions={}; needs=set(); problems=set()
 def rows(path):
  for n,line in enumerate(path.read_text().splitlines(),1):
   if line.startswith('|'):
    yield n,[x.strip() for x in line.strip('|').split('|')]
 def add(s,t,rel,status,path,n):
  key=(s,t,rel); evidence=f'{path.relative_to(a.root).as_posix()}:{n}'
  if key not in records: records[key]={'source':s,'target':t,'relationship':rel,'status':status,'evidence':[]}
  records[key]['evidence'].append(evidence)
 def ids(s,prefix): return re.findall(r'\b'+prefix+r'-\d+\b',s)
 path=base/'03-problems-and-needs.md'
 for n,c in rows(path):
  if re.fullmatch(r'BSN-\d{3}',c[0]): needs.add(c[0])
  if re.fullmatch(r'PRB-\d{3}',c[0]): problems.add(c[0])
 path=base/'10-traceability.md'
 for n,c in rows(path):
  if re.fullmatch(r'BSN-\d{3}',c[0]) and len(c)>=3:
   for x in ids(c[1],'PRB'): add(x,c[0],'addresses','documented',path,n)
   for x in re.findall(r'RMB-F\d+',c[2]): add(c[0],x,'conceptual_family_coverage','documented',path,n)
 def scan(path,prefix,owner=None):
  for n,c in rows(path):
   if len(c)<2: continue
   m=re.fullmatch(prefix+r'-(\d+)(?: to '+prefix+r'-(\d+))?',c[0]);
   if not m: continue
   lo=int(m[1]); hi=int(m[2] or m[1]); targets=ids(c[1],'BSN')
   if targets and re.fullmatch(r'BSN-\d+(?:, BSN-\d+)*',c[1]):
    groups[prefix]+=1
    for i in range(lo,hi+1):
     for t in targets: add(f'{prefix}-{i:03}',t,'need_coverage','pending_group_expansion',path,n)
   elif len(c)==3 and not m[2]:
    k=c[0]; definitions.setdefault(k,[]).append((path,n))
    if owner: add(k,owner,'primary_domain','documented',path,n)
 for path in sorted((base/'05-functional-domains').glob('dom-*.md')): scan(path,'FCT',path.name[:6].upper())
 path=base/'06-business-rules.md'; scan(path,'RMB')
 for n,c in rows(path):
  if re.fullmatch(r'RMB-F\d+',c[0]) and len(c)==4:
   m=re.fullmatch(r'RMB-(\d+) to RMB-(\d+)',c[2]);
   if m:
    for i in range(int(m[1]),int(m[2])+1): add(f'RMB-{i:03}',c[0],'primary_family','documented',path,n)
 for prefix,total in [('FCT',2264),('RMB',635)]:
  expected={f'{prefix}-{i:03}' for i in range(1,total+1)}; actual={k for k in definitions if k.startswith(prefix+'-')}; covered={s for s,t,r in records if r=='need_coverage' and s.startswith(prefix+'-')}
  for label,items in [('missing_definitions',expected-actual),('unexpected_definitions',actual-expected),('no_group_candidates',expected-covered),('duplicate_definitions',{k for k in actual if len(definitions[k])!=1})]:
   if items: issues.append({'type':label,'ids':sorted(items)})
 for s,t,r in records:
  if t.startswith('BSN-') and t not in needs or s.startswith('PRB-') and s not in problems or re.fullmatch(r'(FCT|RMB)-\d+',s) and s not in definitions: issues.append({'type':'unknown_endpoint','source':s,'target':t})
 summary=Counter(f'{r["relationship"]}:{r["source"].split("-")[0]}' for r in records.values())
 report={'summary':dict(sorted(summary.items())), 'group_rows':dict(groups),'issues':issues,'records':list(records.values())}
 compact={k:v for k,v in report.items() if k!='records'}
 out=a.root/a.output; out.parent.mkdir(parents=True,exist_ok=True); out.write_text(json.dumps(report if a.format=='full' else compact,indent=2)+'\n'); print(json.dumps(compact,indent=2))
if __name__=='__main__': main()
