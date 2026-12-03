import XCTest
final class ProbeUITests: XCTestCase {
    func launch(_ args: [String] = []) -> XCUIApplication {
        let app = XCUIApplication(); app.launchArguments = ["--light", "--default-type"] + args; app.launch(); return app
    }
    func capture(_ name: String) {
        let attachment = XCTAttachment(screenshot: XCUIScreen.main.screenshot())
        attachment.name = name; attachment.lifetime = .keepAlways; add(attachment)
    }
    func testDashboardAndNavigation() {
        let app = launch()
        XCTAssertTrue(app.staticTexts["工作节奏与本周投入概览"].waitForExistence(timeout: 10))
        app.swipeUp()
        app.buttons["open-detail"].tap()
        XCTAssertTrue(app.navigationBars["投入详情"].waitForExistence(timeout: 5))
        app.tabBars.buttons["记录"].tap()
        app.tabBars.buttons["概览"].tap()
        XCTAssertTrue(app.navigationBars["投入详情"].exists)
        capture("navigation-retained")
    }
    func testBrandChange() {
        let app = launch(); app.buttons["settings"].tap()
        XCTAssertTrue(app.staticTexts["hybrid-summary"].waitForExistence(timeout: 5))
        let brandSwitch = app.switches["brand-toggle"]
        brandSwitch.coordinate(withNormalizedOffset: CGVector(dx: 0.94, dy: 0.5)).tap()
        XCTAssertEqual(brandSwitch.value as? String, "1")
        app.buttons["完成"].tap()
        XCTAssertEqual(app.staticTexts["brand-label"].label, "品牌：梅紫")
        capture("alternate-brand")
    }
    func testErrorRecovery() {
        let app = launch()
        app.buttons["phase-picker"].tap(); app.buttons["加载失败"].tap()
        XCTAssertTrue(app.buttons["retry"].waitForExistence(timeout: 5))
        app.buttons["retry"].tap()
        XCTAssertTrue(app.staticTexts["本周重点"].exists)
        capture("recovered-state")
    }
    func testMissingValueDetail() {
        let app = launch()
        app.tabBars.buttons["记录"].tap()
        app.buttons["周二"].tap()
        XCTAssertTrue(app.staticTexts["缺失"].waitForExistence(timeout: 5))
        XCTAssertFalse(app.staticTexts["缺失 分钟"].exists)
        capture("missing-value-detail")
    }
    func testRequiredDataStates() {
        let app = launch()
        for (menu, expected) in [("暂无记录", "暂无记录，添加第一项任务后显示。"), ("部分数据", "部分数据：周二缺失，其他记录可用。"), ("离线缓存", "离线缓存 · 更新于 09:30；连接后重试。"), ("需要权限", "需要权限，允许后才能同步。")] {
            app.buttons["phase-picker"].tap(); app.buttons[menu].tap()
            XCTAssertTrue(app.staticTexts[expected].waitForExistence(timeout: 5))
        }
        app.buttons["使用本地记录"].tap()
        XCTAssertTrue(app.staticTexts["本周重点"].exists)
        capture("data-states-recovered")
    }
    func testDarkAppearance() {
        let app = launch(["--dark"])
        XCTAssertTrue(app.staticTexts["本周重点"].waitForExistence(timeout: 5))
        capture("dark-dashboard")
    }
    func testLargestTypeAndReducedMotion() {
        let app = launch(["--large", "--reduce-motion"])
        XCTAssertTrue(app.staticTexts["工作节奏与本周投入概览"].waitForExistence(timeout: 5))
        capture("largest-type-top")
        for _ in 0..<4 { app.swipeUp() }
        XCTAssertTrue(app.staticTexts["动效：简化"].exists)
        XCTAssertFalse(app.otherElements["weekly-chart"].exists)
        capture("largest-type-bottom")
    }
    func testRTLAndLandscape() {
        let app = launch(["--rtl"])
        XCUIDevice.shared.orientation = .landscapeLeft
        XCTAssertTrue(app.staticTexts["本周重点"].waitForExistence(timeout: 5))
        capture("rtl-landscape")
        XCUIDevice.shared.orientation = .portrait
    }
    func testAccessibilityAudit() throws {
        let app = launch()
        XCTAssertTrue(app.staticTexts["本周重点"].waitForExistence(timeout: 5))
        if #available(iOS 17.0, *) { try app.performAccessibilityAudit(for: [.contrast, .elementDetection, .hitRegion, .sufficientElementDescription, .trait]) }
        capture("accessibility-dashboard")
    }
}
