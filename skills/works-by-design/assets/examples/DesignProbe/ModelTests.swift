import XCTest
import UIKit
@testable import DesignProbe
final class ModelTests: XCTestCase {
    func testBrandAssetPreservesBlueIdentityAcrossThemes() {
        for style in [UIUserInterfaceStyle.light, .dark] {
            let traits = UITraitCollection(userInterfaceStyle: style)
            let color = UIColor(named: "Brand", in: .main, compatibleWith: traits)!.resolvedColor(with: traits)
            var r: CGFloat = 0, g: CGFloat = 0, b: CGFloat = 0, a: CGFloat = 0
            XCTAssertTrue(color.getRed(&r, green: &g, blue: &b, alpha: &a))
            XCTAssertGreaterThan(b, g)
            XCTAssertGreaterThan(b, r)
        }
    }
    func testMissingIsDifferentFromZero() {
        XCTAssertEqual(ProbeData.readings[1].display, "缺失")
        XCTAssertEqual(ProbeData.readings[2].display, "0")
        XCTAssertNil(ProbeData.readings[1].value)
        XCTAssertEqual(ProbeData.readings[2].value, 0)
    }
    func testRoutesRequireExistenceAndPermission() {
        XCTAssertEqual(ProbeData.validRoute("0", permitted: true), 0)
        XCTAssertNil(ProbeData.validRoute("99", permitted: true))
        XCTAssertNil(ProbeData.validRoute("0", permitted: false))
        XCTAssertNil(ProbeData.validRoute("../0", permitted: true))
    }
    func testAvailableDataTotal() {
        XCTAssertEqual(ProbeData.readings.compactMap(\.value).reduce(0,+), 30)
        XCTAssertEqual(DataPhase.allCases.count, 7)
    }
}
