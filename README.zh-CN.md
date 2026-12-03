# Works by Design

**因设计而卓越。面向 AI Agent 的产品与界面设计 Skill。**

[English](README.md) · [Skill 入口](skills/works-by-design/SKILL.md) · [参与贡献](CONTRIBUTING.md)

> Design is how it works. — Steve Jobs

**Understand deeply. Explore freely. Design intentionally. Refine continuously.**

深度理解，自由探索，有意识地设计，持续优化。

Works by Design 从理解需求出发，帮助 Agent 组织产品结构与交互、探索视觉方向、细化界面、完成实现与审查。阶段流程说明当前要决定什么、如何使用规则，以及向下游交接哪些结果。设计选择结合用户目标、产品任务、品牌、平台与已有成果。

## 可以用来做什么

- 澄清模糊需求，形成任务简报，比较实质不同的方案并识别待验证假设。
- 设计信息架构、导航、操作状态、反馈与恢复路径。
- 探索布局与视觉方向，细化排版、配色、动效和组件。
- 改善已有产品，核对变更对旧任务、入口与共享资产的影响。
- 交接设计决定的范围、理由、证据、未决项与验收条件。

共享流程覆盖 Web、Android 和 iOS/iPadOS。目前 iOS/iPadOS 专项知识积累更深，各平台的知识覆盖和验证程度不同。详细资料目前以中文为主。

## 在 Codex 中安装

需要 Git 和 Python 3.10+。在希望保留仓库的目录执行：

```sh
git clone https://github.com/deepV-code/works-by-design.git
cd works-by-design
python3 skills/works-by-design/scripts/install_skill.py
```

安装器先校验发布包，再安装到 `~/.agents/skills/works-by-design`，拒绝覆盖已有目录。项目级安装可指定：

```sh
python3 skills/works-by-design/scripts/install_skill.py --destination .agents/skills/works-by-design
```

当前会话未显示时，可在新会话检查。已有 `modern-ios-design-skill` 安装的用户请先阅读[迁移说明](docs/MIGRATION.md)。

## 调用示例

```text
使用 $works-by-design，把这个模糊的产品想法整理成任务简报，
围绕主要任务比较实质不同的方案，指出会改变设计的未验证假设。
```

```text
使用 $works-by-design，改善现有仪表盘。
沿用已确认的业务语义，检查当前任务路径，并用同一场景比较改前改后体验。
```

```text
使用 $works-by-design，为已有移动应用增加这项能力。
确定入口归属、状态与恢复路径，核对受影响的旧任务和共享组件。
```

从最早受影响的决定进入即可。局部修改执行相关阶段；新产品可沿 [S0–S9 阶段流程](skills/works-by-design/references/product-stages.md)推进。交付到简报、规格、原型、实现还是审查，由用户任务与可用工具决定。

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
python3 skills/works-by-design/scripts/validate_skill.py
python3 skills/works-by-design/scripts/skill_identity.py --verify-manifest
python3 -m unittest discover -s skills/works-by-design/tests -v
```

Python 检查仅使用标准库。图像对比测试需要 macOS 和可用的 Swift 工具链，其他平台跳过；原生示例另需兼容的 Xcode、SDK 和模拟器。

这些检查覆盖结构、引用、路由、来源追踪和辅助脚本行为。实际产品的视觉、可用性、无障碍与性能需要结合具体产物验证。历史证据继续保留失败与未运行项，详见[发布范围](docs/RELEASE_SCOPE.md)及[历史验证报告](skills/works-by-design/reports/G5_FINAL_VALIDATION_REPORT.md)。

## 许可与贡献

项目原创内容采用 [MIT 许可证](LICENSE)。外部资料、引言、平台 API 与第三方名称保留各自权利，详见[来源说明](THIRD_PARTY_NOTICES.md)。欢迎通过 Issue 提供使用场景、实际产物和观察，通过 Pull Request 改进流程、平台知识、工具与文档；参见[贡献指南](CONTRIBUTING.md)。
