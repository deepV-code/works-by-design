from pathlib import Path
import copy
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from validate_palette import validate, traits


class PaletteTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / 'study.html').write_text('<section id="a"></section><section id="b"></section>')
        self.plan = {'scope': 'new_open', 'basis': {'kind': 'open'}, 'selected': 'a', 'candidates': [
            {'id': 'a', 'reason': 'Current task comparison', 'preview': 'study.html#a',
             'roles': {'canvas': '#FFFFFF', 'surface': '#F5F5F5', 'text': '#111111',
                       'primary': '#6B21A8', 'on_primary': '#FFFFFF', 'success': '#15803D'}},
            {'id': 'b', 'reason': 'Different task emphasis', 'preview': 'study.html#b',
             'roles': {'canvas': '#101010', 'surface': '#202020', 'text': '#FFFFFF',
                       'primary': '#EF4444', 'on_primary': '#111111'}}]}

    def test_open_non_green_theme_allows_green_success_status(self):
        self.assertEqual('PASS', validate(self.plan, self.root)['status'])

    def test_same_accent_family_cannot_fake_exploration_with_shades(self):
        self.plan['candidates'][1]['roles'].update(primary='#581C87', on_primary='#FFFFFF')
        self.assertTrue(any('same accent family' in x for x in validate(self.plan, self.root)['errors']))

    def test_warm_default_requires_real_fixed_palette_basis(self):
        self.plan['candidates'][0]['roles']['canvas'] = '#F4F1EB'
        self.assertTrue(any('warm-tinted' in x for x in validate(self.plan, self.root)['errors']))

    def test_dark_green_and_lime_themes_are_both_detected(self):
        for color, on in [('#25372F', '#FFFFFF'), ('#C8F36A', '#111111')]:
            with self.subTest(color=color):
                self.plan['candidates'][0]['roles'].update(primary=color, on_primary=on)
                self.assertTrue(any('green-family' in x for x in validate(self.plan, self.root)['errors']))

    def test_explicit_brand_is_preserved_and_must_have_source(self):
        plan = copy.deepcopy(self.plan)
        plan.update(scope='established', basis={'kind': 'approved_brand', 'reference': 'brand.md'})
        self.assertEqual('FAIL', validate(plan, self.root)['status'])
        (self.root / 'brand.md').write_text('Existing approved palette; actual scope must be read.')
        self.assertEqual('EXISTING_SCOPE', validate(plan, self.root)['status'])

    def test_user_specified_green_is_not_a_global_ban(self):
        (self.root / 'brief.md').write_text('User specifies the existing green theme.')
        self.plan['basis'] = {'kind': 'user_specified', 'reference': 'brief.md'}
        self.plan['candidates'][0]['roles'].update(canvas='#F4F1EB', primary='#25372F')
        self.assertEqual('PASS', validate(self.plan, self.root)['status'])

    def test_local_fix_does_not_trigger_full_palette_research(self):
        (self.root / 'profile.md').write_text('Existing theme and local change scope')
        plan = {'scope': 'local_fix', 'basis': {'kind': 'approved_brand', 'reference': 'profile.md'}}
        self.assertEqual('EXISTING_SCOPE', validate(plan, self.root)['status'])

    def test_text_only_missing_and_duplicate_visual_evidence_fail(self):
        for preview in ['DESIGN.md', 'study.html#missing', 'study.html#a']:
            with self.subTest(preview=preview):
                (self.root / 'DESIGN.md').write_text('A and B were compared')
                self.plan['candidates'][1]['preview'] = preview
                self.assertEqual('FAIL', validate(self.plan, self.root)['status'])

    def test_missing_selected_and_unsupported_colors_fail(self):
        self.plan['selected'] = 'missing'
        self.assertEqual('FAIL', validate(self.plan, self.root)['status'])
        self.plan['selected'] = 'a'
        self.plan['candidates'][0]['roles']['primary'] = 'oklch(60% .2 160)'
        self.assertEqual('FAIL', validate(self.plan, self.root)['status'])

    def test_low_contrast_samples_cannot_pass_on_palette_diversity(self):
        self.plan['candidates'][0]['roles']['text'] = '#FFFFFF'
        self.assertTrue(any('contrast' in x for x in validate(self.plan, self.root)['errors']))

    def test_no_fixed_blue_replacement_and_neutral_canvas(self):
        self.assertFalse(traits('#F2F2F7')['warm_tinted_neutral'])
        self.plan['candidates'][0]['roles'].update(primary='#202020')
        self.assertEqual('PASS', validate(self.plan, self.root)['status'])


if __name__ == '__main__':
    unittest.main()
