from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from route_task import PLATFORMS, ROUTES, STAGES, route


class PlatformRoutingTests(unittest.TestCase):
    def test_cross_platform_topics_load_real_scoped_sections(self):
        for platform in ('web', 'android', 'shared'):
            for task in ROUTES:
                with self.subTest(platform=platform, task=task):
                    output = route([task], platform=platform, mode='design')
                    refs = [item['reference'] for item in output['load_plan']]
                    self.assertIn(f'references/platform-design.md#{platform}', refs)
                    self.assertGreaterEqual(len(refs), 2)
                    self.assertEqual(len(set(refs)), len(refs))
                    self.assertTrue(all(ref.startswith('references/platform-design.md#') for ref in refs))
                    self.assertTrue(all(item['characters'] for item in output['load_plan']))
                    self.assertEqual([], output['rule_topics'])

    def test_every_stage_is_available_without_guessing_a_topic(self):
        for platform in PLATFORMS:
            for stage in STAGES:
                with self.subTest(platform=platform, stage=stage):
                    plan = route([], platform=platform, stage=stage, mode='design')['load_plan']
                    self.assertEqual('references/product-stages.md#' + stage.lower(), plan[0]['reference'])

    def test_web_audit_includes_input_and_evidence(self):
        plan = route(['accessibility'], platform='web', mode='audit')['load_plan']
        self.assertTrue(any(item['reference'].endswith('#无障碍与输入') for item in plan))
        self.assertTrue(any(item['stage'] == 'acceptance' for item in plan))

    def test_rejects_apple_host_option_for_other_platforms(self):
        with self.assertRaises(ValueError):
            route(['state'], platform='android', framework='swiftui')

    def test_stage_defaults_and_legacy_topic_defaults(self):
        for stage, mode in [('S2', 'design'), ('S8', 'implementation'), ('S9', 'audit')]:
            result = route([], stage=stage)
            self.assertEqual(('shared', mode), (result['platform'], result['mode']))
            self.assertFalse(any('swiftui' in path for path in result['references']))
        self.assertEqual('ios', route(['color'])['platform'])
        self.assertEqual('implementation', route(['color'])['mode'])

    def test_color_handoff_changes_across_stages(self):
        for platform in ('web', 'android', 'ios'):
            early = route(['color'], stage='S2', platform=platform)
            behavior = route(['color'], stage='S3', platform=platform)
            sample = route(['color'], stage='S6', platform=platform)
            review = route(['color'], stage='S9', platform=platform)
            self.assertEqual(['density'], early['active_topics'])
            self.assertEqual(['state'], behavior['active_topics'])
            self.assertEqual(['color'], early['deferred_detail'])
            self.assertEqual(['color'], sample['active_topics'])
            self.assertEqual(4, len({r['handoff'] for r in (early, behavior, sample, review)}))
            self.assertTrue(any(x['stage'] == 'acceptance' for x in review['load_plan']))

    def test_android_motion_refines_state_when_due(self):
        early = route(['state', 'motion'], platform='android', stage='S3')
        self.assertEqual(['state'], early['active_topics'])
        self.assertEqual(['motion'], early['deferred_detail'])
        later = route(['state', 'motion'], platform='android', stage='S7')
        sections = [x['reference'].split('#')[-1] for x in later['load_plan']]
        self.assertIn('动效与反馈', sections)
        self.assertIn('操作与状态', sections)

    def test_cross_stage_facets_have_an_action_and_a_deferred_detail(self):
        for platform in PLATFORMS:
            for stage, topic in [('S4', 'typography'), ('S3', 'feedback')]:
                result = route([topic], platform=platform, stage=stage)
                facet = result['topic_facets'][topic]
                self.assertNotEqual(facet['use_now'], facet['defer'])
                self.assertTrue(any(item['reference'].endswith('#' + facet['use_now'])
                                    for item in result['load_plan']))

    def test_each_ios_s9_topic_has_a_matching_acceptance_section(self):
        required = {'state': '原生组件验收', 'navigation': '导航验收', 'accessibility': '辅助技术任务验收'}
        for topic in ROUTES:
            plan = route([topic], platform='ios', stage='S9')['load_plan']
            checks = [item['reference'] for item in plan if item['stage'] == 'acceptance']
            self.assertTrue(checks, topic)
            if topic in required:
                self.assertIn('references/testing-specification.md#' + required[topic], checks)

    def test_audit_inherits_each_design_facet(self):
        for platform in PLATFORMS:
            for stage, topic in [('S4', 'typography'), ('S4', 'dynamic-type'), ('S3', 'motion'), ('S3', 'feedback')]:
                design = route([topic], stage=stage, platform=platform)
                audit = route([topic], stage=stage, platform=platform, mode='audit')
                self.assertEqual(design['topic_facets'], audit['topic_facets'])
                section = design['topic_facets'][topic]['use_now']
                self.assertTrue(any(item['stage'] == 'acceptance' and item['reference'].endswith('#' + section)
                                    for item in audit['load_plan']))

    def test_web_navigation_acceptance_is_scoped(self):
        for platform, topic, expected in [('web', 'navigation', True), ('web', 'accessibility', True),
                                          ('web', 'color', False), ('android', 'navigation', False)]:
            plan = route([topic], stage='S9', platform=platform)['load_plan']
            self.assertEqual(expected, any(item['reference'].endswith('#web-导航验收') for item in plan))

    def test_icon_review_matches_asset_family(self):
        for stage in (None, 'S7', 'S9'):
            for kind in (None, 'system', 'custom', 'mixed'):
                plan = route(['icons'], stage=stage, mode='audit', platform='ios', icon_kind=kind)['load_plan']
                refs = {x['reference'].split('#')[-1]: x['stage'] for x in plan}
                self.assertEqual(kind != 'custom', '原生符号验收' in refs)
                self.assertEqual(kind != 'system', '自定义图标验收' in refs)
                if kind != 'system':
                    self.assertEqual('acceptance' if kind else 'when_needed', refs['自定义图标验收'])
