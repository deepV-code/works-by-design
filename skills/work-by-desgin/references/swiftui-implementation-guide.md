# SwiftUI Implementation Guide

正文：[F1](rules/F1.md)、[F2](rules/F2.md)、[F3](rules/F3.md)、[F4](rules/F4.md)、[F5](rules/F5.md)、[E2](rules/E2.md)。系统映射详见 [16系统规范](design-system-specification.md)。

1. 读取xcodeproj/package、deployment target、现有tokens、assets、state/navigation与测试。保持宿主架构；示例不能成为整仓重构理由。
2. 按[状态所有权与异步生命周期](#状态所有权与异步生命周期)放置状态和任务，复用宿主已有数据层。测试夹具的时间和内容从测试入口注入。
3. 按[完整导航条件](navigation.md#顶层与局部路径)为实际需要的Tab保各自路径和上下文，不强制每Tab都有栈；NavigationStack 16+按宿主选择。深链先解析、验证存在性及授权；Sheet/Push依任务边界与完整条件选用，保标准退出与返回。
4. 使用语义颜色、Text Style、自然换行和baseline；大字号重排，不用固定文字高度或极低minimumScaleFactor救布局。Size Class结合实际宽度/字号，不按设备名拼UI。
5. 动画局部绑定真实状态，稳定ID；读取accessibilityReduceMotion并提供替代。该环境值只读，测试不要用.environment写入；可对动画策略注入测试配置，生产仍读取系统。
6. iOS26+自定义浮动控件可用glassEffect；旧版使用语义普通控件。编译SDK不支持symbol时还需条件编译/文件隔离；#available只解决runtime版本。
7. 真实构建后测试状态、navigation、themes、Dynamic Type和a11y；不以Swift语法通过声称视觉验收完成。

可运行例子在 assets/examples/DesignProbe/。它是独立夹具，显式launch arguments仅控制测试外观；迁移到生产时复用宿主theme与environment。复杂加载需真实service、取消与超时测试；fixture的状态picker不等于完整网络实现。

## 状态所有权与异步生命周期

由需要最长存活的读写范围确定所有权。局部交互用 `@State`，子视图通过 `@Binding` 编辑上级状态。宿主使用 `ObservableObject` 时，由拥有者的 `@StateObject` 稳定持有，子视图用 `@ObservedObject` 接收。采用 Observation 时，拥有者可用 `@State` 持有 `@Observable` 模型，确需绑定模型属性时用 `@Bindable`。环境用于真正共享的依赖与系统环境。混合迁移可保留不同功能单元的观察方式。

状态声明还需适配实际编译工具链。[Apple State 文档](https://developer.apple.com/documentation/swiftui/state)说明 Xcode 27 起使用 `State()` 宏，Xcode 26 及更早使用属性包装器；这是编译工具链差异，不能由部署目标推定。沿用宿主可构建的 `@State private var` 写法，初值为 `nil` 或枚举简写而需要类型上下文时，在属性上标注类型，例如 `@State private var selection: Item? = nil`。不要把包装器的泛型拼到宏属性上作为类型推断补救；旧工具链已成立的实现无需因此整体迁移。遇到宏插件启动或权限错误，分别保留环境诊断和可复现的源码诊断，不能凭沙箱失败猜改状态所有权或宣称已构建。按当前工具链验证修改后的实际工程，再交后续运行检查。

缓存、服务器事实和编辑草稿分别说明角色和提交路径。页面相关读取可通过 `.task(id:)` 绑定输入身份，退出或更换身份后取消过时尝试。取消是协作式的，更新前仍核对任务或请求身份，并区分取消、失败和有效旧值。需要在离开页面后持续的写入、上传或同步由适当的业务所有者管理。主线程 UI 状态遵循宿主隔离策略，耗时 I/O 和计算交给对应执行边界。具体版本及验证见 [F5](rules/F5.md) 与[平台核验](official-platform-compatibility.md#f-工程实现核验)。

## 信息组织与容器映射

按[内容与任务](layout-and-information-architecture.md#信息密度与内容组织决策)选择，不把视觉容器与 API 一一绑定：

| 需求 | 候选与采用边界 |
|---|---|
| 标准重复记录与管理 | `List`，需要分组时用 `Section`；输入/设置可用 `Form`。List 自带滚动和常见平台交互，不再无条件外包同向 ScrollView |
| 自定义内容流 | `ScrollView` + 普通 stack；需要时依据性能测量改用 `LazyVStack`。Lazy stack 不自带滚动，不是“条目多”就必须替换 List 的规则 |
| 二维排列 | `Grid` / `LazyVGrid`；按对齐需求、内容数量和性能选择，网格本身不提供滚动。需要标准集合交互时也可复用宿主 UICollectionView |
| 层级与就地披露 | `OutlineGroup` 用于层级数据，`DisclosureGroup` 用于有标签的展开/收起；默认展开与否按任务决定。常用操作不藏在明细里，状态所有权留在稳定模型/祖先 |
| 独立详情 | 宿主导航中使用 `NavigationLink` 等入口；`NavigationStack` 是 16+ 候选，不为引入披露而重建导航架构 |
| 精确多字段比较 | `Table` 等可选；iOS/iPadOS 16+，具体 initializer 另核版本。紧凑环境会收为首列，需合并必要字段、转为有标签的行或专用比较布局，实测目标设备/窗口 |
| 趋势与关系 | Swift Charts 16+ 或宿主已有方案；保留解释、无障碍与所需精确值，见[数据可视化](data-visualization.md) |
| 空间变化 | `ViewThatFits` 16+ 按候选顺序选择受限轴理想尺寸能放下的第一个；不自动优化密度或保证理解正确。提供完整语义的候选，检查压缩、截断及所有候选均不合适的情形 |

`DisclosureGroup` / `OutlineGroup` / lazy grids 是 14+，`Grid` 是 16+；旧部署目标复用宿主可用的列表、stack 或导航方案，具体调用以目标 SDK 为准。来源为 [Apple 容器选择](https://developer.apple.com/documentation/swiftui/picking-container-views-for-your-content)、[DisclosureGroup](https://developer.apple.com/documentation/swiftui/disclosuregroup)、[ViewThatFits](https://developer.apple.com/documentation/swiftui/viewthatfits) 与 [Table](https://developer.apple.com/documentation/swiftui/table)。

研究原文中的 GoalSummaryView / MetricsLayout 是固定样例，尚无本轮编译/运行证据；不是生产组件。落地时从同一数据源派生总数、完成、剩余和进度，区分未完成/缺失等状态，为完成状态提供明确的可访问描述，并验证横纵候选在真实字号、文本与容器中保留必要信息和操作；不能从 SF Symbol 名称或原生控件自动推定全部无障碍已通过。

## 卡片组合的实现边界

卡片的原型与变体先按[内容契约](component-contracts.md#卡片契约与变体)定义，再复用宿主 primitives。共享 Surface 不预设标题/图标/数字/按钮顺序；可让业务 View 组合原生控件，不为了六种原型创建六套必须存在的类或目录。`background` 不裁切超出内容，媒体是否 `clipShape` 依展示目的；容器形状传播另按[几何指导](design-tokens-specification.md#卡片几何与容器形状)，动作命中另按交互契约。

`AnyLayout`（iOS/iPadOS 16+）可在保留子视图状态的情况下改变布局类型，但不负责选择合适布局；输入、身份和状态来源仍须稳定。C4 的 AdaptiveCardPair 只依据辅助字号切换，没有测量可用宽度；普通字号也可能在窄窗口放不下，不能把“非辅助字号”当作横排许可。按实际内容/宽度/字号提供布局策略，`ViewThatFits` 可选择能放下的候选，关键状态最好由稳定祖先/模型持有并实测候选切换。

整卡导航且有独立动作时，使用不重叠的主导航区域与动作区域，避免用 Button/NavigationLink 包住按钮或让父级 tap 同时触发。按系统控件类型与实际容器检查动作、取消、禁用、焦点/VoiceOver 和命中；加 `contentShape` 不能修复相互冲突的动作语义。44pt 一般命中目标见[卡片交互指导](components-and-interactions.md#交互与状态)。

来源为 [AnyLayout](https://developer.apple.com/documentation/swiftui/anylayout) 和 [Composing custom layouts with SwiftUI](https://developer.apple.com/documentation/swiftui/composing-custom-layouts-with-swiftui)。研究中的 CardSurface / MetricCard / AdaptiveCardPair 是示意实现，本轮未将其编译、运行或转为通用生产组件；数值、媒体裁切、可访问语义及宽度策略仍需按宿主实现并验证。
