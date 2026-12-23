//  Budget.swift — the budget a question is asked at (#650, release 1.2).
//
//  The owner's 1.2 item, translated: "Budget: the phone sends the question with its budget, and the
//  answer fits the budget." Since M13-W3 every question was asked at `unlimited`: the budget strip
//  was removed and nothing replaced it. Now the question itself says it ("the cheapest good model for
//  coding", "kodlama için ucuz bir model", "under $3 per million tokens"), and:
//
//  - the on-device model reads it, as one more closed field of its generation schema: one of the ids
//    `/v1/budgets` serves, and nothing else (`ModelOutputBoundary`, D-126, golden rule 2);
//  - a stated amount is read here, in code, because a number is exact: a price per million tokens maps
//    to the tightest cap the engine has that the amount fits under (at or below the cap), and a
//    monthly price is NOT a per-token cap, so it applies none and the screen says so;
//  - where no model reads the question, a short list of words in English and Turkish is the fallback;
//  - the CAP is always the engine's, from `/v1/budgets` (D-134), never a number the model wrote and
//    never one typed here. With no budgets read, the question is asked at `unlimited` and the screen
//    says why.
//
//  What leaves the phone is one of the engine's own budget ids, as the surface id does (INV-64): what
//  was typed never does. `AppliedBudget` is built only in this file (`make client-decls`' provenance),
//  so its id is always an id the engine served, or `unlimited`.
//
//  The phone's own list then keeps only the models whose price fits the cap (`withinBudget`): a
//  comparison against the engine's cap, as the engine's `eligible_for` makes it, and no arithmetic.

import Foundation

/// One budget as `/v1/budgets` publishes it (D-134). `blendedCapPerM` is `nil` for `unlimited`: the
/// ABSENCE of a cap, not a very large one, and nothing here turns it into a number to compare against.
struct BudgetOption: Codable, Equatable, Identifiable {
    let id: String
    let blendedCapPerM: Double?

    enum CodingKeys: String, CodingKey {
        case id
        case blendedCapPerM = "blended_cap_per_m"
    }
}

struct BudgetList: Codable {
    let budgets: [BudgetOption]
}

/// Where the budget on screen came from: what the line under the question says.
enum BudgetSource: Equatable {
    /// The question named no budget: asked at `unlimited`, exactly as before 1.2, and nothing is said.
    case none
    /// The on-device model read a budget in the question.
    case model
    /// The words read one, where no on-device model read the question ("cheap", "ucuz").
    case words
    /// The question named a price per million tokens; the cap is the engine's tightest that it fits under.
    case perMillion(Double)
    /// A price per million tokens above every cap the engine has: no cap applies.
    case aboveEveryCap(Double)
    /// A monthly or subscription price, which is not a price per token: no cap applies.
    case monthly(Double)
    /// A dollar amount that says neither per million tokens nor per month: no cap applies.
    case unclearAmount(Double)
    /// The question asked for a budget, but the engine's budgets could not be read.
    case unreadable
    /// The reader dropped the budget the question set.
    case dropped
}

/// The budget a question is asked at: one of the engine's budget ids, its cap from `/v1/budgets`, and
/// where it came from. Built only in this file.
struct AppliedBudget: Equatable {
    let id: String
    /// The engine's cap in blended dollars per 1M tokens; `nil` for `unlimited`.
    let cap: Double?
    let source: BudgetSource

    fileprivate init(id: String, cap: Double?, source: BudgetSource) {
        self.id = id
        self.cap = cap
        self.source = source
    }

    /// The engine's id for no cap (`BUDGETS` in `src/app/workflows/recommend.py`), what every question
    /// was asked at before 1.2.
    static let unlimitedID = "unlimited"
    static let unlimited = AppliedBudget(id: unlimitedID, cap: nil, source: .none)

    /// No cap, and why: the question named a price that sets none, or the reader dropped the budget.
    fileprivate static func uncapped(_ source: BudgetSource, _ options: [BudgetOption]) -> AppliedBudget {
        AppliedBudget(id: options.first { $0.blendedCapPerM == nil }?.id ?? unlimitedID, cap: nil, source: source)
    }

    /// The reader dropped the question's budget: asked again at `unlimited`.
    static let dropped = AppliedBudget(id: unlimitedID, cap: nil, source: .dropped)

    /// Whether a cap applies: the list is filtered and the line offers to drop it.
    var capped: Bool { cap != nil }

    /// The on-device model's choice, kept only if it is an id the engine served (D-126's boundary, as
    /// `ModelOutputBoundary` keeps a surface). Anything else is no reading, never a guess.
    static func chosen(byModel raw: String?, among options: [BudgetOption]) -> AppliedBudget? {
        guard let raw, let option = options.first(where: { $0.id == raw }) else { return nil }
        guard let cap = option.blendedCapPerM else { return .uncapped(.none, options) }
        return AppliedBudget(id: option.id, cap: cap, source: .model)
    }

    /// The budget for a routed question.
    ///
    /// 1. A price per million tokens stated in the question sets the cap, on every tier: the tightest
    ///    the engine has that the amount fits under, or none above them all.
    /// 2. A monthly price sets none (it is not a per-token cap), and says so.
    /// 3. On the model tier, the model's reading (`model`, already through the boundary).
    /// 4. Otherwise, the fallback words ask for the tightest cap.
    /// 5. A dollar amount with no unit sets none, and says so.
    static func read(_ question: String, tier: RoutingTier, model: AppliedBudget?,
                     options: [BudgetOption]) -> AppliedBudget {
        let amounts = BudgetWords.amounts(question)
        let cheap = BudgetWords.asksCheap(question)
        let talksPrice = BudgetWords.talksAboutPrice(question)
        let asked = !amounts.isEmpty || cheap || (talksPrice && (model?.capped ?? false))
        guard !options.isEmpty else { return asked ? uncapped(.unreadable, options) : .unlimited }
        for amount in amounts {
            if case let .perMillion(value) = amount {
                guard let option = tightest(options, atLeast: value), let cap = option.blendedCapPerM else {
                    return uncapped(.aboveEveryCap(value), options)
                }
                return AppliedBudget(id: option.id, cap: cap, source: .perMillion(value))
            }
        }
        for amount in amounts {
            if case let .monthly(value) = amount { return uncapped(.monthly(value), options) }
        }
        // Golden rule 2: the model reads which budget; measured, it also set one on 50 of 52 questions
        // that name no price, so its cap stands only where the question talks about price at all.
        if tier == .model, talksPrice, let model, model.capped { return model }
        if tier != .model, cheap, let option = tightest(options, atLeast: nil), let cap = option.blendedCapPerM {
            return AppliedBudget(id: option.id, cap: cap, source: .words)
        }
        for amount in amounts {
            if case let .unclear(value) = amount { return uncapped(.unclearAmount(value), options) }
        }
        return .unlimited
    }

    /// The capped budget with the smallest cap at or above `amount` (any cap when `amount` is nil), by
    /// comparison alone.
    static func tightest(_ options: [BudgetOption], atLeast amount: Double?) -> BudgetOption? {
        var best: BudgetOption?
        for option in options {
            guard let cap = option.blendedCapPerM else { continue }
            if let amount, cap < amount { continue }
            if let held = best?.blendedCapPerM, held <= cap { continue }
            best = option
        }
        return best
    }
}

/// What a question says about price, read in code: the fallback where no model reads it, and the
/// stated amounts, which are exact on every tier.
enum BudgetWords {
    /// A dollar amount and what it is per.
    enum Amount: Equatable {
        case perMillion(Double)
        case monthly(Double)
        case unclear(Double)
    }

    /// Words that ask for a cheap model, folded (no case, no diacritics) and matched from a word's
    /// start, so "ucuz" reads "ucuza" and "cheap" reads "cheapest". A bare "budget" or "bütçe" is NOT
    /// one: "a model for budget planning" names a task, not a price.
    static let cheapWords = [
        "cheap", "affordable", "inexpensive", "low cost", "lowest cost", "low price", "lowest price",
        "least expensive", "not expensive", "economical", "budget friendly", "on a budget", "tight budget",
        "low budget", "small budget", "limited budget", "budget model", "budget option",
        "ucuz", "uygun fiyat", "hesapli", "hesaplı", "ekonomik", "dusuk maliyet", "dusuk fiyat",
        "pahali olmayan", "pahalı olmayan", "butce dostu", "butceye uygun", "dusuk butce", "kisitli butce",
        "kısıtlı butce", "butcem az", "butcem kisitli", "butcem kısıtlı",
    ]

    /// Words that talk about price at all, cheap or not, folded and matched from a word's start: the
    /// question a model's budget may be read from.
    static let priceWords = [
        "cost", "price", "pricing", "afford", "budget", "expensive", "money", "spend", "pay", "fee", "free",
        "fiyat", "pahali", "butce", "para ", "paraya", "parasi", "maliyet", "ucret", "odeme", "masraf",
    ]

    /// What follows or precedes an amount to make it a price per million tokens, or per month.
    static let perMillionWords = ["million", "milyon", "1m", "mtok"]
    static let monthlyWords = ["month", "/mo", "subscription", " aylik", " aylık", " ayda", "/ay", " her ay", " abonelik"]
    /// What makes a number a dollar amount.
    static let dollarWords = ["$", "usd", "dollar", "dolar"]

    /// The question folded: lower case, no diacritics, every run of non-letters but `$`, `/` and the
    /// decimal marks one space, padded with a space at each end.
    static func folded(_ question: String) -> String {
        let lowered = question.folding(options: [.caseInsensitive, .diacriticInsensitive], locale: Locale(identifier: "en_US_POSIX"))
        var out = " "
        for character in lowered {
            if character.isLetter || character.isNumber || "$/.,".contains(character) {
                out.append(character)
            } else if out.last != " " {
                out.append(" ")
            }
        }
        return out + " "
    }

    /// Whether the question asks for a cheap model.
    static func asksCheap(_ question: String) -> Bool {
        let text = folded(question)
        return cheapWords.contains { text.contains(" " + folded($0).trimmingCharacters(in: .whitespaces)) }
    }

    /// Whether the question talks about price: a cheap word, a price word or a dollar amount.
    static func talksAboutPrice(_ question: String) -> Bool {
        let text = folded(question)
        return asksCheap(question) || !amounts(question).isEmpty
            || priceWords.contains { text.contains(" " + $0) }
    }

    /// Every dollar amount in the question, in order, with what it is per.
    static func amounts(_ question: String) -> [Amount] {
        let text = Array(folded(question))
        var found: [Amount] = []
        var index = 0
        while index < text.count {
            guard text[index].isASCII, text[index].isNumber else {
                index += 1
                continue
            }
            let start = index
            while index < text.count, text[index].isASCII, text[index].isNumber || ".,".contains(text[index]) {
                index += 1
            }
            // A trailing mark ends a sentence, not a number.
            var end = index
            while end > start, ".,".contains(text[end - 1]) { end -= 1 }
            // A number joined to a letter is a name or a unit ("1m", "4o", "70b"), not an amount.
            if end < text.count, text[end].isLetter { continue }
            let digits = String(text[start..<end]).replacingOccurrences(of: ",", with: ".")
            guard let value = Double(digits), value.isFinite else { continue }
            let before = String(text[max(0, start - 24)..<start])
            let after = String(text[end..<min(text.count, end + 40)])
            let near = String(text[max(0, start - 3)..<start]) + String(text[end..<min(text.count, end + 9)])
            guard dollarWords.contains(where: { near.contains($0) }) else { continue }
            found.append(kind(value, before: before, after: after))
        }
        return found
    }

    /// What an amount is per: the nearer unit after it, else one before it.
    private static func kind(_ value: Double, before: String, after: String) -> Amount {
        let million = perMillionWords.compactMap { after.range(of: $0)?.lowerBound }.min()
        let month = monthlyWords.compactMap { after.range(of: $0)?.lowerBound }.min()
        switch (million, month) {
        case let (million?, month?): return million < month ? .perMillion(value) : .monthly(value)
        case (.some, nil): return .perMillion(value)
        case (nil, .some): return .monthly(value)
        case (nil, nil):
            if perMillionWords.contains(where: { before.contains($0) }) { return .perMillion(value) }
            if monthlyWords.contains(where: { before.contains($0) }) { return .monthly(value) }
            return .unclear(value)
        }
    }
}

// MARK: - The phone's own list under the budget

/// Whether a budget narrows a list, and why not where it does not.
enum BudgetFit: Equatable {
    /// No cap: every row stays.
    case noCap
    /// The surface is ranked on quality only (`priced: false`, D-218 clause 1): no price, so no budget
    /// applies, as the engine applies none there.
    case qualityOnly
    /// The rows over the cap, or with no price, are left out.
    case capped(Double)
}

/// The combined list's rows under the budget, and how many were left out.
struct BudgetedRows: Equatable {
    let entries: [CombinedEntry]
    let leftOut: Int
    let fit: BudgetFit
}

/// The rows a reader on `budget` is shown, as the engine's `eligible_for` decides it: on a priced
/// surface, a model whose blended price is above the cap is left out, and so is one with no price
/// (nothing says it fits); on a surface ranked on quality only, nothing is. Each row keeps its place
/// among all the shared models: the budget hides rows, it does not re-rank them (D-167, as the access
/// filter does).
func withinBudget(_ entries: [CombinedEntry], budget: AppliedBudget, priced: Bool?) -> BudgetedRows {
    guard let cap = budget.cap else { return BudgetedRows(entries: entries, leftOut: 0, fit: .noCap) }
    guard priced != false else { return BudgetedRows(entries: entries, leftOut: 0, fit: .qualityOnly) }
    let kept = entries.filter { entry in
        guard let price = entry.model.blendedPerM else { return false }
        return price <= cap
    }
    return BudgetedRows(entries: kept, leftOut: entries.count - kept.count, fit: .capped(cap))
}
