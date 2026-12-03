# implementation-checklist

- [ ] 宿主target/tokens/components/state/routes/tests已读，未擅自重构。
- [ ] 语义Token与组件契约，缺失/零/错误等实际状态分离。
- [ ] 新API有SDK/runtime检查与fallback；旧runtime缺失不伪报通过。
- [ ] 核心用户流程、恢复路径、焦点和系统设置适配已验证。
- [ ] 脚本、单测、build、UI、截图对比有实际命令与日志。
- [ ] 原始数据和来源未改，失败和未运行项保留。
- [ ] 共享决定可追溯，依赖变化及受影响的回归已记录。
- [ ] 若交付 Skill 版本，检查发布清单、名称、映射和实际制品一致。

记录表：task / rule_ids / environment / command / result / evidence / reviewer / retest。N/A需理由；未执行不得勾选。
