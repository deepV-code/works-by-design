# A — 按需规则正文

A-01～A-09 的原摘要保留在源片段；其中原生选择、色彩、品牌、共享系统和动效概括已按 M/N/T 的局部裁决补足当前条件，层与材质的跨主题复核仍待完成。A-10～A-19 已按用户补充研究 A1.2（2026-11-27）补足判断条件。三类表达策略及案例规律属于研究归纳；未将 Health/Games 的特定布局或配色认定为 Apple 官方要求。旧汇总源片段不代表完整研究正文。

## DES-0001 — 通用交互优先采用原生组件
Original IDs: A-01 | Source: SRC-000003
Priority: MUST | Original: ['必须']
Record type: Rule
Activation: usage
Status: ACTIVE
Condition authorities: references/rules/F2.md#eng-0006--原生组件优先
Rule: 选择常规 iOS/iPadOS 组件时，沿原生选型完整条件比较任务能力与定制价值。
Scope: iOS / iPadOS 设计决策；以项目最低系统版本和规则对象为边界。
Conditions: 本入口涉及当前对象/活动时，读取所列完整条件并核其范围；本地使用说明只承担当前职责。
Exceptions: 专用任务、品牌与必要访问能力的例外沿完整条件，不要求全部控件同外观。
N/A: 项目不存在该对象/能力，或原文触发条件不成立时，记 N/A 并写明证据；N/A 不算 PASS。
Verification: 核对当前对象的实际结果与完整条件的适用证据，保留未验；入口引用本身不证明通过。
Evidence: PROJECT_DECISION
Related: ENG-0006

- [完整条件](../rules/F2.md#eng-0006--原生组件优先)

### 旧汇总源片段 — SRC-000003 / L3–L3
```text
A-01	通用交互优先采用原生组件	必须
```

## DES-0002 — 明确区分 UI Layer 与 Content Layer
Original IDs: A-02 | Source: SRC-000004
Priority: MUST | Original: ['必须']
Record type: Rule
Activation: usage
Status: ACTIVE
Condition authorities: references/rules/E7.md#mat-0001--必须明确区分内容层与功能交互层
Rule: 页面同时出现内容、承载表面与控件时，用完整职责条件确定其身份。
Scope: iOS / iPadOS 设计决策；以项目最低系统版本和规则对象为边界。
Conditions: 本入口涉及当前对象/活动时，读取所列完整条件并核其范围；本地使用说明只承担当前职责。
Exceptions: 内容可点击仍不自动变功能层，也不要求两套工程树。
N/A: 项目不存在该对象/能力，或原文触发条件不成立时，记 N/A 并写明证据；N/A 不算 PASS。
Verification: 核对当前对象的实际结果与完整条件的适用证据，保留未验；入口引用本身不证明通过。
Evidence: PROJECT_DECISION
Related: 

- [完整条件](../rules/E7.md#mat-0001--必须明确区分内容层与功能交互层)

### 旧汇总源片段 — SRC-000004 / L4–L4
```text
A-02	明确区分 UI Layer 与 Content Layer	必须
```

## DES-0003 — Liquid Glass 主要用于导航和交互层
Original IDs: A-03 | Source: SRC-000005
Priority: MUST | Original: ['必须']
Record type: Rule
Activation: usage
Status: ACTIVE
Condition authorities: references/rules/E7.md#mat-0002--liquid-glass-优先用于导航和交互控件; references/rules/E7.md#mat-0003--普通内容区域不得机械使用-liquid-glass
Rule: 选择原生 Liquid Glass 时读功能层完整条件，并读普通内容及 transient 控件例外。
Scope: iOS / iPadOS 设计决策；以项目最低系统版本和规则对象为边界。
Conditions: 本入口涉及当前对象/活动时，读取所列完整条件并核其范围；本地使用说明只承担当前职责。
Exceptions: 玻璃选择不扩成所有可点击内容整体玻璃化，也不外推其他平台。
N/A: 项目不存在该对象/能力，或原文触发条件不成立时，记 N/A 并写明证据；N/A 不算 PASS。
Verification: 核对当前对象的实际结果与完整条件的适用证据，保留未验；入口引用本身不证明通过。
Evidence: PROJECT_DECISION
Related: 

- [完整条件](../rules/E7.md#mat-0002--liquid-glass-优先用于导航和交互控件)
- [完整条件](../rules/E7.md#mat-0003--普通内容区域不得机械使用-liquid-glass)

### 旧汇总源片段 — SRC-000005 / L5–L5
```text
A-03	Liquid Glass 主要用于导航和交互层	必须
```

## DES-0004 — 颜色必须具有明确的表达目的
Original IDs: A-04 | Source: SRC-000006
Priority: MUST | Original: ['必须']
Record type: Rule
Activation: usage
Status: ACTIVE
Condition authorities: references/rules/B.md#col-0001--颜色必须具有明确职责
Rule: 创建或调整颜色时，明确本轮表达职责、真实内容与采用范围，沿色彩角色完整条件选择。
Scope: iOS / iPadOS 设计决策；以项目最低系统版本和规则对象为边界。
Conditions: 本入口涉及当前对象/活动时，读取所列完整条件并核其范围；本地使用说明只承担当前职责。
Exceptions: 保艺术目的、媒体原色与已采用环境默认的范围，不设色数配额。
N/A: 项目不存在该对象/能力，或原文触发条件不成立时，记 N/A 并写明证据；N/A 不算 PASS。
Verification: 核对当前对象的实际结果与完整条件的适用证据，保留未验；入口引用本身不证明通过。
Evidence: PROJECT_DECISION
Related: COL-0001, COL-0005, COL-0008

- [完整条件](../rules/B.md#col-0001--颜色必须具有明确职责)

### 旧汇总源片段 — SRC-000006 / L6–L6
```text
A-04	颜色必须具有明确的表达目的	必须
```

## DES-0005 — 品牌个性优先在内容和核心功能中表达
Original IDs: A-05 | Source: SRC-000007
Priority: MUST | Original: ['必须']
Record type: Rule
Activation: rule
Status: ACTIVE
Condition authorities: references/rules/A.md#des-0005--品牌个性优先在内容和核心功能中表达
Rule: 品牌个性优先结合内容、核心功能和关键时刻表达，再按任务选择适合的控件、导航与环境表现。
Scope: iOS / iPadOS 设计决策；以项目最低系统版本和规则对象为边界。
Conditions: 建立或调整 iOS / iPadOS 的视觉方向时，核对产品特有内容和已采用品牌，再判断表达位置。
Exceptions: 优先不是禁止定制导航或控件；定制应有产品理由且保持目的地、操作预期和访问能力。局部修复继承方向，不强制重新做品牌。
N/A: 项目不存在该对象/能力，或原文触发条件不成立时，记 N/A 并写明证据；N/A 不算 PASS。
Verification: 用代表任务检查品牌是否与内容和功能协同；控件或导航的定制另验实际行为，不用统一装饰替代产品差异。
Evidence: PROJECT_DECISION
Related: DES-0001, DES-0019

方法：见[共享工艺](../design-craft.md#艺术指导与表现机会)；平台/API 条件仍由本主题和兼容性资料承载。

### 旧汇总源片段 — SRC-000007 / L7–L7
```text
A-05	品牌个性优先在内容和核心功能中表达	必须
```

## DES-0006 — 统一几何、排版和设计 Token
Original IDs: A-06 | Source: SRC-000008
Priority: MUST | Original: ['必须']
Record type: Rule
Activation: rule
Status: ACTIVE
Condition authorities: references/rules/A.md#des-0006--统一几何排版和设计-token
Rule: 在共享职责成立时统一几何、排版和设计 Token，保留情境、页面与独特内容所需的差异。
Scope: iOS / iPadOS 设计决策；以项目最低系统版本和规则对象为边界。
Conditions: 相同语义或组件需要跨状态、页面或环境复用时，先核对它们是否承担同一职责及已有宿主约定。
Exceptions: 一致不等于所有页面同构或所有元素同参数；不同任务、媒体和艺术片段可以局部拥有。代表用途未成立前不提前抽象成全局系统。
N/A: 项目不存在该对象/能力，或原文触发条件不成立时，记 N/A 并写明证据；N/A 不算 PASS。
Verification: 检查相同职责是否沿用共同关系，合理差异是否有上下文；改变共享决定时复验消费者，避免局部特例静默改变全局。
Evidence: PROJECT_DECISION
Related: ENG-0005, ENG-0010

方法：见[共享工艺](../design-craft.md#艺术指导与表现机会)；平台/API 条件仍由本主题和兼容性资料承载。

### 旧汇总源片段 — SRC-000008 / L8–L8
```text
A-06	统一几何、排版和设计 Token	必须
```

## DES-0007 — 适配深色模式与无障碍设置
Original IDs: A-07 | Source: SRC-000009
Priority: MUST | Original: ['必须']
Record type: Rule
Activation: rule
Status: ACTIVE
Condition authorities: references/rules/A.md#des-0007--适配深色模式与无障碍设置
Scope: iOS / iPadOS 设计决策；以项目最低系统版本和规则对象为边界。
Conditions: 当任务涉及本规则命名的对象或行为时，先结合原文限制判断适用性。
Exceptions: 无额外推定例外；保留原文的“优先”“根据场景”等限定。平台不支持时记录 fallback；必要无障碍或安全约束经权威矩阵处理。
N/A: 项目不存在该对象/能力，或原文触发条件不成立时，记 N/A 并写明证据；N/A 不算 PASS。
Evidence: PROJECT_DECISION
Verification: 审查适配深色模式与无障碍设置对应设计/代码与实际渲染；记录环境、证据、结果及偏离理由。静态脚本只验证可判定部分。
Related: 

A-07	适配深色模式与无障碍设置	必须

### 旧汇总源片段 — SRC-000009 / L9–L9
```text
A-07	适配深色模式与无障碍设置	必须
```

## DES-0008 — 动效具有明确的体验或表达职责
Original IDs: A-08 | Source: SRC-000010
Priority: SHOULD | Original: ['推荐']
Record type: Rule
Activation: usage
Status: ACTIVE
Condition authorities: references/rules/E5.md#mot-0001--每个动效必须具有明确的体验或表达职责
Rule: 添加或调整动效时，沿动效职责与真实事件条件选择静态、原生或有理由的定制。
Scope: iOS / iPadOS 设计决策；以项目最低系统版本和规则对象为边界。
Conditions: 本入口涉及当前对象/活动时，读取所列完整条件并核其范围；本地使用说明只承担当前职责。
Exceptions: 本入口保原 SHOULD；艺术节奏不自动受高频操作时长约束，状态仍真实可达。
N/A: 项目不存在该对象/能力，或原文触发条件不成立时，记 N/A 并写明证据；N/A 不算 PASS。
Verification: 核对当前对象的实际结果与完整条件的适用证据，保留未验；入口引用本身不证明通过。
Evidence: PROJECT_DECISION
Related: MOT-0001, MOT-0007, MOT-0020, MOT-0031

- [完整条件](../rules/E5.md#mot-0001--每个动效必须具有明确的体验或表达职责)

### 旧汇总源片段 — SRC-000010 / L10–L10
```text
A-08	动效服务于反馈、层级和连续性	推荐
```

## DES-0009 — 设计必须适应不同屏幕和使用环境
Original IDs: A-09 | Source: SRC-000011
Priority: MUST | Original: ['必须']
Record type: Rule
Activation: rule
Status: ACTIVE
Condition authorities: references/rules/A.md#des-0009--设计必须适应不同屏幕和使用环境
Scope: iOS / iPadOS 设计决策；以项目最低系统版本和规则对象为边界。
Conditions: 当任务涉及本规则命名的对象或行为时，先结合原文限制判断适用性。
Exceptions: 无额外推定例外；保留原文的“优先”“根据场景”等限定。平台不支持时记录 fallback；必要无障碍或安全约束经权威矩阵处理。
N/A: 项目不存在该对象/能力，或原文触发条件不成立时，记 N/A 并写明证据；N/A 不算 PASS。
Evidence: PROJECT_DECISION
Verification: 审查设计必须适应不同屏幕和使用环境对应设计/代码与实际渲染；记录环境、证据、结果及偏离理由。静态脚本只验证可判定部分。
Related: 

A-09	设计必须适应不同屏幕和使用环境	必须

### 旧汇总源片段 — SRC-000011 / L11–L11
```text
A-09	设计必须适应不同屏幕和使用环境	必须
```

## DES-0010 — 先识别内容类型
Original IDs: A-10 | Source: SRC-000012
Priority: SHOULD | Original: [None]
Record type: Rule
Activation: rule
Status: ACTIVE
Condition authorities: references/rules/A.md#des-0010--先识别内容类型
Rule: 先按页面或区域的用户任务识别数据、内容、流程等角色，再选择颜色、层级与布局；三种策略可以组合，不以 App 行业名称决定模板。
Scope: 页面新建、改版或视觉策略选择。
Conditions: 在选择新配色或布局前，说明用户要理解、查找、比较或完成什么，以及哪个内容/行动应优先。沿用已批准方案时只检查受影响区域。
Exceptions: 三类不是穷尽或互斥分类；同一产品、页面和区域可混用。无需每页重建 Token 或强行填写三选一。
N/A: 仅审查当前任务涉及的对象；不适用时说明具体原因，未运行的检查保留 NOT RUN。
Evidence: PROJECT_DECISION, USER_RESEARCH, ENGINEERING_RECOMMENDATION
Verification: 用同一产品的任务页、统计页、阅读页检查策略差异与共享规则；混合首页能分别解释待办和趋势，不生成三套品牌。
Related: DES-0006, DES-0017, DES-0019

### 旧汇总源片段 — SRC-000012 / L12–L14
```text
A-10
先识别内容类型
在选择配色前判断页面是数据驱动、内容驱动还是流程驱动。
```

## DES-0011 — 分离颜色语义
Original IDs: A-11 | Source: SRC-000013
Priority: SHOULD | Original: [None]
Record type: Rule
Activation: rule
Status: ACTIVE
Condition authorities: references/rules/A.md#des-0011--分离颜色语义
Rule: 类别、状态与操作分别定义语义角色，保持类别身份稳定；同色不自动表示同义，不能仅凭类别色推断数据状态。
Scope: 类别、状态和操作同时出现的颜色设计。
Conditions: 为颜色说明其表达的身份、状态或交互；状态变化通过相应角色、文字或标记表达。
Exceptions: 不同角色可以共用色值；无需强制使用不同 HEX。共色时须借助标签、形状或位置保持可理解，颜色数量由任务决定。
N/A: 仅审查当前任务涉及的对象；不适用时说明具体原因，未运行的检查保留 NOT RUN。
Evidence: PROJECT_DECISION, USER_RESEARCH, ENGINEERING_RECOMMENDATION
Verification: 检查同一类别的正常/异常、选中/未选中状态：类别仍可辨认，重要状态不只靠颜色；检查共色是否引起误判。
Related: DES-0004, DES-0016, COL-0002, COL-0009

### 旧汇总源片段 — SRC-000013 / L15–L17
```text
A-11
分离颜色语义
类别色、状态色、交互色不能随意混用。
```

## DES-0012 — 建立主视觉锚点
Original IDs: A-12 | Source: SRC-000014
Priority: SHOULD | Original: [None]
Record type: Rule
Activation: rule
Status: ACTIVE
Condition authorities: references/rules/A.md#des-0012--建立主视觉锚点
Rule: 让用户能识别当前视口的任务重点；用位置、面积、字重、对比和空间建立层级，次要信息不无故争抢注意。
Scope: 概览、发现、查找及比较页面的注意力组织。
Conditions: 有明确核心结论或主推内容时形成主要焦点；依据用户任务分配视觉权重。
Exceptions: 焦点可以是标题、搜索、当前任务或清晰的列表结构；等权比较可保持多个对象平衡。无需每个视口新增 Hero、环形图或大数字，也不按像素数规定唯一突出元素。
N/A: 仅审查当前任务涉及的对象；不适用时说明具体原因，未运行的检查保留 NOT RUN。
Evidence: PROJECT_DECISION, USER_RESEARCH, ENGINEERING_RECOMMENDATION
Verification: 分别检查概览与 Library/搜索结果页能否快速理解任务；多指标比较是否保留必要信息，未为大主视觉挤掉关键操作。
Related: LAY-0003, LAY-0027, DES-0019

### 旧汇总源片段 — SRC-000014 / L18–L20
```text
A-12
建立主视觉锚点
每个主要视口应有明确的视觉焦点。
```

## DES-0013 — 控制框架与内容
Original IDs: A-13 | Source: SRC-000015
Priority: SHOULD | Original: [None]
Record type: Rule
Activation: rule
Status: ACTIVE
Condition authorities: references/rules/A.md#des-0013--控制框架与内容
Rule: 将主要视觉表达投入内容和核心功能，通过熟悉、清晰的导航与操作组织内容；避免所有模块同时以彩色卡片、强背景和装饰争夺注意。
Scope: 内容表达与导航、操作框架的视觉分工。
Conditions: 富媒体或鲜艳图表已承担视觉重点时，降低无关背景和控件的竞争；仍保持操作可发现、状态可辨认。
Exceptions: 克制不等于所有控件中性、无品牌或无 tint；主要操作、选中态、必要警示可以使用强调色。文字型内容和流程页面也可用排版与行动建立个性。
N/A: 仅审查当前任务涉及的对象；不适用时说明具体原因，未运行的检查保留 NOT RUN。
Evidence: PROJECT_DECISION, USER_RESEARCH, ENGINEERING_RECOMMENDATION
Verification: 检查内容、主要操作、导航的注意力次序；次要控件不无故抢占焦点，主要行动不会因过度弱化而难以发现。
Related: DES-0001, DES-0002, DES-0005

### 旧汇总源片段 — SRC-000015 / L21–L23
```text
A-13
控制框架与内容
让内容承担主要视觉表达，控件保持克制。
```

## DES-0014 — 优先解释信息
Original IDs: A-14 | Source: SRC-000016
Priority: SHOULD | Original: [None]
Record type: Rule
Activation: rule
Status: ACTIVE
Condition authorities: references/rules/A.md#des-0014--优先解释信息
Rule: 面向理解与决策的概览，有依据时采用“结论 → 证据 → 解释 → 行动”；使摘要与原始数据、时间范围和计算依据可对应。
Scope: 数据概览、洞察与数据解释；不等于所有含数据的页面。
Conditions: 数据与计算足以支持摘要时先给有用结论，并保留详情路径；建议须有对应依据。缺失、过期或不确定时明确数据质量与限制。
Exceptions: 查找、核对、探索或并列比较可优先原始值、列表、表格和图表。没有可靠结论或可用行动时，不编造评分、趋势、因果解释或建议。
N/A: 仅审查当前任务涉及的对象；不适用时说明具体原因，未运行的检查保留 NOT RUN。
Evidence: PROJECT_DECISION, USER_RESEARCH, ENGINEERING_RECOMMENDATION
Verification: 给定完整、缺失、过期及相互矛盾的数据检查摘要与来源；核对页能直接看明细，不被虚构洞察或固定四段模板阻碍。
Related: VIS-0034, VIS-0068, DES-0010

### 旧汇总源片段 — SRC-000016 / L24–L26
```text
A-14
优先解释信息
数据页面优先展示结论，再展示证据和细节。
```

## DES-0015 — 尊重内容原生色彩
Original IDs: A-15 | Source: SRC-000017
Priority: SHOULD | Original: [None]
Record type: Rule
Activation: rule
Status: ACTIVE
Condition authorities: references/rules/A.md#des-0015--尊重内容原生色彩
Rule: 图片、封面和视频默认保留内容自身的颜色与识别信息；通过容器、排版和空间建立产品秩序。
Scope: 以媒体资产为内容的页面。
Conditions: 内容原色有识别或表达价值时，避免为了统一品牌而批量染色；有多个封面时允许其保留不同色彩。
Exceptions: 用户明确要求的艺术处理、内容编辑、单色图标或有语义的状态处理可定向使用；先判断资产职责。局部可读性遮罩不等于全图品牌染色。
N/A: 仅审查当前任务涉及的对象；不适用时说明具体原因，未运行的检查保留 NOT RUN。
Evidence: PROJECT_DECISION, USER_RESEARCH, ENGINEERING_RECOMMENDATION
Verification: 检查不同色相的封面保留内容身份；浅深色和裁切后仍可识别；用户指定的编辑处理没有被误当作违规。
Related: DES-0017, DES-0018, DES-0019

### 旧汇总源片段 — SRC-000017 / L27–L29
```text
A-15
尊重内容原生色彩
媒体内容不应被强行套上统一品牌色。
```

## DES-0016 — 避免颜色单独编码
Original IDs: A-16 | Source: SRC-000018
Priority: SHOULD | Original: [None]
Record type: Rule
Activation: rule
Status: ACTIVE
Condition authorities: references/rules/A.md#des-0016--避免颜色单独编码
Rule: 重要类别差异、状态、选择与数据含义同时提供文字、形状、图标、位置或图表标记等有效线索；交互数据提供可访问标签与必要的概览/明细。
Scope: 颜色承担信息编码的内容和控件。
Conditions: 颜色用于识别关键状态、系列或可操作性时，检查无颜色条件下信息是否仍可理解，辅助技术能否取得必要内容。
Exceptions: 纯装饰颜色不必逐项加标签；无需同时堆叠所有编码手段。此条保持 SHOULD 摘要身份，重要信息另受 B-09、C6-12 等 MUST 约束，不构成降级。
N/A: 仅审查当前任务涉及的对象；不适用时说明具体原因，未运行的检查保留 NOT RUN。
Evidence: PROJECT_DECISION, USER_RESEARCH, ENGINEERING_RECOMMENDATION, OFFICIAL_GUIDANCE
Verification: 检查灰度/色觉模拟、标签与标记，以及适用时的辅助技术表现；血压示例可用圆点/菱形区分系列，不把具体形状强制用于全部图表。
Related: COL-0009, VIS-0012, VIS-0060

### 旧汇总源片段 — SRC-000018 / L30–L32
```text
A-16
避免颜色单独编码
用文字、图标、形状辅助颜色传达信息。
```

## DES-0017 — 根据功能组织组件
Original IDs: A-17 | Source: SRC-000019
Priority: SHOULD | Original: [None]
Record type: Rule
Activation: rule
Status: ACTIVE
Condition authorities: references/rules/A.md#des-0017--根据功能组织组件
Rule: 按功能选择列表、图表、内容封面、任务控件等结构；共享语义 Token、排版、空间和原生交互规则，允许页面与组件的布局、密度不同。
Scope: 同产品的多页面、多组件及自适应布局。
Conditions: 组件结构反映其用户任务；Home 的发现与 Library 的查找可以采用不同呈现，同时维持一致的意义和行为。
Exceptions: 统一设计系统不要求所有模块使用同一种卡片、尺寸、背景、饱和度或圆角数值；业务专属变体保留明确范围。
N/A: 仅审查当前任务涉及的对象；不适用时说明具体原因，未运行的检查保留 NOT RUN。
Evidence: PROJECT_DECISION, USER_RESEARCH, ENGINEERING_RECOMMENDATION
Verification: 对照概览、查找、编辑和统计页面，检查任务效率与共享语义；不同组件不会因套统一卡片而丢失必要结构。
Related: DES-0006, DES-0010, DES-0012

### 旧汇总源片段 — SRC-000019 / L33–L35
```text
A-17
根据功能组织组件
组件风格可以不同，但必须遵循统一设计系统。
```

## DES-0018 — 确保内容可读性
Original IDs: A-18 | Source: SRC-000020
Priority: SHOULD | Original: [None]
Record type: Rule
Activation: rule
Status: ACTIVE
Condition authorities: references/rules/A.md#des-0018--确保内容可读性
Rule: 文字或操作叠在复杂图片上时，按实际对比需要使用局部遮罩、渐隐、底板、裁切或调整位置，保留关键内容和可读性。
Scope: 媒体上叠加文字、图标或操作的场景。
Conditions: 检查所有实际背景、裁切、状态和系统外观；媒体会变化时，不能只对一张易读样图成立。
Exceptions: 文字已处于可读区域或位于图片外时，不强制添加遮罩。遮罩不得无故遮蔽主体，动态文字不可因固定 Hero 高度被截断；必要时移到独立表面。
N/A: 仅审查当前任务涉及的对象；不适用时说明具体原因，未运行的检查保留 NOT RUN。
Evidence: PROJECT_DECISION, USER_RESEARCH, ENGINEERING_RECOMMENDATION
Verification: 用亮、暗、杂乱和动态媒体检查最终合成对比、按钮可发现性、放大文字与裁切；不以设置了渐变即判通过。
Related: DES-0015, COL-0008, DES-0007

### 旧汇总源片段 — SRC-000020 / L36–L38
```text
A-18
确保内容可读性
复杂图片背景需要适当的遮罩或渐隐处理。
```

## DES-0019 — 不要机械复制案例
Original IDs: A-19 | Source: SRC-000021
Priority: SHOULD | Original: [None]
Record type: Rule
Activation: rule
Status: ACTIVE
Condition authorities: references/rules/A.md#des-0019--不要机械复制案例
Rule: 从案例提取职责、比例、信息关系、节奏与制作方法，区分不可直接搬用的业务、品牌身份和资产，再按当前任务、内容与部署目标选择方案。
Scope: 使用 Health、Games 或其他参考设计指导产品时。
Conditions: 区分案例的来源日期、系统版本、正式/测试状态、截图可见事实与研究归纳；只迁移与目标任务匹配的机制。
Exceptions: Health 的浅色、Games 的深色、中性 Play、主推 Hero 及特定图形均不是固定模板；三类策略也不是 Apple 官方命名或完整分类。较新测试版案例不改变宿主最低版本。
N/A: 仅审查当前任务涉及的对象；不适用时说明具体原因，未运行的检查保留 NOT RUN。
Evidence: PROJECT_DECISION, USER_RESEARCH, ENGINEERING_RECOMMENDATION
Verification: 用当前产品的真实内容检验迁移关系，必要时比较跨领域启发与熟悉模板；浅色媒体列表、无插画流程、阅读和旧系统仍可保留各自需求。未实测表现不冒充已验证。
Related: DES-0009, DES-0010, DES-0017


方法：见[共享工艺](../design-craft.md#艺术指导与表现机会)；平台/API 条件仍由本主题和兼容性资料承载。

### 旧汇总源片段 — SRC-000021 / L39–L41
```text
A-19
不要机械复制案例
根据产品目标、内容和使用场景选择设计策略。
```

## SRC-000001 — Note / L1–L1
```text
desgin skill
```

## SRC-000002 — Note / L2–L2
```text
编号	规则	优先级
```
