# work-by-design

**因设计而卓越。面向 AI Agent 的产品与界面设计 Skill。**

[English](README.md) · [Skill 入口](skills/work-by-design/SKILL.md) · [参与贡献](CONTRIBUTING.md)

> Design is how it works. — Steve Jobs

**Understand deeply. Explore freely. Design intentionally. Refine continuously.**

深度理解，自由探索，有意识地设计，持续优化。

work-by-design 从理解需求出发，帮助 Agent 组织产品结构与交互、探索视觉方向、细化界面、完成实现与审查。阶段流程说明当前要决定什么、如何使用规则，以及向下游交接哪些结果。设计选择结合用户目标、产品任务、品牌、平台与已有成果。

## 0.2.3 更新

调用名现为 `$work-by-design`。本版同步已审定的 M–T 专业方法、阶段交接、知识角色与完整条件权威收敛，以及 SwiftUI 状态/工具链加载修订。采用 R05，R06 草案不纳入；实际验证及边界见[发布范围](docs/RELEASE_SCOPE.md)。

当前版本为 **0.2.3**：名称拼写纠正为 `work-by-design`，并包含此前的配色/方向对照更新，以及已批准的字体、导航、动效与材质规则修订。实际范围见[发行说明](docs/RELEASE_SCOPE.md)。

## 可以用来做什么

- 澄清模糊需求，形成任务简报，比较实质不同的方案并识别待验证假设。
- 设计信息架构、导航、操作状态、反馈与恢复路径。
- 探索布局与视觉方向，细化排版、配色、动效和组件。
- 改善已有产品，核对变更对旧任务、入口与共享资产的影响。
- 交接设计决定的范围、理由、证据、未决项与验收条件。

共享流程覆盖 Web、Android 和 iOS/iPadOS。目前 iOS/iPadOS 专项知识积累更深，各平台的知识覆盖和验证程度不同。详细资料目前以中文为主。

## 流程如何组织

Skill 用十个相互衔接的设计决策阶段组织工作。它们帮助确定当前任务需要做什么，不要求每个需求都完整走完一遍。

| 阶段 | 主要工作 |
| --- | --- |
| **S0–S1** | 定义设计任务、用户目标、证据和假设。 |
| **S2–S3** | 组织产品信息与入口；设计操作、状态、反馈和恢复路径。 |
| **S4–S5** | 探索界面结构与布局；选择符合产品和内容的视觉方向。 |
| **S6–S7** | 验证代表页面与共享模式；扩展到本轮需要的页面和状态。 |
| **S8–S9** | 在宿主项目中实现和集成；按任务复核，并回到受影响的决定迭代。 |

新产品可从 S0 推进到 S9。已有产品从最早一个会影响本次变更的未决决定进入。新证据可以重开上游决定，并只复查依赖该决定的下游工作。按需求与可用工具，交付可以是任务简报、规格、原型、实现或审查。

资料按平台、阶段和任务加载。包内有 Web、Android 与 iOS/iPadOS 的共享路由，Apple 专项规则库相对更完整；各平台的知识深度与验证证据并不一致。详细参考资料目前以中文为主。已有安装文档针对 Codex；其他 Agent 宿主可能需要适配自己的技能发现与打包方式。

当前参考库按 29 个主题文件整理了 742 条 Canonical 条目，同时包含阶段流程、平台指导、实现与审查资料。这些数量描述的是项目知识库的整理规模；不表示每条规则都是官方平台要求，也不表示其已在所有环境验证。路由器会按任务挑选相关资料，无需每次读取整套知识库。

## 时间与 token 预期

**完整的产品流程可能耗时较长，并消耗大量模型上下文与 token。** 涉及的阶段、平台和界面越多，需求越开放，代码库探索、原型、实现、视觉检查和多轮复验越多，所需时间与 token 通常也越多。实际开销还取决于模型、项目材料和迭代次数，无法给所有项目一个可靠的固定数值。

Skill 按需组织和加载知识；聚焦的小修改无需读取整套资料。想控制工作量时，可以：

- 明确目标平台、交付物和本轮不涉及的内容。
- 要求先做一个**快速初稿**，聚焦单个页面、流程、阶段或决定，并用精简格式交接；只要方案时，要求先停在实现之前。
- 一开始提供已有 brief、项目约定、代表页面或路径及重要约束，减少重复探索和返工。
- 只有确实需要同时处理产品策略、架构、视觉设计、实现与审查时，才要求完整端到端流程。
- 有硬性时间或 token 预算时，说明预算和停止点。能否精确执行取决于模型宿主是否提供预算控制；Skill 本身不会计量使用量。

快速聚焦示例：

```text
使用 $work-by-design 快速检查结账失败状态，只看这条流程。
沿用已有产品决定，找出主要恢复问题，给一个建议和仍需的证据。
不扩展到其他页面，也先不实现。
```

完整流程示例：

```text
使用 $work-by-design 端到端重设计这条移动流程。
覆盖任务、架构、交互、视觉方向、iOS 与 Android 实现和审查。
在任务简报和代表页面视觉方向完成后，各给一次简短进度交接。
```

## 范围与实际限制

work-by-design 提供设计决策指引与知识路由，不能替代项目或运行环境中尚不存在的证据。文字走查无法确认渲染后的布局；截图无法证明操作行为；包结构检查通过也不能证明产品可用性或品质。真实浏览器、模拟器、设备、无障碍、性能或用户验证，需要对应的产品材料、工具和证据。Skill 中的指导与视觉默认值也要结合宿主产品，并核对适用的平台资料。

## 在 Codex 中安装

需要 Git 和 Python 3.10+。在希望保留仓库的目录执行：

```sh
git clone https://github.com/deepV-code/works-by-design.git
cd works-by-design
python3 skills/work-by-design/scripts/install_skill.py
```

安装器先校验发布包，再安装到 `~/.agents/skills/work-by-design`，拒绝覆盖已有目录。项目级安装可指定：

```sh
python3 skills/work-by-design/scripts/install_skill.py --destination .agents/skills/work-by-design
```

当前会话未显示时，可在新会话检查。已有 `modern-ios-design-skill` 安装的用户请先阅读[迁移说明](docs/MIGRATION.md)。

## 调用示例

```text
使用 $work-by-design，把这个模糊的产品想法整理成任务简报，
围绕主要任务比较实质不同的方案，指出会改变设计的未验证假设。
```

```text
使用 $work-by-design，改善现有仪表盘。
沿用已确认的业务语义，检查当前任务路径，并用同一场景比较改前改后体验。
```

```text
使用 $work-by-design，为已有移动应用增加这项能力。
确定入口归属、状态与恢复路径，核对受影响的旧任务和共享组件。
```

从最早受影响的决定进入即可。局部修改执行相关阶段；新产品可沿 [S0–S9 阶段流程](skills/work-by-design/references/product-stages.md)推进。交付到简报、规格、原型、实现还是审查，由用户任务与可用工具决定。

## 设计理念

| 维度 | 贯穿设计过程的问题 |
| --- | --- |
| **Works · 运作** | 人能否理解产品、完成任务，并应对异常？ |
| **Feels · 感受** | 视觉、反馈和交互是否清晰、舒适、有表现力，符合使用情境？ |
| **Evolves · 演进** | 面对新需求与新证据，产品能否保持连贯并持续改善？ |

三个维度共同帮助判断，贯穿各阶段。规则保留适用条件、例外和平台范围，视觉方向依据产品目标与用户情境选择。

引言来自 Steve Jobs，见 Rob Walker 的 [The Guts of a New Machine](https://designobserver.com/the-guts-of-a-new-machine/)，原载于 2003 年 11 月 30 日《纽约时报杂志》。Works / Feels / Evolves 是本项目的理念表达。

## 验证与当前范围

在仓库根目录执行：

```sh
python3 skills/work-by-design/scripts/validate_skill.py
python3 skills/work-by-design/scripts/skill_identity.py --verify-manifest
python3 -m unittest discover -s skills/work-by-design/tests -v
```

Python 检查仅使用标准库。图像对比测试需要 macOS 和可用的 Swift 工具链，其他平台跳过；原生示例另需兼容的 Xcode、SDK 和模拟器。

这些检查覆盖结构、引用、路由、来源追踪和辅助脚本行为。实际产品的视觉、可用性、无障碍与性能需要结合具体产物验证。历史证据继续保留失败与未运行项，详见[发布范围](docs/RELEASE_SCOPE.md)及[历史验证报告](skills/work-by-design/reports/G5_FINAL_VALIDATION_REPORT.md)。

## 许可与贡献

项目原创内容采用 [MIT 许可证](LICENSE)。外部资料、引言、平台 API 与第三方名称保留各自权利，详见[来源说明](THIRD_PARTY_NOTICES.md)。欢迎通过 Issue 提供使用场景、实际产物和观察，通过 Pull Request 改进流程、平台知识、工具与文档；参见[贡献指南](CONTRIBUTING.md)。
