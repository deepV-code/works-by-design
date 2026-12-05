from pathlib import Path
import json
import re
import shutil
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from read_reference import read
from sync_runtime_rules import check, runtime_blocks


class KnowledgeRoleTests(unittest.TestCase):
    def fixture(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        target = Path(temp.name) / 'skill'
        shutil.copytree(ROOT, target, ignore=shutil.ignore_patterns('__pycache__', '.DS_Store'))
        return target

    def canonical(self, root):
        return json.loads((root / 'reports/canonical-rules.json').read_text())

    def save(self, root, entries):
        (root / 'reports/canonical-rules.json').write_text(json.dumps(entries, ensure_ascii=False, indent=2) + '\n')

    def set_authority(self, root, entries, cid, refs):
        item = next(x for x in entries if x['canonical_id'] == cid)
        item['condition_authorities'] = refs
        block = runtime_blocks(root)[cid]
        text = re.sub(r'^Condition authorities:.*$', 'Condition authorities: ' + '; '.join(refs), block['text'], flags=re.M)
        path = root / block['reference'].split('#')[0]
        path.write_text(path.read_text().replace(block['text'], text, 1))

    def test_history_is_traceable_without_product_activation(self):
        blocks = runtime_blocks(ROOT)
        result = read(ROOT, blocks['TYP-0052']['reference'])
        entry = result['knowledge_entries'][0]
        self.assertEqual(entry['activation'], 'historical_reference')
        self.assertEqual(entry['status'], 'HISTORICAL_REFERENCE')
        self.assertIn('不作为产品设计要求执行', result['text'])
        self.assertIn('SRC-000237', result['text'])

    def test_source_literals_do_not_become_knowledge_entries(self):
        result = read(ROOT, runtime_blocks(ROOT)['TYP-0074']['reference'])
        self.assertEqual([x['canonical_id'] for x in result['knowledge_entries']], ['TYP-0074'])

    def test_usage_reaches_complete_conditions_with_exceptions(self):
        result = read(ROOT, runtime_blocks(ROOT)['DES-0003']['reference'])
        entry = result['knowledge_entries'][0]
        self.assertEqual(entry['activation'], 'usage')
        texts = [read(ROOT, ref)['text'] for ref in entry['condition_authorities']]
        self.assertTrue(any('transient' in text for text in texts))
        self.assertTrue(any('已有系统组件优先' in text for text in texts))

    def test_diagnostic_refers_to_visible_state_and_access_semantics(self):
        result = read(ROOT, runtime_blocks(ROOT)['CMP-0095']['reference'])
        entry = result['knowledge_entries'][0]
        self.assertEqual(entry['activation'], 'diagnostic')
        self.assertTrue(any('col-0009' in ref for ref in entry['condition_authorities']))
        self.assertTrue(any('cmp-0078' in ref for ref in entry['condition_authorities']))

    def test_hist_reactivation_cannot_be_blessed_by_hash_recording(self):
        root = self.fixture()
        data = self.canonical(root)
        next(x for x in data if x['canonical_id'] == 'TYP-0052')['activation'] = 'rule'
        self.save(root, data)
        result = check(root, update=True)
        self.assertEqual(result['status'], 'FAIL')
        self.assertTrue(any('Historical classification/activation mismatch' in x for x in result['errors']))

    def test_classification_only_drift_is_detected(self):
        root = self.fixture()
        data = self.canonical(root)
        data[0]['record_type'] = 'Principle'
        self.save(root, data)
        self.assertEqual(check(root)['status'], 'FAIL')

    def test_dangling_authority_is_rejected_even_when_fields_match(self):
        root = self.fixture()
        data = self.canonical(root)
        self.set_authority(root, data, 'DES-0001', ['references/typography.md#missing-authority'])
        self.save(root, data)
        result = check(root, update=True)
        self.assertTrue(any('Invalid complete-condition reference' in x for x in result['errors']))

    def test_authority_cycle_is_distinct_from_legal_related_links(self):
        root = self.fixture()
        data = self.canonical(root)
        blocks = runtime_blocks(root)
        self.set_authority(root, data, 'DES-0001', [blocks['CMP-0051']['reference']])
        self.set_authority(root, data, 'CMP-0051', [blocks['DES-0001']['reference']])
        self.save(root, data)
        self.assertTrue(any('Complete-condition authority cycle' in x for x in check(root, update=True)['errors']))

    def test_current_requirement_cannot_target_historical_heading(self):
        root = self.fixture()
        data = self.canonical(root)
        self.set_authority(root, data, 'TYP-0074', [runtime_blocks(root)['TYP-0047']['reference']])
        self.save(root, data)
        self.assertTrue(any('points to historical requirement' in x for x in check(root, update=True)['errors']))


if __name__ == '__main__':
    unittest.main()
