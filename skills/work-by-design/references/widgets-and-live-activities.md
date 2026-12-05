# Widgets、App 内小模块与 Live Activities

先确认对象与实际宿主，再选择布局与系统机制。**App 内网格模块**、**WidgetKit 系统 Widget**、**Live Activity** 共用信息取舍方法，但不共用尺寸、交互或刷新契约。本 skill 的实现范围是 iOS/iPadOS；Watch complications 及转发展示可帮助识别边界，不由本专题自动授权新增 watchOS 工程或支持所有平台。

## 场景与小空间构图

从当前任务选择可一眼理解的状态、内容或聚焦操作，而非将 App 页面缩小。Glanceable、Relevant、Personalizable 是 Apple 课程的指导；个性化可在用户确需选择对象/内容时提供配置，不要求每个 Widget 都有设置页。独立价值也可来自有用的快捷行动，不强制每个模块展示统计数据。

Anchor → Context → Support 是项目的信息决策模型，可合并、调整或不用，不是三行模板。优先保留主要概念，以及正确理解它所需的单位、时间、对象或异常；辅助行动按价值加入，不能因“Anchor 最重要”删除必要上下文。主数据与上下文须一致：若百分比表示完成数/总数，4/5 应为80%；权重或口径不同则说明，示意中的85%或82%不能与4/5硬编码成同一计数比例。

视觉焦点、感知重量与几何中心分别判断，不计算未经验证的重心分数。单一温度、图片、状态或行动可以独立成焦点；居中、环形中心负空间、系统边距和少量内容均可合理。仅当分组脱节、标签归属不清或无用途固定高度/Spacer 挤走必要内容时修复，不以图标或更多文字填满中心。

App 内“1×1 / 2×2 / 4×2”只是宿主网格跨度，先读实际单元尺寸、间距和内容。Central Focus、Icon + Value、Gauge Focus、Editorial Focus，以及 Hero + Support、Chart + Metric、Image + Text、Status + Action 均为项目候选，可组合替换；1×1 不等于一个裸数字，2×2 不要求四张子卡或必须增加指标。更大空间可增加有价值的关系、可读性或行动空间，没有新信息时允许保留合理留白。按 [C1/C2/C3 布局判断](layout-and-information-architecture.md)及 [C4 模块关系](components-and-interactions.md#卡片与模块决策)选取，不把 Widget 的禁止普通交互等契约套到 App 内 View。

主/次/辅助文字只表示相对语义，不固定三档字号或强制 rounded/bold。优先使用适合对象的文字角色与实际字体环境；长内容先改写、换行、重排或调整次级层级，不无限缩小重要值。动态数字可用 monospacedDigit 减少跳动，但无需所有文字等宽。重要单位/时间不因标为辅助就不可读；标准 Widget 支持的字体范围与原生页面不完全相同，应在实际展示环境验证。

图标可识别对象、状态、操作或组织信息；不为填空添加。数据型独立单元“一个主图标”是可调整经验默认，不是数量上限。天气多状态、两队身份、复合图形、品牌媒体及必要无障碍冗余可合理；保持主要含义和真实背景下的可读性。

## 按 WidgetFamily 组织内容

`WidgetFamily` 是系统类型，不是固定点尺寸或 App 网格比例。只声明对当前平台/部署和内容有价值的 families；small/medium/large 是常见候选，其他 system/accessory family 按项目真实需要另查。family、实际可用区域、字号、展示位置及系统缩放共同决定排版，不能从某机型截图推导通用宽高。

各 family 围绕同一核心场景选择信息：小尺寸精选核心状态及必要解释，中尺寸可增加相关关系，大尺寸可增加记录/趋势或留出可读空间。这不是每增大一级必多一个指标，也不要求为每个 family 建独立文件。共享数据、语义与适用布局，在需要时重排；相同结构仍适用时可复用。空间映射是项目所称的“空间渐进式披露”，不等同于必须交互展开，也不否认 C3 中滚动等披露方式。

使用 `widgetFamily` 与 `supportedFamilies` 协调实现。原文 LearningWidgetView 的 default 一律返回 Small 只是示意，不能证明附件或未来 family 可用；对声明支持的每种 family 明确处理，其他分支采用符合当前对象的策略，避免把完整 Small 布局塞入狭小 accessory 区域。

## 系统边距与背景

先查系统已应用的外边距，再决定内部 Element/Group/Section 间距。4/8/12/16 等只是宿主可调整起点，不能将各间距套成全局严格比例。多数 Widget 的 HIG 一般边距为16pt，紧凑图形/按钮/背景分组可用11pt，锁屏和其他位置有差异；不是所有 family 的常量。协调实际系统容器与内容几何，不套全局固定 radius。

默认保留系统边距。`widgetContentMargins`（iOS/iPadOS 17+）反映展示上下文，读取它不等于再添加同一外 padding。`contentMarginsDisabled()` 是 WidgetConfiguration 的方法，确有自定义需要才关闭，随后负责各上下文边距；与内部组件 padding 分开。方法及环境属性的可用性分别检查，不从一者版本推断另一者。

Widget 背景使用宿主目标可用的 `containerBackground(for: .widget)`（17+）等系统机制，让系统识别可移除背景；旧目标保留适合旧系统的实现，不提高部署目标。它与普通内部 `.background` 不是同一职责。内部装饰可有背景，但须确认系统移除外背景后仍有合理层级与对比。不要通过多画一层全尺寸背景或对所有 Widget 调用 glassEffect 来绕开系统呈现。这里的系统 Widget 玻璃处理与 C4 的 App 内容卡片选材质是不同对象。

## 渲染模式与用户外观

读取 `widgetRenderingMode`，按当前 family/位置实际可能的 fullColor、accented、vibrant 适配。浅/深外观、用户 tinted/clear 选择及这三种 rendering mode 是不同维度；clear/tinted 不是两个额外枚举 case，也不能仅从 colorScheme 推导渲染模式。类型存在不意味着每个 case 在全部版本/位置都适用，不为不存在的组合制造测试。

fullColor 可呈现完整素材与语义色；accented 由系统处理 default/accent 两组，具体颜色不能由开发者假定；vibrant 将内容去色后与环境结合。含义需由文字、形状/身份等保留，不能只靠原先类别色。现代 tinted/clear 展示可能移除容器背景、重新着色图片与透明/渐变内容，按最终系统结果判断。

`widgetAccentable(true)` 影响该 View 及其子树，子项 false 不能将其移回 default 组；避免为了给一个标签着色而错误标记整个根视图。图片可使用 `Image.widgetAccentedRenderingMode`（18+）选择适合媒体含义的处理，并在实际模式检查识别度；不是任意 View 的通用 modifier。不要统一保留图片原色来逃避系统主题，也不要将关键图形处理成无法辨识的白块；按内容选择简化、替代或合适图像策略。

## Provider、数据状态与交互

Placeholder、Snapshot、Timeline 是内容供应阶段/机制，不是加载、错误、空、零等业务状态的穷尽集合。placeholder 要快速同步返回，不依赖磁盘/网络取数；snapshot 是逼真的预览，可按预览上下文提供有标记的示例，不能让首次添加后的生产内容继续伪装成个人数据。timeline 可含一个或多个日期 entry，entry 携带该时刻需要的快照；零、无记录、缺失、部分、过期、失败与权限仍按实际模型表达。

系统托管 Widget View，不能假设 App 的 on-screen 生命周期、Timer 或任意手势会持续运行。iOS/iPadOS 17+ 的交互 Button/Toggle 通过适当 App Intent；普通 Button action closure 不能直接替代。只暴露相关的快捷任务，读写真实来源并处理不可用/失败与重复触发，成功反馈跟随真实结果。inline/accessory 等目标能力按 family 检查，不把普通 App 的复杂输入/多级编辑塞入 Widget。

按 `widgetURL` / 支持的 Link 与家族能力进入当前对象/状态对应内容，复用宿主路由、对象存在性及授权校验，不统一落到首页。操作型入口可直接完成任务而不强制打开 App；可导航区与 Intent 动作命中分清，系统是否打开 App 随所选机制与场景验证，不承诺每次点击必跳转。

## 内容时效与更新机制

先区分已知时间变化、外部数据变化、用户操作和进行中活动，设计过期/失败时仍诚实的显示。可预测变化用 timeline entries 与合适 reload policy；App 数据改变时按实际对象请求相关 timeline reload。reload 的请求时间不保证执行时间，预算由系统动态决定，不能承诺整点必达、固定秒级或靠反复 reload 获得实时性。开发者模式下的测试也不证明生产预算满足。

普通 Widget 不是持续运行的数据界面，但系统支持的动态日期/倒计时可以在不重载 provider 时更新显示；因此“不是实时 App”不等于禁止任何实时变化文字，不要求为了每秒走字每秒刷新 timeline。

WidgetKit Push Updates 在受支持版本可补充 timeline，针对服务器变化通知刷新；其 handler 为26+，还需对应 capability、令牌与服务端。推送刷新不等于跨设备数据同步协议，也不提供无延迟保证；数据同步仍由宿主数据层负责。不为一个展示需求自行新增服务器或外部发布步骤；无相关能力可沿用适当 timeline/App reload。预算、断网和过期需有降级。

## Live Activities 与 Dynamic Island

持久概览、下一事项或累计状态通常适合 Widget；进行中的配送、比赛、出行或专注会话可考虑 Live Activity。两者可共存：今日累计与当前会话承担不同职责，不能仅因内容会变化就启用 Live Activity。ActivityKit 管理活动生命周期，View 使用 WidgetKit/SwiftUI 展示，但不是普通 Widget timeline；活动 UI 不能自行联网或接收位置更新，动态内容由 App 的 ActivityKit 或相应推送提供。按场景处理未启用、过期、结束、取消与失联，不让已结束活动继续假装进行。

Dynamic Island 的 compact、minimal、expanded 是岛内三种主要 presentation；Lock Screen 是另一呈现位置，并用于相关 fallback，不能称为岛内第四尺寸。compact leading/trailing 是同一视图的两区域，职责按内容可分配，不强制 leading 永远图标、trailing 永远时间。minimal 保留独立可理解的身份/关键状态；expanded 提供额外的相关上下文与适用操作，仍是精选信息，不是完整 App；锁屏保留当前状态和必要解释。同一活动数据与口径在各形态保持一致，系统决定实际可见形态，不由开发者任意固定。

提供当前目标 API 要求的各 presentation，考虑无 Dynamic Island 设备上的锁屏/横幅与系统使用既有布局生成的其他位置；不要求每个自动转发位置都写一套自定义 View 或创建 watchOS 工程。触摸长按可展开，事件告警也可能触发展开；展开不只等于用户手动选择。必要隐私数据在锁屏等位置按产品含义适当隐藏/摘要，不能把完整敏感数据作为主要示例默认展示。

`isDynamicIslandLimitedInWidth` 是 **iOS/iPadOS 27+** 环境值，并非 iOS26 通用能力；使用时同时满足 SDK 与部署条件，较低目标保持可读的紧凑基线，不能让新符号进入不支持的编译路径。受限宽度优先简短值/缩写/可识别图形；leading/trailing 无法同时成立时，官方提供保留有代表性的 leading、trailing 为空的策略。当前 [HIG Live Activities](https://developer.apple.com/design/human-interface-guidelines/live-activities#Creating-Live-Activity-layouts) 明确要求受限宽度的 compact/minimal 内容适配直径 28pt 圆形范围；此条件不扩展至普通 compact、expanded 或锁屏，亦不将整个容器一律硬编码为 28pt。横屏 Dynamic Island 的上述新展示按27+及实际设备核验，不由 WWDC 年份推导系统版本。

实际 Widget/Live Activity 的展示与输入按[专项验收](testing-specification.md#小组件与实时活动验收)记录，API 依据见[核验补充](official-platform-compatibility.md#c5-widget-与-live-activity-核验补充--2026-11-27)，逐条边界见 [C5](rules/C5.md)。文档和 preview 不等于真实 extension 或真机验证。
