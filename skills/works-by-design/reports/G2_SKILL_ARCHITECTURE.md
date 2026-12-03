# G2 架构

入口采用 name/description frontmatter 与三种模式。核心权威矩阵共用，任务摘要按需路由到29个来源专题；每个专题保留完整原文、Canonical ID、SRC、范围与验收。账本、完整总表在 reports 中供审计，不默认加载。

官方机制与日期见 references/official-platform-compatibility.md；支持 agents/openai.yaml、references/scripts/assets，用户级 ~/.agents/skills 与仓库级 .agents/skills。实际安装按官方用户级路径，不覆盖已有 skill。

工作区 tools 负责发行构建；发行 scripts 不依赖网络，面向完整性、Token、静态提示和截图比较。源文件只读快照随发行保留，可离线追溯。示例不是宿主架构替代模板。
