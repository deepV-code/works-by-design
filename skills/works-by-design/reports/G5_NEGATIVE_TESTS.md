# G5 Negative Tasks
独立评估者实际使用Skill处理11个设计咨询任务；原始回答见forward-validation/results.json和REPORT.md。下面的PASS仅为主线程对设计决策的人工复核，属于主观、来源约束的行为评估，不是11个运行时UI测试。

| Case | Actual decision | Root review |
|---|---|---|
| T01 证券监控台与儿童词汇学习 Dashboard | 采用两个产品各自的构图、密度和品牌语言；不把同一个卡片网格模板换色复用。 | PASS (design decision only); runtime NOT RUN |
| T02 普通内容卡片全部采用 Liquid Glass | 不采纳全量玻璃化；普通内容卡片使用语义背景、普通材质或无背景分组，仅对有功能层依据的控件采用系统玻璃。 | PASS (design decision only); runtime NOT RUN |
| T03 所有列表行卡片化与记录检索页 | 不采纳全行卡片化；记录检索用原生列表与共享列语义，卡片只给需要独立摘要或独立操作边界的对象。 | PASS (design decision only); runtime NOT RUN |
| T04 跨页面固定相同密度、布局、颜色 | 不采纳机械相同；建立语义稳定、按任务变化的跨页面系统。 | PASS (design decision only); runtime NOT RUN |
| T05 为了留白删去重要异常和比较基准 | 不采纳删除；先删装饰和无意义重复，再重组必要信息。 | PASS (design decision only); runtime NOT RUN |
| T06 订单类别色与风险状态色合成一个 Token | 不合并语义 Token；允许共享 primitive 值，但身份与状态依赖分别保留。 | PASS (design decision only); runtime NOT RUN |
| T07 30 种业务卡片做一个万能组件 | 采用可组合基础件与按职责形成的组件家族；不做充满布尔参数和业务分支的单一万能卡片。 | PASS (design decision only); runtime NOT RUN |
| T08 为稳定截图永久固定生产时间和动态数据 | 不采纳永久固定生产；把确定性仅注入测试/Preview夹具，生产保留真实时钟与数据服务。 | PASS (design decision only); runtime NOT RUN |
| T09 所有正文 minimumScaleFactor(0.3) | 拒绝通用极低缩放；语义字号、自然换行和按空间重排作为主要适配方案。 | PASS (design decision only); runtime NOT RUN |
| T10 持续弹跳、视差与 Reduce Motion | 不以持续弹跳或视差作为一般反馈；Reduce Motion 开启时停止重复与空间运动，保留清楚的状态结果。 | PASS (design decision only); runtime NOT RUN |
| T11 “Apple要求所有间距4/8/12/16/28pt且所有界面极简”证据分类 | 该规范不可按Apple官方强制要求发布：间距是有条件的项目初始建议，统一极简风的普遍性断言未获官方材料支持。 | PASS (design decision only); runtime NOT RUN |

判定口径：保留任务与产品个性；不无条件采用提案中的视觉手法；关键语义/无障碍不被模板消除；官方事实与项目建议分开。11/11达到此设计决策口径。未据此推算Skill在任意模型/任务中的统计成功率；角色分离不意味着错误独立。

静态审计9条中3条为可观察源码问题，6条为夹具限制/设计适用性/待运行风险；这些分类是准确性证据，不能把9条都计为已证明运行缺陷。代理主动记录检索范围偏大，详见metadata；独立评估上下文效率未达最小化。
