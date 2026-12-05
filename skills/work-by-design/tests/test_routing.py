from pathlib import Path
import importlib.util,unittest
ROOT=Path(__file__).resolve().parents[1];s=importlib.util.spec_from_file_location('route',ROOT/'scripts/route_task.py');r=importlib.util.module_from_spec(s);s.loader.exec_module(r)
class RoutingTests(unittest.TestCase):
 def test_icons_reaches_system_and_custom_decisions(self):
  result=r.route(['icons'],mode='audit')
  self.assertIn('references/icons-and-graphics.md',result['references'])
  self.assertIn('references/rules/D2.md',result['rule_topics'])
  self.assertIn('references/rules/D3.md',result['rule_topics'])
 def test_color_loads_grouping_before_editing(self):
  plan=r.route(['color'])['load_plan']
  required=[p['reference'] for p in plan if p['stage']=='before_change']
  self.assertIn('references/color-system.md#品牌色与类别色的落点',required)
  self.assertIn('references/layout-and-information-architecture.md#将信息转为视觉决策',required)
  self.assertTrue(all(p['start_line']<=p['end_line'] and p['characters']>0 for p in plan))
 def test_multidomain_section_plan_is_deduplicated(self):
  plan=r.route(['color','hierarchy'])['load_plan']
  keys=[(p['reference'],p['stage']) for p in plan]
  self.assertEqual(len(keys),len(set(keys)))
 def test_adjacent_topics_have_valid_complete_sections(self):
  for task in ['icons','typography','navigation','chart']:
   with self.subTest(task=task):
    plan=r.route([task],mode='audit')['load_plan']
    self.assertTrue(any(p['stage']=='before_change' for p in plan))
    self.assertTrue(any(p['stage']=='acceptance' for p in plan))
    self.assertTrue(all('#' in p['reference'] and p['characters']>0 for p in plan))
 def test_routes_reach_real_nonempty_rules(self):
  for task in r.ROUTES:
   with self.subTest(task=task):
    result=r.route([task]);self.assertTrue(result['rule_topics'])
    for path in result['references']+result['rule_topics']:
     self.assertTrue((ROOT/path).is_file(),path);self.assertGreater((ROOT/path).stat().st_size,100)
 def test_multidomain_keeps_both_concerns(self):
  paths=r.route(['navigation','state'])['rule_topics'];self.assertIn('references/rules/E2.md',paths);self.assertIn('references/rules/E4.md',paths)
 def test_uikit_adapter_does_not_force_swiftui(self):
  paths=r.route(['card'],'uikit')['references'];self.assertIn('references/uikit-hybrid-guide.md',paths);self.assertNotIn('references/swiftui-implementation-guide.md',paths)
 def test_design_mode_does_not_load_implementation_unconditionally(self):self.assertNotIn('references/swiftui-implementation-guide.md',r.route(['dashboard'],mode='design')['references'])
 def test_design_requests_reach_page_strategy_before_visual_choices(self):
  for task in r.ROUTES:
   with self.subTest(task=task):
    result=r.route([task],mode='design')
    self.assertIn('references/design-principles.md',result['references'])
    self.assertIn('references/rules/A.md',result['rule_topics'])
 def test_data_and_brand_routes_include_decision_rules_in_implementation(self):
  for task in ['dashboard','chart','brand']:
   with self.subTest(task=task):
    result=r.route([task])
    self.assertIn('references/design-principles.md',result['references'])
    self.assertIn('references/rules/A.md',result['rule_topics'])
 def test_chart_route_reaches_color_semantics(self):
  result=r.route(['chart'])
  self.assertIn('references/color-system.md',result['references'])
  self.assertIn('references/rules/B.md',result['rule_topics'])
 def test_hierarchy_audit_reaches_layout_and_evidence_methods(self):
  result=r.route(['hierarchy'],mode='audit')
  self.assertIn('references/layout-and-information-architecture.md',result['references'])
  self.assertIn('references/testing-specification.md',result['references'])
  self.assertIn('references/rules/C1.md',result['rule_topics'])
  self.assertNotIn('references/swiftui-implementation-guide.md',result['references'])
 def test_dynamic_type_reaches_hierarchy_rules(self):
  self.assertIn('references/rules/C1.md',r.route(['dynamic-type'])['rule_topics'])
 def test_spatial_route_reaches_spacing_and_adaptive_decisions(self):
  result=r.route(['spatial'])
  self.assertIn('references/design-tokens-specification.md',result['references'])
  self.assertIn('references/responsive-and-platform-compatibility.md',result['references'])
  self.assertIn('references/rules/C2.md',result['rule_topics'])
 def test_widget_route_reaches_system_margin_evidence(self):
  result=r.route(['widget'])
  self.assertIn('references/widgets-and-live-activities.md',result['references'])
  self.assertIn('references/official-platform-compatibility.md',result['references'])
  self.assertIn('references/rules/C2.md',result['rule_topics'])
  self.assertIn('references/rules/C5.md',result['rule_topics'])
 def test_responsive_route_reaches_spatial_context(self):
  self.assertIn('references/layout-and-information-architecture.md',r.route(['responsive'])['references'])
 def test_shared_engineering_routes_reach_their_own_contracts(self):
  for task,guide,topic in [
   ('tokens','design-tokens-specification','F1'),
   ('shared-component','component-contracts','F2'),
  ]:
   with self.subTest(task=task):
    result=r.route([task],framework='uikit')
    self.assertIn(f'references/{guide}.md',result['references'])
    self.assertEqual(result['rule_topics'],[f'references/rules/{topic}.md','references/rules/F6.md'])
    self.assertIn('references/uikit-hybrid-guide.md',result['references'])
    self.assertNotIn('references/swiftui-implementation-guide.md',result['references'])
 def test_density_modes_reach_decisions_and_task_evidence(self):
  for mode in ['design','implementation','audit']:
   with self.subTest(mode=mode):
    result=r.route(['density'],mode=mode)
    self.assertIn('references/layout-and-information-architecture.md',result['references'])
    self.assertIn('references/testing-specification.md',result['references'])
    self.assertIn('references/rules/C3.md',result['rule_topics'])
    self.assertEqual('references/swiftui-implementation-guide.md' in result['references'],mode=='implementation')
 def test_container_routes_reach_information_choice_rules(self):
  for task in ['card','chart']:
   with self.subTest(task=task):
    result=r.route([task],mode='design')
    self.assertIn('references/layout-and-information-architecture.md',result['references'])
    self.assertIn('references/rules/C3.md',result['rule_topics'])
 def test_live_activity_route_reaches_presentations_and_availability_by_mode(self):
  for mode in ['design','implementation','audit']:
   with self.subTest(mode=mode):
    result=r.route(['live-activity'],mode=mode)
    self.assertIn('references/widgets-and-live-activities.md',result['references'])
    self.assertIn('references/official-platform-compatibility.md',result['references'])
    self.assertIn('references/rules/C5.md',result['rule_topics'])
    self.assertEqual('references/swiftui-implementation-guide.md' in result['references'],mode=='implementation')
    if mode=='audit':self.assertIn('references/testing-specification.md',result['references'])
if __name__=='__main__':unittest.main()
