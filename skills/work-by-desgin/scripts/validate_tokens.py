#!/usr/bin/env python3
"""Offline validator for this package's finite JSON Schema vocabulary plus token semantics."""
from pathlib import Path
import argparse,json,re,sys
MODES={'light','dark','lightHighContrast','darkHighContrast'}
TYPES={'object':dict,'array':list,'string':str,'number':(int,float),'integer':int,'boolean':bool,'null':type(None)}
def schema_errors(v,s,p='$'):
 e=[]
 if 'type' in s:
  typ=s['type'];ok=isinstance(v,TYPES[typ]) and not (typ in ['number','integer'] and isinstance(v,bool))
  if not ok:return [p+': expected '+typ]
 if 'const' in s and v!=s['const']:e.append(p+': const mismatch')
 if 'enum' in s and v not in s['enum']:e.append(p+': enum mismatch')
 if 'oneOf' in s and sum(not schema_errors(v,x,p) for x in s['oneOf'])!=1:e.append(p+': exactly one of values/alias required')
 if isinstance(v,dict):
  for k in s.get('required',[]):
   if k not in v:e.append(p+': missing '+k)
  if len(v)<s.get('minProperties',0):e.append(p+': too few properties')
  for k,val in v.items():
   prop=s.get('properties',{}).get(k,s.get('additionalProperties',{}))
   if prop is False:e.append(p+': unexpected '+k)
   elif isinstance(prop,dict):e+=schema_errors(val,prop,p+'.'+k)
 if isinstance(v,list):
  if len(v)<s.get('minItems',0):e.append(p+': too few items')
  for i,x in enumerate(v):e+=schema_errors(x,s.get('items',{}),f'{p}[{i}]')
 if isinstance(v,str):
  if len(v)<s.get('minLength',0):e.append(p+': string too short')
  if 'pattern' in s and not re.search(s['pattern'],v):e.append(p+': pattern mismatch')
 return e

def validate(data,schema,known_ids=None):
 e=schema_errors(data,schema)
 if e:return e
 tokens=data['tokens']
 for k,t in tokens.items():
  if not re.fullmatch(r'[a-z][A-Za-z0-9]*(?:\.[a-zA-Z][A-Za-z0-9]*)+',k):e.append(k+': invalid hierarchical name')
  if not k.startswith(t['tier']+'.'):e.append(k+': key/tier mismatch')
  if known_ids is not None:
   for cid in t['source_rule_ids']:
    if cid not in known_ids:e.append(k+': unknown rule '+cid)
  if 'alias' in t:
   a=t['alias']
   if a not in tokens:e.append(k+': missing alias '+a)
   elif tokens[a]['type']!=t['type']:e.append(k+': alias type mismatch')
  else:
   if set(t['values'])!=MODES:e.append(k+': theme coverage mismatch')
   for mode,v in t['values'].items():
    if t['type']=='color' and not (isinstance(v,str) and re.fullmatch('#[0-9A-Fa-f]{6}(?:[0-9A-Fa-f]{2})?',v)):e.append(k+'/'+mode+': expected sRGB HEX')
    if t['type'] in ['dimension','duration','number'] and (type(v) not in [int,float] or (t['type']!='number' and v<0)):e.append(k+'/'+mode+': invalid numeric token')
    if t['type'] in ['font','string'] and not isinstance(v,str):e.append(k+'/'+mode+': expected string')
  if t.get('deprecated') and (t.get('replacement') not in tokens or t.get('replacement')==k):e.append(k+': deprecated replacement invalid')
 def walk(k,stack):
  if k in stack:e.append('alias cycle: '+' -> '.join(stack+[k]));return
  a=tokens[k].get('alias')
  if a in tokens:walk(a,stack+[k])
 for k in tokens:walk(k,[])
 return sorted(set(e))
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('file',type=Path);p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);a=p.parse_args()
 try:
  schema=json.loads((a.root/'assets/schemas/design-token.schema.json').read_text());data=json.loads(a.file.read_text());ids={x['canonical_id'] for x in json.loads((a.root/'reports/canonical-rules.json').read_text())};e=validate(data,schema,ids)
 except (OSError,ValueError,KeyError,TypeError) as x:print('INPUT ERROR: '+str(x));return 2
 print(json.dumps({'status':'FAIL' if e else 'PASS','tokens':len(data.get('tokens',{})),'errors':e,'limits':'Finite schema vocabulary and token semantics, not full JSON Schema or visual contrast validation.'},indent=2));return int(bool(e))
if __name__=='__main__':sys.exit(main())
