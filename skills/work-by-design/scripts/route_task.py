#!/usr/bin/env python3
"""Resolve explicit task categories into a small, traceable reference set; no language-model classification."""
from pathlib import Path
import argparse,json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from read_reference import read
ROUTES={
 'content-discipline':(['platform-design.md'],['C3']),
 'color':(['color-system.md','design-tokens-specification.md'],['B']),
 'icons':(['icons-and-graphics.md','custom-iconography.md'],['D2','D3']),
 'typography':(['typography.md'],['D1']),
 'control':(['components-and-interactions.md','component-contracts.md'],['E1']),
 'shape':(['layout-and-information-architecture.md','components-and-interactions.md'],['C2','C4']),
 'material':(['visual-language-and-materials.md','graphic-language.md'],['E7']),
 'refinement':(['testing-specification.md'],['E8']),
 'tokens':(['design-tokens-specification.md'],['F1','F6']),
 'shared-component':(['component-contracts.md'],['F2','F6']),
 'density':(['layout-and-information-architecture.md','testing-specification.md'],['C3']),
 'spatial':(['layout-and-information-architecture.md','design-tokens-specification.md','responsive-and-platform-compatibility.md'],['C1','C2','F4']),
 'widget':(['widgets-and-live-activities.md','layout-and-information-architecture.md','official-platform-compatibility.md'],['C2','C5']),
 'live-activity':(['widgets-and-live-activities.md','official-platform-compatibility.md'],['C5']),
 'hierarchy':(['layout-and-information-architecture.md','testing-specification.md'],['C1','C2','C3']),
 'dashboard':(['design-principles.md','layout-and-information-architecture.md','data-visualization.md'],['A','C1','C2','C3','C6','E4']),
 'card':(['layout-and-information-architecture.md','components-and-interactions.md','component-contracts.md'],['C3','C4','E3','E7']),
 'brand':(['design-principles.md','color-system.md','design-tokens-specification.md','testing-specification.md'],['A','B','D4','F1']),
 'dark':(['color-system.md','accessibility-specification.md','testing-specification.md'],['B','F3','E7']),
 'graphics':(['graphic-language.md','testing-specification.md'],['D4']),
 'responsive':(['responsive-and-platform-compatibility.md','layout-and-information-architecture.md'],['C2','F4']),
 'navigation':(['navigation.md','components-and-interactions.md'],['E2','F5']),
 'chart':(['data-visualization.md','layout-and-information-architecture.md','design-principles.md','color-system.md'],['A','B','C3','C6','E4']),
 'glass':(['visual-language-and-materials.md','official-platform-compatibility.md'],['A','E7']),
 'motion':(['motion-and-feedback.md','official-platform-compatibility.md'],['E5']),
 'feedback':(['motion-and-feedback.md','official-platform-compatibility.md'],['E6']),
 'dynamic-type':(['typography.md','accessibility-specification.md'],['C1','D1','F3','F4']),
 'audit':(['testing-specification.md'],['E8','F6','F7','F8']),
 'state':(['component-contracts.md'],['E1','E3','E4','F5']),
 'accessibility':(['accessibility-specification.md'],['D1','D2','E8']),
 'visual-regression':(['testing-specification.md'],['F7','F8'])}

# These sections are complete decision units, not individual sentences or fixed reading quotas.
PILOT={
 'content-discipline': [
  ('platform-design.md#界面内容纪律','before_change','判断内容职责、必要性及取舍，保护语义和有价值的表达'),
  ('platform-design.md#内容精简复验','acceptance','对照实际页面与任务，同时检查冗余和必要信息缺失')],
 'spatial': [
  ('layout-and-information-architecture.md#空间构图与间距决策','before_change','Compare spatial relationships using representative content'),
  ('testing-specification.md#空间构图审查','acceptance','Check the composition under the target constraints')],
 'color': [
  ('color-system.md#决策与产出','before_change','Identify approved roles and the affected task'),
  ('color-system.md#品牌色与类别色的落点','before_change','Choose color roles within the actual group'),
  ('layout-and-information-architecture.md#将信息转为视觉决策','before_change','Keep reading and action priority while changing emphasis'),
  ('color-system.md#为鲜明的多类别界面选色','when_needed','Exploring an open multicolor choice or applying an adopted vivid direction within scope'),
  ('color-system.md#浅深外观的背景标准','when_needed','Background or surface roles change'),
  ('testing-specification.md#色彩与品牌验收','acceptance','Check the whole group and actual pairings')],
 'hierarchy': [
  ('layout-and-information-architecture.md#将信息转为视觉决策','before_change','Set task priority before changing emphasis'),
  ('testing-specification.md#视觉层级审查方法','acceptance','Check actual reading and comparison structure')],
 'density': [
  ('layout-and-information-architecture.md#信息密度与内容组织决策','before_change','Choose grouping and disclosure from the task'),
  ('testing-specification.md#信息组织的任务验收','acceptance','Verify preserved access and comparison')]
}

# Promote section extraction, not unproven visual prescriptions, to adjacent topics.
PILOT.update({
 'motion': [
  ('motion-and-feedback.md#动效与空间连续性决策','before_change','Apply Apple host semantics after choosing shared motion intent'),
  ('official-platform-compatibility.md#e5-动效核验','when_needed','Choosing or changing a platform animation API or deployment fallback'),
  ('testing-specification.md#动效与空间连续性验收','acceptance','Exercise actual transitions, interruptions and relevant environment settings')],
 'icons': [
  ('icons-and-graphics.md#符号选择与组件配置','before_change','Choose semantic system symbols and host configuration'),
  ('custom-iconography.md#选择资产路径','when_needed','Custom artwork or a custom icon family is actually needed'),
  ('testing-specification.md#原生符号验收','acceptance','Verify visible symbol and implementation separately')],
 'typography': [
  ('typography.md#系统字体与项目角色','before_change','Preserve the host typography roles'),
  ('typography.md#字号字重与视觉重量','before_change','Check hierarchy before tuning size or weight'),
  ('typography.md#文字设置与布局适配','when_needed','Content length, text settings or available space changes'),
  ('testing-specification.md#文字视觉重量验收','acceptance','Check actual rendered text and reachability')],
 'navigation': [
  ('navigation.md#顶层与局部路径','before_change','Identify destinations and preserve progress and return context'),
  ('navigation.md#手机端导航选型与呈现','when_needed','Creating or redesigning a phone tab bar within authorized scope'),
  ('navigation.md#搜索外部入口与恢复','when_needed','Search, deep links or restoration changes'),
  ('testing-specification.md#导航验收','acceptance','Exercise switching, return and applicable window changes')],
 'chart': [
  ('data-visualization.md#图表决策工作法','before_change','Preserve the actual relationship, units and comparable data'),
  ('color-system.md#色彩科学与数据编码','when_needed','Changing the variable encoded by color or its palette'),
  ('testing-specification.md#图表数据与展示验收','acceptance','Verify real values, missing states and series identification')]
})

def load_plan(tasks, root):
 plan=[];seen=set()
 for task in tasks:
  for reference,stage,reason in PILOT.get(task,[]):
   key=(reference,stage)
   if key in seen:continue
   seen.add(key);item=read(root,'references/'+reference)
   plan.append({'reference':'references/'+reference,'stage':stage,'reason':reason,
                'start_line':item['start_line'],'end_line':item['end_line'],'characters':item['characters']})
 return plan
def ios_route(tasks,framework,mode):
 refs=['rule-authority-matrix.md','project-adaptation.md'];topics=[]
 if mode=='design':refs+=['design-principles.md'];topics+=['A']
 for task in tasks:
  r,t=ROUTES[task];refs+=r;topics+=t
 if mode=='implementation':refs+=['swiftui-implementation-guide.md' if framework=='swiftui' else 'uikit-hybrid-guide.md']
 if mode=='audit':refs+=['testing-specification.md']
 references=list(dict.fromkeys('references/'+r for r in refs));rules=list(dict.fromkeys('references/rules/'+t+'.md' for t in topics))
 plan=load_plan(tasks,Path(__file__).resolve().parents[1])
 return {'mode':mode,'task_categories':tasks,'load_plan':plan,'references':references,'rule_topics':rules,
         'section_characters':sum(p['characters'] for p in plan),
         'limits':'Explicit categories only. Use before_change sections before editing; when_needed sections require their stated condition. references/rule_topics remain compatibility candidates, not a requirement to read every file. Character counts are not tokens or measured reads.'}

PLATFORMS = ('ios', 'android', 'web', 'shared')
STAGES = tuple(f'S{n}' for n in range(10))
PLATFORM_GUIDE = 'platform-design.md'
TASK_SECTIONS = {
    '界面内容纪律': ('content-discipline',),
    '信息与空间': ('density', 'spatial', 'hierarchy', 'dashboard', 'card', 'chart', 'responsive'),
    '操作与状态': ('control', 'navigation', 'state', 'live-activity', 'widget'),
    '控件与导航的跨平台决策': ('control', 'navigation'),
    '动效与反馈': ('motion', 'feedback'),
    '视觉与组件': ('color', 'dark', 'brand', 'graphics', 'glass', 'icons', 'typography',
                'tokens', 'shared-component', 'dynamic-type', 'shape', 'material', 'refinement'),
    '无障碍与输入': ('accessibility', 'dynamic-type'),
    '验收': ('audit', 'visual-regression'),
}


def plan_item(reference, when, reason):
    root = Path(__file__).resolve().parents[1]
    item = read(root, 'references/' + reference)
    return {key: item[key] for key in ('reference', 'start_line', 'end_line', 'characters')} | {
        'stage': when, 'reason': reason}


# Shared craft is independent of Apple rule IDs. Only the relevant topic section
# is returned; specialist details stay deferred by stage_topics/EARLY_RULES.
SHARED_CRAFT = {
    'motion': '运动创作与连续性',
    'color': '色彩创作与动态主题',
    'dark': '色彩创作与动态主题',
    'brand': '艺术指导与表现机会',
    'shape': '形态创作与几何',
    'material': '材质创作与空间深度',
    'glass': '材质创作与空间深度',
    'graphics': '视觉资产创作与融合',
    'typography': '排版艺术与文字工艺',
    'refinement': '光学关系与渲染精修',
    'feedback': '感官选择与声触创作',
}


def add_shared_craft(result, tasks, stage, mode):
    plan = result['load_plan']
    selected = []
    if stage == 'S5':
        selected.append(('艺术指导与表现机会', 'before_change', '继承已采用范围，在开放维度协调意图与专业机会'))
    for topic in tasks:
        if topic in SHARED_CRAFT:
            selected.append((SHARED_CRAFT[topic], 'before_change', f'共享专业方法：{topic}；平台实现另选'))
    if stage in ('S6', 'S9'):
        selected.append(('比较精修与证据', 'acceptance', '以匹配的实际产物检查已采用关系、未验与重开范围'))
    if {'color', 'dark', 'brand'}.intersection(tasks):
        selected.append(('配色采用与默认策略', 'before_change', '开放配色先核用户默认偏好、可见候选及实际采用检查；已有主题保范围'))
    for anchor, when, reason in selected:
        reference = f'references/design-craft.md#{anchor}'
        if not any(item['reference'] == reference and item['stage'] == when for item in plan):
            plan.append(plan_item(f'design-craft.md#{anchor}', when, reason))
    if selected and 'references/design-craft.md' not in result['references']:
        result['references'].append('references/design-craft.md')


# Early-stage prompts use task semantics. Preserve specialist topics for later refinement.
STAGE_DECISIONS = {
    'S0': ('界定交付范围、目标宿主和待验证约束', '范围、代表任务、成功条件'),
    'S1': ('确定谁需要判断什么及出错的后果', '任务优先级、可观察结果和假设'),
    'S2': ('确定对象、入口和用户必须区分的信息', '对象关系、访问路径和信息优先级'),
    'S3': ('确定触发、业务生效、结果未知、取消和恢复的条件', '状态转换、反馈时机和返回上下文'),
    'S4': ('用代表内容验证阅读顺序、比较关系和操作可达性', '可打开的线框或注明尚待验证的结构方案'),
    'S5': ('用同一内容比较能表达产品意图的不同视觉方向', '所选方向、可见特征和理由'),
    'S6': ('继承任务语义，用代表页面验证所选表现、组件和适配条件', '样板、角色映射、变体及验证范围'),
    'S7': ('在各状态与转场中保留已确定的业务含义', '全流程状态规格、中断和静态替代'),
    'S8': ('将已采用决定映射到宿主真实入口与数据', '可运行版本、环境、输入与观察'),
    'S9': ('实际操作代表路径和异常，对照已采用的承诺', '证据、缺陷归因、重开范围与复验结果'),
}


# Only defer the expression of a decision when its meaning is needed now.
EARLY_RULES = {
    ('S4', 'typography'): ('文字容量与标签归属', '具体字体家族、品牌字重与精确字号'),
    ('S4', 'dynamic-type'): ('文字容量与标签归属', '最终字号映射与字体细调'),
    ('S3', 'feedback'): ('反馈事件与可操作状态', '动效曲线、触觉与声音参数'),
    ('S3', 'motion'): ('反馈事件与可操作状态', '转场形式与动效参数'),
}

# Content decisions are usable at every stage; copy editing is not deferred as typography.
CONTENT_FACETS = {
    'S0': ('确认产品声音、已有文案与保留要求', '内容范围及约束'),
    'S1': ('识别任务必需事实、概念和体验意图', '必要信息和表达假设'),
    'S2': ('判断信息必要性、归属与语义重复', '默认内容、情境需要及取舍理由'),
    'S3': ('确定提示、知情后果、反馈和恢复的真实时机', '内容触发条件、入口与必留信息'),
    'S4': ('布局前删除、压缩、替代、延后或保留实际内容', '采用内容、保护事实及空间关系'),
    'S5': ('确定情境语气与有价值的品牌/表现型文字', '实际文案样例、职责及可改范围'),
    'S6': ('在实际页面做删除或替代对照并重组空间', '内容与构图样板、变体及证据范围'),
    'S7': ('扩展页面、语言和状态并核必要信息', '内容条件、允许差异和消费者'),
    'S8': ('保护采用的内容及条件，核真实实现', '可复现页面、变化理由及待验项'),
    'S9': ('同查冗余和缺失，操作延后说明及恢复入口', '具体差异、证据和重开范围'),
}


def add_content_plan(result, requested, stage, mode):
    explicit = 'content-discipline' in requested
    if not (explicit or (not requested and stage in ('S2', 'S4', 'S6', 'S9'))):
        return
    plan = result['load_plan']
    sections = [('界面内容纪律', 'before_change')]
    if mode == 'audit' or stage in ('S6', 'S9'):
        sections.append(('内容精简复验', 'acceptance'))
    for anchor, when in sections:
        reference = f'{PLATFORM_GUIDE}#{anchor}'
        if not any(p['reference'] == 'references/' + reference and p['stage'] == when for p in plan):
            plan.append(plan_item(reference, when, '内容取舍与双向复验；按当前阶段执行'))
    if 'references/' + PLATFORM_GUIDE not in result['references']:
        result['references'].append('references/' + PLATFORM_GUIDE)
    if stage:
        use_now, handoff = CONTENT_FACETS[stage]
        result['topic_facets']['content-discipline'] = {'use_now': use_now, 'handoff': handoff}

# Complete early decision units; specific expression parameters remain deferred.
EARLY_CRAFT = {
    **{(stage, 'shape'): ('形态归属与边界', '轮廓曲率、家族参数与形变制作')
       for stage in ('S2', 'S3', 'S4')},
    **{(stage, 'material'): ('空间关系与实现职责', '照明、阴影、纹理与合成参数')
       for stage in ('S2', 'S3', 'S4')},
    **{(stage, 'graphics'): ('资产机会与事实边界', '摄影插画制作、系列文件与最终裁剪')
       for stage in ('S1', 'S4')},
    ('S4', 'typography'): ('文字角色与内容容量', '字体文件、艺术字形与精确排版参数'),
    ('S3', 'feedback'): ('真实事件与通道职责', '波形、音色、声触制作与精确参数'),
}

IOS_ACCEPTANCE = {
    'state': '原生组件验收', 'navigation': '导航验收', 'accessibility': '辅助技术任务验收',
    'dynamic-type': '文字视觉重量验收', 'typography': '文字视觉重量验收',
    'color': '色彩与品牌验收', 'brand': '色彩与品牌验收', 'dark': '色彩与品牌验收',
    'motion': '动效与空间连续性验收', 'feedback': '触觉与多模态反馈验收',
    'chart': '图表数据与展示验收', 'dashboard': '数据组件状态验收',
    'hierarchy': '视觉层级审查方法', 'spatial': '空间构图审查', 'responsive': '空间构图审查',
    'density': '信息组织的任务验收', 'control': '原生组件验收', 'card': '卡片与模块组合验收',
    'widget': '小组件与实时活动验收', 'live-activity': '小组件与实时活动验收',
    'glass': '材质与交互状态验收', 'icons': '原生符号验收', 'graphics': '图形语言验收',
    'visual-regression': '视觉基准与回归', 'shared-component': '原生组件验收',
    'tokens': '视觉基准与回归', 'audit': '阶段审查与质量迭代',
    'shape': '形态与轮廓验收', 'material': '材质与交互状态验收',
    'refinement': '光学与实际渲染验收',
}


def stage_topics(tasks, stage):
    active, deferred = [], []
    roles = set(TASK_SECTIONS['视觉与组件']) | set(TASK_SECTIONS['动效与反馈'])
    for topic in tasks:
        if stage in ('S0', 'S1', 'S2', 'S3', 'S4') and topic in roles:
            deferred.append(topic)
            if stage == 'S2' or stage == 'S4':
                active.append('density' if stage == 'S2' else 'spatial')
            if stage == 'S3':
                active.append('state')
            if topic == 'dynamic-type':
                active.append('accessibility')
        else:
            active.append(topic)
    return list(dict.fromkeys(active)), deferred


def route(tasks, framework=None, mode=None, platform=None, stage=None, icon_kind=None):
    platform = platform or ('shared' if stage and not framework else 'ios')
    mode = mode or ({'S8': 'implementation', 'S9': 'audit'}.get(stage, 'design') if stage else 'implementation')
    if platform not in PLATFORMS or (stage and stage not in STAGES):
        raise ValueError('Unknown platform or decision stage')
    if framework and platform != 'ios':
        raise ValueError('--framework selects an iOS host. Select --platform for other targets.')
    if not tasks and not stage:
        raise ValueError('Choose a topic with --task or a decision with --stage')
    if icon_kind and (platform != 'ios' or 'icons' not in tasks or icon_kind not in ('system', 'custom', 'mixed')):
        raise ValueError('--icon-kind requires an iOS icons task')
    requested = tasks
    unknown = set(tasks).difference(ROUTES)
    if unknown:
        raise ValueError(f'Unknown topics: {sorted(unknown)}')
    tasks, deferred = stage_topics(tasks, stage)
    if mode == 'audit' and deferred:
        # Audit the actual evidence supplied, including an early visual hypothesis.
        tasks, deferred = list(dict.fromkeys(tasks + deferred)), []
    if platform == 'ios':
        result = ios_route(tasks, framework or 'swiftui', mode)
        plan = result['load_plan']
        if {'control', 'navigation'}.intersection(tasks):
            plan.append(plan_item(f'{PLATFORM_GUIDE}#控件与导航的跨平台决策', 'before_change',
                                  '区分平台默认、项目选择及四种导航场景'))
            result['references'].append('references/' + PLATFORM_GUIDE)
    else:
        plan = [plan_item(f'{PLATFORM_GUIDE}#{platform}', 'before_change', 'Apply target host constraints')]
        for section, topics in TASK_SECTIONS.items():
            if any(task in topics for task in tasks) or (section == '验收' and mode == 'audit'):
                plan.append(plan_item(f'{PLATFORM_GUIDE}#{section}', 'acceptance' if section == '验收'
                                      else 'before_change', ', '.join(t for t in tasks if t in topics)
                                      or 'Inspect task evidence'))
        result = {'mode': mode, 'task_categories': tasks, 'load_plan': plan,
                  'references': ['references/' + PLATFORM_GUIDE], 'rule_topics': [],
                  'limits': '引用当前计划的小节及目标宿主依据。旧 iOS Canonical ID 仅用于 Apple 专项，不能作为本平台的规则编号。'}
    if stage:
        decision, handoff = STAGE_DECISIONS[stage]
        result.update(decision=decision, handoff=handoff, active_topics=tasks, deferred_detail=deferred)
        split_rules = {}
        for topic in requested:
            facets = EARLY_RULES.get((stage, topic))
            if facets:
                now, later = facets
                reference = f'{PLATFORM_GUIDE}#{now}'
                split_rules[topic] = {'use_now': now, 'defer': later}
                if not any(item['reference'] == 'references/' + reference for item in plan):
                    plan.append(plan_item(reference, 'acceptance' if mode == 'audit' else 'before_change', now))
        result['topic_facets'] = split_rules
        for topic in requested:
            craft_facet = EARLY_CRAFT.get((stage, topic))
            if craft_facet:
                now, later = craft_facet
                split_rules.setdefault(topic, {'use_now': now, 'defer': later})
                split_rules[topic]['shared_use_now'] = now
                reference = f'design-craft.md#{now}'
                if not any(item['reference'] == 'references/' + reference for item in plan):
                    plan.append(plan_item(reference, 'acceptance' if mode == 'audit' else 'before_change', now))
                if 'references/design-craft.md' not in result['references']:
                    result['references'].append('references/design-craft.md')
        if platform == 'ios' and stage == 'S9':
            for topic in tasks or ['audit']:
                if topic == 'content-discipline':
                    continue  # Shared acceptance is loaded by add_content_plan for every platform.
                reference = 'testing-specification.md#' + IOS_ACCEPTANCE[topic]
                if not any(item['reference'] == 'references/' + reference and
                           item['stage'] == 'acceptance' for item in plan):
                    plan.append(plan_item(reference, 'acceptance', f'操作复验：{topic}'))
        guide = 'product-stages.md'
        plan.insert(0, plan_item(f'{guide}#{stage.lower()}', 'before_change', 'Use stage inputs, decision and handoff'))
        plan.insert(1, plan_item(f'{guide}#继承采用与重开', 'before_change', '核对采用范围、证据状态及受影响依赖'))
        result['references'].insert(0, 'references/' + guide)
    add_content_plan(result, requested, stage, mode)
    add_shared_craft(result, tasks, stage, mode)
    if (platform == 'ios' and (framework or 'swiftui') == 'swiftui'
            and mode == 'implementation' and stage in (None, 'S8') and 'state' in tasks):
        plan.append(plan_item('swiftui-implementation-guide.md#状态所有权与异步生命周期',
                              'before_change', '实现状态时核对宿主所有权、工具链声明与异步生命周期'))
    if platform == 'web' and (mode == 'audit' or stage == 'S9') and {'navigation', 'accessibility'}.intersection(tasks):
        plan.append(plan_item('platform-design.md#web-导航验收', 'acceptance', '检查导航结果、键盘连续性及真实分享动作'))
    if platform == 'ios' and 'icons' in tasks and (mode == 'audit' or stage == 'S9'):
        native = 'references/testing-specification.md#原生符号验收'
        if icon_kind == 'custom':
            plan[:] = [item for item in plan if item['reference'] != native]
        if icon_kind != 'system':
            when = 'acceptance' if icon_kind else 'when_needed'
            plan.append(plan_item('testing-specification.md#自定义图标验收', when, '包含自定义图标时核对实际图形和跨状态表现'))
    result.update(task_categories=requested, platform=platform, decision_stage=stage, section_characters=sum(item['characters'] for item in plan))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--task', choices=sorted(ROUTES), action='append', default=[])
    parser.add_argument('--framework', choices=['swiftui', 'uikit', 'hybrid'])
    parser.add_argument('--mode', choices=['design', 'implementation', 'audit'])
    parser.add_argument('--platform', choices=PLATFORMS, help='Legacy topic-only calls target iOS.')
    parser.add_argument('--stage', choices=STAGES, help='Current design decision, S0 to S9.')
    parser.add_argument('--icon-kind', choices=['system', 'custom', 'mixed'], help='Asset family for an iOS icon review')
    args = parser.parse_args()
    try:
        result = route(args.task, args.framework, args.mode, args.platform, args.stage, args.icon_kind)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
