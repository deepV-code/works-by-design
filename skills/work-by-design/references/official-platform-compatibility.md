# Official Platform Compatibility
核验日期 2026-11-26。只将表中具体结论认定为官方支持；原规则的额外设计判断保留 PROJECT_DECISION。

| Evidence | Official title / URL | Status / version | Supported conclusion |
|---|---|---|---|
| OAI-SKILLS | [Build skills](https://learn.chatgpt.com/docs/build-skills.md) | VERIFIED; Guidance / check exact API in SDK | Required name/description; progressive disclosure; .agents/skills discovery; openai.yaml metadata and invocation policy. |
| OAI-AGENTS | [Custom instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md.md) | VERIFIED; Guidance / check exact API in SDK | AGENTS guidance discovery and scoped instructions; skill does not replace instruction precedence. |
| APL-MATERIAL | [Materials](https://developer.apple.com/design/human-interface-guidelines/materials.md) | VERIFIED; Guidance / check exact API in SDK | Liquid Glass for functional navigation/control layer; standard materials in content layer, with transient-control exceptions. |
| APL-GLASS | [glassEffect(_:in:)](https://developer.apple.com/documentation/swiftui/view/glasseffect(_:in:).md) | VERIFIED; ['iOS: 26.0.0 -', 'iPadOS: 26.0.0 -', 'macCatalyst: 26.0.0 -', 'macOS: 26.0.0 -', 'tvOS: 26.0.0 -', 'watchOS: 26.0.0 -'] | glassEffect iOS/iPadOS 26+; use availability guards and older-OS fallback. |
| APL-GLASS-GUIDE | [Applying Liquid Glass to custom views](https://developer.apple.com/documentation/swiftui/applying-liquid-glass-to-custom-views.md) | VERIFIED; Guidance / check exact API in SDK | GlassEffectContainer groups effects; scope custom effects to meaningful controls. |
| APL-A11Y | [Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility.md) | VERIFIED; Guidance / check exact API in SDK | Multiple information channels, scalable text, contrast and Accessibility Inspector guidance. |
| APL-TYPE | [Typography](https://developer.apple.com/design/human-interface-guidelines/typography.md) | VERIFIED; Guidance / check exact API in SDK | Semantic text roles and Dynamic Type. |
| APL-SYMBOLS | [SF Symbols](https://developer.apple.com/design/human-interface-guidelines/sf-symbols.md) | VERIFIED; Guidance / check exact API in SDK | Per-symbol OS availability and symbol use restrictions; SF Symbols are not logos. |
| APL-NAV | [NavigationStack](https://developer.apple.com/documentation/swiftui/navigationstack.md) | VERIFIED; ['iOS: 16.0.0 -', 'iPadOS: 16.0.0 -', 'macCatalyst: 16.0.0 -', 'macOS: 13.0.0 -', 'tvOS: 16.0.0 -', 'visionOS: 1.0.0 -', 'watchOS: 9.0.0 -'] | NavigationStack availability: iOS 16+; native back behavior and typed destinations. |
| APL-CHART | [Swift Charts](https://developer.apple.com/documentation/charts.md) | VERIFIED; ['iOS: 16.0 -', 'iPadOS: 16.0 -', 'macCatalyst: 16.0 -', 'macOS: 13.0 -', 'tvOS: 16.0 -', 'visionOS: 1.0 -', 'watchOS: 9.0 -'] | Swift Charts framework for data visualization; exact symbols still require SDK availability check. |
| APL-FONT | [UIFontMetrics](https://developer.apple.com/documentation/uikit/uifontmetrics.md) | VERIFIED; ['iOS: 11.0.0 -', 'iPadOS: 11.0.0 -', 'macCatalyst: 13.1.0 -', 'tvOS: 11.0.0 -', 'visionOS: 1.0.0 -', 'watchOS: 4.0.0 -'] | UIFontMetrics scales custom fonts; iOS 11+. |
| APL-WIDGET | [Keeping a widget up to date](https://developer.apple.com/documentation/widgetkit/keeping-a-widget-up-to-date.md) | VERIFIED; Guidance / check exact API in SDK | Widget extensions are not continuously active; reload budget is dynamic. |
| APL-WIDGET-RENDER | [WidgetRenderingMode](https://developer.apple.com/documentation/widgetkit/widgetrenderingmode.md) | VERIFIED; ['iOS: 16.0.0 -', 'iPadOS: 16.0.0 -', 'macCatalyst: -', 'macOS: 13.0.0 -', 'visionOS: 26.0.0 -', 'watchOS: 9.0.0 -'] | Rendering modes require environment adaptation; inspect per-case availability. |
| APL-LIVE | [Displaying live data with Live Activities](https://developer.apple.com/documentation/activitykit/displaying-live-data-with-live-activities.md) | VERIFIED; Guidance / check exact API in SDK | Live Activities are a distinct ActivityKit workflow, separate from Widget timelines. |
| APL-HAPTIC | [sensoryFeedback(_:trigger:)](https://developer.apple.com/documentation/swiftui/view/sensoryfeedback(_:trigger:).md) | VERIFIED; ['iOS: 17.0.0 -', 'iPadOS: 17.0.0 -', 'macCatalyst: 17.0.0 -', 'macOS: 14.0.0 -', 'tvOS: 17.0.0 -', 'visionOS: 26.0.0 -', 'watchOS: 10.0.0 -'] | sensoryFeedback semantic trigger modifier; iOS 17+. |
| APL-OBS | [Migrating from the Observable Object protocol to the Observable macro](https://developer.apple.com/documentation/swiftui/migrating-from-the-observable-object-protocol-to-the-observable-macro.md) | VERIFIED; ['iOS: 17.0.0 -', 'iPadOS: 17.0.0 -', 'macOS: 14.0.0 -', 'Xcode: 15.0.0 -'] | Observation migration is optional and version-dependent; retain host architecture. |
| APL-UIKIT-GLASS | [UIGlassEffect](https://developer.apple.com/documentation/uikit/uiglasseffect.md) | VERIFIED; ['iOS: 26.0.0 -', 'iPadOS: 26.0.0 -', 'macCatalyst: 26.0.0 -', 'tvOS: 26.0.0 -'] | UIKit UIGlassEffect availability is version-specific; older system uses semantic UIBlurEffect or opaque surfaces. |

## Codex scope and precedence
官方当前用户级发现路径为 `~/.agents/skills`，仓库级 `.agents/skills`；本机现有环境还可见 `~/.codex/skills`（旧环境事实，不宣传为唯一当前标准）。本发行版安装到 `~/.agents/skills/work-by-design`，不创建第二个同名发现项。SKILL.md 必须 name / description YAML frontmatter；正文在使用时加载。agents/openai.yaml 是支持的 UI / invocation policy / tool dependency 扩展。scripts/references/assets 是可选组织方式；脚本参数由 CLI 定义，不是 frontmatter 自定义扩展。Skill 不更改 AGENTS 指令优先级。

## SDK / runtime contract
夹具最低 iOS16；NavigationStack 与 Swift Charts 16+；UIFontMetrics 11+；Observation 与 sensoryFeedback 17+；glassEffect / UIGlassEffect 26+。SDK27.2 编译，iOS26.5模拟器运行。低 target 编译与旧系统实际运行是两种证据，后者本机未具备。旧 SDK 连类型都不存在时用条件编译或独立文件/target；#available 只处理运行时可用性。

## Recheck strategy
每次 Xcode/Deployment Target 升级，或修改相关 API 时，重新检查具体 symbol availability；HIG 建议更新影响设计时写变更日志。核验失败保留旧结论的日期，标 NEEDS_VERIFICATION，不删除来源。官方网页可变，audit hashes 和抓取日志在工作目录 official/。

## Color evidence addendum — 2026-11-27

| Evidence | Official / primary source | Status / scope | Supported conclusion |
|---|---|---|---|
| APL-COLOR | [Color](https://developer.apple.com/design/human-interface-guidelines/color) | VERIFIED 2026-11-27; Guidance | Purposeful/system semantic colors and culturally dependent meanings; no mandated six-palette architecture. |
| APL-DARK | [Dark Mode](https://developer.apple.com/design/human-interface-guidelines/dark-mode) | VERIFIED 2026-11-27; Guidance | Base/elevated system backgrounds and adaptive appearances; not a rule that every nested card must brighten. |
| APL-CONTRAST-GUIDANCE | [Accessibility — contrast guidance](https://developer.apple.com/design/human-interface-guidelines/accessibility) | VERIFIED 2026-11-27; Inspector guidance, not an identical WCAG text-size definition | Apple table includes 3:1 for bold; distinguish this tool guidance from strict WCAG large-text conditions. |
| W3C-WCAG22 | [WCAG 2.2](https://www.w3.org/TR/WCAG22/) | VERIFIED 2026-11-27; W3C Recommendation; referenced measurement baseline | Text 1.4.3, large-scale text definition, non-text 1.4.11 and linearized sRGB relative luminance; scope/exceptions must be identified. |
| W3C-COLOR4 | [CSS Color Module Level 4](https://www.w3.org/TR/css-color-4/) | VERIFIED 2026-11-27; Candidate Recommendation Draft read 2026-11-27; not a SwiftUI API | Color-model distinctions, OKLCH and destination-gamut mapping; perceptual coordinates do not guarantee contrast or in-gamut output. |
| BREWER-SCHEMES | [ColorBrewer — Color Scheme Types](https://colorbrewer2.org/learnmore/schemes.html) | VERIFIED 2026-11-27; Visualization guidance | Qualitative nominal categories, sequential ordered values, diverging meaningful mid-range; not every time series needs a color gradient. |
| APL-COLOR-API | [Color](https://developer.apple.com/documentation/swiftui/color) | VERIFIED 2026-11-27; iOS/iPadOS 13+; specific API availability still checked separately | System and named Asset colors resolve in context; red/blue are not simply fixed HEX or automatically business status semantics. |
| APL-DISPLAY-P3 | [Color.RGBColorSpace.displayP3](https://developer.apple.com/documentation/swiftui/color/rgbcolorspace/displayp3) | VERIFIED 2026-11-27; iOS/iPadOS 13+ | Display P3 uses P3 primaries, D65 white and sRGB transfer function; color-space tags are material information. |
| APL-COLOR-ASSETS | [Specifying your app’s color scheme](https://developer.apple.com/documentation/xcode/specifying-your-apps-color-scheme) | VERIFIED 2026-11-27; Xcode guidance | Asset colors may have appearance/high-contrast variants; named accent may be scoped or overridden, and Any provides default/older-system behavior. |

## Hierarchy evidence addendum — 2026-11-27

下表区分 Apple 官方指导与 NN/g 原始设计论述；均不证明启发式评分有效。Typography 的相对层级另依 APL-TYPE，本轮重新阅读相关段落。

| Evidence | Primary source | Status / scope | Supported conclusion |
|---|---|---|---|
| APL-LAYOUT | [Layout](https://developer.apple.com/design/human-interface-guidelines/layout) | VERIFIED 2026-11-27; Official guidance | Supports relative importance, reading direction, alignment, indentation, grouping, adaptability and safe areas; no mandatory Hero or geometric-center rule. |
| APL-DESIGN-SESSION26 | [Principles of great design](https://developer.apple.com/videos/play/wwdc2026/250/) | VERIFIED 2026-11-27; WWDC26 design guidance | Supports purpose and hierarchy through order, spacing and contrast; not an official four-level taxonomy or 14-point scoring instrument. |
| NNG-VISUAL-PRINCIPLES | [5 Principles of Visual Design in UX](https://www.nngroup.com/articles/principles-visual-design/) | VERIFIED 2026-11-27; Primary design guidance; not a validated universal attention metric | Supports scale, hierarchy, balance, contrast and Gestalt, including symmetric/asymmetric/radial balance; examples do not mandate a composition. |
| NNG-HIERARCHY | [Visual Hierarchy in UX: Definition](https://www.nngroup.com/articles/visual-hierarchy-ux-definition/) | VERIFIED 2026-11-27; Primary design guidance; diagnostic technique | Supports relative visual signals, grouping, squint review and content-dependent hierarchy; blur radii are examples, not universal acceptance thresholds. |
| NNG-PROXIMITY | [Proximity Principle in Visual Design](https://www.nngroup.com/articles/gestalt-proximity/) | VERIFIED 2026-11-27; Primary design guidance | Supports grouping by proximity and checking relationships after responsive changes; not a requirement to remove all containers. |
| APL-WIDGET-FAMILY | [WidgetFamily](https://developer.apple.com/documentation/widgetkit/widgetfamily) | VERIFIED 2026-11-27; iOS/iPadOS 14+ type; cases checked separately | Widget size/shape is expressed by actual families; informal 1x1/2x2 grid labels do not establish a family or point size. |

## Spatial evidence addendum — 2026-11-27

Widget 边距数值为有范围的 HIG 指导，具体 API 能力另按符号与部署版本判断；未对配置方法的版本做本地 SDK 证明。

| Evidence | Primary source | Status / scope | Supported conclusion |
|---|---|---|---|
| APL-WIDGET-SPATIAL | [Widgets — margins and information](https://developer.apple.com/design/human-interface-guidelines/widgets) | VERIFIED 2026-11-27; HIG guidance; current presentation context applies | Most widgets: general 16pt margin, 11pt may suit compact graphic/control groups; other locations differ. Offer sizes only when valuable, retain primary purpose and coordinate content geometry. |
| APL-WIDGET-MARGINS-ENV | [widgetContentMargins](https://developer.apple.com/documentation/swiftui/environmentvalues/widgetcontentmargins) | VERIFIED 2026-11-27; iOS/iPadOS 17+ property | Returns current presentation content margins; system applies defaults. Reading the property does not require adding the same outer padding again. |
| APL-WIDGET-MARGINS-CONFIG | [contentMarginsDisabled()](https://developer.apple.com/documentation/swiftui/widgetconfiguration/contentmarginsdisabled%28%29) | VERIFIED 2026-11-27; WidgetConfiguration method; exact target/SDK availability must be checked for implementation | Disables automatic default content margins; implementation becomes responsible for context-appropriate margins. Not a View modifier or mandatory default. |
| APL-VIEW-THAT-FITS | [ViewThatFits](https://developer.apple.com/documentation/swiftui/viewthatfits) | VERIFIED 2026-11-27; iOS/iPadOS 16+ | Chooses the first supplied candidate whose ideal size fits the proposed size on constrained axes; does not design the best information structure. |
| APL-FIRST-TEXT-BASELINE | [firstTextBaseline](https://developer.apple.com/documentation/swiftui/verticalalignment/firsttextbaseline) | VERIFIED 2026-11-27; iOS/iPadOS 13+ VerticalAlignment guide | Aligns the top-most text baseline in views; distinct from enforcing a page-wide fixed baseline grid or paragraph-spacing scale. |
| NNG-COMMON-REGION | [The Principle of Common Region: Containers Create Groupings](https://www.nngroup.com/articles/common-region/) | VERIFIED 2026-11-27; Primary design guidance | Common boundaries can clarify relationships and override proximity; unnecessary overuse may clutter. Supports contextual container choice, not a universal card ban. |
| NNG-DESIGN-GLOSSARY | [Visual Design: Glossary](https://www.nngroup.com/articles/visual-design-cheat-sheet/) | VERIFIED 2026-11-27; Primary design terminology | Explains visual weight, balance, whitespace and grids; does not establish a universal additive attention equation or Apple spacing scale. |
| APL-FOUNDATIONS25 | [Design foundations from idea to interface](https://developer.apple.com/videos/play/wwdc2025/359/) | VERIFIED 2026-11-27; WWDC25 design guidance | Example changes grid to list to improve structured content and long-text handling; layout decisions follow content rather than a fixed composition catalog. |

## C3 信息组织核验补充 — 2026-11-27

官方建议、API 契约与可用性研究分别使用；四类策略、四种信息深度及审查表属于项目方法。WWDC25 和 ViewThatFits 亦沿用上文已核条目。

| Evidence | Primary source | Status / scope | Supported conclusion |
|---|---|---|---|
| APL-C3-SIMPLICITY | [Principles of great design](https://developer.apple.com/videos/play/wwdc2026/250/) | VERIFIED 2026-11-27; WWDC26; Simplicity 11:13 chapter | Supports purposeful clarity, including adding useful context; Minimum Necessary Complexity is our synthesis, not Apple terminology. |
| APL-C3-LAYOUT | [Layout](https://developer.apple.com/design/human-interface-guidelines/layout) | VERIFIED 2026-11-27; Current HIG design guidance | Recommends related grouping and progressive disclosure including menus, nested views and scrollable sections; no fixed four-level model. |
| APL-C3-LISTS | [Lists and tables](https://developer.apple.com/design/human-interface-guidelines/lists-and-tables) | VERIFIED 2026-11-27; Current HIG design guidance | Text often benefits from row-based scanning; varied sizes and many images can favor collections. |
| APL-C3-COLLECTIONS | [Collections](https://developer.apple.com/design/human-interface-guidelines/collections) | VERIFIED 2026-11-27; Current HIG design guidance | Collections support customizable visual layouts, including rows and grids; textual scanning often favors lists. |
| APL-C3-CHARTING | [Charting data](https://developer.apple.com/design/human-interface-guidelines/charting-data) | VERIFIED 2026-11-27; Current HIG design guidance | Chart choice follows relationships and analysis; lists or tables can suffice for simply providing data. |
| APL-C3-CHARTS | [Charts](https://developer.apple.com/design/human-interface-guidelines/charts) | VERIFIED 2026-11-27; Current HIG; Axes / Accessibility | Label and grid-line density follows task/context/interaction; accessible data needs context, with redundant narration avoided. |
| NNG-C3-DISCLOSURE | [Progressive Disclosure](https://www.nngroup.com/articles/progressive-disclosure/) | VERIFIED 2026-11-27; 2006 design guidance; Usability Criteria | Task analysis and usability observation guide primary/secondary split and discoverable paths; warns deep disclosure can disorient. Not a hard two-level API limit. |
| NNG-C3-CARDS | [Cards: UI-Component Definition](https://www.nngroup.com/articles/cards-component/) | VERIFIED 2026-11-27; 2016 design guidance; When Cards Are Useful | Explains card grouping and heterogeneous browsing benefits, with scan/comparison tradeoffs; not a universal prohibition on homogeneous cards. |
| NNG-C3-SCROLL | [Scrolling and Attention](https://www.nngroup.com/articles/scrolling-and-attention/) | VERIFIED 2026-11-27; 2018 desktop web eye tracking; 120 participants, 1920x1080 | Attention favors earlier content; article discusses sparse pages. Does not establish iOS viewport counts, density thresholds or causal benefits for this skill. |
| NNG-C3-COMPLEX | [8 Design Guidelines for Complex Applications](https://www.nngroup.com/articles/complex-application-design/) | VERIFIED 2026-11-27; 2020 guidance for expert nonlinear workflows | Reduce clutter while retaining capability and contextual secondary information; touchscreen adaptation cannot depend solely on desktop hover examples. |
| APL-C3-CONTAINERS | [Picking container views for your content](https://developer.apple.com/documentation/swiftui/picking-container-views-for-your-content) | VERIFIED 2026-11-27; SwiftUI container guidance | Lists/forms include platform behavior; stacks/grids need scroll containers when needed. Choose lazy stacks for measured worthwhile improvement, not count alone. |
| APL-C3-DISCLOSUREGROUP | [DisclosureGroup](https://developer.apple.com/documentation/swiftui/disclosuregroup) | VERIFIED 2026-11-27; iOS/iPadOS 14+ type | Labeled control shows/hides content with expansion state; does not choose appropriate information priorities. |
| APL-C3-TABLE | [Table](https://developer.apple.com/documentation/swiftui/table) | VERIFIED 2026-11-27; iOS/iPadOS 16+ type; Using tables on different platforms | Space-constrained iPhone/compact presentations hide headers and columns after the first; customize necessary fields. Specific initializer versions need separate checking. |
| APL-C3-OUTLINE | [OutlineGroup](https://developer.apple.com/documentation/swiftui/outlinegroup) | VERIFIED 2026-11-27; iOS/iPadOS 14+ type | Expands tree-structured identified data on demand. |
| APL-C3-LAZYGRID | [LazyVGrid](https://developer.apple.com/documentation/swiftui/lazyvgrid) | VERIFIED 2026-11-27; iOS/iPadOS 14+ type | Creates grid items on demand; example uses enclosing ScrollView. |
| APL-C3-GRID | [Grid](https://developer.apple.com/documentation/swiftui/grid) | VERIFIED 2026-11-27; iOS/iPadOS 16+ type | Two-dimensional row/column layout; chooses alignment with full content, not automatic information architecture. |

## C4 几何与模块核验补充 — 2026-11-27

将形状/API 事实、HIG 建议和研究启发式分别使用；六种原型、表面分类与三层职责没有官方枚举身份。

| Evidence | Primary source | Status / scope | Supported conclusion |
|---|---|---|---|
| NNG-C4-CARDS | [Cards: UI-Component Definition](https://www.nngroup.com/articles/cards-component/) | VERIFIED 2026-11-27; 2016 design guidance | Cards group related information and suit heterogeneous browsing; scanning and comparison have tradeoffs. Does not define all native display cards as links. |
| NNG-C4-REGION | [The Principle of Common Region: Containers Create Groupings](https://www.nngroup.com/articles/common-region/) | VERIFIED 2026-11-27; Design guidance; Common Region / Overuse | Boundaries signal grouping; unnecessary repetition can clutter. Does not ban containers, nesting or multiple visual effects. |
| APL-C4-SHAPES25 | [Get to know the new design system](https://developer.apple.com/videos/play/wwdc2025/356/) | VERIFIED 2026-11-27; WWDC25; geometry passage | Discusses fixed, capsule and concentric shapes plus optical balance and stand-alone fallback. Not a requirement that all cards use one radius. |
| APL-C4-BRAND | [Communicate your brand identity on iOS](https://developer.apple.com/videos/play/wwdc2026/251/) | VERIFIED 2026-11-27; WWDC26; content and color chapters | Encourages familiar conventional controls and purposeful content/brand expression, including immersive imagery and color; no universal neutral-card rule. |
| APL-C4-CONTAINER | [ContainerRelativeShape](https://developer.apple.com/documentation/swiftui/containerrelativeshape) | VERIFIED 2026-11-27; iOS/iPadOS 14+ type | Resolves an inset current container shape; without a current container shape, system uses a rectangle. |
| APL-C4-CONCENTRIC | [ConcentricRectangle](https://developer.apple.com/documentation/swiftui/concentricrectangle) | VERIFIED 2026-11-27; iOS/iPadOS 26+ type; exact initializer/SDK checked during implementation | Supports per-corner fixed, square or concentric styles and minimum radius; custom containerShape supplies geometry. Not guaranteed from an arbitrary background. |
| APL-C4-MATERIALS | [Materials](https://developer.apple.com/design/human-interface-guidelines/materials) | VERIFIED 2026-11-27; Current HIG guidance; Liquid Glass / Standard materials | Separates functional Liquid Glass from standard content materials; transient interactive control exception is narrower than a whole card. |
| APL-C4-BUTTONS | [Buttons](https://developer.apple.com/design/human-interface-guidelines/buttons) | VERIFIED 2026-11-27; Current HIG general touch guidance for iOS/iPadOS | Generally recommends at least 44x44pt hit regions and spacing; not icon artwork dimensions or an API-enforced card size. |
| APL-C4-LAYOUT-SAMPLE | [Composing custom layouts with SwiftUI](https://developer.apple.com/documentation/swiftui/composing-custom-layouts-with-swiftui) | VERIFIED 2026-11-27; WWDC22 sample; iOS16+ layout tools | Demonstrates equal-width controls and size-dependent horizontal/vertical candidates. Equal sizing can serve a real purpose. |
| APL-C4-ANYLAYOUT | [AnyLayout](https://developer.apple.com/documentation/swiftui/anylayout) | VERIFIED 2026-11-27; iOS/iPadOS 16+ type | Switches layout-container type without destroying subview state; layout selection criteria remain the application responsibility. |

## C5 Widget 与 Live Activity 核验补充 — 2026-11-27

按OS/平台和具体API元数据解释；WWDC26不等于所有示例iOS26可用。下表版本来自本轮官方页面，未作宿主SDK编译；contentMarginsDisabled配置方法与17+环境属性分开使用。

| Evidence | Primary source | Status / scope | Supported conclusion |
|---|---|---|---|
| APL-C5-FOUNDATIONS | [WidgetKit foundations](https://developer.apple.com/videos/play/wwdc2026/277/) | VERIFIED 2026-11-27; WWDC26 guidance | Confirms glanceable/relevant/personalizable principles and provider placeholder/snapshot/timeline roles; business errors/empty/zero are a separate dimension. |
| APL-C5-WIDGET-HIG | [Widgets](https://developer.apple.com/design/human-interface-guidelines/widgets) | VERIFIED 2026-11-27; Current HIG; applicable iOS/iPadOS contexts | Purposeful content and interaction, useful families, adaptive padding/typography/appearance. Current note documents widget Dynamic Type Large through AX5 with supported font APIs; examples are not universal grid sizes. |
| APL-C5-FAMILY | [WidgetFamily](https://developer.apple.com/documentation/widgetkit/widgetfamily) | VERIFIED 2026-11-27; iOS/iPadOS 14+ type; cases/platforms checked separately | System families define presentation types, not app-grid spans or one fixed point size; declarations and view branches must agree. |
| APL-C5-RENDER | [Optimizing your widget for accented rendering mode and Liquid Glass](https://developer.apple.com/documentation/widgetkit/optimizing-your-widget-for-accented-rendering-mode-and-liquid-glass) | VERIFIED 2026-11-27; Current guide; newer Home Screen appearance | Tinted/clear system appearance uses accented mode and may replace container background; primary/accent, image opacity and gradients require contextual adaptation. |
| APL-C5-ACCENTED | [accented](https://developer.apple.com/documentation/widgetkit/widgetrenderingmode/accented) | VERIFIED 2026-11-27; iOS/iPadOS 16+ property; actual contexts vary | Groups default and accent content; does not guarantee every OS/location offers the same appearance or two visibly different colors. |
| APL-C5-VIBRANT | [vibrant](https://developer.apple.com/documentation/widgetkit/widgetrenderingmode/vibrant) | VERIFIED 2026-11-27; iOS/iPadOS 16+ property; actual context matters | Desaturates content into an adaptive monochrome effect; distinct from clear/tinted user choices. |
| APL-C5-ACCENTABLE | [widgetAccentable(_:)](https://developer.apple.com/documentation/swiftui/view/widgetaccentable%28_%3A%29) | VERIFIED 2026-11-27; iOS/iPadOS 16+ modifier | Applies to a view subtree; a child false cannot undo an ancestor true. |
| APL-C5-IMAGE-RENDER | [Image.widgetAccentedRenderingMode(_:)](https://developer.apple.com/documentation/swiftui/image/widgetaccentedrenderingmode%28_%3A%29) | VERIFIED 2026-11-27; iOS/iPadOS 18+ Image method | Controls image accented rendering; not an arbitrary-View modifier or a reason to retain all images unchanged. |
| APL-C5-BACKGROUND | [containerBackground(for:alignment:content:)](https://developer.apple.com/documentation/swiftui/view/containerbackground%28for%3Aalignment%3Acontent%3A%29) | VERIFIED 2026-11-27; iOS/iPadOS 17+ method; placement/target checked | Identifies container background to the system; ordinary interior backgrounds do not replace widget background management. |
| APL-C5-MARGINS | [widgetContentMargins](https://developer.apple.com/documentation/swiftui/environmentvalues/widgetcontentmargins) | VERIFIED 2026-11-27; iOS/iPadOS 17+ environment property | Supplies current presentation margins; reading it does not require adding a second copy of existing system padding. |
| APL-C5-MARGIN-CONFIG | [contentMarginsDisabled()](https://developer.apple.com/documentation/swiftui/widgetconfiguration/contentmarginsdisabled%28%29) | VERIFIED 2026-11-27; Web metadata lists iOS/iPadOS 15+; not locally declaration/compile verified | WidgetConfiguration disables automatic margins and assumes responsibility per context. Method availability and widgetContentMargins property availability are separate. |
| APL-C5-RELOAD | [Keeping a widget up to date](https://developer.apple.com/documentation/widgetkit/keeping-a-widget-up-to-date) | VERIFIED 2026-11-27; WidgetKit lifecycle/update guidance | Extension is not continually active; timelines and reload requests are system-managed. Dynamic dates/countdown can update without provider reload; not a fixed reload-time guarantee. |
| APL-C5-PUSH | [Updating widgets with WidgetKit push notifications](https://developer.apple.com/documentation/widgetkit/updating-widgets-with-widgetkit-push-notifications) | VERIFIED 2026-11-27; Current guide; push supplements timelines | Server APNs push requests widget data refresh with capability/tokens/server setup; not a cross-device data synchronization protocol. |
| APL-C5-PUSH-HANDLER | [WidgetPushHandler](https://developer.apple.com/documentation/widgetkit/widgetpushhandler) | VERIFIED 2026-11-27; iOS/iPadOS 26+ protocol | Version-gated handler for widget push updates; unrelated to guaranteeing immediate external-data propagation. |
| APL-C5-INTERACTION | [Adding interactivity to widgets and Live Activities](https://developer.apple.com/documentation/widgetkit/adding-interactivity-to-widgets-and-live-activities) | VERIFIED 2026-11-27; Guide demonstrates iOS17 availability for Button(intent:) | Uses App Intent-backed buttons/toggles rather than arbitrary app-view closures; focused actions can avoid opening the app. |
| APL-C5-LIVE-HIG | [Live Activities](https://developer.apple.com/design/human-interface-guidelines/live-activities) | VERIFIED 2026-11-27; Current HIG; presentations and lifecycle | Compact/minimal/expanded are island presentations; Lock Screen is another presentation/location. Preserve event meaning with focused information and appropriate operation/end states. |
| APL-C5-LIVE-DATA | [Displaying live data with Live Activities](https://developer.apple.com/documentation/activitykit/displaying-live-data-with-live-activities) | VERIFIED 2026-11-27; ActivityKit lifecycle and presentation guide | Provides required presentations and system-selected locations. Activity View cannot access network/location; dynamic data supplied by app ActivityKit or ActivityKit push; stale/ended states matter. |
| APL-C5-LIVE-SESSION | [Live Activities essentials](https://developer.apple.com/videos/play/wwdc2026/223/) | VERIFIED 2026-11-27; WWDC26 session explicitly discusses iOS27 landscape | New limited-width landscape adaptation belongs to iOS27 discussion, not a universal iOS26 requirement; system can derive additional contexts from supplied presentations. |
| APL-C5-LIMITED | [isDynamicIslandLimitedInWidth](https://developer.apple.com/documentation/swiftui/environmentvalues/isdynamicislandlimitedinwidth) · [HIG layouts](https://developer.apple.com/design/human-interface-guidelines/live-activities#Creating-Live-Activity-layouts) | RECHECKED 2026-12-06; property iOS/iPadOS 27+, host SDK separately | Limited-width compact/minimal content fits a 28pt-diameter circle; not ordinary expanded/Lock Screen dimensions. Use abbreviations/graphics, or representative leading with empty trailing when appropriate. Supersedes the earlier unsupported-28pt assessment. |


## D1.3 文字排版核验

2026-11-27 查阅以下 Apple 一手正文。HIG 是设计建议，API availability 是使用边界；当前在线文档与实际宿主 SDK/部署需分别核对。本轮没有新建原生组件或作运行验收。

| ID | 一手资料 | 支持结论及版本边界 |
|---|---|---|
| APL-D13-TYPE | [Typography](https://developer.apple.com/design/human-interface-guidelines/typography.md) | 一般推荐清晰字重，按大小/字重/颜色建立层级；字号设置变化保留相对重要性。iOS/iPadOS 表列 Regular Large Title、Bold 强调与 Semibold Headline，不代表所有导航控件同一字重；系统/自定义字体需响应相应文字辅助设置。 |
| APL-D13-FONTS | [Apple Fonts](https://developer.apple.com/fonts/) | SF Pro 九种字重与光学尺寸；不据此承诺所有语言回退或自定义字体都有等效特性。 |
| APL-D13-BRAND | [Communicate your brand identity on iOS](https://developer.apple.com/videos/play/wwdc2026/251/) | WWDC26 Typography 段的 Crumbl 例子明确说明 Dynamic Type 下布局容纳多行；这是课程文字依据，不是本轮独立截图/应用测试。 |
| APL-D13-VIEW-DIGITS | [View.monospacedDigit()](https://developer.apple.com/documentation/swiftui/view/monospaceddigit().md) | iOS/iPadOS 15+；字体支持时仅数字等宽，其他字符保留比例宽度；不支持时不变。不是整串宽度保证。 |
| APL-D13-FONT-DIGITS | [Font.monospacedDigit()](https://developer.apple.com/documentation/swiftui/font/monospaceddigit().md) | iOS/iPadOS 13+；相同数字特性，可在旧部署通过 Font 表达。 |
| APL-D13-FONT-WEIGHT | [Font.weight(_:)](https://developer.apple.com/documentation/swiftui/font/weight(_:).md) | iOS/iPadOS 13+；在 Font 上设字重。与语义 Font 及等宽数字组合不要求提高 target。 |
| APL-D13-SYSTEM | [Font.system(_:design:weight:)](https://developer.apple.com/documentation/swiftui/font/system(_:design:weight:).md) | iOS/iPadOS 16+，原研究使用的三参数 TextStyle 重载；不能因 system 家族早已存在就推定所有重载同版本。 |
| APL-D13-UIKIT-DIGITS | [UIFont.monospacedDigitSystemFont(ofSize:weight:)](https://developer.apple.com/documentation/uikit/uifont/monospaceddigitsystemfont(ofsize:weight:).md) | iOS 9+（当前元数据同时列 iPadOS 9+）；给定点尺寸的系统字体，仅数字等宽，Dynamic Type 缩放需另按宿主机制处理。 |


## D1.4 文字节奏核验

2026-11-27读取官方具体API正文，详细结论与链接见[文字节奏](typography.md#行距字距与断行决策)。Font.leading为iOS/iPadOS14+且依字体支持；lineSpacing为13+且不是固定总行高。Text.tracking/Text.baselineOffset为13+，对应View重载为16+；tracking非零影响非必要连字，与kerning并用时tracking生效。firstTextBaseline及minimumScaleFactor为13+；前者无文字对象使用底边，后者合法参数范围不代表可读性保证。本轮为在线文档核对，不是本地SDK或原生运行验证。


## D1.1/D1.2 字体基础核验

2026-11-27一手资料：[Typography](https://developer.apple.com/design/human-interface-guidelines/typography.md)确认iOS/iPadOS Large默认字号/leading/权重表及17pt默认/11pt最小建议；动态光学尺寸无需运行时手动切Text/Display。[Apple Fonts](https://developer.apple.com/fonts/)确认SF Pro九字重/四宽及Latin/Greek/Cyrillic覆盖；SF Compact、Mono、New York定位不是所有脚本等效保证。[字体管理](https://developer.apple.com/documentation/technologyoverviews/managing-the-fonts-for-your-app.md)区分三类字体，明确系统API取得与不得打包Apple字体文件；不等于禁止授权自定义字体。[自定义字体指导](https://developer.apple.com/documentation/swiftui/applying-custom-fonts-to-text.md)及[custom relativeTo](https://developer.apple.com/documentation/swiftui/font/custom(_:size:relativeto:).md)支持关联语义角色缩放（后者14+）。[Font.Width](https://developer.apple.com/documentation/swiftui/font/width.md)为16+，列compressed/condensed/standard/expanded；实际调用及部署仍核对具体symbol。在线文档核验不是本轮SDK编译或语言渲染验收。


## D2 符号核验

2026-11-27一手正文核验；具体单符号的最低版本、标注与能力仍需另查。本轮未运行SF Symbols Inspector、SDK编译、原生动画或RTL/VoiceOver。

| 来源 | 支持结论与边界 |
|---|---|
| [HIG SF Symbols](https://developer.apple.com/design/human-interface-guidelines/sf-symbols.md) | 九字重/三scale、四渲染模式、组件可自动选fill/outline、单符号和特性版本不同；禁止在App Icon/Logo/商标中使用符号或混淆性近似；受限符号看Inspector说明 |
| [HIG Icons](https://developer.apple.com/design/human-interface-guidelines/icons.md) | 熟悉语义、光学一致与适当简化；系统与自定义均可，不能据“原生优先”禁止所有自定义 |
| [官方SF Symbols](https://developer.apple.com/sf-symbols/) | 当前页面含语义增强搜索与要求OS27的新符号，不代表所有已有符号都要求27；计数/下载版本是时变事实，不硬编码为最低部署 |
| [WWDC25 SF Symbols7](https://developer.apple.com/videos/play/wwdc2025/337/) | 实心轮廓构造控制比例/负空间；Draw编排与标注、Variable Draw、增强配对Replace、单源渐变与四模式可组合 |
| [UIKit配置指导](https://developer.apple.com/documentation/uikit/configuring-and-displaying-symbol-images-in-your-ui.md) | 通过符号配置/基线与文字协调，不要求UIKit宿主迁移SwiftUI |
| [symbolRenderingMode](https://developer.apple.com/documentation/swiftui/view/symbolrenderingmode(_:).md)、[symbolVariant](https://developer.apple.com/documentation/swiftui/view/symbolvariant(_:).md) | iOS/iPadOS15+；能力/变体仍依单符号，不能以修饰符成功编译推定图形正确 |
| [Image variableValue](https://developer.apple.com/documentation/swiftui/image/init(systemname:variablevalue:).md) | iOS/iPadOS16+；支持的符号用0～1表达值，不等于变量颜色动画 |
| [symbolEffect value](https://developer.apple.com/documentation/swiftui/view/symboleffect(_:options:value:).md)、[symbolEffect内容过渡](https://developer.apple.com/documentation/swiftui/contenttransition/symboleffect.md) | iOS/iPadOS17+；离散入口与内容变化过渡不同，不能从通用入口推定新effect的版本 |
| [symbolColorRenderingMode](https://developer.apple.com/documentation/swiftui/view/symbolcolorrenderingmode(_:).md)、[symbolVariableValueMode](https://developer.apple.com/documentation/swiftui/view/symbolvariablevaluemode(_:).md) | iOS/iPadOS26+；颜色填充方式与变量值模式是独立维度，不是新的基础四模式 |

SwiftUI所有API先适配宿主最低target；需要新能力才做版本保护与功能等价回退。研究中的占位符号不得直接投入代码，导出/自定义资产另核授权及支持能力。

## D3 自定义图标核验

2026-11-27 核对 [HIG Icons](https://developer.apple.com/design/human-interface-guidelines/icons.md) 的尺寸、光学留白、矢量格式及辅助描述建议。[创建自定义符号](https://developer.apple.com/documentation/technologyoverviews/creating-custom-sf-symbols.md) 给出静态/可变模板、三个插值源、路径兼容条件及模板验证。每项标注、变体和最低系统效果仍需宿主证据。[Xcode Image Set](https://developer.apple.com/documentation/xcode/adding-images-to-your-xcode-project.md) 支持外观等变体管理，构建表示依资源配置。[RTL](https://developer.apple.com/design/human-interface-guidelines/right-to-left.md) 支持逐元素判断复合图方向，[Dark Mode](https://developer.apple.com/design/human-interface-guidelines/dark-mode.md) 支持实际背景复核，[App Icons](https://developer.apple.com/design/human-interface-guidelines/app-icons.md) 提供独立的应用图标要求。

## D4 图形语言核验

2026-11-27 核对 [WWDC25 设计基础](https://developer.apple.com/videos/play/wwdc2025/359/) 的虚构唱片收藏案例。其复古形状、图片叠字渐变或模糊属于案例策略。[Branding](https://developer.apple.com/design/human-interface-guidelines/branding.md) 建议内容优先、审慎强调色、熟悉组件及避免无必要重复标志。当前页面不据此断定首次发布日期。[Color](https://developer.apple.com/design/human-interface-guidelines/color.md) 说明 P3 渐变在 sRGB 有时出现裁切，可按需提供色域变体。[Materials](https://developer.apple.com/design/human-interface-guidelines/materials.md) 区分功能层 Liquid Glass 和内容层标准材质，列出短暂交互控件例外。[Motion](https://developer.apple.com/design/human-interface-guidelines/motion.md) 涉及用途及辅助设置。[Canvas](https://developer.apple.com/documentation/swiftui/canvas.md) 为 iOS/iPadOS 15+，个别绘制元素不直接提供交互与无障碍。

## E1 原生组件核验

2026-11-28 核对 Apple 一手资料。HIG 用于判断设计与行为，API 元数据用于部署边界。

| 资料 | 支持结论 |
|---|---|
| [Buttons](https://developer.apple.com/design/human-interface-guidelines/buttons.md)、[Toggles](https://developer.apple.com/design/human-interface-guidelines/toggles.md)、[Segmented Controls](https://developer.apple.com/design/human-interface-guidelines/segmented-controls.md) | 44×44pt 是一般命中建议。自定义按钮有按压反馈。iOS/iPadOS 的 Switch 用于列表行，行外采用按钮式二元控制。iPhone 约五段属于选型建议。分段可以是一致的选择组或动作组 |
| [Alerts](https://developer.apple.com/design/human-interface-guidelines/alerts.md)、[Sheets](https://developer.apple.com/design/human-interface-guidelines/sheets.md)、[Popovers](https://developer.apple.com/design/human-interface-guidelines/popovers.md)、[Context Menus](https://developer.apple.com/design/human-interface-guidelines/context-menus.md) | 减少打断，可撤销动作通常无需 Alert，Sheet 需要任务边界及退出。Popover 关联触发点。上下文菜单是对象操作捷径 |
| [Text Fields](https://developer.apple.com/design/human-interface-guidelines/text-fields.md)、[SecureField](https://developer.apple.com/documentation/swiftui/securefield.md)、[轴向 TextField](https://developer.apple.com/documentation/swiftui/textfield/init(_:text:axis:).md) | 控件按输入规模和隐私需要选择。验证时点随内容变化。轴向 TextField 为 iOS/iPadOS 16+ |
| [ButtonToggleStyle](https://developer.apple.com/documentation/swiftui/togglestyle/button.md)、[PrimitiveButtonStyle](https://developer.apple.com/documentation/swiftui/primitivebuttonstyle.md) | 按钮式 Toggle 为 iOS/iPadOS 15+。需要定制触发行为时用 PrimitiveButtonStyle，普通样式定制用 ButtonStyle |
| [Progress Indicators](https://developer.apple.com/design/human-interface-guidelines/progress-indicators.md)、[ProgressView(value:total:)](https://developer.apple.com/documentation/swiftui/progressview/init(value:total:).md)、[ContentUnavailableView](https://developer.apple.com/documentation/swiftui/contentunavailableview.md) | 确定比例来自任务实际数据。ProgressView 的该重载为 iOS/iPadOS 14+，默认 total=1，nil 表示不确定。ContentUnavailableView 为17+ |
| [PhotosPicker](https://developer.apple.com/documentation/photosui/photospicker.md)、[presentationDetents](https://developer.apple.com/documentation/swiftui/view/presentationdetents(_:).md)、[HelpLink](https://developer.apple.com/documentation/swiftui/helplink.md) | PhotosPicker 和列出的 SwiftUI detents 重载为 iOS/iPadOS 16+。HelpLink 只有 macOS 14+ |
| [WWDC25 SwiftUI](https://developer.apple.com/videos/play/wwdc2025/323/)、[GlassButtonStyle](https://developer.apple.com/documentation/swiftui/glassbuttonstyle.md)、[GlassProminentButtonStyle](https://developer.apple.com/documentation/swiftui/glassprominentbuttonstyle.md) | 26代系统交互外观，以及刻度和 neutralValue 选型。两个 Glass 按钮样式为 iOS/iPadOS 26+。具体 Slider 初始化器按实际重载另核 |
| [WWDC26 SwiftUI](https://developer.apple.com/videos/play/wwdc2026/269/)、[27 带来的 SwiftUI 更新](https://developer.apple.com/wwdc26/guides/swiftui/)、[旧 Alert 重载](https://developer.apple.com/documentation/swiftui/view/alert(item:content:).md) | 新滑动范围、重排、工具栏与数据绑定重载按 27 代能力逐项查 SDK。旧版已有返回 Alert 的 item 重载。可按宿主使用列表动作、可见命令和已支持的呈现方式回退 |

在线资料已核对。具体宿主运行、实际效果和例外需当地工程证据。

## E2 导航核验

2026-11-28 核对 Apple HIG、课程与具体的 API 文档。平台可用性与对应设备的呈现分别验证。

| 资料 | 支持结论 |
|---|---|
| [Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars.md)、[Sidebars](https://developer.apple.com/design/human-interface-guidelines/sidebars.md)、[Split views](https://developer.apple.com/design/human-interface-guidelines/split-views.md) | 顶层切换、单个区域上下文、目录及父子分栏。适量 Tab 与避免溢出是设计建议。HIG 给 iPadOS 可自定义 Tab 的默认列表建议是五个以内。宿主的可见目的地与布局仍依实际空间 |
| [Toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars.md)、[Searching](https://developer.apple.com/design/human-interface-guidelines/searching.md) | 工具栏包括命令与定位辅助。清楚标出搜索范围，统一全局入口的同时保留有价值的局部入口 |
| [NavigationStack](https://developer.apple.com/documentation/swiftui/navigationstack.md)、[NavigationSplitView](https://developer.apple.com/documentation/swiftui/navigationsplitview.md)、[preferredCompactColumn 初始化器](https://developer.apple.com/documentation/swiftui/navigationsplitview/init(columnvisibility:preferredcompactcolumn:sidebar:detail:).md) | 栈和分栏为 iOS/iPadOS 16+。列出的 preferredCompactColumn 重载为 17+，用来约定折叠后优先列。实际折叠、返回与选择同步仍需宿主检查 |
| [理解 NavigationStack](https://developer.apple.com/documentation/swiftui/understanding-the-navigation-stack.md)、[NavigationPath.codable](https://developer.apple.com/documentation/swiftui/navigationpath/codable.md)、[SceneStorage](https://developer.apple.com/documentation/swiftui/scenestorage.md) | 支持轻量可控路径。异构 NavigationPath 的 codable 在有任意非 Codable 元素时为 nil。SceneStorage 按 Scene 管理，不承诺保存频率或在窗口销毁后保留。业务草稿需按用途持久化 |
| [onOpenURL](https://developer.apple.com/documentation/swiftui/view/onopenurl(perform:).md)、[Universal Links](https://developer.apple.com/documentation/xcode/supporting-universal-links-in-your-app.md) | SwiftUI 接收 URL 的重载为 14+。Universal Links 依赖网站与应用双向关联。目标有效、访问条件与场景路径由应用处理 |
| [searchable](https://developer.apple.com/documentation/swiftui/view/searchable(text:placement:prompt:)-18a8f.md)、[TabRole.search](https://developer.apple.com/documentation/swiftui/tabrole/search.md)、[searchToolbarBehavior](https://developer.apple.com/documentation/swiftui/view/searchtoolbarbehavior(_:).md) | 列出的 searchable 重载为 15+，搜索 Tab 角色为 18+，工具栏搜索行为修饰符为 26+。26 代具体布局来自 [WWDC25 演示](https://developer.apple.com/videos/play/wwdc2025/323/)，搜索角色只参与系统呈现，仍需应用实现查询、范围和结果 |
| [sidebarAdaptable](https://developer.apple.com/documentation/swiftui/tabviewstyle/sidebaradaptable.md)、[TabViewCustomization](https://developer.apple.com/documentation/swiftui/tabviewcustomization.md) | 两者为 18+。自适应样式按平台呈现，支持的自定义需按目标容器和项目配置判断 |
| [matchedTransitionSource](https://developer.apple.com/documentation/swiftui/view/matchedtransitionsource(id:in:).md)、[Zoom](https://developer.apple.com/documentation/swiftui/navigationtransition/zoom(sourceid:in:).md) | 列出的 API 为 iOS/iPadOS 18+。对应的来源标识与命名空间一致。按真实视图和环境检查效果 |
| [ToolbarSpacer](https://developer.apple.com/documentation/swiftui/toolbarspacer.md)、[Tab 最小化](https://developer.apple.com/documentation/swiftui/view/tabbarminimizebehavior(_:).md)、[Tab 底部附件](https://developer.apple.com/documentation/swiftui/view/tabviewbottomaccessory(content:).md) | 列出的 API 为 iOS/iPadOS 26+。最小化及附件实际位置依系统和设备，检查所需表现 |
| [WWDC26 SwiftUI](https://developer.apple.com/videos/play/wwdc2026/269/)、[27 代 SwiftUI 指南](https://developer.apple.com/wwdc26/guides/swiftui/) | 展示工具栏可见性优先级、溢出和收缩等新能力。实际采用逐个核对 SDK，实现相同语义的旧版路径 |

最低部署环境按可用的原生路径组织。在线文档核对与实际窗口、手势、关联域和读屏验证分别记录。

## E3 复合卡片核验

2026-11-28 核对 API 及 HIG。先看下表具体容器与版本，再决定宿主回退。

| 资料 | 支持结论 |
|---|---|
| [列表行滑动](https://developer.apple.com/documentation/swiftui/view/swipeactions(edge:allowsfullswipe:content:).md) | iOS/iPadOS 15+ 的文档以 `List` 行为范围。全滑默认触发该方向第一项，`allowsFullSwipe: false` 可关闭。添加自定义滑动动作后，SwiftUI 不再从 `onDelete` 自动合成删除动作。 |
| [SwiftUI 更新](https://developer.apple.com/documentation/updates/swiftui)、[滑动容器](https://developer.apple.com/documentation/swiftui/view/swipeactionscontainer().md)、[带回调的滑动重载](https://developer.apple.com/documentation/swiftui/view/swipeactions(edge:allowsfullswipe:content:onpresentationchanged:).md) | iOS/iPadOS 27+ 扩展到自定义容器。用 `swipeActionsContainer()` 协调同容器的行，`List` 自带协调。只有需要观察操作区显隐时才用回调重载。更早版本优先使用原生列表行或可见等价入口。 |
| [系统重排](https://developer.apple.com/documentation/swiftui/view/reordercontainer(for:isenabled:move:).md)、[reorderable](https://developer.apple.com/documentation/swiftui/dynamicviewcontent/reorderable().md)、[onMove](https://developer.apple.com/documentation/swiftui/dynamicviewcontent/onmove(perform:).md)、[EditMode](https://developer.apple.com/documentation/swiftui/editmode.md) | 系统重排容器为 iOS/iPadOS 27+，`reorderable` 用于动态内容例如 `ForEach`。落下时回调给出变更，宿主负责应用。旧版 `List` 可用 `onMove`（13+）和系统编辑态，其他容器可保留移动命令或项目已有交互。编辑态支持多种列表行为，移动和批量选取的职责由产品说明。 |
| [SwiftUI 拖放示例](https://developer.apple.com/documentation/swiftui/adopting-drag-and-drop-using-swiftui.md)、[WWDC26 拖放课程](https://developer.apple.com/videos/play/wwdc2026/271/)、[UIKit Collection 拖放](https://developer.apple.com/documentation/uikit/supporting-drag-and-drop-in-collection-views.md) | SwiftUI 原有 `draggable` 与 `dropDestination` 路径自 iOS 16 提供，传输类型需要合适的表示。按实际重载核对可用性。UIKit 宿主可沿用集合视图的拖放委托及其数据契约。 |
| [按钮](https://developer.apple.com/design/human-interface-guidelines/buttons.md)、[上下文菜单](https://developer.apple.com/design/human-interface-guidelines/context-menus.md)、[手势](https://developer.apple.com/design/human-interface-guidelines/gestures.md)、[拖放](https://developer.apple.com/design/human-interface-guidelines/drag-and-drop.md) | 44×44pt 是一般按钮命中建议。自定义按钮应有按压反馈。上下文命令在主界面可达。遵循常用手势，并为拖放提供等价入口。 |
| [DisclosureGroup](https://developer.apple.com/documentation/swiftui/disclosuregroup.md)、[contain](https://developer.apple.com/documentation/swiftui/accessibilitychildbehavior/contain.md)、[combine](https://developer.apple.com/documentation/swiftui/accessibilitychildbehavior/combine.md)、[材质](https://developer.apple.com/design/human-interface-guidelines/materials.md) | 披露是显示或隐藏相关内容。contain 保留子元素，combine 合并属性且可能转换动作。Liquid Glass 属于功能层，内容层仅有特定瞬态交互控件的例外。 |

## E4 数据组件核验

2026-11-28 核对 Apple HIG、课程与 API。HIG 的图表与组件建议和 API 的部署边界分别使用。

| 资料 | 支持结论 |
|---|---|
| [加载](https://developer.apple.com/design/human-interface-guidelines/loading.md)、[进度指示器](https://developer.apple.com/design/human-interface-guidelines/progress-indicators.md)、[ProgressView](https://developer.apple.com/documentation/swiftui/progressview/init(value:total:).md) | 尽早呈现可用内容，长任务按已知进度选择反馈。列出的 ProgressView 初始化器为 iOS/iPadOS 14+，nil 表示不确定，非 nil 的范围外值被限制在边界。超额业务数值由组件另行保留。 |
| [Gauge](https://developer.apple.com/documentation/swiftui/gauge.md)、[ContentUnavailableView](https://developer.apple.com/documentation/swiftui/contentunavailableview.md) | Gauge 为 iOS/iPadOS 16+，表达范围内的当前值。ContentUnavailableView 为 17+，提供缺内容的界面，空、搜索无结果与错误的语义和行动仍由宿主选择。旧版可沿用有相同含义的文本和动作。 |
| [Swift Charts](https://developer.apple.com/documentation/charts)、[SectorMark](https://developer.apple.com/documentation/charts/sectormark.md)、[chartXSelection](https://developer.apple.com/documentation/swiftui/view/chartxselection(value:).md)、[chartScrollableAxes](https://developer.apple.com/documentation/swiftui/view/chartscrollableaxes(_:).md)、[WWDC23 交互课程](https://developer.apple.com/videos/play/wwdc2023/10037/) | Charts 基线 16+，列出的 SectorMark、选择与滚动 API 为 17+。SectorMark 接收正值，选择返回的轴值需匹配实际样本或时间桶。旧版可保留指标摘要、其他可访问操作或宿主原有图表。 |
| [Charts](https://developer.apple.com/design/human-interface-guidelines/charts.md)、[Charting data](https://developer.apple.com/design/human-interface-guidelines/charting-data.md)、[accessibilityChartDescriptor](https://developer.apple.com/documentation/swiftui/view/accessibilitychartdescriptor(_:).md) | 根据标记与任务选择尺度。Swift Charts 提供 Audio Graphs 及默认可访问标记语义。列出的描述 API 为 iOS/iPadOS 15+，适用于包括自定义图在内的描述，实际 VoiceOver 与数据读取仍需验证。 |
| [HealthKit 授权](https://developer.apple.com/documentation/healthkit/authorizing-access-to-health-data.md)、[authorizationStatus](https://developer.apple.com/documentation/healthkit/hkhealthstore/authorizationstatus(for:).md) | 读取授权与写入授权不同。空结果无法证明拒绝读取，应用还可能只能看到自己写入的样本。能取得的有限授权信息按目标 SDK 查证，避免将未知原因断定为空记录或未授权。 |
| [HealthKit 统计选项](https://developer.apple.com/documentation/healthkit/hkstatisticsoptions.md)、[统计集合查询](https://developer.apple.com/documentation/healthkit/hkstatisticscollectionquery.md) | 累计与离散选项按数量类型选择。集合查询用于数量样本的区间统计，可接收存储更新。来源、分桶与计算口径由宿主核对。 |

## E5 动效核验

2026-11-28 核对 Apple 官方原生动效指导、课程及具体 API。部署兼容与可观察的实际效果分别验收。

| 资料 | 支持结论 |
|---|---|
| [Motion](https://developer.apple.com/design/human-interface-guidelines/motion.md)、[Animate with springs](https://developer.apple.com/videos/play/wwdc2023/10158/) | 高频反馈力求简短，允许合理中断。感知时长与静止时长有区别，系统预设和项目自定义参数可按实际任务调校。 |
| [Zoom](https://developer.apple.com/documentation/swiftui/navigationtransition/zoom(sourceid:in:).md)、[WWDC24 转场课程](https://developer.apple.com/videos/play/wwdc2024/10145/)、[matchedGeometryEffect](https://developer.apple.com/documentation/swiftui/view/matchedgeometryeffect(id:in:properties:anchor:issource:).md) | Zoom 为 iOS/iPadOS 18+，匹配 ID 与命名空间，按真实来源进入及返回。matchedGeometryEffect 为 14+，只关联几何，当前插入的匹配组需恰有一个来源。复用和无来源由宿主处理并实测回退。 |
| [Reduce Motion](https://developer.apple.com/documentation/swiftui/environmentvalues/accessibilityreducemotion.md)、[SwiftUI Cross-Fade 偏好](https://developer.apple.com/documentation/swiftui/environmentvalues/accessibilitypreferscrossfadetransitions.md)、[UIKit Cross-Fade 偏好](https://developer.apple.com/documentation/uikit/uiaccessibility/preferscrossfadetransitions.md)、[导航 crossFade](https://developer.apple.com/documentation/swiftui/navigationtransition/crossfade.md) | iOS/iPadOS 分别为 13+、26.4+、14+、27+。读取设置与应用具体导航转场是不同能力。Apple 的 crossFade 示例用于 Sheet。较早版本可使用系统导航或为局部内容提供淡变/直接更新。 |
| [withAnimation 完成回调](https://developer.apple.com/documentation/swiftui/withanimation(_:completioncriteria:_:completion:).md)、[Transaction.disablesAnimations](https://developer.apple.com/documentation/swiftui/transaction/disablesanimations.md)、[数字内容替换](https://developer.apple.com/documentation/swiftui/contenttransition/numerictext(value:).md)、[Scroll Transition](https://developer.apple.com/documentation/swiftui/view/scrolltransition(_:axis:transition:).md) | 完成回调重载、所列数值替换与滚动转场自 17+。无动画时完成回调立刻执行，业务成功依任务结果。事务可局部限制动画传播，明确区分瞬时更新与淡变。 |
| [PhaseAnimator](https://developer.apple.com/documentation/swiftui/phaseanimator.md)、[KeyframeAnimator](https://developer.apple.com/documentation/swiftui/keyframeanimator.md)、[CustomAnimation](https://developer.apple.com/documentation/swiftui/customanimation.md)、[UnitCurve](https://developer.apple.com/documentation/swiftui/unitcurve.md) | 列出的 API 自 17+。KeyframeAnimator 的内容闭包逐帧更新，复杂工作放到闭包外。新 SDK 的额外能力按精确 API 核验。 |
| [GlassEffectTransition](https://developer.apple.com/documentation/swiftui/glasseffecttransition.md)、[自定义 Liquid Glass](https://developer.apple.com/documentation/swiftui/applying-liquid-glass-to-custom-views.md)、[理解卡顿](https://developer.apple.com/documentation/xcode/understanding-hitches-in-your-app.md)、[SwiftUI 性能](https://developer.apple.com/documentation/xcode/understanding-and-improving-swiftui-performance.md) | GlassEffectTransition 为 26+，材质的职责沿用 A/E7。定位帧间异常和频繁/耗时的视图更新，据实选择诊断范围。 |

## E6 反馈核验

2026-11-28 核对 Apple 平台规范、API 合同和设备边界。调用成功、系统实际播放和用户能否感知需要分别判断。

| 资料 | 支持结论 |
|---|---|
| [Playing haptics](https://developer.apple.com/design/human-interface-guidelines/playing-haptics.md)、[Apple Pencil 触觉](https://developer.apple.com/documentation/applepencil/playing-haptic-feedback-in-your-app.md)、[SensoryFeedback](https://developer.apple.com/documentation/swiftui/sensoryfeedback.md)、[条件式触觉](https://developer.apple.com/documentation/swiftui/view/sensoryfeedback(_:trigger:condition:).md) | SwiftUI 所列 API 为 iOS/iPadOS 17+。UIKit/SwiftUI 标准请求由系统按硬件、前台状态和系统设置等判定。标准接口提供声音和/或触觉的语义反馈，具体效果依平台。支持的原生控件已有触觉时不要重复。 |
| [UIFeedbackGenerator](https://developer.apple.com/documentation/uikit/uifeedbackgenerator.md)、[init(view:)](https://developer.apple.com/documentation/uikit/uifeedbackgenerator/init(view:).md)、[Impact 的 init(style:view:)](https://developer.apple.com/documentation/uikit/uiimpactfeedbackgenerator/init(style:view:).md)、[UICanvasFeedbackGenerator](https://developer.apple.com/documentation/uikit/uicanvasfeedbackgenerator.md)、[prepare()](https://developer.apple.com/documentation/uikit/uifeedbackgenerator/prepare().md) | 经典 Generator 自 10+。所列视图关联初始化器与 Canvas Generator 自 17.5+，旧版本按实际可用子类回退。Apple Pencil Pro 与兼容 iPad 是 Canvas 的已核验用例；prepare 提前调用才可能降低延迟。 |
| [准备播放触觉](https://developer.apple.com/documentation/corehaptics/preparing-your-app-to-play-haptics.md)、[supportsHaptics](https://developer.apple.com/documentation/corehaptics/chhapticdevicecapability/supportshaptics.md)、[supportsAudio](https://developer.apple.com/documentation/corehaptics/chhapticdevicecapability/supportsaudio.md)、[AHAP](https://developer.apple.com/documentation/corehaptics/representing-haptic-patterns-in-ahap-files.md) | 自定义引擎和两项能力 API 自 13+，可编译不等于有输出。先设停止/重置处理，再启动引擎。重置需要按上下文重启及重建资源。AHAP 是可选事件资产格式，勿用机身能力推导外设输出。 |
| [引擎 mute 触觉](https://developer.apple.com/documentation/corehaptics/chhapticengine/ismutedforhaptics.md)、[引擎 mute 音频](https://developer.apple.com/documentation/corehaptics/chhapticengine/ismutedforaudio.md)、[引擎音频会话](https://developer.apple.com/documentation/corehaptics/chhapticengine/init(audiosession:).md) | 两个 mute 属性配置应用自己的引擎通道，无系统偏好查询语义。选择共享音频会话时音频据该会话静音并路由。使用 AHAP 声音也需考虑音频策略。 |
| [Playing audio](https://developer.apple.com/design/human-interface-guidelines/playing-audio.md)、[ambient](https://developer.apple.com/documentation/avfaudio/avaudiosession/category-swift.struct/ambient.md)、[playback](https://developer.apple.com/documentation/avfaudio/avaudiosession/category-swift.struct/playback.md)、[System Sound Services](https://developer.apple.com/documentation/audiotoolbox/audioservicesplaysystemsound(_:).md) | Ambient 遵循静音且可混音。Playback 适用于主音频，默认不混音且不受静音开关控制，可按会话需要选择混音。传统 System Sound API 的声音走本地设备扬声器且没有程序化音量控制，不能当成通用路由反馈策略。 |
| [WatchKit play](https://developer.apple.com/documentation/watchkit/wkinterfacedevice/play(_:).md)、[无障碍通知](https://developer.apple.com/documentation/accessibility/accessibilitynotification/announcement.md) | Watch 后台限制、活跃锻炼例外与 心率采集期间规避 play 仅用于实际配套端。Announcement 自 iOS/iPadOS 17+，在持久语义不足时按任务提供补充播报。 |

## E7 与 E8 平台核验

2026-11-28 核对。按具体 SDK、部署目标和实际设备验证可用性与表现。

| 资料 | 支持结论 |
|---|---|
| [Materials](https://developer.apple.com/design/human-interface-guidelines/materials.md)、[SwiftUI Material](https://developer.apple.com/documentation/swiftui/material.md) | HIG 以内容/功能区分两类材质，iOS 表列四种标准材质用于设计选择。SwiftUI Material 自 iOS/iPadOS 15+，另有 ultraThick 和 bar 等 API。Regular 是玻璃默认选择，Clear 适用丰富媒体，明亮底层可用约 35% 深色遮罩，AVKit 已提供时判断是否需要再处理。 |
| [Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass.md)、[自定义玻璃](https://developer.apple.com/documentation/swiftui/applying-liquid-glass-to-custom-views.md)、[GlassEffectContainer](https://developer.apple.com/documentation/swiftui/glasseffectcontainer.md) | 26 代 SDK 的系统组件采用新设计。SwiftUI 自定义 Glass API 自 iOS/iPadOS 26+。容器让相关效果一起渲染，支持组合与形变。旧版维持实际可用的操作和语义，外观可选标准或普通表面。 |
| [Buttons](https://developer.apple.com/design/human-interface-guidelines/buttons.md)、[Focus and Selection](https://developer.apple.com/design/human-interface-guidelines/focus-and-selection.md)、[FocusState](https://developer.apple.com/documentation/swiftui/focusstate.md)、[AccessibilityFocusState](https://developer.apple.com/documentation/swiftui/accessibilityfocusstate.md) | 44×44pt 是一般命中建议，自定义按钮具备按压态。焦点和选择可以共存，避免无故改焦点。两个 SwiftUI 属性包装自 15+，分别表示输入与辅助技术焦点。 |
| [Reduce Transparency](https://developer.apple.com/documentation/swiftui/environmentvalues/accessibilityreducetransparency.md)、[Color Scheme Contrast](https://developer.apple.com/documentation/swiftui/environmentvalues/colorschemecontrast.md)、[Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility.md)、[WCAG 2.2 对比度](https://www.w3.org/TR/WCAG22/#contrast-minimum) | 所列环境属性自 13+，按各设置核对自定义表面。Apple Inspector 参考表与 WCAG 文本条件分别采用[本 Skill 的对比度口径](accessibility-specification.md#颜色对比度的验收口径)。 |
| [Accessibility Inspector](https://developer.apple.com/documentation/accessibility/accessibility-inspector.md)、[审查工作流](https://developer.apple.com/documentation/accessibility/performing-accessibility-audits-for-your-app.md)、[系统无障碍功能测试](https://developer.apple.com/documentation/accessibility/testing-system-accessibility-features-in-your-app.md)、[XCUITest 审查](https://developer.apple.com/documentation/xcuiautomation/xcuiapplication/performaccessibilityaudit(for:_:).md) | 自动审查覆盖当前可检查视图及选用的检查类型。所列 XCUITest API 自 iOS/iPadOS 17+。工作流测试仍需按任务实际使用 VoiceOver 和适用系统设置。 |
| [Undo and Redo](https://developer.apple.com/design/human-interface-guidelines/undo-and-redo.md)、[Testing and Performance](https://developer.apple.com/documentation/technologyoverviews/testing-and-performance.md)、[WWDC26 SwiftUI](https://developer.apple.com/videos/play/wwdc2026/269/) | 区分工具可检查的行为、性能及实际用户结果。按操作后果决定撤销与恢复路径。演示 API 按具体 SDK 核对，27 代能力依前述 E2/E3 记录和宿主部署处理。 |

## F 工程实现核验

2026-11-28 核对。这里列出的版本依实际重载、平台和工具链验证，设计选择按现有宿主处理。

| 资料 | 支持结论 |
|---|---|
| [Color Scheme Contrast](https://developer.apple.com/documentation/swiftui/environmentvalues/colorschemecontrast.md)、[ScaledMetric](https://developer.apple.com/documentation/swiftui/scaledmetric.md)、[自定义字体的相对 Text Style](https://developer.apple.com/documentation/swiftui/font/custom(_:size:relativeto:).md) | 当资源差异仅由外观或对比度决定时采用 Asset Catalog。后两项自 iOS/iPadOS 14+，指定语义文字样式缩放相关数值及自定义字体，不需要让全部几何随字体变化。 |
| [ViewThatFits](https://developer.apple.com/documentation/swiftui/viewthatfits.md)、[AnyLayout](https://developer.apple.com/documentation/swiftui/anylayout.md)、[Layout](https://developer.apple.com/documentation/swiftui/layout.md)、[safeAreaInset](https://developer.apple.com/documentation/swiftui/view/safeareainset(edge:alignment:spacing:content:)-4s51l.md) | 前三项自 iOS/iPadOS 16+。ViewThatFits 按顺序试受限轴上的理想尺寸。AnyLayout 用来切换布局容器并保持子视图状态。复杂分配才考虑自定义 Layout。所列 safeAreaInset 重载自 15+，保留插入区域所需空间。 |
| [迁移到 Observation](https://developer.apple.com/documentation/swiftui/migrating-from-the-observable-object-protocol-to-the-observable-macro.md)、[task(id:)](https://developer.apple.com/documentation/swiftui/view/task(id:name:priority:file:line:_:).md)、[Task 取消](https://developer.apple.com/documentation/swift/task) | SwiftUI 的 Observation 集成自 iOS/iPadOS 17+，可按功能渐进迁移。页面 task 的 id 改变时 SwiftUI 取消旧任务并启动新任务，视图消失时也可取消相应任务。基本重载自 15+，SDK 文档中的命名参数早期系统可能无效果。取消是协作式，持久任务另选所有者。 |
| [截图 API](https://developer.apple.com/documentation/xcuiautomation/xcuiscreenshotproviding/screenshot().md)、[测试与性能](https://developer.apple.com/documentation/technologyoverviews/testing-and-performance.md)、[迁移到 Swift Testing](https://developer.apple.com/videos/play/wwdc2026/267/) | 截图和附件属原生测试输出，比较阈值、基准和审批在工程实现。XCTest 支持 UI 自动化和性能测试，纯逻辑可并存使用 Swift Testing。WWDC26 展示的跨框架断言互操作按 Xcode、Swift 及测试配置分别验证。 |
| [Xcode, agents, and you](https://developer.apple.com/videos/play/wwdc2026/259/)、[Instruments 响应性](https://developer.apple.com/videos/play/wwdc2026/268/)、[Accessibility Audit](https://developer.apple.com/documentation/accessibility/performing-accessibility-audits-for-your-app.md) | Xcode 演示包含预览渲染与模拟器交互。实际可用功能依工具启用和目标运行环境。性能证据从可操作的场景与测量取得，无障碍自动审查按屏幕和工作流运行。 |


## 已裁决修订的依据与项目边界

本节对应用户批准的 A/B/C 修订（维护记录：2026-12-06）。直接核对一手正文；旧来源摘录保留原貌，当前正文与本节取代其过时结论。设计建议、API 可用性和项目选择分别判断，不据文本检查声称真实设备或审美收益。

| 范围 | 一手依据与本轮结论 | 项目边界 |
|---|---|---|
| A1、C1–C4 字体 | [Typography](https://developer.apple.com/design/human-interface-guidelines/typography#Using-system-fonts)：继承系统文字组合，必要时调整；三行及以上避免 tight；避免非必要字体混用 | 两行不是自动可读。角色与根因诊断是项目方法，无统一大字轻重、手调义务或字体数量配额；保留品牌和用户文字设置 |
| A2 菜单 | [Context menus](https://developer.apple.com/design/human-interface-guidelines/context-menus#Best-practices)：全部上下文命令也从主界面可达 | 可以在对象详情工具栏或可见菜单，不要求卡片摆满按钮；低频不豁免 |
| A3 实时活动 | [Live Activities layouts](https://developer.apple.com/design/human-interface-guidelines/live-activities#Creating-Live-Activity-layouts)：受限宽度 compact/minimal 内容适配直径 28pt 圆形范围；[环境属性](https://developer.apple.com/documentation/swiftui/environmentvalues/isdynamicislandlimitedinwidth)标注 iOS/iPadOS 27+ | 不将尺寸扩展至普通展示、expanded、锁屏或所有容器；宿主 SDK/部署和实机结果分别核对。取代此前“28pt 未获支持”的结论 |
| B1 二态控件 | [Toggles](https://developer.apple.com/design/human-interface-guidelines/toggles#iOS-iPadOS)：iOS/iPadOS Switch 默认只用于列表行，行外用按钮式二态控制 | 自排但语义等价的配置行按行处理。确需偏离标项目选择；Android 类比是用户策略，Web 按控件实际语义 |
| B2 导航 | [Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars#Best-practices)支持跨区域导航可见与模态覆盖；其 iOS 小节说明最小化及恢复 | 普通、模态、最小化、沉浸分别判断，沉浸退出与跨端处理为项目任务设计；不将所有详情等同，亦不对所有页面一律显示或隐藏 |
| B3 减动效 | [Reduced Motion evaluation criteria](https://developer.apple.com/help/app-store-connect/manage-app-accessibility/reduced-motion-evaluation-criteria/)要求识别敏感触发并逐项处理；持续运动可考虑停止或给停止控制 | 保留有意义的信息连续性，不能由循环身份判失败，也不能仅缩短时间即声称适配 |
| B4 图标 | [SF Symbols](https://developer.apple.com/design/human-interface-guidelines/sf-symbols#Rendering-modes)提供多种渲染并要求检查实际上下文；[Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars#Best-practices)含系统填充偏好 | 统一实心/线性、系统变体与品牌/视觉 Palette 都可成立；品牌配色不意味着可将 SF Symbols 用作商标或 App 图标 |
| B5 路由 | 无 Apple 通用 Router 架构要求；这里不将工程组织冒称 HIG | 状态归属与防跨区耦合是项目工程方法，局部绑定与宿主协调器均可成立 |
| C5–C6 背景与导航选型 | [平台指南](platform-design.md#控件与导航的跨平台决策)区分宿主能力与用户策略；[Web 导航结构](https://www.w3.org/WAI/tutorials/menus/structure/)支持真实网页导航语义 | 中性/带色背景与胶囊均不是官方统一美学。授权内按证据采用背景；Android 不使用原生导航视觉组件，以自定义外壳与 iOS 类比；系统返回机制保留，Web 使用真实链接、历史与适当控件 |
| C7 Clear Glass | [Materials](https://developer.apple.com/design/human-interface-guidelines/materials#Liquid-Glass)仍明确将 clear 用于丰富视觉背景，并区分功能与内容层 | 标题改为优先；其他功能情境经评估采用时标为超出该官方条件的项目选择，不冒称官方放宽，也不扩至普通内容卡片 |
| C8 阴影 | 非 Apple 通用“关阴影仍完整分层”要求 | 阴影可承担真实深度，关闭仅作诊断；以实际空间、阅读、输入和归属复验 |

完整跨平台活动与 S3→S6→S8/S9 交接集中在[控件与导航决策](platform-design.md#控件与导航的跨平台决策)，编号规则仍保留 Apple 专项范围，不直接变成 Android/Web 的编号义务。
