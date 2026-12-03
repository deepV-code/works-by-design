# responsive-and-platform-compatibility

内容、可用空间、字号和输入环境共同驱动重排。Size Class是信号，不等于具体设备。新API同时检查编译SDK与runtime版本；[官方证据](official-platform-compatibility.md) 记录核验日期。

在实际容器提议尺寸、内容理想尺寸及字号下选择可读结构，不能仅凭 regular 强制双列，或凭 compact 判定所有子区域都用单列。可按宿主采用 ViewThatFits、布局组合、Auto Layout 或集合视图等；候选布局需保留任务必要的内容/行动，不能用自动“能放下”掩盖裁切或信息丢失。ViewThatFits 选择的是给定顺序中理想尺寸能适配受限轴的第一个候选，不自动发现最佳信息结构。[Apple API](https://developer.apple.com/documentation/swiftui/viewthatfits)

动态字体与窗口变化可以改变列数、间距、换行和滚动，尽量保留内容身份、选择与导航上下文。固定坐标可适用于图表、画布和有明确坐标语义的对象；一般内容流优先关系布局，避免依赖 UIScreen 或设备名称。边距、对齐与可读宽度共同决定可用内容区域；背景可有意延伸到安全区之外，关键内容和操作仍需保护。布局选择见[空间构图](layout-and-information-architecture.md#空间构图与间距决策)。

规范正文按需加载：[F3](rules/F3.md)、[F4](rules/F4.md)、[E2](rules/E2.md)。

工程映射见 [系统规范](design-system-specification.md)，证据分类与偏离依据见 [权威矩阵](rule-authority-matrix.md)。原规则的 MUST 有明确范围；接口示例不扩大规则作用域。
