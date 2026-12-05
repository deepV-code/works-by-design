# Design System Specification 1.0.0
所有设计判断来自来源规则；实现策略标为 ENGINEERING_RECOMMENDATION。数值样例为 PROPOSED_DEFAULT。官方API事实见 [兼容性证据](official-platform-compatibility.md)。

## Design Tokens
Original: F1, F6, A-06
Canonical: ENG-0001, ENG-0002, ENG-0003, ENG-0004, ENG-0005, ENG-0026, ENG-0027, ENG-0028, ENG-0029, DES-0006

- **设计意图**：建立单一语义来源与可追踪依赖；版本化变更，不强制相同视觉。
- **Token / 组件契约**：primitive → semantic → component；component声明业务scope，alias不成环。
- **SwiftUI**：Color assets / Font roles / spacing constants注入Environment或宿主DI。
- **UIKit**：UIColor(named:)、UIFont.TextStyle、NSDirectionalEdgeInsets；复用宿主provider。
- **混合桥接**：共享语义键；桥接传值或protocol，不重新复制调色板。
- **Deployment / fallback**：Token数据本身无API下限；按使用symbol检查版本。
- **无障碍**：主题身份一致、允许高对比值；不能用硬编码关闭辅助设置。
- **状态与错误**：缺失Token报出路径，不静默回落到任意HEX；移除前提供migration。
- **验收**：Schema、alias循环、浅深色与高对比、变更影响回归；宿主不必复制本参考四字段格式，结构通过不代表颜色对比通过。

## Color
Original: B-01, B-02, B-07, B-08, B-11, B-12
Canonical: COL-0001, COL-0002, COL-0007, COL-0008, COL-0011, COL-0012

- **设计意图**：让品牌、状态、类别、数值与交互状态按任务分工；这些职责不等于六套色板或 Token 引用层级。
- **Token / 组件契约**：semantic.text.primary / surface.base / action.primary；category.identity独立于status；onAction 等前景与真实表面成对验收，语义不同可共用原值。
- **SwiftUI**：Asset Catalog颜色按light/dark/high解析；媒体默认保留原色，明确的内容创作或编辑需求可定向处理。
- **UIKit**：动态UIColor、traitCollection；跨版本用trait变化更新缓存。
- **混合桥接**：SwiftUI Color(uiColor:)适配语义角色，勿转换成固化CGColor后丢失动态。
- **Deployment / fallback**：动态颜色iOS13+；保留宿主更低target时用trait provider。
- **无障碍**：用文字/形状冗余，按最终合成背景测对比，不只测原色。
- **状态与错误**：错误状态与品牌色分开；不因缺失值改变系列身份。
- **验收**：按[明确的文字/非文字口径](accessibility-specification.md#颜色对比度的验收口径)计算实际配对并看渲染；使用 P3 时再检查相应转换、回退与截图 profile，不对纯 sRGB 任务强制重建 P3 色板。

## Typography
Original: D1-02, D1-13～22, D1-23, D1-29, D1-33, D1-34, D1-35, D1-36
Canonical: TYP-0002, TYP-0023～0032, TYP-0033, TYP-0039, TYP-0043, TYP-0044, TYP-0045, TYP-0046

- **设计意图**：语义角色决定层级；先继承宿主 Text Style 的字号、字重与间距组合，必要时按具体问题调整相应维度，不逐项强制手调或默认减轻大字。
- **Token / 组件契约**：文本角色/数字格式/截断恢复路径；text.inline等间距是项目建议值。
- **SwiftUI**：font(.body/.headline)；firstTextBaseline；monospacedDigit按情境；自然换行。
- **字号/字重与数字契约**：[文字决策](typography.md)保留宿主角色与系统默认；数字格式、本地化单位/符号、更新对齐及字体支持分别处理。语义字号/等宽数字/基线不单独保证布局适配或整串宽度稳定；具体 API 版本见[文字平台证据](official-platform-compatibility.md#d13-文字排版核验)。五角色与字重组合按需映射到宿主。
- **UIKit**：preferredFont、UIFontMetrics、adjustsFontForContentSizeCategory、numberOfLines；baselineAnchor。
- **混合桥接**：UILabel桥接保持intrinsic size与动态更新；避免固定height。
- **Deployment / fallback**：UIFontMetrics iOS11+；API细节按宿主target核验。
- **无障碍**：最大辅助字号重排；不以minimumScaleFactor绕过Dynamic Type。
- **状态与错误**：摘要可截断但有详情；未知单位、超长中英混排保持语义。
- **验收**：按支持语言、宿主与本轮影响检查真实文字、默认/相关辅助字号、窗口与外观；必要混排和基线以实际渲染核对。局部改动复用已有证据，不强制所有产品中文或每次全矩阵。

字体配对、表现型文字、四类尺度和实际字形工艺沿[共享文字](design-craft.md#排版艺术与文字工艺)。选择文件/轴/特性、请求、加载/回退、塑形与实际阅读分别核验；不设家族数量门槛或万能偏移，系统/宿主既有光学处理先核再补偿。

## Geometry
Original: C2-06, C2-07, C2-08, C4-07, D3-06
Canonical: LAY-0018, LAY-0019, LAY-0020, CMP-0007, ICO-0048

- **设计意图**：空间表达分组、视觉重量与光学关系。
- **Token / 组件契约**：语义间距映射宿主尺度，directional margins、radius role 与业务geometry有scope；4pt 档位非硬约束，组内/组间按相邻关系判断。
- **SwiftUI**：layoutPriority、alignmentGuide、safeAreaInset；文字基线与全局 baseline grid 分开，嵌套圆角结合实际容器/padding，不一律固定数值。
- **UIKit**：Auto Layout、safeAreaLayoutGuide、readableContentGuide、directionalLayoutMargins。
- **混合桥接**：UIViewRepresentable尺寸由父约束与内容决定；无双重safe area。
- **Deployment / fallback**：safeAreaInset iOS15+；旧版用安全区约束。
- **无障碍**：不固定正文容器高度；触控区域可大于视觉图标。
- **状态与错误**：空内容不制造假视觉平衡；布局溢出记录实际场景。
- **验收**：按实际容器与内容检查窄宽/横屏、相关辅助字号、RTL和长文本；不能只以 Token 命中率或模块等大判断空间质量。

专业轮廓/生成/形变沿[共享形态](design-craft.md#形态创作与几何)，视觉/布局/命中/焦点/裁切分别交接；简单圆弧内缩公式保原前提，数学超椭圆不等同宿主私有算法。参数化只为实际缺口，家族/Token在代表用途成立后提取。

## Materials
Original: A-02, A-03, E7-01, E7-05, E7-07
Canonical: DES-0002, DES-0003, MAT-0001, MAT-0005, MAT-0007

- **设计意图**：区分内容承载表面与浮动功能层。
- **Token / 组件契约**：surface.content与control.floating分开；clear需背景依据。
- **SwiftUI**：标准控件自动适配；自定义功能控件iOS26+ glassEffect，必要多元素GlassEffectContainer。
- **UIKit**：系统导航/工具栏优先；iOS26+ UIGlassEffect；旧版语义UIBlurEffect或实色表面。
- **混合桥接**：单层负责材质；桥接边界不重复叠加SwiftUI和UIKit blur。
- **Deployment / fallback**：glassEffect / UIGlassEffect 26+；#available和旧SDK隔离都要处理。
- **无障碍**：Reduce Transparency、Increase Contrast下保留内容与控件辨识度。
- **状态与错误**：loading/disabled不靠透明度独立表达；按压状态仍有反馈。
- **验收**：深浅背景、内容滚动、减少透明度、旧版本fallback截图。

一般照明、阴影、体积、纹理和透明合成的创作沿[共享材质](design-craft.md#材质创作与空间深度)，其艺术价值不只限功能层级。材料特征、实际表面、空间层级和语义角色分开；平台原生玻璃继续依本节具体条件，风格化表面不冒称系统光学能力。

## Motion
Original: E5-01, E5-20, E5-31, E5-34, E5-36
Canonical: MOT-0001, MOT-0020, MOT-0031, MOT-0034, MOT-0036

- **设计意图**：反馈、状态、层级、身份连续性，或有产品理由的品牌、叙事、情绪与艺术表达；按[运动创作方法](design-craft.md#运动创作与连续性)选择静态、原生或定制表现，不阻碍必要操作。
- **Token / 组件契约**：motion.role与reduceMotion策略；交接对象/驱动源、模型、可接管时点及合法终态。时长/曲线复用宿主，无强制万能毫秒数；代表用途成立后提取共享策略，独特艺术片段可局部拥有。
- **SwiftUI**：局部animation(value:)；withAnimation绑定真实状态；稳定ForEach id。
- **UIKit**：UIViewPropertyAnimator支持interrupt；保留导航系统转场。
- **混合桥接**：一个状态拥有者触发动画；桥接只消费变化，避免双执行。
- **Deployment / fallback**：API逐symbol判断；iOS16夹具用基础动画，无需强行新动画API。
- **无障碍**：Reduce Motion 独立检测；逐项判断敏感运动，选择减弱、替代、停止或提供停止控制，不按循环身份一律删除；重要状态仍有等价可感知线索。
- **状态与错误**：输入响应、请求结果和视觉稳定分开；取消/重复触发落在最新合法状态，完成动画不提交业务。等待已结束或内容离开后停止无价值循环，持续媒体按其控制和生命周期处理。
- **验收**：按[动效验收](testing-specification.md#动效与空间连续性验收)检查快速反向、过程/终态、后台前台与Reduce Motion；复杂动效用代表性真机和对应诊断，缺设备保留未验。

## Haptics
Original: E6-03, E6-09, E6-13, E6-14, E6-29, E6-32
Canonical: MOT-0039, MOT-0045, MOT-0049, MOT-0050, MOT-0065, MOT-0068

- **设计意图**：以真实语义节点和有理由的体验/表达意图选择安静、系统或定制；强度、锐度、时长和重复由任务、性格、环境/设备及用户控制共同调校，重要性不唯一决定频率/强弱。
- **Token / 组件契约**：共享feedback语义与真实事件，按需交文件/模式、语义锚点、拥有者/有效期、控制与回退；标准系统与自定义能力分别核，不强制每动作有输出。
- **SwiftUI**：iOS17+ sensoryFeedback(trigger:)；旧版通过注入service调用UIKit generators。
- **UIKit**：UISelectionFeedbackGenerator/UIImpactFeedbackGenerator/UINotificationFeedbackGenerator；自定义Core Haptics检查能力与engine生命周期。
- **混合桥接**：业务事件仅发一次；桥接渲染update不触发haptic。
- **Deployment / fallback**：sensoryFeedback17+；具体Core Haptics设备支持需实际查询。
- **无障碍**：Reduce Motion与触觉开关分别处理；关触觉仍有文本/VoiceOver结果。
- **状态与错误**：成功触觉仅真实提交成功后；取消、失败不能发成功；避免系统重复。
- **验收**：注入spy核对事件次数；强度、静音、硬件差异与能耗真机验收。

## Native Components
Original: A-01, E1-03, E1-05, E1-20, E1-31
Canonical: DES-0001, CMP-0053, CMP-0055, CMP-0070, CMP-0081

- **设计意图**：组件表达操作、持续状态、选择和任务边界。见[原生组件决策与验收](components-and-interactions.md#原生组件选择)。
- **Token / 组件契约**：Button一次操作、Toggle持续二元值、Picker选择；sheet临时任务有退出。
- **SwiftUI**：Button/Toggle/Picker/Slider/TextField/SecureField，原生导航和sheet。
- **UIKit**：UIButton/UISwitch/UISegmentedControl/UISlider/UITextField；UISheetPresentationController按target使用。
- **混合桥接**：UIHostingController或representable保留原生delegate/target语义。
- **Deployment / fallback**：每个新API核验；不为外观自绘全部系统控件。
- **无障碍**：可访问标签、value/traits、键盘类型、焦点和辅助输入。
- **状态与错误**：未知进度用不确定ProgressView；异步状态给恢复；避免控件嵌套。
- **验收**：操作预期、可发现性、VoiceOver、键盘与disabled真实不可操作。

## Custom Components
Original: C4-12, C4-13, E3-06, E3-10, E7-19, F2
Canonical: CMP-0012, CMP-0013, CMP-0106, CMP-0110, MAT-0019, ENG-0006, ENG-0007, ENG-0008, ENG-0009, ENG-0010

- **设计意图**：按[卡片与模块决策](components-and-interactions.md#卡片与模块决策)补足业务语义与必要视觉/交互边界；原型、表面、尺寸可组合，不强制六种组件或统一内部布局。
- **Token / 组件契约**：按[变体契约](component-contracts.md#卡片契约与变体)定义输入/事件/必要状态与保留内容；共享宿主基础语言，pressed/selected/focused 与业务 state 分开，避免无效组合。
- **SwiftUI**：组合 View 与明确 init；外部 binding 单一状态；ButtonStyle 负责按压，Surface 不暗中接管全部导航/动作；裁切、容器形状与命中分别处理。
- **UIKit**：UIView组合+delegate/closure；intrinsic size与trait变化；避免复杂继承。
- **混合桥接**：Coordinator只转换事件；update不回写触发循环；复用共享契约。
- **Deployment / fallback**：保留宿主 target，按具体 API 选择替代；ContainerRelativeShape 14+ 与 ConcentricRectangle 26+ 的上下文/回退见[几何指导](design-tokens-specification.md#卡片几何与容器形状)。
- **无障碍**：复合卡片主导航与次操作分开；既不合并掉按钮也不重复朗读。
- **状态与错误**：loading、disabled、readonly、partial区别；未用状态不加API。
- **验收**：按[组合验收](testing-specification.md#卡片与模块组合验收)检查必要状态预览、实际主/次交互与完整页面关系；同等比较可等大，多色/嵌套/效果组合依实际作用判断，未运行不靠清单补通过。

## Page Layout
Original: C1-01, C1-03, C3-01, C3-06, C3-10
Canonical: LAY-0001, LAY-0003, LAY-0027, LAY-0032, LAY-0036

- **设计意图**：用户任务与信息优先级先于网格；[数据、内容与流程策略](design-principles.md)按页/区域组合，各页密度可变。信息重要性、视觉显著性与操作优先级分别判断，Utility 不自动最低。
- **Token / 组件契约**：按[信息组织决策](layout-and-information-architecture.md#信息密度与内容组织决策)先选默认可见内容及披露路径；必要信息、比较对象、滚动/导航/披露边界明确，不强制 Hero 或四级导航。
- **SwiftUI**：按[容器映射](swiftui-implementation-guide.md#信息组织与容器映射)选择 List/Form/stacks/Grid/Table 等；卡片可与列表/网格组合，lazy 按性能需要采用，紧凑 Table 不自动保留全部比较字段。
- **UIKit**：UITableView/UICollectionView compositional layout按真实分组；content inset与safe area。
- **混合桥接**：宿主容器负责滚动/导航；子内容不重复嵌套同向滚动。
- **Deployment / fallback**：Grid iOS16+；较低target用stacks或集合视图。
- **无障碍**：阅读顺序随语义，放大时允许纵向重排，不隐藏关键异常。
- **状态与错误**：有充分依据的概览可先结论后证据；查找/探索可先原始数据，缺失时不编造洞察；离线/错误与可用内容并存。
- **验收**：代表性内容、窄宽屏、直接比较与原生字号变化；按[视觉方法](testing-specification.md#视觉层级审查方法)和[任务验收](testing-specification.md#信息组织的任务验收)选择实际检查。时间/步骤须实测，认知负担须有用户证据，启发式评分不替代关键缺陷与可用性结果。

## Responsive
Original: A-09, C2-12, F4, E2-16
Canonical: DES-0009, LAY-0024, ENG-0016, ENG-0017, ENG-0018, ENG-0019, ENG-0020, INT-0016

- **设计意图**：实际可用空间驱动重排；不依赖设备名称。
- **Token / 组件契约**：compact/regular只是信号；窗口、字号、内容长度共同决定。
- **SwiftUI**：ViewThatFits、AnyLayout、NavigationSplitView按任务；检查实际可用空间和内容理想尺寸，regular 不直接等于双列；动态字号时按需重排。
- **UIKit**：traitCollection、Auto Layout priorities、compositional layout effectiveContentSize。
- **混合桥接**：父布局传可用空间；代表视图不读UIScreen固定尺寸。
- **Deployment / fallback**：NavigationStack/SplitView/ViewThatFits iOS16+；旧版原生导航容器。
- **无障碍**：支持旋转、RTL、键盘/指针、safe area和可变窗口。
- **状态与错误**：切换布局保持选中项、编辑草稿与导航对象标识。
- **验收**：按实际支持的设备/窗口/方向、字号与语言及本次改动风险选择窄宽、长内容和重排任务；平台范围内的适用项缺证据记未验。

## State & Data Flow
Original: F5, E1-22, E2-26, E2-29, E4-30
Canonical: ENG-0021, ENG-0022, ENG-0023, ENG-0024, ENG-0025, CMP-0072, INT-0026, INT-0029, VIS-0064

- **设计意图**：状态有明确权威来源；异步的真实生效、未知结果、允许离开及恢复依服务能力定义，取消等待不等于业务撤回。
- **Token / 组件契约**：按宿主区分UI/feature/persisted职责；实际需要的Tab保各自路径与上下文，轻量路由ID验证访问；不为没有导航的Tab强配栈。
- **SwiftUI**：沿宿主用ObservableObject/StateObject或17+Observation；task(id:)绑定身份，MainActor更新。
- **UIKit**：ViewModel/store注入；Task cancellation与view生命周期匹配；diffable snapshot消费真实数据。
- **混合桥接**：一方拥有状态，另一方发事件；Coordinator避免双向循环。
- **Deployment / fallback**：保留现有架构；Observation17+不强制迁移，16用ObservableObject。
- **无障碍**：loading/error不吞焦点；可恢复提示有标签，状态变化可被感知。
- **状态与错误**：cancel、重复提交、超时、offline、permission、partial/stale明确；编辑防丢失。
- **验收**：实际状态模型、延迟/未知/重复/迟到及支持的取消/恢复；有相应路径的Tab验证返回与上下文，客户端去重不证明后端幂等。

## Accessibility
Original: A-07, B-09, E8-16, E8-20, E8-22, E8-28
Canonical: DES-0007, COL-0009, QG-0016, QG-0020, QG-0022, QG-0028

- **设计意图**：感知、操作、理解不依赖单一感官。
- **Token / 组件契约**：label/value/traits/actions、reading order、Dynamic Type、对比与输入矩阵。
- **SwiftUI**：accessibilityLabel/Value/Action、合适children分组、semantic Text Styles与环境设置。
- **UIKit**：UIAccessibility协议、preferredFont/metrics、adjustsFontForContentSizeCategory、focus guides。
- **混合桥接**：UIHosting与UIView边界检查是否重复/缺失元素；原生traits优先。
- **Deployment / fallback**：performAccessibilityAudit在测试中iOS17+；较低runtime人工Inspector流程。
- **无障碍**：颜色/动画/触觉都不是唯一信息；RTL按语义镜像，品牌标记不盲镜。
- **状态与错误**：错误有原因和修复；触控区域验收，不以图标画布等于hit region。
- **验收**：自动审查+Inspector+VoiceOver核心流程；键盘/指针与真机分别留证。

## Widgets & Live Activities
Original: C5-06, C5-13, C5-17, C5-19
Canonical: CMP-0034, CMP-0041, CMP-0045, CMP-0047

- **设计意图**：按[对象与场景](widgets-and-live-activities.md)区分 App 内网格、Widget 和 Live Activity；明确一眼可用的信息/行动价值，保留必要上下文与合理留白。
- **Token / 组件契约**：family、renderingMode 与用户外观分别处理；外边距与内部 padding 分开。Placeholder/Snapshot/Timeline 是供应机制，缺失/零/失败仍需业务状态；尺寸仅支持有价值者。
- **SwiftUI**：provider 与系统背景按目标使用，17+交互通过适当 App Intent；WidgetKit 推送补充 timeline，不承担数据同步；ActivityKit 生命周期与推送单独管理，活动 View 不直接联网。
- **UIKit**：Widget以SwiftUI extension承载；UIKit宿主共享受控数据service/App Group需项目授权。
- **混合桥接**：跨进程数据快照与更新时间，不传视图状态；App负责深链验证。
- **Deployment / fallback**：保留宿主目标，按具体 API/平台核验；交互与 containerBackground 17+、图片着色18+、WidgetPushHandler 26+、受限岛宽度属性27+；不从WWDC年份推导系统版本。
- **无障碍**：fullColor/accented/vibrant等按系统与family核验；无背景仍清楚，字号不缩成微型Dashboard。
- **状态与错误**：无数据、过期、权限、预算延迟可解释；reload 不保证即时，系统动态日期不等于 provider 持续运行；活动结束/取消及时反映。
- **验收**：按[专项检查](testing-specification.md#小组件与实时活动验收)区分实际 family/presentation、系统渲染/背景、动态路径和真机证据；preview不替代系统容器。新修订无 extension 运行证据。

## Data Visualization
Original: C6-03, C6-06, C6-09, C6-20, E4-23, E4-36
Canonical: VIS-0003, VIS-0006, VIS-0009, VIS-0020, VIS-0057, VIS-0070

- **设计意图**：先回答数据问题；诚实编码缺失、单位、基线和不确定性。
- **Token / 组件契约**：category/sequential/diverging配色；series stable ID；原始数据与推断分开。
- **SwiftUI**：Swift Charts按实际任务与部署选用；BarMark合理零基线，缺失不补零；摘要及所需数据访问不强制每图附列表。
- **UIKit**：UIHostingController承载Charts或保宿主图表；按任务选择可访问分组、逐点或表格等路径。
- **混合桥接**：统计在数据层，图层只映射；避免重算或桥接时插值。
- **Deployment / fallback**：Swift Charts iOS16+；旧target采用项目已批准库或列表，不能臆造UIKit Charts API。
- **无障碍**：图表有标题、范围、单位、摘要/可访问数据；颜色加标签或形状。
- **状态与错误**：空/零/缺失/partial/stale不同；真精度，预测和平滑透明。
- **验收**：真实数据边界、可比尺度、缺失断点及图形/数字/所选访问路径一致；表格是可选实现，不作为每图的固定附加物。

## Testing
Original: F7, F8, E8-24, E8-29, E8-30
Canonical: TST-0001, TST-0002, TST-0003, TST-0004, TST-0005, TST-0006, TST-0007, TST-0008, TST-0009, QG-0024, QG-0029, QG-0030

- **设计意图**：静态、模型、UI、视觉、无障碍、真机性能互补，证据决定PASS。
- **Token / 组件契约**：测试ID/规则/fixture/环境/command/status/evidence；snapshot baseline有review。
- **SwiftUI**：XCTest/XCUITest、Preview状态库、注入时间与数据；snapshot仅测试边界稳定。
- **UIKit**：同样XCTest；UIKit布局与accessibility树也需验收。
- **混合桥接**：共享fixture核事件身份、重复回调处理与状态一致；前端防重复不证明服务端幂等，真实重试能力按业务协议验证。
- **Deployment / fallback**：使用当前Xcode和runtime；旧runtime缺失写NOT RUN，不能用编译代替。
- **无障碍**：自动a11y不代替VoiceOver/Inspector实操；真机反馈不可模拟宣称通过。
- **状态与错误**：保留失败日志与修复前后证据；动态生产数据不因快照而固定。
- **验收**：自动脚本单测、UI任务矩阵、独立前后截图、人工视觉审查；失败→修复→回归。
