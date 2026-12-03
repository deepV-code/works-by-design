import Foundation
// Original: C4-16 / E4-22 / F5. Canonical mapping in G3_DESIGN_SYSTEM_TRACEABILITY.csv.
enum DataPhase: String, CaseIterable, Identifiable {
    case loading, content, empty, failure, partial, offline, permission
    var id: String { rawValue }
    var title: String {
        switch self {
        case .loading: return "加载中"
        case .content: return "已加载数据"
        case .empty: return "暂无记录"
        case .failure: return "加载失败"
        case .partial: return "部分数据"
        case .offline: return "离线缓存"
        case .permission: return "需要权限"
        }
    }
}
struct Reading: Identifiable, Equatable {
    let id: Int
    let day: String
    let value: Double?
    var display: String { value.map { String(format: "%.0f", $0) } ?? "缺失" }
}
struct ProbeData {
    static let readings = [Reading(id: 0, day: "周一", value: 12), Reading(id: 1, day: "周二", value: nil), Reading(id: 2, day: "周三", value: 0), Reading(id: 3, day: "周四", value: 18)]
    static func validRoute(_ text: String, permitted: Bool) -> Int? {
        guard permitted, let id = Int(text), readings.contains(where: { $0.id == id }) else { return nil }
        return id
    }
}
