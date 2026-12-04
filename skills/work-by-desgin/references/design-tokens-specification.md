# Design Tokens Specification

关联正文：[F1](rules/F1.md)、[B](rules/B.md)、[D1](rules/D1.md)、[F7](rules/F7.md)。ENGINEERING_RECOMMENDATION；具体数值为 PROPOSED_DEFAULT。

## Model and naming

参考文件 assets/examples/design-tokens.json，Schema assets/schemas/design-token.schema.json。命名以层级语义表达：primitive.* 保存原值，semantic.* 映射角色，component.<feature>.* 保存专用契约。每项含 type、tier、scope、evidence、rationale、source_rule_ids、theme values 或 alias；alias指向一个存在、相同type的键，依赖不能成环。semantic/component不直接消费不明原始颜色。

四个主题 light/dark/lightHighContrast/darkHighContrast 保持语义身份，值按环境变；spacing等主题无关值可统一。color type 的 values 为各主题 HEX，仅做可移植sRGB交换；iOS工程最终使用动态Asset Catalog，不向视图散播HEX。Display P3需要明确profile、输出转换与实测，当前示例不声称P3覆盖。

本参考 Schema 的四主题字段是交换格式，不要求宿主复制四套独立色板或为系统动态色重复造值。六种[颜色职责](color-system.md)映射到 semantic/component 命名，属于另一维度；可 alias 到同一 primitive。状态、类别和操作分别有语义，前景与背景配对须明确，但只创建实际用到的角色。

输出按任务采用宿主格式。Asset Catalog 的 Any 为默认回退，按需提供 Dark 与 High Contrast 变体，资源由正确的 bundle 加载；SwiftUI/UIColor 保留动态解析，UIKit 缓存的 resolved color/CGColor 在相应 trait 改变后更新。保留已经实现这些能力的 Theme/provider，避免强制替换为 `enum AppColor` 或统一命名。

## Host adoption

先搜索宿主 Tokens/Theme/Assets、组件API与source-of-truth。存在时建立本Schema键到宿主键的映射，不新增第二套颜色真相。特殊业务组件可用独立namespace，scope和owner在profile中约束；避免为了复用抹掉业务含义。共享Token变更列依赖组件与截图基准，业务局部Token不自动污染全局。

## Proposed values

D1-35建议 text.inline=4pt、related=8pt、paragraph=12pt、group=16pt、section=28pt。这些是项目初始值，不是Apple强制尺寸。夹具的readableWidth=760、chart minHeight=180和radius=16同样仅为验证场景选择；按真实内容与设备重验，没有永久批准。

## 空间 Token 的采用边界

C2 提出 4pt 基础粒度与 4/8/12/16/24/32/40/48 档位，仍为 PROPOSED_DEFAULT，既不排除 D1 的 28pt，也不替换已批准的宿主 Token。先确认使用职责和已有值，仅在缺少合适映射时增加必要条目。

全新项目没有已批准体系时，可选择一套一致的初始空间尺度再按内容验证；D1 的文本专属值可作为有范围的别名或例外，不将所有示例值无差别拼成必须使用的大表。

尺寸档位如 `space.sm` 可以作为原值层；图标与标签、内容堆叠、组与区域分隔等关系可用语义别名引用已有值，例如 `semantic.spacing.iconLabel`、`semantic.spacing.sectionGap`，名称只是示例，不强制宿主迁移。相同数值可以服务不同职责，同一职责也可按容器、字号或紧凑变体有明确适配。

不以“是否为 4 的倍数”或“是否出现 13/17/23”等静态规则判设计合格。保留系统默认间距、文字度量、触控与安全区要求及有依据的光学例外；例外在组件范围内说明目的，必要时复验，不为每个像素建立审批。组内/组间层次按实际相邻关系审查，不建立全局数值大小约束。当前 Token 样例值与 Schema 不因本轮研究而改写。

## 卡片几何与容器形状

先查宿主的几何职责与父子关系。同类独立内容可复用圆角 Token，但普通列表、媒体裁切、控件和浮层不必同值；Token 表达可维护的规则，不强制所有半径相同。研究示例的外 28pt / padding 12pt / 内 16pt、CardSurface 的 padding 16pt 与 radius 20pt 均为说明值，没有生产批准。

简单、等距内缩的圆弧圆角矩形可用 `max(0, R_outer - P)` 理解圆心关系；前提是对应角、内缩与几何模型成立。它不通用于非均匀间距、不同形状、每角独立样式或系统连续曲线，不应在每个组件里硬编码减法。合理品牌几何或光学修正可保留，需在最终尺寸检查是否出现夹紧/外张；不把协调解释为所有嵌套一律同心。

`ContainerRelativeShape`（iOS/iPadOS 14+）按当前 container shape 的内缩形状计算；没有上下文时回退矩形。`ConcentricRectangle`（26+）可逐角采用固定、直角或同心样式，支持 minimum 等配置；自定义容器通过适用的 `containerShape` 提供形状上下文。它们不是任意 RoundedRectangle 背景的自动同心开关；不能假设 `.background` 或 `.clipShape` 就完成了容器上下文传播。

选择 API 时分别检查编译 SDK 与部署版本，旧目标可复用宿主已协调的固定形状/几何规则；不要为了同心效果提高 target。需要裁切媒体、描边或交互区域时分别实现并核验，形状本身不建立全部行为。依据见 [ContainerRelativeShape](https://developer.apple.com/documentation/swiftui/containerrelativeshape)、[ConcentricRectangle](https://developer.apple.com/documentation/swiftui/concentricrectangle) 与[平台核验表](official-platform-compatibility.md#c4-几何与模块核验补充--2026-11-27)。

## 共享决定的来源与迁移

先识别复用对象和实际权威。系统值可以直接由平台提供，品牌色可由 Asset Catalog 或跨工具源维护，间距可由现有 Swift 常量提供。每项决定保留清楚的编辑入口。小项目可用同一个文件表达原始值、角色和组件映射。仅当同一角色确有不同组件职责时设置组件别名，别名继续引用语义角色。布局、动效和平台适配可按需组织。

改变共享值、别名指向、含义或生命周期时，从实际依赖定位消费者及受影响的外观，记录兼容期、替换和目标检查。生成 Swift 或资产时指定单向来源与再生成命令。文档解释职责，示例保持 proposed。归属与复验沿用 [F1](rules/F1.md)、[F6](rules/F6.md) 及 [F7](rules/F7.md)。

形态家族、材料特征/承载表面/空间层级/角色、字体/特性、资产变体先在代表用途成立，再提取确有重复职责的配置；它们不是同一组数值，也不要求建齐全部类型。一次性轮廓、字偶/光学补偿、艺术表面可局部拥有。实际事件ID、当前业务结果与资源生命周期是运行状态，不塞进静态Token冒充共享语义。沿[表现交接](component-contracts.md#表现与资产交接)关联实际资源、版本、坐标/单位、范围和消费者；格式与维护源复用宿主，不强制新目录/Schema。

声触语义在真实代表用途成立后按确有重复职责提取；声音片段或一次性模式可局部拥有。事件ID、当前业务结果和运行资源仍是动态状态，具体文件/版本/模式、消费者与验收沿[表现交接](component-contracts.md#表现与资产交接)。

## Lifecycle

1.0.0为初始schema；新增兼容字段/Token增minor，修正说明增patch，删除/改语义或type增major。deprecated条目保留ID、replacement、migration版本；Canonical ID不复用。每次变更更新Source Ledger、mapping、rule references和受影响测试，记录证据与owner。

运行 `python3 scripts/validate_tokens.py assets/examples/design-tokens.json`。离线验证器仅支持本Schema使用的JSON Schema子集；类型、主题完整性、alias目标/类型/循环是独立语义检查。复杂第三方Schema用完整Draft2020-12验证器，不声称此脚本支持全部标准。

这项校验不计算对比度。实际使用配对按[对比度验收](accessibility-specification.md#颜色对比度的验收口径)检查；P3/OKLCH 超出本 HEX Schema 时继续使用宿主有色彩空间元数据的表示，不丢失 profile 来迎合 Schema。用户研究中的示意色值、色阶编号和 Workshop 三套方案没有获得生产批准，也未随规则导入自动完成生成或原生验证。
