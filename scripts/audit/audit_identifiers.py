"""Audit functional documentary identifiers. Run from repository root."""
import argparse, collections, json, re
from pathlib import Path
p=argparse.ArgumentParser(); p.add_argument('--root',type=Path,default=Path('.')); p.add_argument('--output',type=Path); a=p.parse_args()
root=a.root/'docs/specifications/functional'
files=sorted(root.rglob('*.md'))
assert files, 'Functional documentation not found'
registers={'USR':(6,2,'02-'), 'PRB':(43,3,'03-'),'BSN':(55,3,'03-'),'DOM':(16,2,'05-functional-requirements'), 'FCT':(2264,3,'dom-'),'RMB':(635,3,'06-'),'REQ-NF':(165,3,'07-'),'CTR':(51,3,'08-'),'DEP':(12,3,'08-'),'RSK':(18,3,'08-')}
result={'registers':{},'nomenclature_candidates':{},'broken_file_links':[]}; local=collections.defaultdict(list)
for prefix,(count,width,source) in registers.items():
 sep='' if prefix=='REQ-NF' else '-'; pattern=re.escape(prefix+sep)+r'\d{'+str(width)+(',' if prefix=='FCT' else '')+'}'
 expected={f'{prefix}{sep}{i:0{width}d}' for i in range(1,count+1)}; refs=set(); rows=collections.Counter()
 for f in files:
  for line in f.read_text().splitlines():
   refs.update(re.findall(r'(?<![\w-])'+pattern+r'(?![\w-])',line))
   cells=[x.strip() for x in line.strip().strip('|').split('|')]
   if f.name.startswith(source) and line.startswith('|') and re.fullmatch(pattern,cells[0]):
    if prefix=='FCT' and len(cells)!=3: continue
    rows[cells[0]]+=1
 result['registers'][prefix]={'expected':count,'distinct_rows':len(rows),'missing_rows':sorted(expected-rows.keys()),'unexpected_mentions':sorted(refs-expected),'repeated_rows':{k:v for k,v in rows.items() if v>1}}
for f in files:
 for n,line in enumerate(f.read_text().splitlines(),1):
  m=re.match(r'^\|\s*([A-Z]+-[A-Z]\d+)\s*\|\s*([^|]+)',line)
  if m and not f.name.startswith('11-'): local[m[1]].append({'label':m[2].strip(),'file':str(f.relative_to(root)),'line':n})
  for target in re.findall(r'\]\(([^)#]+\.md)(?:#[^)]*)?\)',line):
   if '://' not in target and not (f.parent/target).is_file(): result['broken_file_links'].append([str(f.relative_to(root)),n,target])
result['nomenclature_candidates']={k:v for k,v in local.items() if len({x['label'] for x in v})>1}
result['distinct_local_table_ids']=len(local)
# Extended checks: candidate findings are not automatically semantic errors.
from urllib.parse import unquote
texts = {f: f.read_text().splitlines() for f in files}
known = set(local)
for prefix, (count, width, _) in registers.items():
 sep = '' if prefix == 'REQ-NF' else '-'
 known.update(f'{prefix}{sep}{i:0{width}d}' for i in range(1,count+1))
known.update(f'RSK-{i:02d}' for i in range(1,5))
identifier = r'[A-Z][A-Z-]*-[A-Z]?\d+|REQ-NF\d+'
range_re = re.compile(r'(?<![\w-])('+identifier+r')\s*(?:to|through|[–—])\s*('+identifier+r'|\d+)(?![\w-])')
secondary = re.compile(r'(?<![\w-])[A-Z]+-[A-Z]\d+(?![\w-])')
result['extended'] = ext = {'ranges_checked':0,'range_candidates':[], 'inline_secondary_candidates':{},'anchor_links_checked':0,'anchor_candidates':[]}
def anchors(path):
 seen = collections.Counter(); out = set()
 for line in path.read_text().splitlines():
  m = re.match(r'^#{1,6}\s+(.+?)\s*#*$',line)
  if m:
   slug = re.sub(r'[^\w\- ]','',m[1].lower()).replace(' ','-')
   n = seen[slug]; seen[slug]+=1; out.add(slug if not n else f'{slug}-{n}')
  out.update(re.findall(r'<a\s+(?:id|name)=["\']([^"\']+)',line))
 return out
# Ordered nomenclature definitions in the reference register and family headings.
for f, lines in texts.items():
 for line in lines:
  if f.name.startswith('11-'):
   m = re.match(r'^\| ([A-Z]+-[A-Z])(\d+)–(\d+) \| ([^|]+) \|',line)
   if m:
    prefix,lo,hi,labels=m.groups()
    if int(hi)-int(lo)+1 == len(labels.split(';')):
     known.update(f'{prefix}{i:0{len(lo)}d}' for i in range(int(lo),int(hi)+1))
  if f.name.startswith('07-'):
   m=re.match(r'^### \d+\.\d+\. (ENF-F\d+) - ',line)
   if m: known.add(m[1])
for f, lines in texts.items():
 for n,line in enumerate(lines,1):
  location = [str(f.relative_to(root)),n]
  for m in range_re.finditer(line):
   ext['ranges_checked']+=1
   left,right=m.groups(); a1=re.fullmatch(r'(.*?)(\d+)',left); a2=re.fullmatch(r'(.*?)(\d+)',right)
   prefix,start=a1.groups(); endprefix,end=a2.groups(); lo,hi=int(start),int(end)
   if endprefix not in ('',prefix) or hi<lo or hi-lo>10000:
    ext['range_candidates'].append([*location,m[0],'incompatible or reversed range']); continue
   missing=[f'{prefix}{i:0{len(start)}d}' for i in range(lo,hi+1) if f'{prefix}{i:0{len(start)}d}' not in known]
   if missing: ext['range_candidates'].append([*location,m[0],missing])
  for token in set(secondary.findall(line))-known:
   ext['inline_secondary_candidates'].setdefault(token,[]).append(location)
  for target in re.findall(r'\]\(([^)]+#[^)]*)\)',line):
   if '://' in target or target.startswith('mailto:'): continue
   name,fragment=unquote(target).split('#',1); dest=f.parent/name if name else f
   if dest.suffix.lower()!='.md': continue
   ext['anchor_links_checked']+=1
   if not dest.is_file() or fragment not in anchors(dest): ext['anchor_candidates'].append([*location,target])
s=json.dumps(result,indent=2); print(s) if not a.output else a.output.write_text(s+'\n')
