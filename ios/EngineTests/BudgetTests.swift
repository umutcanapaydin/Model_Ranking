//  #650 (release 1.2) -- the question's budget: read by the on-device model where it runs, from a stated
//  amount in code, by words in English and Turkish where no model reads the question; the cap always the
//  engine's (`/v1/budgets`); and the phone's own list cut to it as the engine cuts its picks.

import XCTest
#if canImport(FoundationModels)
import FoundationModels
#endif

@testable import ModelRankingEngine

/// The engine's budgets as `/v1/budgets` serves them today (`BUDGETS` in `recommend.py`).
private let served: [BudgetOption] = {
    let json = #"{"budgets": [{"id": "low", "blended_cap_per_m": 2.0}, {"id": "medium", "blended_cap_per_m": 8.0},"#
        + #"{"id": "unlimited", "blended_cap_per_m": null}]}"#
    // swiftlint:disable:next force_try
    return try! JSONDecoder().decode(BudgetList.self, from: Data(json.utf8)).budgets
}()

private let surfaces = ["coding", "assistant", "vision"]

/// The budget the wording tier reads: no model, as on a device without Apple Intelligence.
private func worded(_ question: String, options: [BudgetOption] = served) async -> AppliedBudget {
    let router = TieredRouter(model: nil, similarity: AnsweringWordingTier(surface: "coding"))
    return await router.route(question, within: surfaces, budgets: options).budget
}

/// The budget the model tier reads, the model having chosen `budget`.
private func modelled(_ question: String, budget: String?, options: [BudgetOption] = served) async -> AppliedBudget {
    let router = TieredRouter(model: BudgetReadingModelTier(surface: "coding", budget: budget),
                              similarity: SilentTier())
    return await router.route(question, within: surfaces, budgets: options).budget
}

final class BudgetReadingTests: OfflineTestCase {
    func testCheapWordsInEnglishAskForTheTightestCap() async {
        for question in ["cheapest good model for coding", "an affordable model to write emails",
                         "a low-cost chatbot", "I am on a budget, which coding model?", "inexpensive model for code"] {
            let budget = await worded(question)
            XCTAssertEqual(budget.id, "low", question)
            XCTAssertEqual(budget.cap, 2.0, question)
            XCTAssertEqual(budget.source, .words, question)
        }
    }

    func testCheapWordsInTurkishAskForTheTightestCap() async {
        for question in ["kodlama için ucuz bir model", "en ucuz kodlama modeli", "uygun fiyatlı bir sohbet modeli",
                         "bütçe dostu bir model", "UCUZA kod yazan yapay zekâ", "ekonomik bir model öner"] {
            let budget = await worded(question)
            XCTAssertEqual(budget.id, "low", question)
            XCTAssertEqual(budget.source, .words, question)
        }
    }

    func testAPricePerMillionTokensMapsToTheTightestCapItFitsUnder() async {
        let cases: [(String, String, BudgetSource)] = [
            ("a coding model under $2 per million tokens", "low", .perMillion(2)),
            ("coding model, $1.5 per 1M tokens at most", "low", .perMillion(1.5)),
            ("under $3 per million tokens for code", "medium", .perMillion(3)),
            ("a model for code at $8/1M", "medium", .perMillion(8)),
            ("milyon token başına 2 dolar altı bir kodlama modeli", "low", .perMillion(2)),
            ("1M token başına 5 dolardan ucuz model", "medium", .perMillion(5)),
            ("kodlama için 2,5 dolar / 1M token", "medium", .perMillion(2.5)),
        ]
        for (question, id, source) in cases {
            let budget = await worded(question)
            XCTAssertEqual(budget.id, id, question)
            XCTAssertEqual(budget.source, source, question)
        }
    }

    func testAPriceAboveEveryCapAppliesNone() async {
        let budget = await worded("a coding model under $20 per million tokens")

        XCTAssertEqual(budget.id, "unlimited")
        XCTAssertNil(budget.cap)
        XCTAssertEqual(budget.source, .aboveEveryCap(20))
    }

    func testAMonthlyPriceIsNotAPerTokenCap() async {
        for (question, amount) in [("a coding assistant for $20 a month", 20.0), ("cheap model, $10/month subscription", 10.0),
                                   ("ayda 20 dolar olan ucuz bir model", 20.0)] {
            let budget = await worded(question)
            XCTAssertEqual(budget.id, "unlimited", question)
            XCTAssertNil(budget.cap, question)
            XCTAssertEqual(budget.source, .monthly(amount), question)
        }
    }

    func testNoStatedBudgetIsUnlimitedAsBefore() async {
        for question in ["best model for coding", "a model for budget planning", "bütçe planlaması için bir model",
                         "kod yazan en iyi model", "gpt-4o or claude 3.5 for 2025?", "a 70b model for code"] {
            let budget = await worded(question)
            XCTAssertEqual(budget, .unlimited, question)
            XCTAssertNil(UIText.budgetLine(budget, .english), question)
        }
    }

    func testADollarAmountWithNoUnitAppliesNoneAndSaysSo() async {
        let budget = await worded("a coding model under $5")

        XCTAssertEqual(budget.id, "unlimited")
        XCTAssertEqual(budget.source, .unclearAmount(5))
    }

    func testTheModelsReadingIsUsedOnItsTier() async {
        // Golden rule 2: where the model reads the question, its reading stands, not the words'.
        let low = await modelled("something for code that will not cost me much", budget: "low")
        XCTAssertEqual(low.id, "low")
        XCTAssertEqual(low.cap, 2.0)
        XCTAssertEqual(low.source, .model)

        let none = await modelled("a cheap trick to learn python", budget: "unlimited")
        XCTAssertEqual(none, .unlimited, "the model read no price; the words are not asked over it")
    }

    func testTheModelsCapNeedsAQuestionThatTalksAboutPrice() async {
        // Measured on the on-device model (greedy, 69 questions): it set a cap on 50 of the 52 that
        // name no price, among them "best model for coding". A cap the question did not ask for hides
        // most of the list, so the model's choice stands only where the question talks about price.
        for (question, budget) in [("best model for coding", "low"), ("kodlama için en iyi model", "low"),
                                   ("which ai is best at fixing bugs in a large java project", "medium"),
                                   ("help me with my calculus homework on limits", "low")] {
            let read = await modelled(question, budget: budget)
            XCTAssertEqual(read, .unlimited, question)
            XCTAssertNil(UIText.budgetLine(read, .english), question)
        }
        for question in ["kodlama için ucuz bir model", "something for code that will not cost me much",
                         "a coding model whose price I can afford", "pahalı olmayan bir kod modeli"] {
            let read = await modelled(question, budget: "low")
            XCTAssertEqual(read.id, "low", question)
            XCTAssertEqual(read.source, .model, question)
        }
    }

    func testTheCapIsTheEnginesNeverTheModels() async throws {
        let json = #"{"budgets": [{"id": "low", "blended_cap_per_m": 1.5}, {"id": "unlimited", "blended_cap_per_m": null}]}"#
        let options = try JSONDecoder().decode(BudgetList.self, from: Data(json.utf8)).budgets

        let budget = await modelled("cheap coding model", budget: "low", options: options)

        XCTAssertEqual(budget.cap, 1.5, "the cap is read from /v1/budgets")
    }

    func testAnIdTheEngineDidNotServeIsNoReading() async {
        for raw in ["cheap", "LOW", "low ", "medium"] {
            let options = served.filter { $0.id != "medium" }
            let budget = await modelled("a model for code", budget: raw, options: options)
            XCTAssertEqual(budget, .unlimited, raw)
        }
    }

    func testAStatedAmountOverridesTheModel() async {
        let budget = await modelled("coding model, at most $3 per million tokens", budget: "low")

        XCTAssertEqual(budget.id, "medium")
        XCTAssertEqual(budget.source, .perMillion(3))
    }

    func testNoBudgetsReadAsksAtUnlimitedAndSaysWhy() async {
        let budget = await worded("cheapest model for coding", options: [])

        XCTAssertEqual(budget.id, "unlimited")
        XCTAssertNil(budget.cap)
        XCTAssertEqual(budget.source, .unreadable)
        XCTAssertNotNil(UIText.budgetLine(budget, .english))
        let none = await worded("best model for coding", options: [])
        XCTAssertEqual(none, .unlimited)
    }

    func testTheSchemaOffersExactlyTheServedBudgetIdsLast() throws {
        XCTAssertEqual(ModelOutputBoundary.budgetChoices(for: served), ["low", "medium", "unlimited"])
        XCTAssertEqual(ModelOutputBoundary.budgetChoices(for: []), [])
        let guidance = ModelOutputBoundary.budgetGuidance(served)
        XCTAssertTrue(guidance.contains("low for a price up to $2 per million tokens, or for a cheap"), guidance)
        XCTAssertTrue(guidance.contains("medium for a price up to $8 per million tokens"), guidance)
        #if canImport(FoundationModels)
        if #available(iOS 26.0, macOS 26.0, *) {
            // The budget is read in its own pass: measured, a budget field in the routing schema moved the
            // search reading on 8 of 49 golden questions. The routing schema is the one measured before 1.2.
            let routing = try JSONEncoder().encode(try ModelRouter.schema(for: surfaces))
            let without = try XCTUnwrap(try JSONSerialization.jsonObject(with: routing) as? [String: Any])
            XCTAssertNil(try RefinementBoundaryTests.closedChoices(in: without)["budget"])
            XCTAssertEqual((without["x-order"] as? [String])?.last, "request")
            let data = try JSONEncoder().encode(try XCTUnwrap(try ModelRouter.budgetSchema(for: served)))
            let root = try XCTUnwrap(try JSONSerialization.jsonObject(with: data) as? [String: Any])
            XCTAssertEqual(try RefinementBoundaryTests.closedChoices(in: root)["budget"], ["low", "medium", "unlimited"])
            XCTAssertEqual(root["x-order"] as? [String], ["budget"], "the budget pass asks for the budget alone")
            XCTAssertNil(try ModelRouter.budgetSchema(for: []), "no budgets served, no budget pass")
        }
        #endif
    }
}

final class BudgetLineTests: OfflineTestCase {
    func testTheLineSaysWhichBudgetAndFromWhatInBothLanguages() async {
        let low = await worded("cheapest good model for coding")
        XCTAssertEqual(UIText.budgetLine(low, .english), "Budget from your question: up to $2 per 1M tokens.")
        XCTAssertEqual(UIText.budgetLine(low, .turkish), "Sorundaki bütçe: 1M token başına en fazla $2.")

        let three = await worded("under $3 per million tokens for code")
        XCTAssertEqual(UIText.budgetLine(three, .english),
                       "Budget from your question: up to $3 per 1M tokens. The engine's nearest budget is up to $8, "
                       + "so models priced up to $8 are shown.")
        XCTAssertTrue(UIText.budgetLine(three, .turkish)?.contains("en fazla $8") == true)

        let monthly = await worded("a coding assistant for $20 a month")
        XCTAssertEqual(UIText.budgetLine(monthly, .english),
                       "$20 a month is a subscription price, not a price per token, so no budget is applied.")
        XCTAssertTrue(UIText.budgetLine(monthly, .turkish)?.hasPrefix("Ayda $20 bir abonelik fiyatı") == true)
    }

    func testDroppingTheBudgetAsksAgainAtUnlimitedAndSaysSo() {
        XCTAssertEqual(AppliedBudget.dropped.id, "unlimited")
        XCTAssertNil(AppliedBudget.dropped.cap)
        XCTAssertEqual(UIText.budgetLine(.dropped, .english), "Budget removed: every price is shown.")
        XCTAssertEqual(UIText.budgetLine(.dropped, .turkish), "Bütçe kaldırıldı: tüm fiyatlar gösteriliyor.")
        XCTAssertEqual(UIText.dropBudget(.english), "Show every price")
        XCTAssertEqual(UIText.dropBudget(.turkish), "Tüm fiyatları göster")
    }

    func testTheBestQualitySentenceSaysWithinYourBudgetOnlyUnderACap() {
        let fact: [String: Any] = ["reason": "highest_score", "benchmark": "SWE-bench", "unit": "%"]

        XCTAssertEqual(whySentence(fact, in: .english), "The highest score on SWE-bench of all the models ranked here.")
        XCTAssertEqual(whySentence(fact, in: .english, withinBudget: true),
                       "The highest score on SWE-bench of the models within your budget.")
        XCTAssertEqual(whySentence(fact, in: .turkish, withinBudget: true),
                       "Bütçene uyan modeller arasında SWE-bench üzerindeki en yüksek puan.")
    }
}

final class BudgetListTests: OfflineTestCase {
    private func entry(_ id: String, price: Double?, place: Int) -> CombinedEntry {
        CombinedEntry(model: StandingModel(id: id, display: id, vendor: "v", blendedPerM: price, accessibility: nil),
                      positions: [], place: place)
    }

    private var entries: [CombinedEntry] {
        [entry("a", price: 12, place: 1), entry("b", price: 2, place: 2), entry("c", price: nil, place: 3),
         entry("d", price: 0.4, place: 4), entry("e", price: 2.01, place: 5)]
    }

    func testOverTheCapAndUnpricedModelsAreLeftOutAndCounted() async {
        let low = await worded("cheapest good model for coding")

        let rows = withinBudget(entries, budget: low, priced: true)

        XCTAssertEqual(rows.entries.map(\.model.id), ["b", "d"], "a model at exactly the cap fits; above it, or unpriced, does not")
        XCTAssertEqual(rows.leftOut, 3)
        XCTAssertEqual(rows.fit, .capped(2))
        XCTAssertEqual(rows.entries.map(\.place), [2, 4], "each row keeps its place among all the shared models")
        XCTAssertEqual(UIText.budgetFit(rows, of: 5, .english),
                       "2 of 5 fit your budget of up to $2 per 1M tokens; 3 over it or with no price are left out. "
                       + "Places are among all 5.")
        XCTAssertTrue(UIText.budgetFit(rows, of: 5, .turkish)?.hasPrefix("5 modelin 2 tanesi") == true)
    }

    func testAQualityOnlySurfaceIsUntouchedAndSaysSo() async {
        let low = await worded("cheapest good model for coding")

        let rows = withinBudget(entries, budget: low, priced: false)

        XCTAssertEqual(rows.entries, entries)
        XCTAssertEqual(rows.leftOut, 0)
        XCTAssertEqual(rows.fit, .qualityOnly)
        XCTAssertNotNil(UIText.budgetFit(rows, of: 5, .english))
    }

    func testNoCapLeavesEveryRowAndSaysNothing() {
        let rows = withinBudget(entries, budget: .unlimited, priced: true)

        XCTAssertEqual(rows.entries, entries)
        XCTAssertEqual(rows.fit, .noCap)
        XCTAssertNil(UIText.budgetFit(rows, of: 5, .english))
    }
}
