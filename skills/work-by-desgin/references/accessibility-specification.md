# Accessibility Specification

正文：[E8](rules/E8.md)、[D1](rules/D1.md)、[D2](rules/D2.md)、[D3](rules/D3.md)、[E5](rules/E5.md)、[E6](rules/E6.md)。APL-A11Y为官方建议证据。

| Area | Implementation | Acceptance |
|---|---|---|
| VoiceOver | label/value/traits/action；组合展示文本但保留次级操作独立元素 | 核心流程可完成；无重复/缺失/错误朗读；自动审查不替代实际朗读 |
| Dynamic Type | 语义Text Style、UIFontMetrics、自然换行和reflow | 按支持范围与改动检查默认、较大及相关最大辅助字号；关键值可理解、详情与操作可达，允许重排滚动 |
| Contrast | 语义主题、实际合成背景测量；透明/图片背景取最不利情况 | light/dark、Increase Contrast；按下文明确的口径、文字/非文字职责与实际使用配对验收 |
| Reduced settings | Reduce Motion、Reduce Transparency分别读取；触觉设置独立 | 切换后状态与操作依然明确；不靠颜色或动画独传信息 |
| Hit/focus | 原生Button/Toggle/NavigationLink与合适hit region | 测量触控区域、焦点可见/顺序、键盘和指针流程；不要把图标像素当触控尺寸 |
| Locale/RTL | 语义方向、系统字体fallback、完整label | 按支持语言/地区检查长文本、实际混排、适用RTL及日期金额单位；不盲目镜像Logo |
| Charts | 按任务提供摘要、单位、周期及可操作的数据访问；列表/表格是可选路径 | 缺失/零/预测可区分，核心值不只靠手势；按[图表完整条件](data-visualization.md#图表决策工作法)选择实际表达 |

XCUITest performAccessibilityAudit 17+可识别部分contrast/hit/trait问题；Accessibility Inspector是另一工具；人工VoiceOver核心流程、真机触觉/输入和视觉评估分开记录。任何未执行项记NOT RUN而非PASS。

## 颜色对比度的验收口径

先记录采用的规范、工具和适用对象，避免将不同口径写成同一标准：

- **Apple 工具指导**：当前 [HIG Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility) 的 Inspector 参考表列出不超过 17 pt 的普通文字 4.5:1、18 pt 的文字及粗体 3:1。它是 Apple 工具的指导表，不能据此宣称任意字号粗体均满足严格 WCAG AA。
- **WCAG 2.2 文本 AA**：通常为 4.5:1；大文本为 3:1，大文本定义包含至少 18 CSS pt，或至少 14 CSS pt 且粗体等条件。CSS pt 与原生界面的点数应按采用的测试方法说明映射，不能仅凭 `.bold()` 或截图像素降档。[SC 1.4.3](https://www.w3.org/TR/WCAG22/#contrast-minimum)
- **项目默认**：有信息作用的文本先按至少 4.5:1 检查；仅在采用的标准与实际排版条件支持时记录 3:1 的依据。此默认是保守工程选择，不冒称 Apple 强制。禁用、纯装饰、Logo 等按相应条款处理，不能把正常操作或重要提示标成装饰来豁免。
- **非文字对象**：识别控件/状态所必要的视觉信息与重要图形，按适用的 [SC 1.4.11](https://www.w3.org/TR/WCAG22/#non-text-contrast) 检查相邻颜色通常至少 3:1，并考虑条款例外；不是所有边框或装饰都必须达到文本门槛。

建立“前景 Token → 背景/表面 → 用途与状态 → 外观 → 阈值/依据 → 结果”的使用配对记录。检查实际需要的正文、次级文字、按钮标题、图标、选中/聚焦、警示及图例；不把任意色板两两组合当作全部实际用途，也不凭一组正文配对通过宣称整套色彩系统合格。

对已解析的、不透明 sRGB 配对，可运行：

```sh
python3 scripts/check_contrast.py '#687386' '#F6F7FA' --minimum 4.5
```

工具使用线性化 sRGB 的相对亮度及 `(L亮 + 0.05) / (L暗 + 0.05)`，以未舍入的结果判定；默认阈值 4.5，退出码 0=配对通过、1=配对不通过、2=输入不支持/无效。它不读取字体、不自动选择规范，也不直接计算透明、玻璃、渐变、图片、P3、HDR 或未解析动态颜色。遇到这些情况应取得有明确颜色管理的最终合成值并检查最不利背景，或使用适合的原生工具；不能用重标色域或忽略 alpha 的办法制造 PASS。

数值检查外，复核灰度、适用的色觉模拟、系统增强对比/减少透明度及关键标签；真机的亮度、环境光与显示设置按条件实测。模拟不能替代全部用户体验验证，未做的矩阵明确保留 NOT RUN。
