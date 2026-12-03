import SwiftUI
import Charts
import UIKit
// Design fixture, not a production template. Proposed defaults, not Apple mandated geometry.
enum ProbeToken {
    static let inline: CGFloat = 4
    static let related: CGFloat = 8
    static let group: CGFloat = 16
    static let section: CGFloat = 28
    static let readableWidth: CGFloat = 760
    static func brand(_ alternate: Bool) -> Color { Color(alternate ? "BrandAlt" : "Brand") }
}
@main
struct DesignProbeApp: App {
    var body: some Scene {
        WindowGroup {
            ProbeLaunchConfiguration()
        }
    }
}
// Test overrides are opt-in; ordinary launches preserve the actual system environment.
struct ProbeLaunchConfiguration: View {
    @Environment(\.dynamicTypeSize) private var systemType
    @Environment(\.layoutDirection) private var systemDirection
    private let args = ProcessInfo.processInfo.arguments
    var body: some View {
        ProbeRoot()
            .preferredColorScheme(args.contains("--dark") ? .dark : args.contains("--light") ? .light : nil)
            .environment(\.dynamicTypeSize, args.contains("--large") ? .accessibility5 : args.contains("--default-type") ? .large : systemType)
            .environment(\.layoutDirection, args.contains("--rtl") ? .rightToLeft : systemDirection)
    }
}
struct ProbeRoot: View {
    @State private var dashboardPath: [Int] = []
    @State private var libraryPath: [Int] = []
    @State private var alternateBrand = false
    @State private var showSettings = false
    var body: some View {
        TabView {
            NavigationStack(path: $dashboardPath) {
                Dashboard(alternateBrand: $alternateBrand)
                    .navigationDestination(for: Int.self) { Detail(id: $0) }
                    .toolbar { Button("设置") { showSettings = true }.accessibilityIdentifier("settings") }
            }
            .tabItem { Label("概览", systemImage: "chart.bar") }
            NavigationStack(path: $libraryPath) {
                List(ProbeData.readings) { row in
                    NavigationLink(row.day, value: row.id)
                }
                .navigationDestination(for: Int.self) { Detail(id: $0) }
                .navigationTitle("记录")
            }
            .tabItem { Label("记录", systemImage: "list.bullet") }
        }
        .tint(ProbeToken.brand(alternateBrand))
        .sheet(isPresented: $showSettings) {
            NavigationStack {
                Form {
                    Toggle("替代品牌", isOn: $alternateBrand).accessibilityIdentifier("brand-toggle")
                    LegacySummary(summary: "仅改变交互品牌色；数据类别、风险状态保留语义。")
                        .accessibilityIdentifier("hybrid-summary")
                }
                .navigationTitle("显示设置")
                .toolbar { Button("完成") { showSettings = false } }
            }
        }
    }
}
struct Dashboard: View {
    @Binding var alternateBrand: Bool
    @State private var phase: DataPhase = .content
    @State private var expanded = false
    @State private var selected = false
    @Environment(\.dynamicTypeSize) private var typeSize
    @Environment(\.horizontalSizeClass) private var horizontalSize
    @Environment(\.accessibilityReduceMotion) private var systemReduceMotion
    private var reduceMotion: Bool { systemReduceMotion || ProcessInfo.processInfo.arguments.contains("--reduce-motion") }
    var body: some View {
        ScrollView {
            VStack(alignment: .leading, spacing: ProbeToken.section) {
                VStack(alignment: .leading, spacing: ProbeToken.related) {
                    Text("工作节奏与本周投入概览").font(.largeTitle).accessibilityAddTraits(.isHeader)
                    Text("一项任务值得继续；周二缺少数据，周三真实为零。").font(.body)
                    Text(alternateBrand ? "品牌：梅紫" : "品牌：海蓝").font(.subheadline).accessibilityIdentifier("brand-label")
                }
                Picker("数据状态", selection: $phase) {
                    ForEach(DataPhase.allCases) { Text($0.title).tag($0) }
                }.pickerStyle(.menu).accessibilityIdentifier("phase-picker")
                stateContent
                if [.content, .partial, .offline].contains(phase) {
                VStack(alignment: .leading, spacing: ProbeToken.related) {
                    Text("每周投入").font(.title2).accessibilityAddTraits(.isHeader)
                    Text("分钟 · 本周一至周四 · 缺失日期不连线、不补零").font(.subheadline)
                    if typeSize.isAccessibilitySize {
                        readingsList
                    } else if horizontalSize == .regular {
                        HStack(alignment: .top, spacing: ProbeToken.group) { chart; readingsList }
                    } else {
                        chart
                        readingsList
                    }
                }
                }
                Toggle("关注本周计划", isOn: $selected).accessibilityIdentifier("follow-toggle")
                DisclosureGroup("阅读详细计划", isExpanded: $expanded) {
                    Text("保留超长中文与 English mixed content，不缩小字号；详情可换行，信息不会为了固定卡片高度被裁切。下次同步后检查缺失记录。")
                }.accessibilityIdentifier("details-disclosure")
                HStack {
                    NavigationLink("打开周一详情", value: 0).accessibilityIdentifier("open-detail")
                    Spacer()
                }
                Text(reduceMotion ? "动效：简化" : "动效：系统").font(.footnote).accessibilityIdentifier("motion-label")
                Text("本页为独立设计验证；间距与宽度是可调整的示例值。").font(.footnote)
            }
            .padding(ProbeToken.group)
            .frame(maxWidth: ProbeToken.readableWidth, alignment: .leading)
            .frame(maxWidth: .infinity, alignment: .leading)
        }
        .modifier(ProbeScrollEdge())
        .navigationTitle("节奏")
        .toolbar { floatingControl }
        .animation(reduceMotion ? nil : .default, value: expanded)
    }
    @ViewBuilder private var stateContent: some View {
        switch phase {
        case .loading: ProgressView("正在加载记录")
        case .empty: Label("暂无记录，添加第一项任务后显示。", systemImage: "tray")
        case .failure:
            VStack(alignment: .leading) {
                Text("加载失败，请重试。")
                Button("重试") { phase = .content }.accessibilityIdentifier("retry")
            }
        case .partial: Label("部分数据：周二缺失，其他记录可用。", systemImage: "exclamationmark.triangle")
        case .offline: Label("离线缓存 · 更新于 09:30；连接后重试。", systemImage: "wifi.slash")
        case .permission:
            VStack(alignment: .leading) {
                Text("需要权限，允许后才能同步。")
                Button("使用本地记录") { phase = .content }
            }
        case .content:
            VStack(alignment: .leading, spacing: ProbeToken.related) {
                Text("本周重点").font(.headline)
                HStack(alignment: .firstTextBaseline, spacing: ProbeToken.inline) {
                    Text("30").font(.largeTitle).monospacedDigit()
                    Text("分钟已记录").font(.body)
                }
                Text("已知记录合计；缺失记录不参与总计。")
            }
            .padding(ProbeToken.group)
            .frame(maxWidth: .infinity, alignment: .leading)
            .background(Color(uiColor: .secondarySystemGroupedBackground), in: RoundedRectangle(cornerRadius: ProbeToken.group))
        }
    }
    private var chart: some View {
        Chart(ProbeData.readings) { row in
            if let value = row.value { BarMark(x: .value("日期", row.day), y: .value("分钟", value)) }
        }
        .foregroundStyle(Color(uiColor: .label))
        .chartXScale(domain: ProbeData.readings.map(\.day))
        .chartYScale(domain: 0...20)
        .chartXAxis { AxisMarks { _ in AxisGridLine(); AxisValueLabel().foregroundStyle(Color.primary) } }
        .chartYAxis { AxisMarks { _ in AxisGridLine(); AxisValueLabel().foregroundStyle(Color.primary) } }
        .frame(minHeight: 180)
        .accessibilityLabel("本周投入图表。周一12分钟，周二缺失，周三0分钟，周四18分钟。")
        .accessibilityIdentifier("weekly-chart")
    }
    private var readingsList: some View {
        VStack(alignment: .leading, spacing: ProbeToken.related) {
            ForEach(ProbeData.readings) { row in
                HStack(alignment: .firstTextBaseline) {
                    Text(row.day)
                    Text(row.display + (row.value == nil ? "" : " 分钟")).monospacedDigit()
                }
                .accessibilityElement(children: .combine)
            }
        }.accessibilityIdentifier("readings-list")
    }
    // Native toolbar owns the functional layer and adaptive material; no nested custom glass.
    private var floatingControl: some View {
        Button("刷新") { phase = .content }
            .accessibilityIdentifier("refresh")
    }
}
// A hard bottom edge keeps data readable as it approaches the floating tab bar.
// iOS26 API verified in the installed SwiftUI SDK interface; no effect on older systems.
struct ProbeScrollEdge: ViewModifier {
    @ViewBuilder func body(content: Content) -> some View {
        if #available(iOS 26.0, *) { content.scrollEdgeEffectStyle(.hard, for: .bottom) }
        else { content }
    }
}
struct Detail: View {
    let id: Int
    var body: some View {
        if let row = ProbeData.readings.first(where: { $0.id == id }) {
            List {
                Text(row.day).font(.title)
                Text(row.value == nil ? row.display : row.display + " 分钟")
                Text("使用系统返回，Tab 保留独立路径。")
            }.navigationTitle("投入详情")
        } else {
            Text("记录不存在或已不可访问。")
        }
    }
}
// Hybrid boundary: data and navigation stay with caller; no global router mutation.
struct LegacySummary: UIViewRepresentable {
    let summary: String
    func makeUIView(context: Context) -> UILabel {
        let label = UILabel()
        label.numberOfLines = 0
        label.font = .preferredFont(forTextStyle: .body)
        label.adjustsFontForContentSizeCategory = true
        label.textColor = .label
        return label
    }
    func updateUIView(_ uiView: UILabel, context: Context) { uiView.text = summary }
}
