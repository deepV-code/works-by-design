# G5 Test Results

FinalAuditFix：11/12 PASS，1 FAIL。FinalTheme：7/7 PASS。两组共19次执行，18 PASS、1 FAIL；去重13用例，12 PASS、1 FAIL。iPad早一轮3/3也通过，作为历史证据，不用于放大最终通过率。

| Task | Result | Scope / evidence |
|---|---|---|
| P01 新建Dashboard | PASS_SCOPED | 独立Dashboard原生构建与导航入口已运行。 |
| P02 复杂信息卡片 | PARTIAL | 指标信息、折叠/关注/导航组合存在；未覆盖所有复杂卡片内容边界。 |
| P03 修改品牌色 | PASS_SCOPED | 实际开关value、标签与UIKit挂载检查通过；浅深色语义资产另有模型测试。 |
| P04 实现深色模式 | PASS_SCOPED | 最终iPad深色测试与蓝色身份测试通过；不等同所有增强对比环境。 |
| P05 响应式布局 | PASS_SCOPED | SE与iPad、横屏/RTL和AX5有证据；任意窗口尺寸未穷尽。 |
| P06 复杂导航 | PARTIAL | Tab路径和sheet运行；deep-link/授权仅模型验证，无完整恢复持久化集成。 |
| P07 数据图表 | PASS_SCOPED | 真实fixture图表、零/缺失模型、摘要与列表审查；不是所有图表类型。 |
| P08 优化Liquid Glass | PASS_SCOPED | 正文自定义glass移除，系统Toolbar承担功能层；旧runtime未跑。 |
| P09 支持Dynamic Type | PASS_SCOPED | 最大辅助字号可滚动到末尾，图表换数据列表；真实系统开关/所有本地化未跑。 |
| P10 审查已有页面 | PASS_STATIC_AUDIT | 独立快照审计9项完成，3处源码缺陷已修复并复测；不是视觉准确率统计。 |
| P11 复杂交互状态 | PARTIAL | 必要数据状态与恢复实际运行；网络取消/超时/旧响应是fixture未实现边界。 |
| P12 检查无障碍 | FAIL_OPEN | 自动audit仍1个contrast失败；未过滤。VoiceOver/Inspector/真机NOT RUN。 |
| P13 执行视觉回归 | PASS_SCOPED | 两次独立最终capture逐像素一致；有意的版本差异独立保留并审查。 |

## Script and schema
28/28 offline script tests PASS；13/13 task categories route to existing nonempty references（一个subtest循环，不能算13个独立单测）。官方frontmatter验证通过；Draft2020-12 Schema与样例通过。静态scan是REVIEW_REQUIRED提示，不能把输出1写成Swift编译失败。

## Not run / boundaries
无iOS16 runtime：最低target编译不证明iOS16运行。无真机：触觉/声音/性能/功耗/VoiceOver实操未运行。Accessibility Inspector未手动运行。Widget/Live Activity extension未构建/安装到真实family环境。高对比与减少透明度全矩阵未跑。无真实网络异步service，不宣称生命周期全验证。

## Snapshot provenance
两次独立launch并capture，专用SE模拟器；09:41仅覆盖系统状态栏时间，图片不mask任何像素。生产默认环境不固定；固定数据为明确测试fixture。命令、exit code及清除status_bar override见logs/capture-regression-final.json。
