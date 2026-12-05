# G2 决策

| 问题 | 证据/候选 | 决策 | 影响/验证 |
|---|---|---|---|
| 长源文上下文 | 全文约72KB，含重复版 | 29专题正文，轻量router与系统映射 | 不默认加载全库；运行路由测试 |
| 多份真相 | 摘要与原文可能漂移 | reports/canonical-rules.json为规范化数据，摘要只解释实现 | 所有ID回指，validator验证 |
| 安装路径 | 官方build-skills与本机旧路径并存 | 当前 ~/.agents/skills 单份安装 | 对比SHA与discovery路径 |
| 工具依赖 | 无XcodeBuildMCP连接，PyYAML缺失 | CLI fallback，发行验证器使用标准库 | 不添加依赖MCP，不改全局设置 |
| 用户个性 | 未提供真实产品 | profile与PROJECT_OVERRIDE保持产品约束 | 独立反例任务验证 |
