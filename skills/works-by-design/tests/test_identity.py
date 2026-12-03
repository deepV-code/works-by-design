from pathlib import Path
import json
import shutil
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from skill_identity import identity, compare, file_hashes
from markdown_sections import headings, section


class IdentityTests(unittest.TestCase):
    def test_reference_change_changes_payload_even_when_entry_is_unchanged(self):
        with tempfile.TemporaryDirectory() as tmp:
            left, right = Path(tmp) / 'a', Path(tmp) / 'b'
            for root in (left, right):
                root.mkdir()
                (root / 'SKILL.md').write_text('same entry')
                (root / 'reference.md').write_text('before')
            (right / 'reference.md').write_text('after')
            result = compare(left, right)
            self.assertEqual(result['source']['entry_sha256'], result['comparison']['entry_sha256'])
            self.assertFalse(result['payload_identical'])
            self.assertEqual(result['different_files'], ['reference.md'])

    def test_stale_manifest_is_detected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'SKILL.md').write_text('entry')
            (root / 'RELEASE_MANIFEST.json').write_text(json.dumps({'files': file_hashes(root)}))
            self.assertTrue(identity(root)['manifest_matches_files'])
            (root / 'SKILL.md').write_text('changed')
            self.assertFalse(identity(root)['manifest_matches_files'])

    def test_complete_section_keeps_nested_exceptions(self):
        text = '# Title\n## Decision\nDo this\n### Exception\nKeep this\n## Next\nOther\n'
        result = section(text, 'decision')
        self.assertIn('Keep this', result['text'])
        self.assertNotIn('Other', result['text'])

    def test_duplicate_unicode_headings(self):
        entries = headings('# 中文 / SDK\n## Same\n## Same\n')
        self.assertEqual([h['anchor'] for h in entries], ['中文--sdk', 'same', 'same-1'])
        self.assertRaises(ValueError, section, '# Title', 'missing')
