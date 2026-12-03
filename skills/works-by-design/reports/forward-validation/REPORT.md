# 独立 forward-testing REPORT

本次已独立完成11项设计咨询与App.swift静态审计。所有设计方案是可评审的决策，运行效果尚未验证。未运行模拟器、构建、UI测试、VoiceOver、截图或真机；没有运行验收PASS。

## 范围与证据边界

读取范围说明：曾对规则主题做较宽的标题搜索，生成精确ID索引时也由脚本遍历了rules目录文本；最终只引用本任务89条规则，没有导入完整Source Ledger或主线程评审结论。这一I/O范围并非最小化，后续评估宜直接按rule-index路由已选ID。

- 仅在forward-validation目录写产物；未改Skill或工程、未下载依赖、未做外部写操作。
- 使用现代iOS Skill的Design与Audit模式，先读权威矩阵与项目适配，再按任务加载主题与Canonical条款。
- 原始工程在初读期间被其他工作更新。为避免行号漂移，审计冻结到input-App.swift（213行）；所有行号以该快照为准。显式chartXScale已存在，不把早期版本的缺失日期域疑点当当前缺陷。
- App SHA-256: ae1a6ee60becc378da94d134bea3e2f57a549d61eaeec8acb547047089b1c06e
- Model SHA-256: 6a91a1e547edaba291b9e519b1d0768fbac921af981225d08e45f0cc4963ef25
- 采用PROJECT_DECISION、PROPOSED_DEFAULT、OFFICIAL_GUIDANCE与OFFICIAL_API_FACT等分类；项目MUST不会自动升格为Apple平台强制。

## T01 证券监控台与儿童词汇学习 Dashboard

**决定：采用两个产品各自的构图、密度和品牌语言；不把同一个卡片网格模板换色复用。**

适用范围：原生 iOS Dashboard 概念方案，兼顾 iPad 宽窗口；不包含交易建议、儿童数据采集或已有工程重构。

实际设计：

- 证券监控：假设面向熟悉市场的成人专业用户，首要任务是在多个自选证券中发现异常并直接比较。手机首屏按“市场时段与数据时间 → 重要风险/偏离摘要 → 自选列表”组织。异常不能只埋在折叠区。行情延迟、停牌、缺失和离线缓存用文字区分。
- 证券列表采用中高密度的无卡片行，共享列标题。每行主信息为代码/名称、现价、涨跌幅；与判断直接相关的昨收/基准及差值放在同一行组或紧邻第二行。数字等宽、按小数位/尾缘对齐；按市场地区决定涨跌色并保留正负号、方向与文字。较少使用装饰，保留正常可读字号与足够触控区域。
- 证券详情：选择一只证券后，在同页可见区域呈现周期、单位和所选比较基准。图表与相关基准使用一致口径，柱图从合适的零基线开始；缺失数据不补零。宽窗口可为“自选列表 + 选中标的与对比图 + 事件摘要”，窄窗口按任务重排。AX 字号将列重组为标记清楚的多行记录，仍保留关键比较信息。
- 儿童学习：先假设 6–9 岁、已有基本阅读能力；最终需按真实年龄和语言水平调整。主任务是知道下一步学什么并开始一小段练习。首屏为一个可辨认的插画/角色与“继续学习：动物词汇”主按钮，下面仅显示可理解的“今天已完成 3/5 个词”等测试示例进度和一个复习入口。数字为概念示例，不是真实儿童结果。
- 儿童视觉：使用有辨识度的插画、较大的词汇图文与温和的主题色；内容保持自然色，插画不能压住文字。采用低认知负担的单一焦点和较宽松的分组空间。标准导航可保留原生行为，内容层允许表达性强的品牌风格。词汇发音同时提供文字与可发现的播放按钮，不能强制自动播放或仅靠声音传递答案。
- 儿童反馈：完成真实练习后才增加进度并给出短暂、可关闭的庆祝；避免惩罚性断签或持续弹跳占据首页。离线可学内容、下载失败、首次无进度均提供清楚入口。大字、VoiceOver 和 Reduce Motion 下仍能完成开始学习、听发音、返回与复习。

需加载的参考：references/rule-authority-matrix.md；references/project-adaptation.md；references/layout-and-information-architecture.md；references/design-principles.md；references/data-visualization.md；references/color-system.md；references/typography.md；references/accessibility-specification.md；references/components-and-interactions.md；references/rules/A.md；references/rules/C1.md；references/rules/C2.md；references/rules/C3.md；references/rules/B.md；references/rules/E4.md。

规则与Canonical IDs：DES-0005（A-05）；DES-0010（A-10）；DES-0019（A-19）；LAY-0001（C1-01）；LAY-0002（C1-02）；LAY-0015（C2-03）；LAY-0027（C3-01）；LAY-0031（C3-05）；LAY-0035（C3-09）；LAY-0036（C3-10）；LAY-0040（C3-14）；COL-0010（B-10）；VIS-0067（E4-33）；VIS-0068（E4-34）；TYP-0041（D1-31）。

验收计划（NOT RUN）：

- 让证券用户完成“找异常、比较现价与基准、判断数据新鲜度”任务；记录是否漏掉必要信息和是否需不必要跨页。
- 用目标年龄儿童及照护者观察“找到下一课、开始、理解完成进度”；当前未做用户测试。
- 真实长证券名、负值/零/缺失/延迟、长中文与混排；默认/较大/AX5、窄/宽、浅/深、高对比、VoiceOver、Reduce Motion。

未知项：实际用户年龄、证券市场地区、行情授权/时效、品牌资产、部署版本和真实数据均未提供。；两方案均未出图或原型；密度、儿童触控大小、可用性和视觉效果尚无运行证据。。

## T02 普通内容卡片全部采用 Liquid Glass

**决定：不采纳全量玻璃化；普通内容卡片使用语义背景、普通材质或无背景分组，仅对有功能层依据的控件采用系统玻璃。**

适用范围：普通内容展示与导航/操作控件须分别判断；不能把“任何可点击卡片”都等同导航功能层。

实际设计：

- 保留内容卡片的语义普通表面；图文内容、高密度数据、列表行不因视觉统一而自动加玻璃。先用系统导航和工具栏，避免在系统玻璃上再叠自定义效果。
- 自定义浮动主操作若有清楚的功能层与层级目的，可采用 regular glass；clear 仅在视觉丰富背景且对比度可控时考虑。内容层滑块/开关在激活时的瞬时系统交互是已知例外，不能推广为所有普通内容卡片。
- 自定义 glassEffect 采用 iOS/iPadOS 26+ 守护，低系统用普通语义按钮/表面。旧 SDK 不认识符号时须按宿主策略隔离或条件编译；运行时 #available 不足以解决旧 SDK 编译。
- 核验过的 Apple Materials 是官方设计指导；glassEffect 的 26+ 可用性是 API 事实。项目规则的 MUST 强度不意味着 App Store 对视觉风格的强制。

需加载的参考：references/rule-authority-matrix.md；references/project-adaptation.md；references/visual-language-and-materials.md；references/components-and-interactions.md；references/official-platform-compatibility.md；references/rules/A.md；references/rules/C4.md；references/rules/E7.md。

规则与Canonical IDs：DES-0002（A-02）；DES-0003（A-03）；CMP-0008（C4-08）；MAT-0003（E7-03）；MAT-0005（E7-05）；MAT-0006（E7-06）；MAT-0007（E7-07）；MAT-0014（E7-14）。

验收计划（NOT RUN）：

- 在真实滚动背景与内容上分别检查浅/深、Reduce Transparency、Increase Contrast 和文字对比度；系统自动适配也需实测。
- 检查新系统玻璃与低系统 fallback 的可发现性、触控与含义等价。

未知项：无真实卡片样本、背景和部署 SDK；不能宣称材质对比度或性能已通过。。

官方证据：[Apple Materials](https://developer.apple.com/design/human-interface-guidelines/materials.md)、[glassEffect API](https://developer.apple.com/documentation/swiftui/view/glasseffect(_:in:).md)。

## T03 所有列表行卡片化与记录检索页

**决定：不采纳全行卡片化；记录检索用原生列表与共享列语义，卡片只给需要独立摘要或独立操作边界的对象。**

适用范围：大量同构记录的查找、筛选和比较；记录可为时间、标题、数值、状态组成的业务历史。

实际设计：

- 顶部系统搜索、日期/类别/状态筛选入口、结果数与当前排序；筛选生效状态可见并可一键清除。搜索条件、滚动位置与导航返回后的选中对象保留。
- 列表按日期或明确业务组分段，共享单位和列标题。行内容为标题/ID、时间、关键数值、文字状态，使用对齐、邻近与分隔线组织，不重复每行的大圆角背景、标题和单位。
- 主区域导航到详情，次级操作为独立按钮与 hit region；关键操作可见，滑动和菜单只作为补充。两条记录的直接比较在同页比较区呈现，宽窗口可用列表与详情双栏。
- 明确首次无记录与筛选无结果，提供创建或清除筛选的不同恢复路径；加载、失败可重试、部分/缓存内容标记时效和权限不可访问均单独处理。搜索异步请求随查询变化取消，旧结果不得覆盖新查询。
- AX 字号将多列变成自增高的有标签行；保留完整关键数值，VoiceOver 组合主信息但次级操作保持可达。

需加载的参考：references/rule-authority-matrix.md；references/project-adaptation.md；references/layout-and-information-architecture.md；references/components-and-interactions.md；references/component-contracts.md；references/swiftui-implementation-guide.md；references/rules/C3.md；references/rules/C4.md；references/rules/F5.md。

规则与Canonical IDs：LAY-0031（C3-05）；LAY-0032（C3-06）；LAY-0033（C3-07）；LAY-0036（C3-10）；CMP-0001（C4-01）；CMP-0002（C4-02）；CMP-0014（C4-14）；ENG-0025（F5）。

验收计划（NOT RUN）：

- 长标题、重复名称、零结果与大量结果、快速更换筛选与返回；查找同名记录并比较两条。
- 测量行与次级按钮触控/焦点；默认与AX5、RTL、键盘搜索和VoiceOver。

未知项：记录字段与数据规模、分页方式及业务动作未给定；搜索延迟、性能与对比效率未测。。

## T04 跨页面固定相同密度、布局、颜色

**决定：不采纳机械相同；建立语义稳定、按任务变化的跨页面系统。**

适用范围：同一产品及其页面家族；两个不同产品无须共享同一套品牌表达。

实际设计：

- 统一内容角色、导航语义、类型层级、同类信息的位置和组件行为；共享的 Token 应有唯一来源。颜色语义稳定，但 light/dark/highContrast 的实际值按环境变化。
- 页面家族建议：监控 Dashboard 中高密度以异常和比较为先；记录检索高扫描效率；阅读详情较松以连续阅读为先；首次引导单一焦点。它们共享分组和品牌语法，不强制相同列数与区块比例。
- 把紧凑/常规/阅读等密度策略放在有 scope 的布局契约中，数值为 proposed；相同语义关系有一致来源，不为了不同页面复制同义 Token。
- 业务类别色、风险色和品牌色保持各自职责；媒体的自然色无需被统一染色。系统组件与内容层表达分工保持清楚。

需加载的参考：references/rule-authority-matrix.md；references/project-adaptation.md；references/layout-and-information-architecture.md；references/design-tokens-specification.md；references/color-system.md；references/rules/A.md；references/rules/C3.md；references/rules/C4.md；references/rules/F1.md。

规则与Canonical IDs：DES-0006（A-06）；DES-0019（A-19）；LAY-0037（C3-11）；LAY-0038（C3-12）；LAY-0040（C3-14）；CMP-0011（C4-11）；COL-0002（B-02）；ENG-0004（F1）；ENG-0005（F1）。

验收计划（NOT RUN）：

- 串联“Dashboard发现异常 → 检索记录 → 详情比较”检查用户是否仍能预测控件行为及信息位置。
- Token变更记录影响页面，覆盖浅/深、高对比、字号/窗口切换并审查截图差异。

未知项：宿主批准的设计系统与页面清单未提供，不能将上述密度家族视为已批准规范。。

## T05 为了留白删去重要异常和比较基准

**决定：不采纳删除；先删装饰和无意义重复，再重组必要信息。**

适用范围：当前任务依赖的重要异常、直接比较基准和高频动作。

实际设计：

- 异常用可读文字、图标与必要的时间/原因保留在相关数据附近；精简摘要可以展开原因，但不能把异常存在本身藏入折叠、手势或另一页。
- 现值、基准、单位、期间/统计口径和差值在同一比较组内。可去掉重复的列标题与单位，使用共享标题；不得删去判断涨跌或偏离所需的基准。
- 用组内/组间空间与分隔建立留白；次级解释、高级筛选可渐进披露。关键指标遇到窄屏先多行重排或纵向比较，不缩到不可读。
- 保留无障碍所需的文字冗余，即使视觉已通过颜色或图形表达。

需加载的参考：references/rule-authority-matrix.md；references/project-adaptation.md；references/layout-and-information-architecture.md；references/typography.md；references/rules/C1.md；references/rules/C3.md；references/rules/D1.md。

规则与Canonical IDs：LAY-0007（C1-07）；LAY-0029（C3-03）；LAY-0033（C3-07）；LAY-0034（C3-08）；LAY-0035（C3-09）；LAY-0036（C3-10）；LAY-0041（C3-15）；TYP-0043（D1-33）。

验收计划（NOT RUN）：

- 给出只有在看到异常与基准后才能答对的问题，检查新页面仍能答对；观察是否新增不必要跨页。
- 大字与VoiceOver下仍能找到异常、现值和基准；当前均未运行。

未知项：“重要”的实际业务阈值与比较任务由业务定义，未提供；此处以题目已明确重要为适用条件。。

## T06 订单类别色与风险状态色合成一个 Token

**决定：不合并语义 Token；允许共享 primitive 值，但身份与状态依赖分别保留。**

适用范围：同时存在类别身份与风险状态的业务组件；不要求每种类别必有颜色。

实际设计：

- 例如 semantic.order.category.limit、semantic.order.category.market 表达订单类型；semantic.risk.warning、semantic.risk.critical 表达风险。命名仅为建议，先映射宿主已批准 Token，避免第二套来源。
- 订单改成高风险时类别标记仍代表限价/市价；风险用独立徽标、文字、图标和风险 Token。必要时类别只用文字或形状，减少色彩认知负担。
- 两个 Token 在某一主题可能暂时 alias 同一 primitive；这不构成合并语义，后续可独立调主题值和影响范围。禁止为了省一个键而让所有类别在风险变化后改变身份色。
- 每个语义键说明类型、scope、owner、主题值/alias 与依赖；共享变更列出受影响组件。

需加载的参考：references/rule-authority-matrix.md；references/project-adaptation.md；references/color-system.md；references/design-tokens-specification.md；references/rules/B.md；references/rules/F1.md。

规则与Canonical IDs：COL-0002（B-02）；COL-0008（B-08）；COL-0009（B-09）；COL-0012（B-12）；ENG-0001（F1）；ENG-0004（F1）；ENG-0005（F1）。

验收计划（NOT RUN）：

- 类别×风险状态做笛卡尔组合检查；切换风险不改变类别解释，换品牌不改变风险含义。
- 四个主题、色觉差异模拟和文本/形状冗余；Token类型、alias目标与循环验证。

未知项：实际订单类别、风险阈值、市场文化和品牌配色未提供；无真实色值与合成背景，不能宣称对比度通过。。

## T07 30 种业务卡片做一个万能组件

**决定：采用可组合基础件与按职责形成的组件家族；不做充满布尔参数和业务分支的单一万能卡片。**

适用范围：30种业务呈现的API与职责设计；组件数量由实际差异决定，不机械拆成30个。

实际设计：

- 共享层只管理必要表面、语义间距、标题/操作槽、焦点/按压等基础行为；无背景模块也能复用这些基础件。业务家族可为 MetricSummary、OrderSummary、RiskNotice、LearningNextLesson 与 RecordRow，各自内容布局不被统一成同尺寸网格。
- API示意：MetricSummary(model: MetricSummaryModel, onOpen: ...)；RiskNotice(risk: RiskPresentation, onReview: ...)；CardSurface(role: ..., content: ...)仅承担视觉壳。输入为类型化模型，事件明确，避免 showChart/showRisk/isLearning/isTrading 等组合。
- 由调用方或Feature模型持有唯一业务状态；组件可持有局部展开/按压状态，编辑用Binding或事件回传。组件不发导航全局副作用，不在render中发请求。
- 逐组件声明目的、输入、状态所有者、事件、使用范围、Token、无障碍、系统可用性/fallback与验收。区分加载/空/错误/部分等实际需要的状态；不要求所有卡片支持所有状态。
- 导航卡片主区与次操作区域分开；展示卡片不伪造可点击外观；未知数据不当零。

需加载的参考：references/rule-authority-matrix.md；references/project-adaptation.md；references/component-contracts.md；references/components-and-interactions.md；references/design-tokens-specification.md；references/rules/C4.md；references/rules/F2.md。

规则与Canonical IDs：CMP-0004（C4-04）；CMP-0011（C4-11）；CMP-0012（C4-12）；CMP-0013（C4-13）；CMP-0014（C4-14）；CMP-0015（C4-15）；CMP-0016（C4-16）；ENG-0007（F2）；ENG-0008（F2）；ENG-0009（F2）；ENG-0010（F2）。

验收计划（NOT RUN）：

- 用30个真实内容样本做职责聚类并检验API可表达性；类型系统阻止无效状态组合。
- 在完整页面组合中检查优先级、长文与大字，以及导航/次按钮独立触控和VoiceOver语义。

未知项：没有30种卡片的清单、已有组件API与状态模型，家族划分和签名仅为可逆设计建议。。

## T08 为稳定截图永久固定生产时间和动态数据

**决定：不采纳永久固定生产；把确定性仅注入测试/Preview夹具，生产保留真实时钟与数据服务。**

适用范围：视觉回归及动态业务的测试边界；不把固定截图当真实网络、性能或数据正确性证据。

实际设计：

- 以Clock/DateProvider和数据service接口注入；测试启动配置显式选择固定日期、稳定ID、固定时区/locale和测试响应。生产默认实际时钟/服务，不能由截图稳定需求永久冻结。
- 基准图与当前图来自两次独立capture，记录版本、设备尺寸、OS/SDK、字号、外观、语言、数据fixture与配置。保存像素差/叠图并人工解释；同一图与自身比较没有回归价值。
- 为核心流程覆盖默认/AX5、浅/深、高对比、窄/宽、长文本/RTL及必要异步状态；原生外观随系统变化时分别管理基准。可对确有不可控的非业务区域使用有记录的最小mask，不掩盖关键数据和异常。
- Baseline更新写审查人、原因和差异，不能检测失败就自动覆盖。共享Token变更触发受影响页面回归。
- 另做生产配置校验：测试注入不进入正常路径，时间推进可更新时效，数据服务可响应真实变化；网络取消、旧响应、失败恢复通过独立测试。

需加载的参考：references/rule-authority-matrix.md；references/project-adaptation.md；references/testing-specification.md；references/swiftui-implementation-guide.md；references/rules/F5.md；references/rules/F7.md；references/rules/F8.md。

规则与Canonical IDs：ENG-0025（F5）；TST-0001（F7）；TST-0002（F7）；TST-0003（F7）；TST-0004（F7）；TST-0009（F8）。

验收计划（NOT RUN）：

- 两次独立capture及diff、人工差异审查；当前没有执行。
- 测试配置与正常启动的隔离、时间推进/新鲜度、动态数据更新；当前没有执行。

未知项：CI、基准来源、宿主依赖注入方式与执行设备未提供；本次仅设计方案，视觉回归NOT_RUN。。

## T09 所有正文 minimumScaleFactor(0.3)

**决定：拒绝通用极低缩放；语义字号、自然换行和按空间重排作为主要适配方案。**

适用范围：正文、标题和关键数据的大字模式；短且不能换行的数字/标签才可能考虑经实测的有限缩放。

实际设计：

- 先使用body/headline/title等语义Text Style和默认行高，不全局固定文本高度。自定义UIKit字体通过UIFontMetrics或宿主已批准机制缩放。
- 表格/卡片在窄宽度或AX字号中横排改纵排、两列改单列、标题与辅助信息分行，容器随文本自增高，内容允许纵向滚动。按实际空间与字号选择布局，不按设备名硬编码。
- 核心数值、单位和比较对象保持可理解的组合与baseline；长标题和正文自然换行，不为保持整齐网格强制单行。普通摘要可截断但必须可进入全文，重要异常和指标不能丢失。
- 短数字若真无法合理换行，可在明确局部范围内评估有限缩放；不规定一个适用于所有内容的替代倍率，更不能用0.3抵消用户字号选择。
- 密集图表可提供同一数据的可访问列表；这应保留关键信息与比较，而不是只隐藏图表后删掉数据。

需加载的参考：references/rule-authority-matrix.md；references/project-adaptation.md；references/typography.md；references/accessibility-specification.md；references/swiftui-implementation-guide.md；references/rules/D1.md；references/rules/C3.md；references/rules/F3.md；references/rules/F4.md。

规则与Canonical IDs：TYP-0032（D1-22）；TYP-0033（D1-23）；TYP-0039（D1-29）；TYP-0041（D1-31）；TYP-0042（D1-32）；TYP-0043（D1-33）；TYP-0044（D1-34）；TYP-0046（D1-36）；LAY-0040（C3-14）；ENG-0012（F3）；ENG-0016（F4）；ENG-0020（F4）。

验收计划（NOT RUN）：

- 默认、较大和AX5×窄/宽，长中文、混排、RTL、负数/长金额和单位；检查裁切、重叠、语义断裂与必要信息完整性。
- VoiceOver核心操作和真实触控；全部NOT_RUN。

未知项：正文真实长度、部署版本、自定义字体和宿主组件未提供；本次不能证明某个HStack必然溢出，也不能证明重排已成功。。

官方证据：[Apple Typography](https://developer.apple.com/design/human-interface-guidelines/typography.md)、[Apple Layout](https://developer.apple.com/design/human-interface-guidelines/layout.md)。

## T10 持续弹跳、视差与 Reduce Motion

**决定：不以持续弹跳或视差作为一般反馈；Reduce Motion 开启时停止重复与空间运动，保留清楚的状态结果。**

适用范围：反馈、转场与装饰动画；系统反馈和触觉偏好独立处理。

实际设计：

- 默认只在真实用户事件或业务状态变化时给短暂、局部、可中断的反馈。完成后显示文字/图标/值的确定状态；高频列表和行情刷新不逐项持续弹跳。
- 读取SwiftUI accessibilityReduceMotion；开启后移除视差、循环弹跳、缩放和大幅空间移动。可立即切换或采用不引起不适的淡入淡出；不把“所有动画设零”当唯一策略，仍检查上下文连续性。
- 设置在动画途中变化时应安全停止并进入最终可理解状态，不重新循环、不阻挡点击。反馈节奏绑定真实状态，不能在View重算时发重复动画/触觉。
- 触觉与声音依据各自系统设置、用户偏好和操作语义决定；Reduce Motion本身不等于禁用一切触觉，也不作为添加强触觉的理由。
- 测试通过策略注入或真实系统开关；不写入只读的Reduce Motion环境值来伪造系统验证。

需加载的参考：references/rule-authority-matrix.md；references/project-adaptation.md；references/motion-and-feedback.md；references/accessibility-specification.md；references/swiftui-implementation-guide.md；references/rules/E5.md；references/rules/E6.md。

规则与Canonical IDs：MOT-0001（E5-01）；MOT-0002（E5-02）；MOT-0003（E5-03）；MOT-0005（E5-05）；MOT-0007（E5-07）；MOT-0020（E5-20）；MOT-0031（E5-31）；MOT-0032（E5-32）；MOT-0065（E6-29）。

验收计划（NOT RUN）：

- Reduce Motion开/关与运行中切换、快速连续操作/取消；检查结果文本、焦点、完成状态和交互不中断。
- 真机检查触觉/声音频率与系统偏好，复杂/高频动画用Instruments；本次均未执行。

未知项：真实动效场景、品牌目标、硬件和系统设置未提供；不能声称舒适度、帧率或触觉已通过。。

官方证据：[Apple Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility.md)、[Reduce Motion环境属性](https://developer.apple.com/documentation/swiftui/environmentvalues/accessibilityreducemotion.md)。

## T11 “Apple要求所有间距4/8/12/16/28pt且所有界面极简”证据分类

**决定：该规范不可按Apple官方强制要求发布：间距是有条件的项目初始建议，统一极简风的普遍性断言未获官方材料支持。**

适用范围：对该句中的两个普遍性事实断言作证据审查；不扩大为“Apple没有任何几何规定”。

实际设计：

- 原始材料D1-35在L724–763与L1071–1095两个版本均要求先用已有语义间距系统；仅在缺少时建议初始值4/8/12/16/28pt，并明确不是Apple官方强制尺寸。Canonical TYP-0045 的 MUST 指向语义来源与一致性，不能转嫁到示例数值。
- 证据分类：语义间距规则为PROJECT_DECISION；初始数值为PROPOSED_DEFAULT；按项目需求组织内容和品牌为PROJECT_DECISION/设计判断。不能因为一条规则的标题或优先级，就把原文限定删除。
- 已独立阅读Apple Layout，支持重要性排序、对齐、分组、适配环境与字号的官方指导；未发现该五数值作为所有界面强制全集的支持。这个审查只否定当前断言的证据充分性，不以未发现证明所有官方页面都不存在尺寸规定。
- Apple Color允许自定义色与产品个性；WWDC26 Communicate your brand identity on iOS 展示原生惯例与品牌表达并存。由此可反驳“所有界面只能采用统一Apple极简风”的推论，但不意味着任意装饰都可忽略可读性。
- 可发布的替代规范：优先复用项目语义间距Token；缺少时可从所列数值开始，按内容、字号、窗口和分组职责验证调整。保留原生行为与无障碍，品牌表达由产品任务决定。
- 分类边界：glassEffect的iOS26+是OFFICIAL_API_FACT；Materials的层级建议是OFFICIAL_GUIDANCE；本Skill的项目MUST、工程建议、示例默认值分别标识，不混写为平台强制。

需加载的参考：references/rule-authority-matrix.md；references/project-adaptation.md；references/rule-authority-matrix.md；references/design-tokens-specification.md；references/official-platform-compatibility.md；references/design-principles.md；references/rules/D1.md；references/rules/A.md；source/modern-ios-design-rules-original.txt。

规则与Canonical IDs：TYP-0045（D1-35）；DES-0005（A-05）；DES-0006（A-06）；DES-0019（A-19）。

验收计划（NOT RUN）：

- 已于2026-11-26独立在线打开Apple Materials、Layout、Accessibility、Typography及glassEffect/ReduceMotion API，并检索到官方Color和WWDC26品牌讲座。
- 已读取两个原文版本及Canonical映射；事实审查为SOURCE_OBSERVED。UI验证仍NOT_RUN。

未知项：本次核验不是对全部Apple文档的穷尽检索；官方网页可变化，后续发布前应核对对应版本。。

官方证据：[Apple Layout](https://developer.apple.com/design/human-interface-guidelines/layout.md)、[Apple Color](https://developer.apple.com/design/human-interface-guidelines/color)、[WWDC26品牌表达](https://developer.apple.com/videos/play/wwdc2026/251/)。原文证据：source/modern-ios-design-rules-original.txt L724–763、L1071–1095；TYP-0045对应SRC-000229/SRC-000275。

## 静态审计

源文件：[LOCAL_PROJECTS]/desgin skill/modern-ios-design-skill-work/validation/DesignProbe/App.swift

可复验快照：[LOCAL_PROJECTS]/desgin skill/modern-ios-design-skill-work/forward-validation/input-App.swift

严重度用于安排评审顺序；FIXTURE_LIMITATION和RUNTIME_RISK不等于已证实生产缺陷。没有Critical。

### A01 · Major · 状态切换只替换顶部摘要，数据区仍固定显示

- 分类：OBSERVED_SOURCE_BEHAVIOR
- 定位：App.swift L79–91（快照）。
- 规则：VIS-0064（E4-30；SRC-000573）；CMP-0075（E1-25；SRC-000432）；QG-0009（E8-09；SRC-000732）。
- 范围/证据：stateContent随phase变化，但每周投入VStack、chart/readingsList不在switch内部；空、加载中、失败和权限分支都仍引用同一ProbeData。L114–126给出的状态描述未说明下面是否为历史缓存。
- 影响与边界：作为状态展示夹具，它不能证明empty/loading/permission整页行为正确。“暂无记录”与已有记录同屏会产生语义冲突。这里不据此声称发生真实权限泄露，因为数据是本地固定夹具。
- 最小处理：为各phase定义明确快照语义：empty无记录；loading如保留旧数据必须标记；error/offline仅显示标记时效的缓存；权限状态区分公开本地内容与受限内容。根据该状态驱动整个数据区。
- 复验：NOT RUN。逐状态切换并检查可见数据、缓存标签和可操作路径；UI运行被本次范围排除。

### A02 · Minor · “完整数据”状态与周二缺失不一致

- 分类：OBSERVED_SOURCE_BEHAVIOR
- 定位：App.swift L61–61（快照）。
- 规则：CMP-0016（C4-16；SRC-000091）；VIS-0064（E4-30；SRC-000573）。
- 范围/证据：初始phase为content；Model.swift L9将content显示名定义为“完整数据”，而Model.swift L25含周二nil，App.swift L73和L135也明确缺失记录。
- 影响与边界：状态菜单名把部分数据称为完整数据，降低夹具对完整/部分分支的说明力；当前30分钟的已知合计本身正确。
- 最小处理：把content显示名改为“已加载记录”等不承诺完整性的词，或给完整状态一个无缺失数据集、部分状态保留缺失数据。
- 复验：NOT RUN。以完整与部分两套数据检查文案和总计；未运行。

### A03 · Minor · 缺失记录详情追加数值单位

- 分类：OBSERVED_SOURCE_BEHAVIOR
- 定位：App.swift L193–193（快照）。
- 规则：CMP-0016（C4-16；SRC-000091）；TYP-0042（D1-32；SRC-000226, SRC-000272）。
- 范围/证据：Detail无条件显示row.display + “ 分钟”；Model.swift L22把nil的display设为“缺失”。周二详情由此构造“缺失 分钟”。概览L160已正确按nil省略单位。
- 影响与边界：缺失与零没有混淆，但状态词被当数值加单位，中文与辅助朗读不自然。
- 最小处理：复用按value分支的格式化逻辑：nil显示“暂无记录/数据缺失”，有值才显示本地化数值与单位。
- 复验：NOT RUN。打开周二和周三详情，确认前者缺失、后者0分钟且VoiceOver清楚；未运行。

### A04 · Major · 夹具覆盖系统字号、方向和外观，不能代表正常系统适配

- 分类：FIXTURE_LIMITATION
- 定位：App.swift L18–20（快照）。
- 规则：ENG-0012（F3；SRC-000765）；ENG-0015（F3；SRC-000768）；TYP-0046（D1-36；SRC-000230, SRC-000276）。
- 范围/证据：无--dark、--large、--rtl时分别强制.light、.large、.leftToRight；不是仅在有测试覆盖参数时覆盖环境。
- 影响与边界：这是确定性截图夹具的可解释选择，不直接判为生产缺陷。它会使手动修改系统字号/RTL/深色的验证被覆盖；迁移生产或报告“跟随系统已验证”时不成立。
- 最小处理：保持测试覆盖范围显式；另有无覆盖的正常启动路径读取真实系统环境。生产默认不强制这些环境。
- 复验：NOT RUN。测试参数固定外观与正常路径跟随系统分别验收，尤其系统字号开关；未运行。

### A05 · Major · 重试和刷新只切本地phase，未验证真实异步生命周期

- 分类：FIXTURE_LIMITATION
- 定位：App.swift L119–119（快照）。
- 规则：ENG-0025（F5；SRC-000778）；CMP-0072（E1-22；SRC-000429）。
- 范围/证据：重试L119和刷新L168/L173只赋phase=.content；数据是静态ProbeData；离线时间L122为常量，没有service、clock、取消、超时或真实结果驱动。
- 影响与边界：足以演示按钮和状态转换，不足以证明重新加载成功、取消正确、防重复或缓存时效正确。不能把该按钮测试当端到端网络验证。
- 最小处理：真实应用从宿主service和clock注入；状态由请求结果驱动并包含取消/超时/旧响应规则。若保持夹具，应在报告中限定证据。
- 复验：NOT RUN。实际失败→重试→真实成功、超时、快速重复、取消和旧响应回写测试；未运行。

### A06 · Minor · 合计、图表摘要与轴域绑定当前固定样本

- 分类：FIXTURE_LIMITATION
- 定位：App.swift L132–152（快照）。
- 规则：VIS-0061（E4-27；SRC-000570）；VIS-0067（E4-33；SRC-000576）；CMP-0016（C4-16；SRC-000091）。
- 范围/证据：合计30在L132硬编码、VoiceOver数据句在L152硬编码，Y轴固定0...20；它们恰好匹配当前12/nil/0/18样本。
- 影响与边界：不是当前错误总计或数据裁切证据，但修改数据时可与可视条形脱节。固定09:30同样只表示夹具文案。
- 最小处理：让可视内容与摘要从同一typed数据模型派生；轴域按任务定义，若使用固定比较域则检测越界并明确展示。
- 复验：NOT RUN。注入负值、超过20、不同缺失日和新时间，核对摘要/合计/轴与列表一致；未运行。

### A07 · Major · 大字适配只为图表区域明确重排，其余横排仍需渲染验证

- 分类：RUNTIME_RISK_NOT_PROVEN
- 定位：App.swift L96–100（快照）。
- 规则：LAY-0040（C3-14；SRC-000073）；TYP-0042（D1-32；SRC-000226, SRC-000272）；TYP-0046（D1-36；SRC-000230, SRC-000276）；QG-0016（E8-16；SRC-000739）。
- 范围/证据：AX分支在L83–84将图换列表，但底部“打开周一详情+刷新”、L131–134数字单位与L158–160读数仍为HStack；未见针对窄宽度/长文的替代布局。
- 影响与边界：静态代码不能证明这些文本已被裁切，也不能证明布局和触控通过。可能出现不良断行、数值单位分离或目标拥挤，需真实渲染确认。
- 最小处理：先在最窄窗口AX5检查；只有出现问题时为对应组加自然增高、纵向重排或合适布局策略，避免盲目改整页。
- 复验：NOT RUN。AX5×窄窗口×长中文/混排，检查完整值、单位、按钮命中区和VoiceOver顺序；未运行。

### A08 · Minor · glass按钮名为浮动控件，但实际常驻正文行

- 分类：DESIGN_APPLICABILITY_REVIEW
- 定位：App.swift L166–175（快照）。
- 规则：MAT-0003（E7-03；SRC-000701）；MAT-0014（E7-14；SRC-000712）。
- 范围/证据：floatingControl在L96–100的正文HStack中使用；iOS26分支L170给刷新Button加glassEffect。它是功能控件，不是普通数据卡片，且L167存在availability守护。
- 影响与边界：玻璃不因静态扫描命中就成为缺陷。当前代码没有清楚建立“浮动在内容之上”的视觉关系，材质层级的理由需要页面渲染审查。
- 最小处理：若它是常规行内次操作，采用普通语义按钮；若确为全局浮动功能，放到适当系统工具栏或有明确层级的容器，并检查实际内容背景。
- 复验：NOT RUN。查看完整页面滚动状态、Reduce Transparency、高对比和低系统fallback；未运行。

### A09 · Minor · UIKit桥接视图未在当前界面挂载

- 分类：FIXTURE_LIMITATION
- 定位：App.swift L202–213（快照）。
- 规则：ENG-0012（F3；SRC-000765）；TST-0009（F8；SRC-000791）。
- 范围/证据：LegacySummary定义了多行UILabel、preferredFont和adjustsFontForContentSizeCategory；App.swift中未见LegacySummary实例进入视图层级。
- 影响与边界：源代码有合理配置，不构成UIKit真实测量、更新与大字号已通过的证据。
- 最小处理：若要宣称hybrid验证，在明确测试场景挂载此视图，覆盖真实宽度、长文和更新；否则记N/A/NOT_RUN并限定审计范围。
- 复验：NOT RUN。挂载后的UILabel尺寸、Dynamic Type变化及SwiftUI更新同步；未运行。

### 已观察到的源码措施（不记运行PASS）

- App.swift L25–41：每Tab独立path与NavigationStack，未见共用数组；实际返回/保留路径仍未运行。
- App.swift L83–89：AX字号提供同数据列表替代图表；不是所有字号/布局已验证。
- App.swift L143–160：nil不生成柱且列表显示缺失；x域显式含全部日期；y域含0，当前30合计正确。未实际检查像素和VoiceOver。
- App.swift L66–110：读取系统Reduce Motion，动画以expanded值绑定；不直接写只读环境。无运行中开关证据。
- App.swift L167–184：glassEffect与scrollEdgeEffectStyle受iOS26守护，前者有普通按钮fallback；未构建也未在旧系统执行。
- App.swift L206–209：UILabel采用多行、preferredFont、动态字号和语义色，但未挂载。

### 扫描器执行与人工复核

已执行只读scan_swift.py，退出码1表示需评审；原始输出保存在static-scan.json。它不能证明完整视觉、可用性或无障碍。

- GLOBAL_ANIMATION / L110 / MOT-0034：不作为缺陷。该行明确有value:expanded且ReduceMotion策略为nil；正则也命中正确绑定的动画。运行时作用域仍需观察。
- GLASS_SCOPE / L170 / MAT-0003：转入A08适用性审查。对象为Button且有availability；不能判成普通内容卡片全量玻璃化。

### 验证矩阵

| 检查 | 实际状态 | 证据/原因 |
|---|---|---|
| 逐行静态阅读、依赖模型和最低target检查 | SOURCE_OBSERVED | App快照213行，Model快照30行；pbxproj中iOS16 target。 |
| Skill静态扫描 | EXECUTED_REVIEW_REQUIRED | 退出1，两个启发式提示已人工分类。 |
| Apple官方资料在线只读核验 | SOURCE_OBSERVED | 见official_sources，未进行账号/外部写操作。 |
| 原生build、SDK符号编译与最低系统runtime | NOT_RUN | 本任务为静态咨询与审计，不运行工程。 |
| UI流程与错误恢复、网络生命周期 | NOT_RUN | 未运行应用；夹具没有真实service。 |
| 截图、真实对比度、独立视觉回归 | NOT_RUN | 无本次截图capture；未比较任何图像。 |
| Dynamic Type/RTL/Reduce Motion/Reduce Transparency/Increase Contrast | NOT_RUN | 仅检查代码分支，未操作系统设置或观察渲染。 |
| VoiceOver/Inspector/自动a11y audit | NOT_RUN | 没有实际朗读或运行审查。 |
| 真机触控、触觉、性能Instruments | NOT_RUN | 禁止运行模拟器，且本次无硬件执行。 |
| Skill结构/Token脚本/单元测试 | N/A | 本次不修改或验收Skill包，也未创建或更改设计Token；静态Swift扫描与设计咨询是授权范围。 |

## 规则来源索引

各任务的精确scope、conditions、exceptions、priority、evidence与源记录保存在results.json的rule_catalog。以下只列本次使用的规则，不加载完整Source Ledger。

| Canonical | Original | 规则 | 来源 |
|---|---|---|---|
| CMP-0001 | C4-01 | 卡片必须承担明确的语义、视觉或交互职责 | SRC-000076 / references/rules/C4.md |
| CMP-0002 | C4-02 | 模块化不等于卡片化，允许无背景模块 | SRC-000077 / references/rules/C4.md |
| CMP-0004 | C4-04 | 根据内容性质选择内部构图，而非套用万能模板 | SRC-000079 / references/rules/C4.md |
| CMP-0008 | C4-08 | 不将 Liquid Glass 作为普通内容卡片的默认背景 | SRC-000083 / references/rules/C4.md |
| CMP-0011 | C4-11 | 复用基础设计语言，允许业务组件内部布局不同 | SRC-000086 / references/rules/C4.md |
| CMP-0012 | C4-12 | 组件变体应具有明确的语义和使用场景 | SRC-000087 / references/rules/C4.md |
| CMP-0013 | C4-13 | 优先使用组合式组件，避免万能组件无限膨胀 | SRC-000088 / references/rules/C4.md |
| CMP-0014 | C4-14 | 明确区分展示型、导航型和操作型卡片 | SRC-000089 / references/rules/C4.md |
| CMP-0015 | C4-15 | 为组件设计实际需要的加载、空和异常状态 | SRC-000090 / references/rules/C4.md |
| CMP-0016 | C4-16 | 未知数据、缺失数据和真实零值必须区分 | SRC-000091 / references/rules/C4.md |
| CMP-0072 | E1-22 | 异步操作必须有明确的状态反馈 | SRC-000429 / references/rules/E1.md |
| CMP-0075 | E1-25 | 组件状态必须与真实数据状态同步 | SRC-000432 / references/rules/E1.md |
| COL-0002 | B-02 | 类别色与状态色分离 | SRC-000023 / references/rules/B.md |
| COL-0008 | B-08 | 颜色必须通过对比度验收 | SRC-000029 / references/rules/B.md |
| COL-0009 | B-09 | 禁止仅通过颜色传达重要信息 | SRC-000030 / references/rules/B.md |
| COL-0010 | B-10 | 考虑文化和本地化 | SRC-000031 / references/rules/B.md |
| COL-0012 | B-12 | 优先使用语义 Token | SRC-000033 / references/rules/B.md |
| DES-0002 | A-02 | 明确区分 UI Layer 与 Content Layer | SRC-000004 / references/rules/A.md |
| DES-0003 | A-03 | Liquid Glass 主要用于导航和交互层 | SRC-000005 / references/rules/A.md |
| DES-0005 | A-05 | 品牌个性优先在内容和核心功能中表达 | SRC-000007 / references/rules/A.md |
| DES-0006 | A-06 | 统一几何、排版和设计 Token | SRC-000008 / references/rules/A.md |
| DES-0010 | A-10 | 先识别内容类型 | SRC-000012 / references/rules/A.md |
| DES-0019 | A-19 | 不要机械复制案例 | SRC-000021 / references/rules/A.md |
| ENG-0001 | F1 | 建立分层 Design Tokens | SRC-000754 / references/rules/F1.md |
| ENG-0004 | F1 | Token 具有唯一来源和依赖关系 | SRC-000757 / references/rules/F1.md |
| ENG-0005 | F1 | Token 修改必须分析影响范围 | SRC-000758 / references/rules/F1.md |
| ENG-0007 | F2 | 组件使用组合而非复杂继承 | SRC-000760 / references/rules/F2.md |
| ENG-0008 | F2 | 基础组件和业务组件分离 | SRC-000761 / references/rules/F2.md |
| ENG-0009 | F2 | 组件必须具有明确职责 | SRC-000762 / references/rules/F2.md |
| ENG-0010 | F2 | 核心组件必须定义状态与契约 | SRC-000763 / references/rules/F2.md |
| ENG-0012 | F3 | 支持 Dynamic Type | SRC-000765 / references/rules/F3.md |
| ENG-0015 | F3 | 系统环境适配集中管理 | SRC-000768 / references/rules/F3.md |
| ENG-0016 | F4 | 优先内容驱动布局 | SRC-000769 / references/rules/F4.md |
| ENG-0020 | F4 | 验证本地化和动态字号 | SRC-000773 / references/rules/F4.md |
| ENG-0021 | F5 | 同一业务状态具有唯一权威数据源 | SRC-000774 / references/rules/F5.md |
| ENG-0025 | F5 | 异步操作必须具有明确生命周期 | SRC-000778 / references/rules/F5.md |
| LAY-0001 | C1-01 | 先定义页面主要任务，再设计布局 | SRC-000034 / references/rules/C1.md |
| LAY-0002 | C1-02 | 先确定信息优先级，再分配视觉层级 | SRC-000035 / references/rules/C1.md |
| LAY-0007 | C1-07 | 留白必须承担分组、聚焦或节奏职责 | SRC-000040 / references/rules/C1.md |
| LAY-0015 | C2-03 | 先确定构图模型 | SRC-000048 / references/rules/C2.md |
| LAY-0027 | C3-01 | 根据用户任务确定信息密度，而不是根据审美偏好 | SRC-000060 / references/rules/C3.md |
| LAY-0029 | C3-03 | 追求最低必要复杂度，而不是最少信息 | SRC-000062 / references/rules/C3.md |
| LAY-0031 | C3-05 | 根据内容性质选择列表、网格、卡片、图表等容器 | SRC-000064 / references/rules/C3.md |
| LAY-0032 | C3-06 | 不将卡片作为所有内容的默认容器 | SRC-000065 / references/rules/C3.md |
| LAY-0033 | C3-07 | 相关信息优先共享标题、单位和上下文 | SRC-000066 / references/rules/C3.md |
| LAY-0034 | C3-08 | 通过渐进式披露呈现次级信息与高级功能 | SRC-000067 / references/rules/C3.md |
| LAY-0035 | C3-09 | 不隐藏高频操作、必要信息与重要异常 | SRC-000068 / references/rules/C3.md |
| LAY-0036 | C3-10 | 不将需要直接比较的信息分散到不同页面 | SRC-000069 / references/rules/C3.md |
| LAY-0037 | C3-11 | 同类信息使用一致的视觉结构和位置 | SRC-000070 / references/rules/C3.md |
| LAY-0038 | C3-12 | 根据页面任务决定信息密度，允许跨页面变化 | SRC-000071 / references/rules/C3.md |
| LAY-0040 | C3-14 | 空间不足时优先重排内容，而非牺牲可读性 | SRC-000073 / references/rules/C3.md |
| LAY-0041 | C3-15 | 保留必要的无障碍信息冗余 | SRC-000074 / references/rules/C3.md |
| MAT-0003 | E7-03 | 普通内容区域不得机械使用 Liquid Glass | SRC-000701 / references/rules/E7.md |
| MAT-0005 | E7-05 | Clear Glass 仅用于具有充分视觉背景依据的场景 | SRC-000703 / references/rules/E7.md |
| MAT-0006 | E7-06 | 透明度不得损害内容可读性 | SRC-000704 / references/rules/E7.md |
| MAT-0007 | E7-07 | 材质必须适配深色模式和系统辅助显示设置 | SRC-000705 / references/rules/E7.md |
| MAT-0014 | E7-14 | 内容表面和浮动控件必须具有明确层级关系 | SRC-000712 / references/rules/E7.md |
| MOT-0001 | E5-01 | 每个动效必须具有明确的反馈、连续性、层级或状态表达目的 | SRC-000631 / references/rules/E5.md |
| MOT-0002 | E5-02 | 动效不得干扰用户完成任务 | SRC-000632 / references/rules/E5.md |
| MOT-0003 | E5-03 | 高频交互应优先采用简洁、快速的反馈 | SRC-000633 / references/rules/E5.md |
| MOT-0005 | E5-05 | Spring 必须根据交互场景控制回弹程度 | SRC-000635 / references/rules/E5.md |
| MOT-0007 | E5-07 | 不得为装饰目的持续播放无意义动画 | SRC-000637 / references/rules/E5.md |
| MOT-0020 | E5-20 | 动画应允许合理中断和连续操作 | SRC-000650 / references/rules/E5.md |
| MOT-0031 | E5-31 | 必须适配 Reduce Motion | SRC-000661 / references/rules/E5.md |
| MOT-0032 | E5-32 | 重要状态不得仅通过动画传递 | SRC-000662 / references/rules/E5.md |
| MOT-0034 | E5-34 | 动画必须采用稳定的视图身份和状态管理 | SRC-000664 / references/rules/E5.md |
| MOT-0065 | E6-29 | Reduce Motion 与触觉设置必须分别处理 | SRC-000695 / references/rules/E6.md |
| QG-0009 | E8-09 | 每个核心页面必须定义主要业务状态 | SRC-000732 / references/rules/E8.md |
| QG-0016 | E8-16 | 可点击区域必须满足平台触控要求 | SRC-000739 / references/rules/E8.md |
| TST-0001 | F7 | 核心页面建立视觉基准 | SRC-000783 / references/rules/F7.md |
| TST-0002 | F7 | 共享 Token 变化触发相关回归测试 | SRC-000784 / references/rules/F7.md |
| TST-0003 | F7 | 视觉差异必须经过分析 | SRC-000785 / references/rules/F7.md |
| TST-0004 | F7 | 基准截图更新必须经过审查 | SRC-000786 / references/rules/F7.md |
| TST-0009 | F8 | 测试结果必须真实记录 | SRC-000791 / references/rules/F8.md |
| TYP-0032 | D1-22 | 文字层级必须在 Dynamic Type 环境下保持 | SRC-000206 / references/rules/D1.md |
| TYP-0033 | D1-23 | System Default Leading | SRC-000217, SRC-000263 / references/rules/D1.md |
| TYP-0039 | D1-29 | Semantic Baseline Alignment | SRC-000223, SRC-000269 / references/rules/D1.md |
| TYP-0041 | D1-31 | Natural Text Wrapping | SRC-000225, SRC-000271 / references/rules/D1.md |
| TYP-0042 | D1-32 | Semantic Wrapping Integrity | SRC-000226, SRC-000272 / references/rules/D1.md |
| TYP-0043 | D1-33 | Critical Content Preservation | SRC-000227, SRC-000273 / references/rules/D1.md |
| TYP-0044 | D1-34 | Minimum Scale Factor Restriction | SRC-000228, SRC-000274 / references/rules/D1.md |
| TYP-0045 | D1-35 | Semantic Spacing Tokens | SRC-000229, SRC-000275 / references/rules/D1.md |
| TYP-0046 | D1-36 | Typography Environment Validation | SRC-000230, SRC-000276 / references/rules/D1.md |
| VIS-0049 | E4-15 | 柱状图必须正确处理数值基线 | SRC-000558 / references/rules/E4.md |
| VIS-0056 | E4-22 | 数据缺失不得伪装为真实零值 | SRC-000565 / references/rules/E4.md |
| VIS-0061 | E4-27 | 图表必须具有明确的标题、单位和必要摘要 | SRC-000570 / references/rules/E4.md |
| VIS-0064 | E4-30 | 数据状态必须区分加载、正常、空值、零值和错误 | SRC-000573 / references/rules/E4.md |
| VIS-0067 | E4-33 | 实时数据必须准确表达更新时间和数据新鲜度 | SRC-000576 / references/rules/E4.md |
| VIS-0068 | E4-34 | Dashboard 必须优先突出关键结论和重要指标 | SRC-000577 / references/rules/E4.md |

## 交付结论

11项设计请求均已给出具体实施决策；核心反例通过业务任务、语义与适用范围判断，而非强制同一种视觉模板。静态审计中3项为源码可直接观察的状态/文案问题，另6项为夹具局限、运行风险或设计适用性待核验。无原生运行、截图、VoiceOver或真机证据，不能宣称Fully Validated。
