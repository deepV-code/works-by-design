#!/usr/bin/env python3
"""Offline structural/traceability audit. Exit 0 clean, 1 invariant failure, 2 input error."""
from pathlib import Path
import argparse,collections,csv,hashlib,json,re,sys
from urllib.parse import unquote
sys.path.insert(0,str(Path(__file__).resolve().parent))
from markdown_sections import headings
from sync_runtime_rules import check as check_runtime
CID=re.compile(r'\b(?:DES|VIS|COL|LAY|TYP|ICO|CMP|INT|MOT|MAT|A11Y|ENG|TST|QG)-\d{4}\b')
DISPOSITIONS={'MAPPED_TO_CANONICAL','PRESERVED_AS_STANDALONE','PRESERVED_AS_ANTIPATTERN','PRESERVED_AS_PROCEDURE_OR_CRITERION','NEEDS_REVIEW'}
def frontmatter(path):
 t=path.read_text();parts=t.split('---',2)
 if not t.startswith('---\n') or len(parts)!=3:raise ValueError('SKILL.md requires delimited YAML frontmatter')
 # Entrypoint intentionally uses plain single-line strings. Reject unsupported syntax rather than guessing YAML.
 d={}
 for l in parts[1].strip().split('\n'):
  if not l or l.startswith('#'):continue
  if ':' not in l or l.startswith(' '):raise ValueError('unsupported frontmatter scalar syntax')
  k,v=l.split(':',1)
  if k in d:raise ValueError('duplicate frontmatter key '+k)
  d[k]=v.strip().strip('"\'')
 name=d.get('name','');description=d.get('description','')
 if not re.fullmatch('[a-z0-9]+(?:-[a-z0-9]+)*',name) or len(name)>64 or not 1<=len(description)<=1024:raise ValueError('invalid skill name/description')
 return d

def audit(root):
 errors=[];checks={}
 def require(ok,msg):
  if not ok:errors.append(msg)
 frontmatter(root/'SKILL.md')
 manifest=json.loads((root/'source/manifest.json').read_text());raw=(root/'source/modern-ios-design-rules-original.txt').read_bytes();source=raw.decode().split('\n')
 require(hashlib.sha256(raw).hexdigest()==manifest['sha256'],'source hash mismatch')
 require(len(source)==manifest['lines'],'source physical line count mismatch')
 ledger=[json.loads(l) for l in (root/'reports/G1_SOURCE_LEDGER.jsonl').read_text().split('\n') if l]
 canon=json.loads((root/'reports/canonical-rules.json').read_text())
 keys=[r['source_record_key'] for r in ledger];cids=[c['canonical_id'] for c in canon]
 require(len(set(keys))==len(keys),'duplicate source_record_key');require(len(set(cids))==len(cids),'duplicate canonical_id')
 bysrc={r['source_record_key']:r for r in ledger};bycid={c['canonical_id']:c for c in canon};cover=collections.Counter()
 registry=json.loads((root/'references/canonical-id-registry.json').read_text())
 reserved=json.loads((root/'reports/canonical-id-status.json').read_text())
 allocated=list(registry.values());active=set(cids);inactive=set(allocated)-active
 require(len(allocated)==len(set(allocated)),'duplicate registry canonical ID')
 require(active<=set(allocated),'active Canonical absent from registry')
 require(inactive==set(reserved),'registry inactive IDs differ from explicit status records')
 for cid,record in reserved.items():
  require(bool(CID.fullmatch(cid)) and record.get('status') in {'RESERVED_UNRESOLVED','DEPRECATED','SUPERSEDED'} and bool(record.get('reason')),'invalid reserved ID status '+cid)
  if record.get('status')=='SUPERSEDED':require(record.get('replaced_by') in active,'invalid replacement '+cid)
 for r in ledger:
  a,b=r['source_line_start'],r['source_line_end'];k=r['source_record_key']
  require(1<=a<=b<=len(source),'invalid source range '+k)
  require(r['original_text']=='\n'.join(source[a-1:b]),'source text/range mismatch '+k)
  cover.update(range(a,b+1));require(r['disposition'] in DISPOSITIONS,'invalid disposition '+k)
  for c in r['canonical_ids']:require(c in bycid and k in bycid[c]['source_record_keys'],'broken canonical backlink '+k)
 for n,line in enumerate(source,1):
  if line.strip():require(cover[n]==1,f'nonblank source line {n}: coverage {cover[n]}')
 for c in canon:
  cid=c['canonical_id'];require(bool(CID.fullmatch(cid)),'invalid canonical ID '+cid)
  require(c['canonical_priority'] in ['MUST','SHOULD','MAY'],'invalid priority '+cid)
  require(bool(c['source_record_keys']),'unsourced canonical rule '+cid)
  for k in c['source_record_keys']:require(k in bysrc and cid in bysrc[k]['canonical_ids'],'broken source backlink '+cid)
  source_rows=[bysrc[k] for k in c['source_record_keys'] if k in bysrc]
  require(set(c['original_ids'])=={r['original_id'] for r in source_rows if r['original_id']},'original ID provenance mismatch '+cid)
  require(set(c['original_priorities'])=={r['original_priority'] for r in source_rows},'original priority provenance mismatch '+cid)
  for k in ['scope','conditions','exceptions','not_applicable','verification','evidence_types','priority_mapping_reason']:require(bool(c.get(k)),'missing scope/evidence field '+cid+'/'+k)
  for related in c['related_rules']:require(related in bycid,'dangling related rule '+related)
  path=root/'references/rules'/f'{c["tags"][0]}.md';require(path.exists() and f'## {cid} ' in path.read_text(),'canonical absent from routed reference '+cid)
 with (root/'reports/G1_RULE_MAPPING.csv').open() as f:maps=list(csv.DictReader(f))
 require(collections.Counter(m['source_record_key'] for m in maps)==collections.Counter(keys),'mapping not exactly one row per source')
 for m in maps:
  r=bysrc.get(m['source_record_key'])
  if r:require((m['original_id'] or None)==r['original_id'] and json.loads(m['canonical_ids'])==r['canonical_ids'] and m['disposition']==r['disposition'],'mapping differs from ledger '+r['source_record_key'])
 for path in root.rglob('*.md'):
  txt=path.read_text()
  for c in set(CID.findall(txt)):require(c in bycid or c in reserved,f'unknown canonical reference {c} in {path.relative_to(root)}')
  # Literal fenced examples are data, not navigable Markdown.
  txt=re.sub(r'```.*?```','',txt,flags=re.S)
  for link in re.findall(r'\[[^\]\n]+\]\(([^)\n]+)\)',txt):
   link=link.strip('<>')
   if re.match(r'[a-zA-Z][a-zA-Z0-9+.-]*:',link):continue
   target,_,anchor=link.partition('#');target=unquote(target);anchor=unquote(anchor)
   dest=path.parent/target if target else path
   require(dest.exists(),f'broken local link {path.relative_to(root)} -> {link}')
   if anchor and dest.is_file() and dest.suffix=='.md':
    require(anchor in {h['anchor'] for h in headings(dest.read_text())},f'broken local anchor {path.relative_to(root)} -> {link}')
 runtime=check_runtime(root)
 errors.extend(runtime['errors'])
 checks.update(source_records=len(ledger),canonical_entries=len(canon),runtime_rules=runtime['runtime_rules'],explicit_fields_checked=runtime['explicit_fields_checked'],nonblank_lines=sum(bool(l.strip()) for l in source),source_hash=hashlib.sha256(raw).hexdigest(),errors=len(errors))
 return {'status':'PASS' if not errors else 'FAIL','checks':checks,'errors':errors,'limits':'Structure/traceability only; no claim about complete semantic, visual or runtime correctness.'}
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);p.add_argument('--output',type=Path);a=p.parse_args()
 try:r=audit(a.root.resolve())
 except (OSError,ValueError,KeyError,TypeError) as e:print('INPUT ERROR: '+str(e),file=sys.stderr);return 2
 s=json.dumps(r,ensure_ascii=False,indent=2);print(s)
 if a.output:a.output.write_text(s+'\n')
 return int(r['status']!='PASS')
if __name__=='__main__':sys.exit(main())
