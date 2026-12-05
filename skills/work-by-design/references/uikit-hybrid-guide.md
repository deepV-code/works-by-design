# UIKit and Hybrid Guide

正文：[F2](rules/F2.md)、[F3](rules/F3.md)、[F4](rules/F4.md)、[F5](rules/F5.md)。

复用宿主UIViewController、UINavigationController、UITabBarController、diffable source与Auto Layout。语义UIColor随trait变化解析，避免提前缓存CGColor；preferredFont/UIFontMetrics结合adjustsFontForContentSizeCategory与多行UILabel。方向用leading/trailing与directional margins，不给所有图标手动镜像。

SwiftUI进入UIKit使用UIHostingController并正确管理child containment；UIKit进入SwiftUI使用UIViewRepresentable/UIViewControllerRepresentable。make建立视图，update消费输入，Coordinator转换delegate事件；update不启动重复业务请求、声音或触觉。避免两套router同时推栈、一份状态双向无限回写、双层scroll/safe area和材质重复叠加。bridge的销毁必须取消监听与任务。

示例LegacySummary演示UILabel Dynamic Type桥接；验收包括本地化、intrinsic content size、超长值、焦点顺序及是否重复朗读。iOS26新玻璃类型隔离与availability guard；旧版保留语义UIBlurEffect或实色，不伪造新材质。UIKit全流程和自定义容器仍需宿主UI测试，当前SwiftUI夹具不能证明全部UIKit行为。
