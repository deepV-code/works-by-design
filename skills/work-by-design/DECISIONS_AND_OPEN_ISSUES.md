# 决策与未决项

- 2026-12-06：用户纠正拼写，当前正式名称与调用统一为 `work-by-design` / `$work-by-design`，安装目录为 `~/.agents/skills/work-by-design`，发布包为 `skills/work-by-design`。此前 `work-by-desgin` 仅保历史追踪。仓库地址 `deepV-code/works-by-design` 拼写正确，保持不变。
- 同步已批准的配色/方向对照和 A/B/C 条件修订；当前依据见[修订依据](references/official-platform-compatibility.md#已裁决修订的依据与项目边界)。旧编号库仍有 iOS 范围与共享原则混合的问题，跨平台逐条映射尚未完成，不以通过率声称各平台质量可比。


- 当前版本身份用 `python3 scripts/skill_identity.py --compare [LOCAL_HOME]/.agents/skills/work-by-desgin` 现场计算，包括入口、全部受管理文件及 manifest。未发布工作副本可以与安装版不同；以下案例 SHA 是当时快照，不代表当前安装状态。安装与行为验收分别记录，不追改历史 SHA。

- 2026-11-30 Kira 使用复核：验收与产物位于 `[LOCAL_PROJECTS]/kira_finance/artifacts/ui-redesign-v2/`。主内容 Tab 由 `lib/main.dart` 的 `IndexedStack` 切换，选中线由 `KiraTabBar` 以 160ms `AnimatedContainer` 过渡；引导页用 380ms `PageView` 翻页并尊重 Reduce Motion。用户对“没有动效”的反馈应针对主页面切换体验记录，代码并非零动画。加载清单未含 `graphic-language.md`，但产物有无封面梦想几何海报、引导海报和原创封面，属于 D4 适用范围。验收文档自评视觉“通过”，用户当前反馈仍未满意，故视觉结果保持未签收；两者反映的评价来源不同。工作副本起始 SHA 与验收记录一致，修订只落工作副本；已安装副本 SHA 为 `8c205b38…cbade`，未同步。设备键盘、VoiceOver、深色模式等按验收原文继续标记未验证。

- 需要产品负责人最终确认：宿主品牌方向、密度、默认几何、动效和触觉强度。所有示例值仅 Proposed Default；继续使用宿主已批准 Token。
- NEEDS_VERIFICATION：原文引用 D1.5，但交接材料未提供其正文；章节范围引用保留，不能虚构已存在的规则。
- 兼容性：最低 iOS16 的编译不证明 iOS16 运行；本机仅 iOS26.5 runtime。新系统效果需 #available 与编译 SDK 双重检查。
- 真机触觉、声音、功耗、VoiceOver实操、Accessibility Inspector、Widget实际family/着色环境需后续设备验收；模拟器静态结果不能替代。
- 规则合并仅限已核对的26组格式副本；其他相似规则保留职责和关系。详见 reports/G1_DECISION_LOG.md。

- OPEN-CONTRAST-001：最终SE自动audit仍报告contrast失败；根因尚未证明，不能按工具误报直接豁免。详见G5失败日志。
