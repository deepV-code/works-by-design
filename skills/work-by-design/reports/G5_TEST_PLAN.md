# G5 Test Plan

环境：macOS27.2.1 arm64；Xcode27.2 / Swift6.4.2；SDK27.2，runtime26.5；示例target16。没有现成宿主产品，独立DesignProbe及专用SE/iPad模拟器验证，不修改用户产品。SwiftLint/SwiftFormat未安装。

任务执行并非只验证文件存在：正向任务有原生实现、构建/模型/UI/截图；负向任务有独立agent实际设计决策。自动路由仅验证检索，不替代模型行为。

| Task | Decision | Actual artifact / tests | Rules |
|---|---|---|
| P01 新建Dashboard | 根据工作投入任务先结论后证据，原生导航、无背景分组与必要摘要卡片混用 | Dashboard; testDashboardAndNavigation | LAY-0001, LAY-0032, VIS-0068 |
| P02 复杂信息卡片 | 指标名称/值/单位/上下文，折叠详情、关注状态和独立导航；避免控件嵌套 | Dashboard.stateContent; DisclosureGroup; Toggle | CMP-0014, CMP-0015, CMP-0106 |
| P03 修改品牌色 | 仅切交互Brand/BrandAlt；图表系列使用独立中性语义，不随品牌变 | testBrandChange; Assets.xcassets | COL-0002, COL-0012, ENG-0001, ENG-0002, ENG-0003, ENG-0004, ENG-0005 |
| P04 实现深色模式 | 动态Asset主题和系统语义色，不固化CGColor | testDarkAppearance | COL-0007, ENG-0011, ENG-0012, ENG-0013, ENG-0014, ENG-0015 |
| P05 响应式布局 | 窄/宽与辅助字号重排，保持自然换行 | iPhone SE / iPad mini; testRTLAndLandscape | LAY-0024, ENG-0016, ENG-0017, ENG-0018, ENG-0019, ENG-0020 |
| P06 复杂导航 | 两Tab独立路径与sheet；route存在/权限验证模型，不宣称完整deep-link运行 | testDashboardAndNavigation; testRoutesRequireExistenceAndPermission | INT-0013, INT-0029 |
| P07 数据图表 | 缺失不补零、零基线、稳定日期域、单位/时间/可访问列表 | Chart; testMissingIsDifferentFromZero; chartXScale | VIS-0006, VIS-0009, VIS-0020 |
| P08 优化Liquid Glass | 独立审计后将常驻正文glass控件移到原生Toolbar，移除重复自定义材质 | Dashboard.toolbar; forward A08 | DES-0002, MAT-0003 |
| P09 支持Dynamic Type | 系统环境默认继承；测试注入AX5；图表改数据列表 | testLargestTypeAndReducedMotion; ProbeLaunchConfiguration | TYP-0044, TYP-0046 |
| P10 审查已有页面 | 独立agent静态审计固定SHA快照；分清可观察问题、夹具边界与待实测风险 | forward-validation/REPORT.md; 9 findings | QG-0029, ENG-0026, ENG-0027, ENG-0028, ENG-0029 |
| P11 复杂交互状态 | 加载/空/失败/部分/离线/权限控制数据展示；真实数据缺失≠零，错误有恢复 | testRequiredDataStates; testErrorRecovery; testMissingValueDetail | VIS-0064, ENG-0021, ENG-0022, ENG-0023, ENG-0024, ENG-0025 |
| P12 检查无障碍 | 自动contrast/hit/traits审查与大字体；未运行VoiceOver和Inspector单独保留 | testAccessibilityAudit; screenshots; NOT RUN device checks | QG-0020, QG-0028, QG-0030 |
| P13 执行视觉回归 | 两次独立启动固定测试时间，独立图像比较；生产默认不固定 | capture-regression.json; visual-regression.json | TST-0001, TST-0002, TST-0003, TST-0004 |

## Commands and outcomes
`xcodebuild -project <work>/validation/DesignProbe/DesignProbe.xcodeproj -scheme DesignProbe -destination platform=iOS Simulator,id=<recorded UDID> -derivedDataPath <work>/validation/DerivedData -resultBundlePath <unique>.xcresult -parallel-testing-enabled NO ONLY_ACTIVE_ARCH=YES test`。具体各轮参数与结果见日志和xcresult元数据。截图脚本记录每条simctl命令与exit code。

预设停止条件：针对同一问题最多3轮有证据修复；仍存在的contrast问题记录FAIL，继续其他任务。新独立审计发现另做最小修复与针对性回归；不以隐藏失败或更新baseline制造通过。
