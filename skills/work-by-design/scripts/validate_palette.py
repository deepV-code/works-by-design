#!/usr/bin/env python3
"""Check a scoped palette decision before adopting an open theme; never score taste.

JSON fields: scope (new_open/established/local_fix), selected, basis {kind, reference},
candidates [{id, reason, preview, roles {canvas,surface,text,primary,on_primary}}].
Optional roles, including success, are preserved but not treated as brand colors.
Preview is a local image/SVG/HTML/PDF; HTML fragments must identify real elements.
Only resolved #RRGGBB sRGB samples are checked; native/dynamic colors stay in the host.
"""
from pathlib import Path
import argparse
import colorsys
from html.parser import HTMLParser
import json
import re
from check_contrast import check as check_contrast


class IDs(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        self.ids.update(v for k, v in attrs if k == 'id')


def rgb(value):
    if not isinstance(value, str) or not re.fullmatch(r'#[0-9a-fA-F]{6}', value):
        raise ValueError('Expected resolved #RRGGBB sRGB sample')
    return tuple(int(value[n:n + 2], 16) / 255 for n in (1, 3, 5))


def contrast(a, b):
    return check_contrast(a, b)['ratio']


def traits(value):
    c = rgb(value)
    h, s, v = colorsys.rgb_to_hsv(*c)
    h *= 360
    # Diagnostic bands for this user's recurring defaults, not aesthetic laws.
    warm_tint = v >= .86 and .012 <= max(c) - min(c) and s < .22 and 0 <= h <= 70
    green = 70 <= h <= 175 and s >= .18 and max(c) - min(c) >= .04
    if max(c) - min(c) < .04 or s < .15:
        family = 'achromatic'
    elif green:
        family = 'green'
    elif h < 40 or h >= 325:
        family = 'red-pink'
    elif h < 70:
        family = 'yellow-orange'
    elif h < 220:
        family = 'cyan'
    elif h < 270:
        family = 'blue'
    else:
        family = 'violet'
    return {'warm_tinted_neutral': warm_tint, 'green_family': green, 'family': family}


def local(root, value):
    if not isinstance(value, str) or not value or '://' in value:
        raise ValueError('Expected local evidence path')
    path, _, fragment = value.partition('#')
    p = (root / path).resolve()
    if not p.is_relative_to(root.resolve()) or not p.is_file():
        raise ValueError('Evidence is missing or outside project')
    return p, fragment


def validate(plan, root):
    errors, details = [], []
    scope = plan.get('scope')
    basis = plan.get('basis', {})
    kind = basis.get('kind', 'open') if isinstance(basis, dict) else None
    if scope not in ('new_open', 'established', 'local_fix'):
        errors.append('Unknown scope')
    established = kind in ('user_specified', 'approved_brand', 'required_content')
    if established:
        try:
            local(root, basis.get('reference'))
        except ValueError as error:
            errors.append('Basis: ' + str(error))
    elif kind != 'open':
        errors.append('Unknown basis kind')
    if scope in ('established', 'local_fix'):
        if not established:
            errors.append('Reusing a fixed theme requires its actual source reference')
        return {'status': 'FAIL' if errors else 'EXISTING_SCOPE', 'errors': errors,
                'limits': 'Source existence is checked; an agent must verify actual approval and scope.'}
    candidates = plan.get('candidates', [])
    if not isinstance(candidates, list):
        candidates = []
        errors.append('candidates must be a list')
    if not established and len(candidates) < 2:
        errors.append('Open palette needs a visible alternative before adoption')
    ids, families, previews = set(), set(), set()
    selected = None
    for item in candidates:
        if not isinstance(item, dict):
            errors.append('Invalid candidate')
            continue
        cid = item.get('id')
        if not isinstance(cid, str) or not cid or cid in ids:
            errors.append('Candidate IDs must be unique and nonempty')
        else:
            ids.add(cid)
        if not isinstance(item.get('reason'), str) or not item['reason'].strip():
            errors.append(f'{cid}: missing task-specific selection reason')
        try:
            p, fragment = local(root, item.get('preview'))
            if p.suffix.lower() not in ('.html', '.svg', '.png', '.jpg', '.jpeg', '.webp', '.pdf'):
                raise ValueError('Preview must be a visual artifact, not a written explanation')
            if fragment:
                if p.suffix.lower() != '.html':
                    raise ValueError('Fragments require HTML')
                parser = IDs()
                parser.feed(p.read_text())
                if fragment not in parser.ids:
                    raise ValueError('Preview HTML fragment does not exist')
            key = (str(p), fragment)
            if key in previews:
                raise ValueError('Candidates cannot all point to the same undifferentiated preview')
            previews.add(key)
        except (ValueError, OSError) as error:
            errors.append(f'{cid}: {error}')
        roles = item.get('roles', {})
        try:
            for key in ('canvas', 'surface', 'text', 'primary', 'on_primary'):
                rgb(roles[key])
            background, primary = traits(roles['canvas']), traits(roles['primary'])
            families.add(primary['family'])
            pairs = {name: contrast(roles[a], roles[b]) for name, a, b in (
                ('text/canvas', 'text', 'canvas'), ('text/surface', 'text', 'surface'),
                ('on_primary/primary', 'on_primary', 'primary'))}
            if any(ratio < 4.5 for ratio in pairs.values()):
                errors.append(f'{cid}: normal-text sample contrast below 4.5; repair actual pairs')
            row = {'id': cid, 'canvas': background, 'primary': primary, 'sample_contrast': pairs}
            details.append(row)
            if cid == plan.get('selected'):
                selected = row
        except (KeyError, TypeError, ValueError) as error:
            errors.append(f'{cid}: invalid or incomplete role samples: {error}')
    if not established and len(families) < 2:
        errors.append('Alternatives reuse the same accent family; shade changes are not palette exploration')
    if selected is None:
        errors.append('selected must name a valid candidate')
    elif not established:
        if selected['canvas']['warm_tinted_neutral']:
            errors.append('Unrequested warm-tinted neutral selected as default; use a different supported candidate')
        if selected['primary']['green_family']:
            errors.append('Unrequested green-family theme selected as default, including dark/olive/lime variants')
    return {'status': 'FAIL' if errors else 'PASS', 'errors': errors, 'candidates': details,
            'limits': 'Checks samples, evidence paths and this user default policy only. Hue bands are diagnostics; '
                      'source truth, rendered application, all contrast pairs and taste need actual review. '
                      'A green success status is not a green theme. No replacement hue is prescribed.'}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('decision', type=Path)
    p.add_argument('--root', type=Path, default=Path.cwd())
    args = p.parse_args()
    try:
        plan = json.loads(args.decision.read_text())
        if not isinstance(plan, dict):
            raise ValueError('Decision must be an object')
        result = validate(plan, args.root)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return int(result['status'] == 'FAIL')
    except (OSError, ValueError) as error:
        p.exit(2, f'PALETTE INPUT ERROR: {error}\n')


if __name__ == '__main__':
    raise SystemExit(main())
