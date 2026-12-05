# G5 Quality Scorecard

比例只适用于列出的明确分母，不是全库运行覆盖率。

| Metric | Numerator / denominator | Method / evidence / limitation |
|---|---|---|
| 规则遵守率（定向检查） | 9/10 | 缺失≠零、路由存在/权限、独立Tab路径、恢复、状态控制、缺失单位、品牌主题、AX字号、材质边界9项有定向模型/UI/源码证据；contrast为FAIL。不是742条规则全覆盖 |
| 来源追溯完整率 | 797/797 SRC；742/742 canonical | validate_skill逐行、hash、双向引用、mapping；1483/1483非空物理行唯一归属 |
| 设计一致性 | 5/6 reviewed checks | 主线程主观审查：层级、语义颜色、卡片有目的、内容/功能层、字号可读5项可接受；滚动边缘contrast仍未关闭。仅所见截图，不代表产品审美普适评分 |
| 原生组件合理性 | 6/6 sampled roles | Button一次动作、Toggle持续状态、Picker选择、NavigationStack层级、Tab顶层、Sheet临时任务；代码/实际核心流程核对，主观任务匹配 |
| SwiftUI/UIKit工程质量 | 4/4 model；1/1 mounted bridge scenario | FinalTheme模型4项；FinalAuditFix品牌设置挂载UILabel；真实异步、完整UIKit应用和bridge AX5更新未覆盖 |
| 无障碍质量 | 2/3 automated categories of work | AX5/reduced-strategy与辅助语义可访问流程有测试；自动contrast audit FAIL；VoiceOver/Inspector/辅助输入完整矩阵NOT RUN，不给总体a11y通过率 |
| 视觉审查准确性 | N/A (0/0 annotated visual ground truth) | 无独立标注真值无法量化。独立静态审计3/3可观察源码问题经主线程确认，这不是视觉准确率 |
| Skill上下文效率 | 13/13 explicit routes；平均加载字节约占全文 11.8% | context-routing-metrics.json 按UTF-8 bytes可复算；不是实际模型token计数。独立评估曾较宽检索，不能声称其I/O最小化 |
| 负向设计决策通过率 | 11/11 | 独立代理产出真实设计决定，主线程按来源人工复核；runtime负向验证NOT RUN；角色分离不保证错误独立 |
| 测试可重复性 | 28/28 script；1/1 final pixel pair | 28项脚本含坏样本；最终截图1000500像素0差异；Xcode命令/模拟器ID/SDK/runtime/fixture保存。不是跨系统视觉稳定承诺 |

Native final unique cases：12/13 PASS，1/13 FAIL；最终两组实际执行18/19 PASS。仅在同一环境与明确fixture内解释。
