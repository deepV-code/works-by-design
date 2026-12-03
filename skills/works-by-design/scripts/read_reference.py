#!/usr/bin/env python3
"""Read a complete local Markdown section, including nested conditions and exceptions."""
from pathlib import Path
from urllib.parse import unquote
import argparse
import hashlib
import json
from markdown_sections import section


def read(root, reference):
    path, _, anchor = reference.partition('#')
    root = root.resolve()
    target = (root / unquote(path)).resolve()
    if not target.is_relative_to(root) or target.suffix != '.md':
        raise ValueError('Reference must be a Markdown file inside this package')
    text = target.read_text()
    result = section(text, unquote(anchor) or None)
    return {'reference': reference, 'file_sha256': hashlib.sha256(target.read_bytes()).hexdigest(),
            **result, 'characters': len(result['text'])}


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
