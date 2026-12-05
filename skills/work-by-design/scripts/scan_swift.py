#!/usr/bin/env python3
"""Heuristic Swift review hints. Exit 1 means review needed, not proven visual violation."""
from pathlib import Path
import argparse,json,re,sys
PATTERNS=[('TEXT_SCALE',r'minimumScaleFactor\(0\.[0-5]\b','D1-34','Check text reflow and short-label exception; never infer global failure from regex alone.'),('FIXED_SCREEN',r'UIScreen\.main\.bounds','F4','Use actual available content space.'),('UNSTABLE_ID',r'id:\s*UUID\(\)','E5-34','Check stable data identity.'),('GLOBAL_ANIMATION',r'\.animation\([^\n]*\)\s*$','E5-34','Check explicit value binding and animation scope.'),('GLASS_SCOPE',r'\.glassEffect','E7-03','Review content/control layer and availability; glass is not automatically wrong.'),('ICON_ONLY',r'Button\s*\(\s*systemImage:','D2-24','Check accessibility label and system-provided semantics.')]
def scan(path):
 out=[]
 for p in ([path] if path.is_file() else path.rglob('*.swift')):
  for n,l in enumerate(p.read_text().split('\n'),1):
   if l.strip().startswith('//'):continue
   for code,pat,oid,msg in PATTERNS:
    if re.search(pat,l):out.append({'file':str(p),'line':n,'code':code,'original_rule':oid,'message':msg,'status':'REVIEW_REQUIRED'})
 return out
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('path',type=Path);a=p.parse_args()
 if not a.path.exists():print('INPUT ERROR: path does not exist');return 2
 r=scan(a.path);print(json.dumps({'findings':r,'limits':'Heuristic hints only. No findings does not prove visual or accessibility quality.'},ensure_ascii=False,indent=2));return int(bool(r))
if __name__=='__main__':sys.exit(main())
