---
name: works-by-design
description: Design, implement, and review UI/UX for Android apps, websites, web apps, iPhone and iPad apps, and shared product flows. Use for information architecture, interaction, wireframes, visual design, handoffs and screenshot-only interface audits. 适用于安卓、网页、iOS 界面设计和截图审查。
---

# Works by Design

跨平台产品与界面设计。Understand deeply. Explore freely. Design intentionally. Refine continuously.

## Choose scope, mode, and decision stage

先确定用户要完成的任务、这次要交付的产物、目标平台和现有项目已采用的决定。沿用宿主的品牌、组件和业务语义。平台未知时先做可逆的共享设计，等平台差异会改变决定时核实。

先看两个会改变做法的条件。需求有歧义且不同解释会改变结果时，用 [S1](references/product-stages.md#s1) 选择暂定、提问或原型；收到模糊反馈时也从这项判断定位问题。变更会影响已交付的任务、入口或共享资产时，按 [S2](references/product-stages.md#s2) 确定归属、[S8](references/product-stages.md#s8) 处理迁移、[S9](references/product-stages.md#s9) 核对旧体验。两种条件可以同时成立，只执行影响本次交付的部分。

1. **按当前问题进入。** 新产品从 [S0](references/product-stages.md#s0) 开始。已有产品从最早需要改变的决定开始。任务与架构见 [S1](references/product-stages.md#s1)、[S2](references/product-stages.md#s2)，操作与恢复见 [S3](references/product-stages.md#s3)，线框与布局见 [S4](references/product-stages.md#s4)，视觉方向、样板及完整界面见 [S5](references/product-stages.md#s5)、[S6](references/product-stages.md#s6)、[S7](references/product-stages.md#s7)，实现与审查见 [S8](references/product-stages.md#s8)、[S9](references/product-stages.md#s9)。局部调整直接执行对应阶段。
2. **选择目标环境。** iPhone／iPad 的设计、原生实现与截图审查进入 [iOS 专项入口](references/ios-design-guide.md)。Android 读 [Android](references/platform-design.md#android)，浏览器和 PWA 读 [Web](references/platform-design.md#web)，多端共用或其他宿主读 [共享与其他宿主](references/platform-design.md#shared)。Android、Web 和其他宿主在同一份指南中选[信息与空间](references/platform-design.md#信息与空间)、[操作与状态](references/platform-design.md#操作与状态)、[视觉与组件](references/platform-design.md#视觉与组件)或[输入与焦点](references/platform-design.md#无障碍与输入)。包内旧主题文档及 references/rules/ 编号库归属 iOS 专项。需要更多平台细节时查目标宿主和对应官方资料。只有任务包含 Apple 目标时才进入 iOS 专项资料。引用编号时先核对原规则的对象与触发条件。框架与运行平台分开判断，例如 React Native 的 Android 端按 Android 验收。共享项目按各目标分别选择平台资料。
3. **用规则做一次具体判断。** 针对当前任务读一个会影响选择的小节，把选择落实到命名、路径、状态、布局、组件或验收步骤。重要开放问题用同一任务比较实质不同的方案。只补读会改变决定的条件和例外。可从 Skill 根目录运行 `python3 scripts/route_task.py --platform web --stage S4 --task spatial --mode design`，再用 `scripts/read_reference.py` 读取返回的小节。同一主题有早期与后期职责时，先按 topic_facets 的 use_now 活动执行，defer 仅指所列细节。例如 S4 先核对长标签换行与比较关系，S3 先确定受理、超时与成功的反馈时机。阶段调用会给出当前决定、有效主题、延后细节及交接产物。仅指定阶段时默认共享设计，S8 默认实现，S9 默认审查。若品牌、无障碍或宿主限制已经影响当前选择，提前核对该条件并记录理由。无脚本时也可沿阶段链接执行：例如状态配色在 S2 先列出要区分的含义，S3 定义何时生效，S6 在样板上确定表现，S9 操作实际路径复验。

## Improve an existing interface

先用现有入口和代表内容复现摩擦，定位是任务、结构、行为、表达还是实现的问题。只读截图审查应检查整图、局部归属和可见影响，注明待操作验证项。重新设计时保留已批准的任务结果，在同一场景比较修改前后。审查沿用设计阶段的当前检查项，并按证据增加检查。Web 导航与键盘操作读 [Web 导航验收](references/platform-design.md#web-导航验收)。iOS 图标审查可用 `--icon-kind system|custom|mixed` 标明资产。Apple 截图验收及既有规则编号查 [iOS 审查](references/ios-design-guide.md#choose-scope-mode-and-decision-stage)。

## Apply and verify

交付实际要求的产物。下游应能回答「沿用哪个决定、依什么证据、还有什么需要决定、怎样复验」。有原型或实现时提供入口、输入及观察到的结果；仅走查了文字就标明其范围。遇到新证据时回到产生问题的阶段，仅更新依赖该决定的产物。一次局部修正可以用几句话完成交接。
