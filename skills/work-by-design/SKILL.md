---
name: work-by-design
description: Design, implement, and review UI/UX for Android apps, websites, web apps, iPhone and iPad apps, and shared product flows. Use for information architecture, interaction, wireframes, visual design, handoffs and screenshot-only interface audits. 适用于安卓、网页、iOS 界面设计和截图审查。
---

# work-by-design

## Choose scope, mode, and decision stage

先确定用户要完成的任务、这次要交付的产物、目标平台和现有项目已采用的决定。沿用宿主的品牌、组件和业务语义。平台未知时先做可逆的共享设计，等平台差异会改变决定时核实。

先看两个会改变做法的条件。需求有歧义且不同解释会改变结果时，用 [S1](references/product-stages.md#s1) 选择暂定、提问或原型；收到模糊反馈时也从这项判断定位问题。变更会影响已交付的任务、入口或共享资产时，按 [S2](references/product-stages.md#s2) 确定归属、[S8](references/product-stages.md#s8) 处理迁移、[S9](references/product-stages.md#s9) 核对旧体验。两种条件可以同时成立，只执行影响本次交付的部分。

1. **按当前问题进入。** 新产品从 [S0](references/product-stages.md#s0) 开始。已有产品从最早需要改变的决定开始。任务与架构见 [S1](references/product-stages.md#s1)、[S2](references/product-stages.md#s2)，操作与恢复见 [S3](references/product-stages.md#s3)，线框与布局见 [S4](references/product-stages.md#s4)，视觉方向、样板及完整界面见 [S5](references/product-stages.md#s5)、[S6](references/product-stages.md#s6)、[S7](references/product-stages.md#s7)，实现与审查见 [S8](references/product-stages.md#s8)、[S9](references/product-stages.md#s9)。局部调整直接执行对应阶段。
2. **选择目标环境。** iPhone／iPad 的设计、原生实现与截图审查进入 [iOS 专项入口](references/ios-design-guide.md)。Android 读 [Android](references/platform-design.md#android)，浏览器和 PWA 读 [Web](references/platform-design.md#web)，多端共用或其他宿主读 [共享与其他宿主](references/platform-design.md#shared)。Android、Web 和其他宿主在同一份指南中选[信息与空间](references/platform-design.md#信息与空间)、[操作与状态](references/platform-design.md#操作与状态)、[视觉与组件](references/platform-design.md#视觉与组件)或[输入与焦点](references/platform-design.md#无障碍与输入)。包内旧主题文档及 references/rules/ 编号库归属 iOS 专项。需要更多平台细节时查目标宿主和对应官方资料。只有任务包含 Apple 目标时才进入 iOS 专项资料。引用编号时先核对原规则的对象与触发条件。框架与运行平台分开判断，例如 React Native 的 Android 端按 Android 验收。共享项目按各目标分别选择平台资料。
3. **用规则做一次具体判断。** 针对当前任务读一个会影响选择的小节，把选择落实到命名、路径、状态、布局、组件或验收步骤。重要开放问题用同一任务比较实质不同的方案。只补读会改变决定的条件和例外。可从 Skill 根目录运行 `python3 scripts/route_task.py --platform web --stage S4 --task spatial --mode design`，再用 `scripts/read_reference.py` 读取返回的小节。同一主题有早期与后期职责时，先按 topic_facets 的 use_now 活动执行，defer 仅指所列细节。例如 S4 先核对长标签换行与比较关系，S3 先确定受理、超时与成功的反馈时机。阶段调用会给出当前决定、有效主题、延后细节及交接产物。仅指定阶段时默认共享设计，S8 默认实现，S9 默认审查。若品牌、无障碍或宿主限制已经影响当前选择，提前核对该条件并记录理由。无脚本时也可沿阶段链接执行：例如状态配色在 S2 先列出要区分的含义，S3 定义何时生效，S6 在样板上确定表现，S9 操作实际路径复验。

开放设计任务先从真实内容、对象、变化与使用情境判断有价值的表现机会，再选择相关主题；不等用户逐项点名颜色或动效。在已授权维度按[共享艺术指导](references/design-craft.md#艺术指导与表现机会)探索，成熟局部任务继承已有方向。该指南的[运动](references/design-craft.md#运动创作与连续性)、[色彩](references/design-craft.md#色彩创作与动态主题)、[形态](references/design-craft.md#形态创作与几何)、[材质](references/design-craft.md#材质创作与空间深度)、[资产](references/design-craft.md#视觉资产创作与融合)、[文字](references/design-craft.md#排版艺术与文字工艺)与[光学](references/design-craft.md#光学关系与渲染精修)按当前决定选择，比较与证据复用[精修方法](references/design-craft.md#比较精修与证据)；平台 API/控件仍沿各专项选择。发现机会可以保留静态或现状，不新增固定方案数、效果配额或额外审批。 新产品或整体方向重开且尚无已批准视觉基线时，按[首轮方向对照](references/design-craft.md#首轮方向对照与同质化)制作可见对照后选择；第一稿保持暂定，熟悉的风格组合不自动成为当前产品默认。

新产品或整体配色重开且无指定/批准色板时，先执行[配色采用](references/design-craft.md#配色采用与默认策略)：当前用户不接受自动套用暖中性底或绿系主主题（包括科技风下的荧光绿）。交可见候选与项目内 `palette-decision.json`，运行 `scripts/validate_palette.py`；未通过或未运行时配色保持未完成。其他色系也不作为统一替代。已指定品牌、局部主题维护和真实绿色状态沿原范围。

## Content Discipline — 界面内容纪律

默认采用最小充分表达：不自动给标题、卡片、数据或控件补副标题、说明、装饰标签和鼓励语，不为填空复述已有信息，也不把内部设计理由或实现说明直接放进普通用户界面。先判断文字的信息、操作或体验职责，再按[内容必要性与取舍](references/platform-design.md#界面内容纪律)删除、压缩、替代、延后或保留；保护必要事实、标签、风险、恢复、无障碍及有价值的品牌表达。解释过多时回查结构与行为，不靠缩小字号、降低对比度或隐藏关键信息取得简洁。S2/S4 决定内容，S6 在实际画面精修，S8 保护采用结果，S9 同查冗余与缺失；可用 `--task content-discipline`，局部任务无需重跑全流程。

## Improve an existing interface

先用现有入口和代表内容复现摩擦，定位是任务、结构、行为、表达还是实现的问题。只读截图审查应检查整图、局部归属和可见影响，注明待操作验证项。重新设计时保留已批准的任务结果，在同一场景比较修改前后。审查沿用设计阶段的当前检查项，并按证据增加检查。Web 导航与键盘操作读 [Web 导航验收](references/platform-design.md#web-导航验收)。iOS 图标审查可用 `--icon-kind system|custom|mixed` 标明资产。Apple 截图验收及既有规则编号查 [iOS 审查](references/ios-design-guide.md#choose-scope-mode-and-decision-stage)。

## Apply and verify

交付实际要求的产物。下游应能回答「沿用哪个决定、依什么证据、还有什么需要决定、怎样复验」。有原型或实现时提供入口、输入及观察到的结果；仅走查了文字就标明其范围。遇到新证据时回到产生问题的阶段，仅更新依赖该决定的产物。一次局部修正可以用几句话完成交接。

轮廓/形态、一般照明/表面与光学诊断可分别用 `--task shape`、`--task material`、`--task refinement`；资产沿 `graphics`，文字沿 `typography`。早期按活动切片确定归属/边界、事实/容量，后期细化制作参数；类别用于明确加载，不要求每项目采用全部能力。

声触创作使用 `--task feedback` 按当前阶段加载[感官方法](references/design-craft.md#感官选择与声触创作)：S3先定真实事件与职责，S5/S6细化实际文件/模式与控制，S7/S8扩展实现，S9按实际输出和感知范围审查；普通控件不因此强制更多通道。


读取编号知识时核对正文的 Activation 和完整条件去向。usage保使用入口，diagnostic保具体症状与修复，按[共同诊断用法](references/rule-authority-matrix.md#诊断条目的使用)读取完整条件/例外并复验，evaluation保验收问题；historical_reference仅保来源与历史结构/状态，不执行为产品要求。入口简述不取代完整条件及例外，分类或文本校验通过也不证明实际任务验收。
