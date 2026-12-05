# Typography

先确认文字承担阅读、导航、比较、结果展示还是辅助解释，再复用宿主的语义角色、系统 Text Style 和默认 leading/tracking。规则与旧摘要见 [D1](rules/D1.md)；D1-13～22 及 AP-D1-01～10 的现行解释按下述决策执行，不单独按摘要标题判定违规。中文不机械加字距；换行先于缩小。D1-35 的 4/8/12/16/28pt 仍只作项目初始建议。

## 系统字体与项目角色

先区分系统界面文字、用户文档内容和品牌/专用字体。默认复用宿主系统字体角色，避免增加没有阅读、品牌、专业内容或语言职责的字体家族，不设固定数量上限；有授权的品牌字体、衬线阅读、代码与用户文档可采用不同字体类别。通过系统字体API取得系统字体，让平台、locale与文字角色共同选择字形；不要按内部名称锁定SF Pro或中文PingFang SC，也不把系统语言回退算作多字体滥用。自定义字体需检查目标脚本、缺字回退、Dynamic Type和Bold Text，不能为了保持同一文件而牺牲中文或其他语言。

SF Pro的九字重、四宽和可变光学尺寸是字体能力，不是每个项目必须建立的Token数。四种标准宽度为 Compressed、Condensed、Standard、Expanded；宽度选择不能以横向拉伸代替，也不保证回退字形具有相同宽度变体。系统字体API负责运行时光学适配，不按20pt手动切换Text/Display；不支持变量字体的设计工具可用离散版本作参考。SF Compact的watchOS定位不构成本skill扩展到watchOS的授权。Rounded、Mono与New York按内容目的选择，不把时间或数字一律改成全字符等宽；数字稳定性沿用下文判断。

HIG的iOS/iPadOS Large默认表（34/28/22/20/17/17/16/15/13/12/11pt及相应leading）是特定平台与文字类别的参考，不是固定Token或自定义字体的等尺寸保证。Body与Headline可同为17pt而权重不同；HIG推荐默认17pt、最小11pt，11pt不是所有元数据的目标，更不是自动可读的证明。表中leading也不应直接传入lineSpacing作为固定总行高。实际宿主还需考虑字体、文字设置、组件上下文、版本与布局。

项目可按需映射页面标题、分区/卡片标题、正文、说明、核心指标、数据标签和元数据，不要求固定八角色、固定一对一Text Style映射或每页凑齐。先复用已批准映射；特殊指标或品牌字体可按语义角色建立动态尺度，例如 `Font.custom(_:size:relativeTo:)`（iOS/iPadOS14+）关联缩放，不靠复制Large表点数完成适配。字体API的存在不证明换行、基线、可读性或布局已通过。

Apple [字体管理指导](https://developer.apple.com/documentation/technologyoverviews/managing-the-fonts-for-your-app.md)区分系统、文档和自定义字体，并明确要求系统字体通过系统API获取，不把Apple随系统或Apple Fonts等渠道提供的字体打包进App。该限制不禁止有相应授权的自有/第三方字体，也不能扩大成所有通过名称取得字体的调用都不合法。字体分发和字体技术获取方式分别核对。更多事实见[基础平台核验](official-platform-compatibility.md#d11d12-字体基础核验)。

## 字号、字重与视觉重量

字号是字体的名义点尺寸，不是可见字形的实际边界；不同字体、语言与光学尺寸在同字号下仍会不同。字重描述笔画粗细，视觉重量则是字体、字号、字重、颜色对比、宽度、空间和结构位置共同形成的感知。此模型用于比较候选方案，不是可计算的分数；更显眼也不自动代表更易读。SF Pro 有九种字重，但中文等回退字体及自定义字体的可用字重与感知效果需另看真实渲染。

1. 明确本区域要先读什么、哪些内容应同组；相同语义的角色在相关页面保持一致，差异由任务/组件环境解释。可按需使用 Display、Primary、Secondary、Body、Metadata 等项目角色，不要求凑齐五级，也不把它们等同于 Apple Text Style 或 `.secondary` 颜色。
2. 先采用宿主/系统组件的排版，再判断局部是否需要调整。沿用已有字号与字重组合，有具体问题时调整相应维度，不执行“越大越粗”或“越大越细”的递推；无需为每个控件分别手动选字重。
3. 层级不清时，先识别是角色、关联、对齐、空间还是可读性的问题，再选择能解决问题的属性。综合考虑不要求同时改变所有变量；可用同字号、同字重配合分组、位置与颜色建立层级。不要用持续放大/加粗掩盖错误分组，也不要为了增加留白拆散单位、标签或可比较的数据。
4. 在完整页面和相关状态中检查主次与可读性。大字号可用于单指标、远距离可读或品牌展示，紧凑专业表也可保持统一字号；没有通用的字号上限、粗体配额或“一项只能用一种强调”的硬限制。

以下仅为缺少宿主规范时的可调整起点，不是组件的固定分配：

| 任务 | 候选组合与取舍 |
|---|---|
| 连续阅读、常规信息 | Regular 或系统角色默认；按实际字体、语言、尺寸和对比检查清晰度 |
| 轻度强调、数据或卡片标题 | Medium 可作候选；系统 Headline、按钮或已有 Semibold/Bold 可直接保留 |
| 明确标题、关键结果或状态 | Semibold/Bold 可用；不因“克制”取消必要辨识度 |
| 大标题、展示数字 | 先继承系统组件、品牌或已采用角色组合，再按真实字体与页面效果选择字重；Regular 至 Bold–Black 均可有用途，不预设大字偏轻 |

Apple 的 [Typography](https://developer.apple.com/design/human-interface-guidelines/typography) 建议通常避免很细的字重，尤其小字；Regular、Medium、Semibold、Bold 都是推荐候选。HIG 的 iOS/iPadOS Text Style 表列有 Regular Large Title 及其 Bold 强调样式、Semibold Headline；这不规定所有导航组件的大标题必须为 Regular。Ultralight–Light 的特殊展示可按实际阅读任务判断，不能以小字细重追求轻盈。四个字重区间、二维矩阵和上述角色映射均属项目设计工具。

颜色与间距分别复用 [颜色规则](color-system.md) 和 [空间决策](layout-and-information-architecture.md#空间构图与间距决策)。必要元数据/单位使用 secondary 仍需满足实际配对的可读性；不能用低对比把必读信息变成装饰。警告、品牌展示可组合字号、字重、颜色等强调，以相对优先级和页面效果判断，不逐项削弱。深色模式复核后按需调整，不能因“亮字显粗”自动降低所有字重/对比，也不能抵消用户的 Bold Text 设置。

## 数字、单位与更新稳定性

先确定数值的业务角色、本地化格式、单位/符号及精度。数字可有较高层级，也可在表格或正文中与其他文字同等突出；不按“数字一律 Medium”执行。单位可同字号、同行、共享于列标题或在必要时另行显示，不能因缩小/淡化/分离而失去解释。货币、百分号、正负号和小数分组依 locale/业务语义格式化，不把 `8,426` 或“数字后加小单位”推广为通用拼接规则。

不同大小的同行文字可用 firstTextBaseline 或 UIKit baselineAnchor 建立关系；多段时长、换行/RTL 情况按整体语义和实际字体检查。读屏中数值、正负、单位、指标名应可理解，必要时合并或提供本地化语义，不能只靠视觉靠近推定正确。

当频繁更新造成可观察的横向跳动，或表格需要数位对齐时，优先考虑等宽数字；静态数值若有列对齐任务同样可用。普通行文中的数字不因此全局等宽，SF Mono 全字符等宽也不是数字稳定性的前提。

SwiftUI 的 `View.monospacedDigit()`（iOS/iPadOS 15+）只在字体支持时使数字等宽，其他字符仍保留比例宽度；旧部署可使用 `Font.monospacedDigit()`（13+）。例如 `.font(Font.largeTitle.weight(.medium).monospacedDigit())` 表达语义字号、独立字重与等宽数字，不承诺容器适配。UIKit 有 `UIFont.monospacedDigitSystemFont(ofSize:weight:)`（iOS 9+），固定点字号还需通过宿主的 Dynamic Type 缩放方案处理；不要为此提高部署版本。

等宽数字只能减少数字替换带来的宽度差异。`09:59 → 10:00` 与 `999 → 1,000`、符号/精度/本地化格式改变是不同问题；后者仍会改变整串宽度。按真实值范围选择数值对齐、格式稳定、可伸缩或必要的预留空间，并测试最长值与缺失状态；不要全局固定宽度或补零改变数值语义。自定义字体不支持等宽数字时另选布局策略。基于文档核对的具体 API 与版本见 [平台证据](official-platform-compatibility.md#d13-文字排版核验)。

## 文字设置与布局适配

动态字体保留[相对重要性与任务顺序](layout-and-information-architecture.md)，不强制固定坐标、精确字号比例或原首屏容量。主要操作的优先级与文字视觉尺寸分别判断；放大后检查换行、分组、滚动可达和关键操作，不能用截图缩放冒充原生 Dynamic Type 测试。

语义 Text Style 有各自缩放曲线，不以全页手动同比缩放代替按角色适配；字号、间距和字重可以因任务适配，但不能锁死字号/抵消辅助功能来保持截图。重要信息保持可发现与可读，不要求每个主次角色始终严格大一档。自定义字体也应支持 Dynamic Type 与 Bold Text。仅含语义字体与基线的横排指标组件还不足以证明适配：HStack 不会自动变成 VStack，`.monospacedDigit()` 不保证整串不动，语义字号也不保证不截断。窄宽、长单位或辅助字号下应按可用空间选择换行、重排或滚动，保留解释关系；沿用宿主布局方式，不强制某个新 API。

按改动选取默认/辅助字号、浅深外观、Bold Text、长标题/数值及目标语言等代表性状态，实际检查层级、碰撞/裁切、单位关联、值更新和阅读顺序。具体操作及证据边界见 [文字视觉重量验收](testing-specification.md#文字视觉重量验收)。

规范正文按需加载：[D1](rules/D1.md)、[F3](rules/F3.md)。

工程映射见 [系统规范](design-system-specification.md)，证据分类与偏离依据见 [权威矩阵](rule-authority-matrix.md)。原规则的 MUST 有明确范围；接口示例不扩大规则作用域。


## 行距、字距与断行决策

D1-23～36 的现行条件与修复见 [D1](rules/D1.md)，优先级为12 MUST/2 SHOULD；AP-D1-11～22 为对应问题的审查入口。根据当前问题选择以下决策，沿用宿主已确认的角色与组件，不为局部修订重新执行整套设计流程。

先识别阅读角色、长度与可用空间，从语义字体、默认行距/字符排版开始；再分别确定行内、段落、分组和对齐关系，选择自然换行、有限行数及必要的完整内容访问。复用项目间距 Token，检查受影响环境，发现问题后修相应职责。可读性或裁切问题可直接修复；原稿十步是有依赖的检查路径，不是禁止调整字号或必须逐项交付十份记录。

- 行距、字形高度和段落距离分别判断。`Font.leading(_:)`（iOS/iPadOS14+）是否有效依字体而定；`.loose` 是长文候选，不是默认必选。`lineSpacing(_:)`（13+）设置行间空间，不是固定总行高，不能把17pt字号直接换算成17pt行高或使用段落Token作为所有正文行距。合理段落可以同一文本通过段落样式管理，也可用容器管理；按阅读连续性、选择/复制和可访问性选择，不强制拆成许多Text。
- 高度受限的一至两行文字可评估 tight leading；三行及以上即使位于紧凑列表也避免 tight，放大或换行达到三行时重新选择行距或布局。两行也需真实内容检查，长文的 loose 仍是候选。该行数边界来自 [HIG Typography](https://developer.apple.com/design/human-interface-guidelines/typography#Using-system-fonts)，是设计指导，不是 API 禁用条件。
- 自定义 tracking 可以服务品牌、可读性和专业内容；需检查真实字体、语言、宽度与缩放。`Text.tracking(_:)`（13+）按字符簇增加点数，0为系统默认；非零可能影响非必要连字。同时应用 tracking 与 kerning 时 tracking 优先生效，不能把二者当成可随意叠加的同一工具。`View.tracking(_:)`（16+）作用域与版本另看，不为API重载提高宿主target。
- 基线是对齐候选，不是全场景强制。同行不同字号先考虑first/last baseline，多行组可顶部，按钮/图标可中心；无文字的视图firstTextBaseline可能落在底边，不能直接认为图标自动对齐。`Text.baselineOffset(_:)`（13+）会移动文字并扩展边界，既可有局部光学校正，也可承担上下标等语义，仍需检查缩放与裁切。对应View重载为16+。
- 自然换行不排除作者分段、诗歌、地址等语义换行。数值与单位保持解释关系，按D1-19可有意分行；不要把所有长文件名、标识符强制不换行而制造溢出。截断方式按识别任务选择，middle仅适合需要保留首尾的对象；关键警告、差异与当前决策所需数值要当场可理解，详情入口不能替代这一点。
- `minimumScaleFactor(_:)`（13+）是容许缩小的下限，API接受0～1不代表低比例可读，也不是文字必然使用该比例。短而难以断行的数值/标签可有限缩放；根据最终渲染与辅助字号判断，不能用持续缩小保持原布局。没有通用最低合格比例。

段落、组内与组间距复用[空间Token边界](design-tokens-specification.md#空间-token-的采用边界)。text.inline/related/paragraph/group/section 的4/8/12/16/28pt仅缺少体系时的候选，不能替代系统自动间距或宿主规范；语义不同可以同值、同一语义可以有明确组件变体。不要为一次性修订新建同义Token。

冲突时先保护内容正确、可读与可访问，再考虑系统习惯、语义层级、空间效率及装饰；此为本模块设计取舍，仍受[统一权威矩阵](rule-authority-matrix.md)和用户明确产品目标约束，不升级成新的跨模块优先级。规则已整合、示例已实现与工程验收通过是不同状态；一个SwiftUI示例不代表UIKit或全部宿主已验证。

具体API与版本来自2026-11-27查阅的 Apple [leading](https://developer.apple.com/documentation/swiftui/font/leading(_:).md)、[lineSpacing](https://developer.apple.com/documentation/swiftui/view/linespacing(_:).md)、[Text.tracking](https://developer.apple.com/documentation/swiftui/text/tracking(_:).md)、[Text.baselineOffset](https://developer.apple.com/documentation/swiftui/text/baselineoffset(_:).md)、[firstTextBaseline](https://developer.apple.com/documentation/swiftui/verticalalignment/firsttextbaseline.md)及[minimumScaleFactor](https://developer.apple.com/documentation/swiftui/view/minimumscalefactor(_:).md)。这是文档核验，仍需在目标SDK与原生布局中验证实际效果。

开放字体方向、表现型文字与真实字形制作沿[共享文字工艺](design-craft.md#排版艺术与文字工艺)，光学根因与渲染见[精修方法](design-craft.md#光学关系与渲染精修)。本指南的iOS字体/API/文字设置条件保原范围，成熟体系可直接继承，具体艺术取舍在真实内容与页面上比较。
