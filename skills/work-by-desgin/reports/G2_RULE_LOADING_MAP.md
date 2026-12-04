# 任务加载矩阵

- design-principles.md: A；全部ID在rule-index反查。
- visual-language-and-materials.md: A, E7, D4；全部ID在rule-index反查。
- color-system.md: A（页面策略）、B, F1, F3；全部ID在rule-index反查。
- layout-and-information-architecture.md: C1, C2, C3, F4；全部ID在rule-index反查。
- typography.md: D1, F3；全部ID在rule-index反查。
- icons-and-graphics.md: D2, D3, D4；全部ID在rule-index反查。
- components-and-interactions.md: C4, E1, E2, E3, E7, F2, F5；全部ID在rule-index反查。
- motion-and-feedback.md: E5, E6；全部ID在rule-index反查。
- accessibility.md: A, D1, E8；全部ID在rule-index反查。
- widgets-and-live-activities.md: C5；全部ID在rule-index反查。
- data-visualization.md: A（证据前提与页面策略）、C6, E4；全部ID在rule-index反查。
- swiftui-engineering.md: F1, F2, F3, F4, F5；全部ID在rule-index反查。
- uikit-and-hybrid-engineering.md: F2, F3, F4, F5；全部ID在rule-index反查。
- design-tokens-and-components.md: F1, F2, F6；全部ID在rule-index反查。
- responsive-and-platform-compatibility.md: F3, F4, E2；全部ID在rule-index反查。
- testing-and-quality-gates.md: F7, F8, E8；全部ID在rule-index反查。

主入口与权威矩阵为共用；按任务只读匹配摘要及其主题原文。多域任务组合加载；审计需实际代码和截图，不默认读全库。

2026-11-27 A1.2 修订：design 模式先加载页面策略及 A；dashboard/chart/brand 路由包含 A。新版策略见 design-principles.md；CLI 路由按显式类别加载，不宣称自动内容识别。

2026-11-27 B 修订：color-system.md 提供按任务建色流程；accessibility-specification.md 定义文字/非文字口径与 check_contrast.py 的限制；chart 路由增加 B 与色彩系统。Token Schema 和配对对比计算分别验收。

2026-11-27 C1 修订：hierarchy 路由到 layout-and-information-architecture.md、testing-specification.md 与 C1/C2/C3；dynamic-type 增加 C1。十四种路由按显式任务选择，五种视觉方法按问题按需运行。

2026-11-27 C2 修订：spatial 到达空间构图/语义间距/响应式，widget 到达 C2/C5 与系统边距依据；responsive 加载空间上下文。当前十六种显式路由，原生构图未由路由测试证明。

- C3 补充：density → layout-and-information-architecture.md + testing-specification.md + rules/C3.md；card/chart 路由同步到达信息组织决策。共 17 个显式类别；不自动推断任务或强制每次加载全部布局专题。

2026-11-27 C5：widget既有路径继续到达系统指导与C5；新增live-activity显式路径到达同一系统指导、平台证据与C5。当前18类别，App内网格与extension按对象选规则；引用可达不证明系统运行。
