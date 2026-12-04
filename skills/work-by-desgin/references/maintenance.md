# Maintenance and compatibility

版本1.0.0。共享流程/工艺按目标宿主使用，旧Canonical与iOS专项正文保原平台范围；参考示例target16，Skill自身不提高宿主target。具体官方事实以平台兼容记录中的日期和版本为准。

新增规则：保存新输入版本与SHA，建立SRC记录，保留Original ID；查询canonical-id-registry，再分配从未使用过的序号。修改规则保留原ID与版本历史；语义职责重大改变时新ID并写supersedes。拆分保留旧条目deprecated和replaced_by；合并保留多源映射及差异/例外；不复用弃用ID，不按展示排序重编号。

修改时同步受影响的 Canonical 总表、主题正文、引用及测试。来源、映射、路由、工程职责或 Token 依赖发生变化时，更新对应记录。旧来源/旧矩阵放历史版，不静默改写证据。更新共享Token时按依赖图选择受影响页面做回归，差异需说明，baseline更新需记录审查。

项目覆盖保存在宿主profile，含scope/reason/replacement/evidence/tests/owner/status；不fork核心全文。每个产品保持不同任务密度、品牌与图形语言。proposed不会因被示例使用就变成approved。

升级Xcode、SDK、最低target、导航/Widget/图标/玻璃能力时，重新读取官方具体symbol availability，并记录URL/title/date/version/conclusion。页面打不开标NEEDS_VERIFICATION；不以第三方意见填官方事实。版本升级前运行结构、Schema、脚本单测、当前支持的任务路由、负向设计评估以及受影响原生/视觉/无障碍测试；保留未运行与失败。

工作目录的tools/build_governance.py及后续构建脚本为本次可复现治理工具；发行ZIP包含其审计工作目录，排除缓存/虚拟环境/DerivedData。修改解析器后先对照原文边界，不能只用“行覆盖100%”证明分类正确。

2026-11-27 起的补充研究在 canonical-rules.json 的 revision_evidence 中关联完整来源与裁决，旧 original_text 继续保留摘要身份。初次导入的生成脚本包含历史硬编码摘要；后续生成前须保留已审定的条件、例外和路由，不能直接重跑后覆盖新版正文。未发布修订在 CHANGELOG 与工作副本 manifest 中单独标记，不更新历史验收或冒充已同步安装。

## 实际任务评估

`reports/G1_CANONICAL_RULES.md` 保留初次导入的历史报告身份，不随当前规则改写；当前结构字段与修订证据看 `reports/canonical-rules.json`，实际执行看主题正文。M/N/T 的共享工艺来源身份集中在 `design-craft.md`，关联旧规则的 `revision_evidence` 记录局部裁决与研究哈希；它不升级为用户实验或官方统一规范。

当前运行时权威是已审定的主题指南和规则 Markdown。Canonical 保留来源映射、结构字段和当前正文的 `runtime_contract`。`python3 scripts/sync_runtime_rules.py` 检查 742 个条目的一一对应、显式字段与优先级、正文和元数据的文本身份；无显式对应字段的自由正文仍需人工核对。文本哈希不证明语义正确。修改后先审查相关正文、结构字段及来源，再运行 `--record-current` 记录文本身份；它不会生成或覆盖运行时 Markdown。不能用该命令替代来源审查或行为验证。

本轮仅迁移 B/C1/C3 的 40 段旧摘要到维护层 `reports/runtime-source-excerpts.json`，每段与初始 Source Ledger 逐字核对。完整初始来源、原始 Ledger 和历史报告不改。其他主题的旧片段可能仍含独有细则，未审查前不批量删除。未补齐的 D1.5 继续待核实，未追明的 CMP-0050 保留已分配状态，不复用。

版本记录用 `python3 scripts/skill_identity.py` 现场计算入口、全部受管理文件和 manifest 的身份。评估记录实际加载路径与 payload SHA，安装器在新目录写入 `INSTALLATION_RECEIPT.json`。安装回执与旧 manifest 是当时快照；当前是否相同用 `--compare` 计算，不通过修改旧记录冒充已同步。清单校验用 `--verify-manifest`；每次交付更新工作清单，不自动安装。

[F9](rules/F9.md) 适用于实质改动和发布。挑选原生设计、实现和审查中真正会受影响的任务，再加入边界案例，如只改文案、已有 UIKit 宿主或明确采用独立画面风格的原生游戏。固定任务、输入、可见 Skill 版本、工具和预期可观察结果。评审实际改动、运行及证据，必要时以旧版或无 Skill 作为对照，并保留未参与改写的任务。显式加载只验证可执行性，自动发现需要在相应环境单独验证。

长期项目约定保留在宿主 AGENTS.md。构建、类型与真正可判定的门禁归已有脚本、测试或 CI，设计决策通过实际内容和任务检查。维护修订只同步受影响的权威记录、索引与验证，涉及部署或安装仍沿用用户的授权范围。发布时检查必验缺项、失败和退路，以实际产物与环境判断。

## 知识角色与完整条件

742是可追踪知识条目数，含使用、诊断、程序、评价和历史结构/状态。Activation区分 rule/usage/diagnostic/procedure/evaluation/historical_reference，status与record_type共同说明当前角色；历史结构/状态保稳定ID和原来源/强度映射，但不激活为产品要求。分类修正不复用ID，原分类历史可追踪，不通过删除来源制造去重。

完整条件归属与related_rules不同。condition_authorities记录当前完整条件去向；入口保活动、具体诊断或评价用途及独有例外，不能以摘要代替所引用条件。引用指向已存在小节，归属无环；共享工艺不把旧iOS编号变成跨平台API契约。读取器返回当前正文角色，Canonical与Markdown的角色、状态、完整条件及文本身份同步检查；这些检查仍不证明语义、事实或设计品质。
