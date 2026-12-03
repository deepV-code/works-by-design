from pathlib import Path
import copy,importlib.util,json,shutil,tempfile,unittest
ROOT=Path(__file__).resolve().parents[1]
def module(name):
 s=importlib.util.spec_from_file_location(name,ROOT/'scripts'/f'{name}.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
skill=module('validate_skill');token=module('validate_tokens');scan=module('scan_swift')
class IntegrityTests(unittest.TestCase):
 def fixture(self):
  temp=tempfile.TemporaryDirectory();self.addCleanup(temp.cleanup);p=Path(temp.name)/'skill'
  shutil.copytree(ROOT,p,ignore=shutil.ignore_patterns('__pycache__'));return p
 def test_source_ledger_baseline(self):self.assertEqual(skill.audit(ROOT)['errors'],[])
 def test_deleted_source_record_is_rejected(self):
  p=self.fixture();f=p/'reports/G1_SOURCE_LEDGER.jsonl';r=f.read_text().split('\n');f.write_text('\n'.join(r[1:]));self.assertEqual(skill.audit(p)['status'],'FAIL')
 def test_modified_source_is_rejected(self):
  p=self.fixture();f=p/'source/modern-ios-design-rules-original.txt';f.chmod(0o644);f.write_bytes(f.read_bytes()+b'changed');self.assertEqual(skill.audit(p)['status'],'FAIL')
 def test_priority_corruption_is_rejected(self):
  p=self.fixture();f=p/'reports/canonical-rules.json';d=json.loads(f.read_text());d[0]['canonical_priority']='GLOBAL';f.write_text(json.dumps(d));self.assertEqual(skill.audit(p)['status'],'FAIL')
 def test_dangling_related_rule_is_rejected(self):
  p=self.fixture();f=p/'reports/canonical-rules.json';d=json.loads(f.read_text());d[0]['related_rules'].append('DES-9999');f.write_text(json.dumps(d));self.assertEqual(skill.audit(p)['status'],'FAIL')
 def test_duplicate_canonical_is_rejected(self):
  p=self.fixture();f=p/'reports/canonical-rules.json';d=json.loads(f.read_text());d.append(copy.deepcopy(d[0]));f.write_text(json.dumps(d));self.assertEqual(skill.audit(p)['status'],'FAIL')
 def test_broken_local_link_is_rejected(self):
  p=self.fixture();f=p/'SKILL.md';f.write_text(f.read_text()+'\n[bad](references/missing-file.md)');self.assertEqual(skill.audit(p)['status'],'FAIL')
 def test_broken_anchor_is_rejected(self):
  p=self.fixture();f=p/'SKILL.md';f.write_text(f.read_text()+'\n[bad](references/color-system.md#missing-anchor)');self.assertTrue(any('anchor' in e for e in skill.audit(p)['errors']))
 def test_anchor_in_code_fence_is_not_a_heading(self):
  p=self.fixture();f=p/'SKILL.md';f.write_text(f.read_text()+'\n```md\n# Imaginary Heading\n```\n[bad](#imaginary-heading)');self.assertEqual(skill.audit(p)['status'],'FAIL')
 def test_unregistered_canonical_is_rejected(self):
  p=self.fixture();f=p/'references/canonical-id-registry.json';d=json.loads(f.read_text());d.pop(next(iter(d)));f.write_text(json.dumps(d));self.assertEqual(skill.audit(p)['status'],'FAIL')
 def test_unexplained_registry_id_is_rejected(self):
  p=self.fixture();f=p/'references/canonical-id-registry.json';d=json.loads(f.read_text());d['probe']='CMP-9999';f.write_text(json.dumps(d));self.assertEqual(skill.audit(p)['status'],'FAIL')
 def test_reserved_id_is_not_reusable(self):
  p=self.fixture();f=p/'references/canonical-id-registry.json';d=json.loads(f.read_text());d['probe']='CMP-0050';f.write_text(json.dumps(d));self.assertEqual(skill.audit(p)['status'],'FAIL')
 def test_frontmatter_rejects_ambiguous_names_and_long_description(self):
  p=self.fixture();f=p/'SKILL.md'
  for name,description in [('bad--name','valid'),('-bad','valid'),('valid','x'*1025)]:
   with self.subTest(name=name):
    f.write_text(f'---\nname: {name}\ndescription: {description}\n---\n');self.assertRaises(ValueError,skill.frontmatter,f)
 def test_invalid_frontmatter_rejected(self):
  p=self.fixture();f=p/'SKILL.md';f.write_text('---\nname: Invalid NAME\ndescription: text\n---\n');self.assertRaises(ValueError,skill.frontmatter,f)
class TokenTests(unittest.TestCase):
 def setUp(self):
  self.d=json.loads((ROOT/'assets/examples/design-tokens.json').read_text());self.s=json.loads((ROOT/'assets/schemas/design-token.schema.json').read_text())
 def test_valid_reference_tokens(self):self.assertEqual(token.validate(self.d,self.s),[])
 def test_alias_cycle_rejected(self):
  self.d['tokens']['primitive.ink'].pop('values');self.d['tokens']['primitive.ink']['alias']='semantic.text.primary';self.assertTrue(any('cycle' in e for e in token.validate(self.d,self.s)))
 def test_missing_theme_rejected(self):
  del self.d['tokens']['primitive.ink']['values']['dark'];self.assertTrue(token.validate(self.d,self.s))
 def test_missing_alias_target_rejected(self):
  self.d['tokens']['semantic.text.primary']['alias']='absent.token';self.assertTrue(any('missing alias' in e for e in token.validate(self.d,self.s)))
 def test_bool_not_dimension(self):
  self.d['tokens']['semantic.text.inline']['values']['light']=True;self.assertTrue(token.validate(self.d,self.s))
 def test_double_source_rejected(self):
  self.d['tokens']['semantic.text.primary']['values']={k:'#111111' for k in token.MODES};self.assertTrue(token.validate(self.d,self.s))
 def test_unknown_rule_rejected(self):self.assertTrue(token.validate(self.d,self.s,set()))
class StaticHints(unittest.TestCase):
 def test_bad_text_adaptation_detected(self):
  with tempfile.TemporaryDirectory() as t:
   p=Path(t)/'Bad.swift';p.write_text('Text(title).minimumScaleFactor(0.3)');self.assertIn('TEXT_SCALE',[x['code'] for x in scan.scan(p)])
 def test_glass_remains_review_hint(self):
  with tempfile.TemporaryDirectory() as t:
   p=Path(t)/'Glass.swift';p.write_text('control.glassEffect()');self.assertEqual(scan.scan(p)[0]['status'],'REVIEW_REQUIRED')
 def test_comment_is_not_code(self):
  with tempfile.TemporaryDirectory() as t:
   p=Path(t)/'Good.swift';p.write_text('// Text(title).minimumScaleFactor(0.3)\nText(title).font(.body)');self.assertEqual(scan.scan(p),[])
if __name__=='__main__':unittest.main()
