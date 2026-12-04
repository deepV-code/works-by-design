#!/usr/bin/env python3
"""Check runtime/ledger text identity and explicit fields. No claim of semantic equivalence."""
from pathlib import Path
import argparse
import hashlib
import json
import re
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from markdown_sections import headings, section
from read_reference import read

FIELDS = {'Rule': 'description', 'Scope': 'scope', 'Conditions': 'conditions',
          'Exceptions': 'exceptions', 'N/A': 'not_applicable', 'Verification': 'verification',
          'Record type': 'record_type', 'Activation': 'activation', 'Status': 'status'}
METADATA = ('canonical_id', 'name', 'description', 'canonical_priority', 'scope', 'conditions',
            'exceptions', 'not_applicable', 'verification', 'evidence_types', 'related_rules', 'revision_evidence',
            'record_type', 'status', 'activation', 'condition_authorities', 'classification_history')

ACTIVATIONS = {'rule', 'usage', 'diagnostic', 'procedure', 'evaluation', 'historical_reference'}
HISTORICAL_TYPES = {'Historical Structure', 'Historical Status'}


def knowledge_errors(canonical, blocks, root):
    errors = []
    by_id = {r['canonical_id']: r for r in canonical}
    by_ref = {v['reference']: k for k, v in blocks.items()}
    graph = {}
    checked = set()
    for item in canonical:
        cid = item['canonical_id']
        activation = item.get('activation')
        historical = item.get('record_type') in HISTORICAL_TYPES
        if activation not in ACTIVATIONS:
            errors.append('Invalid knowledge activation: ' + cid)
        if historical != (activation == 'historical_reference') or historical != (item.get('status') == 'HISTORICAL_REFERENCE'):
            errors.append('Historical classification/activation mismatch: ' + cid)
        if not historical and item.get('status') != 'ACTIVE':
            errors.append('Invalid current knowledge status: ' + cid)
        if item.get('record_type') == 'Anti-pattern' and activation != 'diagnostic':
            errors.append('Diagnostic activation mismatch: ' + cid)
        refs = item.get('condition_authorities')
        if not isinstance(refs, list) or not refs or any(not isinstance(ref, str) or not ref for ref in refs):
            errors.append('Missing complete-condition authorities: ' + cid)
            continue
        graph[cid] = []
        for ref in refs:
            if ref not in checked:
                try:
                    read(root, ref)
                except (OSError, ValueError) as error:
                    errors.append(f'Invalid complete-condition reference: {cid}/{ref}: {error}')
                checked.add(ref)
            target = by_ref.get(ref)
            if target and target != cid:
                graph[cid].append(target)
                if target not in by_id:
                    errors.append('Complete-condition ID missing from Canonical: ' + target)
                elif not historical and by_id[target].get('activation') == 'historical_reference':
                    errors.append('Active knowledge points to historical requirement: ' + cid)
    done, active = set(), set()
    def visit(cid):
        if cid in active:
            errors.append('Complete-condition authority cycle: ' + cid)
            return
        if cid in done:
            return
        active.add(cid)
        for target in graph.get(cid, []):
            visit(target)
        active.remove(cid)
        done.add(cid)
    for cid in graph:
        visit(cid)
    return errors


def digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
                                     separators=(',', ':')).encode()).hexdigest()


def runtime_blocks(root):
    result = {}
    for path in sorted((root / 'references/rules').glob('*.md')):
        text = path.read_text()
        entries = headings(text)
        lines = text.splitlines(keepends=True)
        for index, heading in enumerate(entries):
            match = re.match(r'([A-Z][A-Z0-9]*-\d{4})\b', heading['title'])
            if heading['level'] != 2 or not match:
                continue
            cid = match[1]
            if cid in result:
                raise ValueError('Duplicate runtime ID: ' + cid)
            end = next((h['line'] - 1 for h in entries[index + 1:] if h['level'] <= heading['level']), len(lines))
            result[cid] = {'reference': str(path.relative_to(root)) + '#' + heading['anchor'],
                           'text': ''.join(lines[heading['line'] - 1:end])}
    return result


def expected_contract(canonical, block):
    return {'reference': block['reference'],
            'body_sha256': hashlib.sha256(block['text'].encode()).hexdigest(),
            'metadata_sha256': digest({k: canonical.get(k) for k in METADATA}),
            'scope': 'Text identity and explicit field agreement only; semantic validity requires review and behavior evidence.'}


def check(root, update=False):
    path = root / 'reports/canonical-rules.json'
    canonical = json.loads(path.read_text())
    blocks = runtime_blocks(root)
    errors = []
    ids = {c['canonical_id'] for c in canonical}
    if ids != blocks.keys():
        errors.append('Runtime IDs and Canonical IDs differ')
    errors.extend(knowledge_errors(canonical, blocks, root))
    explicit_fields = 0
    for item in canonical:
        cid = item['canonical_id']
        if cid not in blocks:
            continue
        block = blocks[cid]
        # Only current prose above source excerpts is eligible for explicit-field comparison.
        prose = re.split(r'^### (?:旧汇总|原文完整保留)', block['text'], maxsplit=1, flags=re.M)[0]
        for label, key in FIELDS.items():
            match = re.search(r'^' + re.escape(label) + r': (.*)$', prose, re.M)
            if match:
                explicit_fields += 1
                if match[1] != item.get(key):
                    errors.append(f'Runtime field differs from Canonical: {cid}/{key}')
        priority = re.search(r'^Priority:\s*(MUST|SHOULD|MAY)\b', prose, re.M)
        if priority and priority[1] != item['canonical_priority']:
            errors.append('Runtime priority differs from Canonical: ' + cid)
        authority = re.search(r'^Condition authorities: (.*)$', prose, re.M)
        if not authority or authority[1].split('; ') != item.get('condition_authorities'):
            errors.append('Runtime complete-condition authorities differ from Canonical: ' + cid)
        contract = expected_contract(item, block)
        if update:
            item['runtime_contract'] = contract
        elif item.get('runtime_contract') != contract:
            errors.append('Runtime contract changed; inspect both texts before recording: ' + cid)
    if update and not errors:
        path.write_text(json.dumps(canonical, ensure_ascii=False, indent=2) + '\n')
    return {'status': 'FAIL' if errors else 'PASS', 'runtime_rules': len(blocks),
            'explicit_fields_checked': explicit_fields, 'errors': errors,
            'limits': 'Hashes detect text changes. They do not establish equivalent meaning, source validity or design quality.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--record-current', action='store_true',
                        help='Record current text identities after reviewing the diff; never regenerates runtime Markdown')
    args = parser.parse_args()
    try:
        result = check(args.root.resolve(), args.record_current)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return int(result['status'] != 'PASS')
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(2, f'RUNTIME CONTRACT ERROR: {error}\n')


if __name__ == '__main__':
    raise SystemExit(main())
