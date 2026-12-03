#!/usr/bin/env python3
"""Read-only package identity and optional comparison. No installation or synchronization."""
from pathlib import Path
import argparse
import hashlib
import json

EXCLUDED_FILES = {'RELEASE_MANIFEST.json', 'INSTALLATION_RECEIPT.json', '.DS_Store'}


def file_hashes(root):
    return {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(root.rglob('*')) if p.is_file()
            and p.name not in EXCLUDED_FILES and '__pycache__' not in p.parts}


def identity(root):
    root = root.resolve()
    files = file_hashes(root)
    manifest_path = root / 'RELEASE_MANIFEST.json'
    manifest = json.loads(manifest_path.read_text()) if manifest_path.exists() else {}
    return {'path': str(root), 'entry_sha256': files.get('SKILL.md'),
            'payload_sha256': hashlib.sha256(json.dumps(files, sort_keys=True, ensure_ascii=False,
                                                       separators=(',', ':')).encode()).hexdigest(),
            'manifest_sha256': hashlib.sha256(manifest_path.read_bytes()).hexdigest() if manifest_path.exists() else None,
            'manifest_version': manifest.get('version'), 'working_revision': manifest.get('working_revision'),
            'manifest_matches_files': manifest.get('files') == files,
            'file_count': len(files), 'files': files}


def compare(left, right):
    a, b = identity(left), identity(right)
    changed = sorted(k for k in a['files'].keys() | b['files'].keys()
                     if a['files'].get(k) != b['files'].get(k))
    return {'source': a, 'comparison': b, 'payload_identical': not changed, 'different_files': changed}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--compare', type=Path)
    parser.add_argument('--verify-manifest', action='store_true')
    args = parser.parse_args()
    try:
        result = compare(args.root, args.compare) if args.compare else identity(args.root)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        own = result['source'] if args.compare else result
        return int(args.verify_manifest and not own['manifest_matches_files'])
    except (OSError, ValueError) as error:
        parser.exit(2, f'IDENTITY ERROR: {error}\n')


if __name__ == '__main__':
    raise SystemExit(main())
