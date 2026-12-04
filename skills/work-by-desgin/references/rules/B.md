# B — 按需规则正文

已按用户完整研究 B（2026-11-27）补足职责、条件与例外。原始片段来自旧汇总，不代表完整研究正文；六种职责、注意力预算和建色流程属于研究方法。官方事实与项目默认分开，优先级以本轮明确裁决为准。

## COL-0001 — 颜色必须具有明确职责
Original IDs: B-01 | Source: SRC-000022
Priority: MUST | Original: [None]
Record type: Rule
Activation: rule
Status: ACTIVE
Condition authorities: references/rules/B.md#col-0001--颜色必须具有明确职责
Rule: 为人为定义的 UI 颜色说明基础环境、品牌、状态、类别、数据或交互职责，按任务创建需要的语义角色并映射宿主 Token。
Scope: iOS / iPadOS 色彩系统；仅在本条对象与触发条件下生效，复用宿主已批准约束。
Conditions: 创建或调整 UI 色彩系统时，先确认页面任务、已有品牌/Token 和实际使用角色。 类别着色调整前，先识别当前分组的阅读、查找或比较任务。
Exceptions: 六种职责不是六套独立色板或六层 Token 引用；不要求四种状态色、单一品牌锚点或为媒体每个像素建立 Token。 同一对象的相邻标记可比较减少重复；图表系列与图例、独立定位、类别与状态表达及无障碍多通道线索可保留，不限制每张卡的颜色数。 六职责也不是艺术表达的穷尽分类；叙事或艺术用途可以成立，不必伪装状态含义。
N/A: 不涉及该颜色职责或输出能力时说明原因；未执行的色域、环境或运行检查保留 NOT RUN。
Evidence: PROJECT_DECISION, USER_RESEARCH, ENGINEERING_RECOMMENDATION
Verification: 审查颜色角色与组件使用关系；简单阅读页不会被迫生成全部类别/图表色，混合页面仍共享语义。 对照减少一处类别标记后的正文阅读和类别识别；提高鲜明度后重新检查主次与状态区分。
Related: DES-0010, DES-0011, COL-0012


方法：见[共享工艺](../design-craft.md#色彩创作与动态主题)；平台/API 条件仍由本主题和兼容性资料承载。

## COL-0002 — 类别色与状态色分离
Original IDs: B-02 | Source: SRC-000023
Priority: MUST | Original: [None]
Record type: Rule
Activation: rule
Status: ACTIVE
Condition authorities: references/rules/B.md#col-0002--类别色与状态色分离
Rule: 分别管理类别身份与状态含义，状态变化不随意抹去类别识别；通过状态标签、标记或专属角色表达当前情况。
Scope: iOS / iPadOS 色彩系统；仅在本条对象与触发条件下生效，复用宿主已批准约束。
Conditions: 同一类别在不同状态、主题或页面中出现时，保持其身份可追踪。
Exceptions: 颜色角色可共用色值；组件背景或边框可因警示改变，但类别身份仍须可理解。用户明确的业务语义调整应有一致映射。
N/A: 不涉及该颜色职责或输出能力时说明原因；未执行的色域、环境或运行检查保留 NOT RUN。
Evidence: PROJECT_DECISION, USER_RESEARCH, ENGINEERING_RECOMMENDATION
Verification: 对正常/异常、选中/未选中及浅深外观检查类别与状态；不为满足“分离”强制采用不同 HEX。
Related: DES-0011, DES-0016

## COL-0003 — 优先使用感知均匀的色彩方法
Original IDs: B-03 | Source: SRC-000024
Priority: SHOULD | Original: [None]
Record type: Rule
Activation: rule
Status: ACTIVE
Condition authorities: references/rules/B.md#col-0003--优先使用感知均匀的色彩方法
Rule: 需要生成或调整色阶时，可采用 OKLCH 等感知方法辅助控制明度、色度与色相；转换到目标色域后再验证最终输出。
Scope: iOS / iPadOS 色彩系统；仅在本条对象与触发条件下生效，复用宿主已批准约束。
Conditions: 任务涉及新色阶、跨色相协调或色域输出时，先定实际角色和前景配对，再明确计算模型、目标空间和输出环境。
Exceptions: OKLCH 是可选工具，不是 Apple 强制或 SwiftUI 通用原生参数；已验证色板无需重建。Chroma 不等同 HSL Saturation，感知 L 不是 WCAG 相对亮度，也不保证对比度通过。
N/A: 不涉及该颜色职责或输出能力时说明原因；未执行的色域、环境或运行检查保留 NOT RUN。
Evidence: PROJECT_DECISION, USER_RESEARCH, ENGINEERING_RECOMMENDATION, PRIMARY_TECHNICAL_SOURCE
Verification: 依次核对角色所需范围、计算、目标色域映射、导出与实际组件；记录输入/输出空间和方法。检查色域内外，不静默裁切后宣称一致，不用 OKLCH L 差代替对比计算。
Related: COL-0008, COL-0011


方法：见[共享工艺](../design-craft.md#色彩创作与动态主题)；平台/API 条件仍由本主题和兼容性资料承载。

## COL-0004 — 不使用固定色彩面积比例
Original IDs: B-04 | Source: SRC-000025
Priority: SHOULD | Original: [None]
Record type: Rule
Activation: rule
Status: ACTIVE
Condition authorities: references/rules/B.md#col-0004--不使用固定色彩面积比例
Rule: 按重要性、位置、面积、对比、饱和度、频率与动态共同分配注意力，不把固定颜色比例当作合格公式。
Scope: iOS / iPadOS 色彩系统；仅在本条对象与触发条件下生效，复用宿主已批准约束。
Conditions: 决定页面颜色的分布与视觉主次时，说明核心信息、行动与次要识别的相对权重。
Exceptions: 面积比例可作为经说明的草图实验或用户明确要求；不是 Apple 规范或通用验收阈值。“注意力预算”是定性方法，未实测不生成精确注意力分数。
N/A: 不涉及该颜色职责或输出能力时说明原因；未执行的色域、环境或运行检查保留 NOT RUN。
Evidence: PROJECT_DECISION, USER_RESEARCH, ENGINEERING_RECOMMENDATION
Verification: 审查核心内容和操作的可发现性；高饱和度内容可保留，不为凑百分比删除必要信息或一律降饱和度。
Related: DES-0012, DES-0013

## COL-0005 — 按任务选择配色起点并建立环境关系
Original IDs: B-05 | Source: SRC-000026
Priority: SHOULD | Original: [None]
Record type: Rule
Activation: rule
Status: ACTIVE
Condition authorities: references/rules/B.md#col-0005--按任务选择配色起点并建立环境关系
Rule: 构造新方案时先检查背景、表面与文字的关系，再与品牌及其他角色共同迭代，建立足够对比和符合产品气质的环境。
Scope: iOS / iPadOS 色彩系统；仅在本条对象与触发条件下生效，复用宿主已批准约束。
Conditions: 新建或开放调整色彩系统时，可从中性关系、已有品牌、内容素材、语义或环境出发，用实际页面共同迭代背景、表面与文字。
Exceptions: 已有品牌、主题与成熟系统优先复用，允许品牌作为固定锚点；不是强制推翻现有工作或每页重新选色。冷暖色的情绪联想是待验证假设。 已授权开放范围可探索带色或强表现候选；采用仍遵守当前功能页默认及其产品理由/范围条件，探索前不要求先批准结果。
N/A: 不涉及该颜色职责或输出能力时说明原因；未执行的色域、环境或运行检查保留 NOT RUN。
Evidence: PROJECT_DECISION, USER_RESEARCH, ENGINEERING_RECOMMENDATION
Verification: 检查正文与表面层级，以及带色相中性色的可读性；局部修改没有无关地重做品牌、基础色或其他页面。
Related: DES-0010, COL-0008, COL-0012


方法：见[共享工艺](../design-craft.md#色彩创作与动态主题)；平台/API 条件仍由本主题和兼容性资料承载。

## COL-0006 — 颜色必须符合数据类型
Original IDs: B-06 | Source: SRC-000027
Priority: MUST | Original: [None]
Record type: Rule
Activation: rule
Status: ACTIVE
Condition authorities: references/rules/B.md#col-0006--颜色必须符合数据类型
Rule: 颜色承担数据编码时使配色关系匹配无序类别、有序量、有意义基准的双向偏差或其他实际数据关系，并提供图例和必要的冗余线索。
Scope: iOS / iPadOS 色彩系统；仅在本条对象与触发条件下生效，复用宿主已批准约束。
Conditions: 先确定由颜色编码的变量及其尺度；不能只根据“健康趋势”等页面名称选择色板。
Exceptions: 三类色板不是穷尽分类；单色折线可由位置编码数值。发散基准不必是零、两端范围不必对称；缺失可留空或使用标记/文字，不强制统一灰色。
N/A: 不涉及该颜色职责或输出能力时说明原因；未执行的色域、环境或运行检查保留 NOT RUN。
Evidence: PROJECT_DECISION, USER_RESEARCH, ENGINEERING_RECOMMENDATION, PRIMARY_TECHNICAL_SOURCE
Verification: 检查分类没有虚假大小暗示、顺序可理解、发散基准有意义，缺失不等于零；色觉条件下关键系列仍可分辨。
Related: VIS-0012, DES-0014, COL-0009

## COL-0007 — 深色模式复核并按需适配色阶
Original IDs: B-07 | Source: SRC-000028
Priority: MUST | Original: [None]
Record type: Rule
Activation: rule
Status: ACTIVE
Condition authorities: references/rules/B.md#col-0007--深色模式复核并按需适配色阶
Rule: 深色模式重新检查语义身份、前景/背景对比与空间层级，再按需要调整明度、色度、色相或配对；保持系统动态解析。
Scope: iOS / iPadOS 色彩系统；仅在本条对象与触发条件下生效，复用宿主已批准约束。
Conditions: 新增或修改颜色/主题时，在所支持外观和对比设置中复核相同角色。
Exceptions: 复核合格可保留原值或系统动态颜色，不要求重建色板、全部变亮或简单反相。base/elevated 是系统界面层级，不等于每个嵌套卡片必须再提亮一档。
N/A: 不涉及该颜色职责或输出能力时说明原因；未执行的色域、环境或运行检查保留 NOT RUN。
Evidence: PROJECT_DECISION, USER_RESEARCH, ENGINEERING_RECOMMENDATION, OFFICIAL_GUIDANCE
Verification: 检查主题切换、base/elevated 及实际表面上下文；共享语义仍正确，未因固定 RGB/CGColor 缓存丢失动态变化。
Related: ENG-0011, ENG-0013, ENG-0015, DES-0007, COL-0012

## COL-0008 — 颜色必须通过对比度验收
Original IDs: B-08 | Source: SRC-000029
Priority: MUST | Original: [None]
Record type: Rule
Activation: rule
Status: ACTIVE
Condition authorities: references/rules/B.md#col-0008--颜色必须通过对比度验收
Rule: 为真实使用的文字、图标/控件和数据图形配对进行适用的对比度验收，记录规范口径、实际背景、状态、外观和结果。
Scope: iOS / iPadOS 色彩系统；仅在本条对象与触发条件下生效，复用宿主已批准约束。
Conditions: 颜色承担阅读、交互辨识或重要数据表达时，按用途检查最终合成结果；跨浅深与增强对比等适用设置。
Exceptions: Apple Inspector 参考与严格 WCAG 文本/非文字条件分开；不得仅凭任意字号粗体按 3:1 宣称 WCAG AA。禁用、装饰等按适用条款处理；工具不支持的合成/P3 输入保留待验证。
N/A: 不涉及该颜色职责或输出能力时说明原因；未执行的色域、环境或运行检查保留 NOT RUN。
Evidence: PROJECT_DECISION, USER_RESEARCH, ENGINEERING_RECOMMENDATION, OFFICIAL_GUIDANCE
Verification: 按 accessibility-specification 的口径审查实际配对和必要渲染；数值不舍入后判通过，结构校验与单对颜色通过不等于整套系统合格。
Related: QG-0019, COL-0009, COL-0011

## COL-0009 — 禁止仅通过颜色传达重要信息
Original IDs: B-09 | Source: SRC-000030
Priority: MUST | Original: [None]
Record type: Rule
Activation: rule
Status: ACTIVE
Condition authorities: references/rules/B.md#col-0009--禁止仅通过颜色传达重要信息
Rule: 禁止只用颜色表达重要类别、状态、选择、交互或数据差异；提供文字、形状、图标、位置等有效替代线索和必要的可访问信息。
Scope: iOS / iPadOS 色彩系统；仅在本条对象与触发条件下生效，复用宿主已批准约束。
Conditions: 信息需要被识别、操作或理解时，检查去掉色相差异后含义是否仍清楚。
Exceptions: 纯装饰颜色无需逐项增加标签；不必同时堆叠全部替代编码。色觉模拟和灰度检查辅助判断，不能替代真实可用性及辅助技术检查。
N/A: 不涉及该颜色职责或输出能力时说明原因；未执行的色域、环境或运行检查保留 NOT RUN。
Evidence: PROJECT_DECISION, USER_RESEARCH, ENGINEERING_RECOMMENDATION, OFFICIAL_GUIDANCE
Verification: 在适用色觉/灰度条件和辅助技术下检查关键状态、图例和操作；未执行的检查不计通过。
Related: DES-0016, VIS-0012, VIS-0060

## COL-0010 — 考虑文化和本地化
Original IDs: B-10 | Source: SRC-000031
Priority: SHOULD | Original: [None]
Record type: Rule
Activation: rule
Status: ACTIVE
Condition authorities: references/rules/B.md#col-0010--考虑文化和本地化
Rule: 按业务领域、目标地区、用户惯例和本地化场景定义颜色含义，并用文字或标记保持状态明确。
Scope: iOS / iPadOS 色彩系统；仅在本条对象与触发条件下生效，复用宿主已批准约束。
Conditions: 上涨/下跌、警告、类别等含义可能受文化与领域影响时，核验真实目标用户与宿主约定。
Exceptions: 红色并非总是负面、绿色并非总是正面；也不能只凭界面语言自动交换颜色。通用的冷暖色心理联想不作为普遍事实。
N/A: 不涉及该颜色职责或输出能力时说明原因；未执行的色域、环境或运行检查保留 NOT RUN。
Evidence: PROJECT_DECISION, USER_RESEARCH, ENGINEERING_RECOMMENDATION, OFFICIAL_GUIDANCE
Verification: 检查相同业务含义在目标地区的文案、颜色与图例一致；切语言不会无依据改写数据或状态语义。
Related: DES-0011, COL-0009

## COL-0011 — 合理管理色彩空间
Original IDs: B-11 | Source: SRC-000032
Priority: SHOULD | Original: [None]
Record type: Rule
Activation: rule
Status: ACTIVE
Condition authorities: references/rules/B.md#col-0011--合理管理色彩空间
Rule: 明确颜色数据所属空间与资源 profile，按内容、宿主和输出选择 sRGB/Display P3，并对必要的转换、回退与实际显示进行验证。
Scope: iOS / iPadOS 色彩系统；仅在本条对象与触发条件下生效，复用宿主已批准约束。
Conditions: 导入、生成、导出或跨工具传递颜色和媒体时，确认数值的颜色空间以及目标输出能力。
Exceptions: P3 并非质量等级，纯 sRGB 任务不强制生成 P3。普通 HEX 不能独自表达 P3；不能只改标签而不转换数字。未测试的 P3/显示环境不冒充已覆盖。
N/A: 不涉及该颜色职责或输出能力时说明原因；未执行的色域、环境或运行检查保留 NOT RUN。
Evidence: PROJECT_DECISION, USER_RESEARCH, ENGINEERING_RECOMMENDATION, OFFICIAL_GUIDANCE
Verification: 检查资源 profile、转换/色域映射、适用的 sRGB 回退和渐变；无法实测时记录限制，不用 sRGB 计算器直接给 P3 配对出具通过结论。
Related: COL-0003, COL-0008

## COL-0012 — 优先使用语义 Token
Original IDs: B-12 | Source: SRC-000033
Priority: SHOULD | Original: [None]
Record type: Rule
Activation: rule
Status: ACTIVE
Condition authorities: references/rules/B.md#col-0012--优先使用语义-token
Rule: 复用宿主的语义接口，将颜色资产或系统动态色映射到稳定角色，再供组件与页面使用；避免把随意 HEX 散落到视图。
Scope: iOS / iPadOS 色彩系统；仅在本条对象与触发条件下生效，复用宿主已批准约束。
Conditions: 维护系统颜色、品牌、类别、状态及组件变体时，保持来源单一与动态解析。
Exceptions: 无需强制新增 enum AppColor、全套资源、固定名称或 Figma 导出。Color.primary 等可直接复用；Color.red/blue 本身可随上下文变化，但没有自动赋予业务错误/成功语义。
N/A: 不涉及该颜色职责或输出能力时说明原因；未执行的色域、环境或运行检查保留 NOT RUN。
Evidence: PROJECT_DECISION, USER_RESEARCH, ENGINEERING_RECOMMENDATION, OFFICIAL_GUIDANCE
Verification: 检查资源 bundle、系统设置变化、别名来源与实际配对；结构验证不会被误当作色彩验收，未连接工具不声称已同步 Figma Variables。
Related: DES-0006, ENG-0001, ENG-0002, ENG-0004, ENG-0005, COL-0001, COL-0007

