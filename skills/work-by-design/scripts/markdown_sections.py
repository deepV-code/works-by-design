"""Markdown heading anchors and complete sections for local references (standard library)."""
import re
import unicodedata


def slug(text):
    text = re.sub(r'<[^>]*>', '', text).strip().lower()
    text = ''.join(c for c in text if unicodedata.category(c)[0] in 'LN' or c in '_- ')
    return text.replace(' ', '-')


def headings(text):
    result, seen, emitted, fence = [], {}, set(), None
    for number, line in enumerate(text.splitlines(), 1):
        marker = re.match(r'^\s{0,3}(`{3,}|~{3,})', line)
        if marker:
            chars = marker[1]
            if fence is None:
                fence = (chars[0], len(chars))
            elif chars[0] == fence[0] and len(chars) >= fence[1]:
                fence = None
            continue
        if fence:
            continue
        match = re.match(r'^(#{1,6})\s+(.+?)(?:\s+#+)?\s*$', line)
        if match:
            title = match[2]
            base = slug(title)
            count = seen.get(base, 0)
            anchor = base if not count else f'{base}-{count}'
            while anchor in emitted:
                count += 1
                anchor = f'{base}-{count}'
            seen[base] = count + 1
            emitted.add(anchor)
            result.append({'line': number, 'level': len(match[1]), 'title': title, 'anchor': anchor})
    return result


def section(text, anchor=None):
    lines = text.splitlines(keepends=True)
    if not anchor:
        return {'start_line': 1, 'end_line': len(lines), 'text': text}
    entries = headings(text)
    for index, entry in enumerate(entries):
        if entry['anchor'] != anchor:
            continue
        end = next((h['line'] - 1 for h in entries[index + 1:] if h['level'] <= entry['level']), len(lines))
        return {'start_line': entry['line'], 'end_line': end,
                'text': ''.join(lines[entry['line'] - 1:end])}
    raise ValueError('Unknown Markdown anchor: ' + anchor)
