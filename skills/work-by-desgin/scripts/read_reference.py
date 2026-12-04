#!/usr/bin/env python3
"""Read a complete local Markdown section, including nested conditions and exceptions."""
from pathlib import Path
from urllib.parse import unquote
import argparse
import hashlib
import json
import re
from markdown_sections import section


def read(root, reference):
    path, _, anchor = reference.partition('#')
    root = root.resolve()
    target = (root / unquote(path)).resolve()
    if not target.is_relative_to(root) or target.suffix != '.md':
        raise ValueError('Reference must be a Markdown file inside this package')
    text = target.read_text()
    result = section(text, unquote(anchor) or None)
    output = {'reference': reference, 'file_sha256': hashlib.sha256(target.read_bytes()).hexdigest(),
              **result, 'characters': len(result['text'])}
    entries = []
    # Classification belongs to current Markdown. Literal source excerpts are
    # historical data; do not interpret their headings or labels as new entries.
    current = re.sub(r'```.*?```', '', result['text'], flags=re.S)
    for block in re.split(r'(?=^## [A-Z][A-Z0-9]*-\d{4}\b)', current, flags=re.M):
        match = re.match(r'^## ([A-Z][A-Z0-9]*-\d{4})\b', block)
        if not match:
            continue
        entry = {'canonical_id': match[1]}
        for label, key in [('Record type', 'record_type'), ('Activation', 'activation'), ('Status', 'status')]:
            value = re.search(r'^' + label + r': (.*)$', block, re.M)
            if value:
                entry[key] = value[1]
        authority = re.search(r'^Condition authorities: (.*)$', block, re.M)
        if authority:
            entry['condition_authorities'] = authority[1].split('; ')
        if len(entry) > 1:
            entries.append(entry)
    if entries:
        output['knowledge_entries'] = entries
        if any(e.get('activation') == 'diagnostic' for e in entries):
            output['diagnostic_use_reference'] = 'references/rule-authority-matrix.md#诊断条目的使用'
        output['activation_note'] = 'historical_reference 仅作追踪，不执行为产品设计要求；usage/diagnostic/evaluation 按职责及完整条件使用。分类字段不证明条件适用或任务验收通过。'
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('reference')
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    try:
        print(json.dumps(read(args.root, args.reference), ensure_ascii=False, indent=2))
    except (OSError, ValueError) as error:
        parser.exit(2, f'REFERENCE ERROR: {error}\n')


if __name__ == '__main__':
    main()
