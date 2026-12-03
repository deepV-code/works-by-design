#!/usr/bin/env python3
"""Install this standalone skill to a verified local discovery path without overwriting an existing directory."""
from pathlib import Path
import argparse,shutil,sys,uuid,json
from datetime import datetime,timezone
from validate_skill import audit
from skill_identity import identity

def install(source,destination):
 if destination.exists() or destination.is_symlink():raise ValueError('Destination exists; inspect ownership and use versioned backup before an intentional update: '+str(destination))
 result=audit(source)
 if result['status']!='PASS':raise ValueError('Source validation failed: '+str(result['errors'][:5]))
 if not identity(source)['manifest_matches_files']:raise ValueError('Source manifest does not match current files; inspect changes and update the working manifest before installation')
 destination.parent.mkdir(parents=True,exist_ok=True)
 stage=destination.parent/('.'+destination.name+'-install-'+uuid.uuid4().hex)
 try:
  shutil.copytree(source,stage,ignore=shutil.ignore_patterns('__pycache__','.DS_Store'))
  if audit(stage)['status']!='PASS':raise ValueError('Staged skill failed validation')
  receipt={'installed_at':datetime.now(timezone.utc).isoformat(),'source':identity(source),
           'destination':str(destination),'limits':'Installation identity only; no behavioral acceptance.'}
  (stage/'INSTALLATION_RECEIPT.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
  stage.rename(destination)
 finally:
  if stage.exists():shutil.rmtree(stage)
 return destination

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--source',type=Path,default=Path(__file__).resolve().parents[1]);p.add_argument('--destination',type=Path,default=Path.home()/'.agents/skills/works-by-design');a=p.parse_args()
 try:print('INSTALLED: '+str(install(a.source.resolve(),a.destination.expanduser().absolute())));return 0
 except (OSError,ValueError) as e:print('INSTALL ERROR: '+str(e),file=sys.stderr);return 1
if __name__=='__main__':sys.exit(main())
