from pathlib import Path
import importlib.util
import json
import shutil
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from sync_runtime_rules import check
from read_reference import read


class RuntimeSyncTests(unittest.TestCase):
    def fixture(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name) / 'skill'
        shutil.copytree(ROOT, root, ignore=shutil.ignore_patterns('__pycache__', '.DS_Store'))
        return root

    def test_runtime_baseline(self):
        self.assertEqual(check(ROOT)['status'], 'PASS')

    def test_free_prose_change_is_detected(self):
        root = self.fixture()
        path = root / 'references/rules/E2.md'
        path.write_text(path.read_text().replace('以用户任务和内容结构决定导航。', '任意重排导航。', 1))
        self.assertTrue(any('INT-0001' in error for error in check(root)['errors']))

    def test_field_change_cannot_be_blessed_by_recording_hash(self):
        root = self.fixture()
        path = root / 'references/rules/B.md'
        path.write_text(path.read_text().replace('Conditions: ', 'Conditions: WRONG ', 1))
        self.assertTrue(any('field differs' in error for error in check(root, update=True)['errors']))

    def test_canonical_only_change_is_detected(self):
        root = self.fixture()
        path = root / 'reports/canonical-rules.json'
        data = json.loads(path.read_text())
        data[0]['conditions'] = 'silently changed'
        path.write_text(json.dumps(data))
        self.assertEqual(check(root)['status'], 'FAIL')

    def test_migrated_sources_remain_exact(self):
        ledger = {item['source_record_key']: item for item in
                  [json.loads(line) for line in (ROOT / 'reports/G1_SOURCE_LEDGER.jsonl').read_text().split('\n') if line]}
        archive = json.loads((ROOT / 'reports/runtime-source-excerpts.json').read_text())
        self.assertEqual(len(archive['blocks']), 40)
        for block in archive['blocks']:
            raw = block['exact_runtime_block'].split('```text\n', 1)[1].split('\n```', 1)[0]
            self.assertEqual(raw, ledger[block['source_record_key']]['original_text'])

    def test_reader_rejects_escape_and_keeps_conditions(self):
        self.assertRaises(ValueError, read, ROOT, '../AGENTS.md')
        result = read(ROOT, 'references/color-system.md#品牌色与类别色的落点')
        self.assertIn('图表系列与图例', result['text'])
        self.assertIn('不规定一张卡片只能有一种颜色', result['text'])


if __name__ == '__main__':
    unittest.main()
