# Works by Design — Skill package

从任务、架构与交互到界面、实现与验收，按阶段调用知识并交接决定。支持 Web、Android 和 iOS/iPadOS；其他宿主可复用共享流程。既有原生 iOS 规则按需加载。调用名为 `$works-by-design`。

本目录是 Works by Design 0.1.0 公开预览的独立安装包，身份见 [RELEASE_MANIFEST.json](RELEASE_MANIFEST.json)。早期项目 1.0.0 的截图与验收记录为历史证据，不代表本版本已通过模型行为或原生界面验证。变更见 [CHANGELOG](CHANGELOG.md)，公开证据的脱敏范围见 [PUBLIC_EXPORT](reports/PUBLIC_EXPORT.md)。

## Install and invoke

安装前在本目录运行：

```sh
python3 scripts/validate_skill.py --root .
python3 scripts/skill_identity.py --verify-manifest
python3 -m unittest discover -s tests -v
python3 scripts/install_skill.py
```

默认用户级目录：`~/.agents/skills/works-by-design`。项目级可用 `.agents/skills/works-by-design`。安装器拒绝覆盖已有目录；先审查差异并保留版本备份再升级。避免同时在多个发现路径放同名副本。Codex若未刷新，在新会话或技能选择器中检查。

调用示例：`$works-by-design 为现有iOS页面实现深色模式，复用项目Tokens，完成Implementation和Audit并列出实际测试。` 也可按description自动选择。入口与路由参见 [SKILL.md](SKILL.md)。

## Reproduce checks

```sh
python3 scripts/validate_tokens.py assets/examples/design-tokens.json
python3 scripts/route_task.py --platform ios --stage S9 --task icons --icon-kind custom
python3 scripts/route_task.py --stage S2 --task color
python3 scripts/route_task.py --platform web --stage S4 --task spatial --mode design
python3 scripts/route_task.py --platform android --stage S3 --task state --mode design
python3 scripts/route_task.py --task dashboard --task state --mode implementation
python3 scripts/route_task.py --task color --task hierarchy --mode audit
python3 scripts/read_reference.py references/color-system.md#品牌色与类别色的落点
python3 scripts/sync_runtime_rules.py
python3 scripts/scan_swift.py assets/examples/DesignProbe/App.swift
swiftc scripts/compare_images.swift -o /tmp/modern-ios-compare
```

`route_task.py` 在旧式 iOS 调用中为 color、hierarchy、density、icons、typography、navigation、chart、spatial 返回按修改前、条件成立时和验收区分的完整小节。其他分类仍返回兼容候选；未声称全部路由已细化。`references` 和 `rule_topics` 是候选，不要求整文件读取。`read_reference.py` 的参数相对于 skill 根目录，保留小节内嵌条件与例外；字符数不等于 token 或实际读取量。实际会话沿 [SKILL.md](SKILL.md) 判断依赖和范围。静态扫描返回1表示需人工审查，不等于确定违例；所有离线检查不代替运行。图像工具需要 macOS Swift SDK。Token 验证器使用有限 Schema 词汇。

`skill_identity.py --compare <另一副本路径>` 只读计算当前差异，不同步文件。安装器拒绝覆盖已有目录，并要求工作清单与文件一致；新安装目录的 `INSTALLATION_RECEIPT.json` 记录来源身份。`sync_runtime_rules.py` 检查文本身份和显式字段，不证明语义或产物质量。审查正文与账本后才用 `--record-current` 更新对应身份，不能重跑历史生成器覆盖现行裁决。

示例Xcode工程在 assets/examples/DesignProbe/，最低iOS16。用`xcodebuild -project assets/examples/DesignProbe/DesignProbe.xcodeproj -scheme DesignProbe -destination 'platform=iOS Simulator,id=<available UDID>' -parallel-testing-enabled NO ONLY_ACTIVE_ARCH=YES test`复现；换成自己的可用模拟器，不复制本机UDID。测试覆写参数仅用于确定夹具，普通运行读取实际系统外观、字体和方向。

## Evidence and limits

来源快照与manifest在source/；797条Source Ledger、742条Canonical条目、35种重复原始ID均在reports/。所有原文和无编号内容保留；26组格式副本合并，F章节多条不同规则不合并。解析去向完整不代表全部体验已验收。

早期 iOS 项目的验收状态见 [历史报告](reports/G5_FINAL_VALIDATION_REPORT.md)，该报告不代表本次公开发布的验证。自动无障碍contrast检查存在未关闭问题；真机VoiceOver/触觉/性能、Accessibility Inspector、旧runtime与Widget extension实测等不能由脚本通过替代。检查 [未决项](DECISIONS_AND_OPEN_ISSUES.md)。发行保留失败证据。

## Maintenance

参见 [维护规范](references/maintenance.md)、[来源覆盖](reports/G1_SOURCE_COVERAGE.md)、[官方核验](references/official-platform-compatibility.md)。源文件不改；更新使用新source版本+hash，保留旧版。Canonical ID持久分配，废弃不复用；规则变化同时更新账本/映射/路由/实现/测试/CHANGELOG。API与部署目标变化时核验具体symbol，不无条件套最新视觉能力。

## License

Project-authored material is distributed under the [MIT License](LICENSE). Linked documents, external quotations, platform assets and third-party names retain their respective rights. The source snapshot is a project input, not an official vendor specification.
