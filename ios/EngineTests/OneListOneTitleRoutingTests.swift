import XCTest
@testable import ModelRankingEngine

/// D-267: the engine stops listing `web-dev` while its family is `coding`'s, so the on-device model no longer sees
/// a surface that says "website". Measured on the golden set with build 9's hints, a website question then went to
/// `agentic-coding` or to `text_to_image`. Where `web-dev` is not served, `coding`'s description names the website
/// work, so such a question lands on `coding`, whose list `web-dev` repeated.
final class OneListOneTitleRoutingTests: OfflineTestCase {
    private let withWebDev = ["coding", "agentic-coding", "web-dev", "text_to_image"]
    private let withoutWebDev = ["coding", "agentic-coding", "text_to_image"]

    func testCodingNamesTheWebsiteWorkWhenWebDevIsNotServed() throws {
        let coding = try XCTUnwrap(CategoryHints.description("coding", within: withoutWebDev))
        XCTAssertTrue(coding.contains("website"), coding)
        XCTAssertTrue(coding.contains("landing page"), coding)
    }

    func testCodingIsUnchangedWhenWebDevIsServed() {
        XCTAssertEqual(CategoryHints.description("coding", within: withWebDev), CategoryHints.byID["coding"])
        XCTAssertEqual(CategoryHints.description("web-dev", within: withWebDev), CategoryHints.byID["web-dev"])
    }

    func testTheModelIsShownTheSameDescriptions() {
        let lines = CategoryHints.surfaceLines(for: withoutWebDev)
        XCTAssertTrue(lines.contains("- coding: \(CategoryHints.description("coding", within: withoutWebDev)!)"))
        XCTAssertFalse(lines.contains("- web-dev:"))
        XCTAssertEqual(lines.split(separator: "\n").count, withoutWebDev.count)
    }
}
