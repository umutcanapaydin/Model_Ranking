//  ContentView.swift — the home screen (M8-W2; the front door rebuilt at M13-W3).
//
//  M13-W3, REQ-ASK-001..004. The owner, translated from Turkish: *"it felt like a search bar, not an
//  AI"*. The question field is now the only input on the home screen. The category strip and the
//  budget strip are gone: the council removed the budget strip unanimously, and the nine surfaces
//  moved behind a `Change` sheet reached from the matched-surface row, which keeps the correction
//  D-126 requires. The model-name filter moved to the full ranking. Two text fields on one screen
//  is why the question bar read as the weaker of two search boxes.
//
//  Every decision this screen makes lives in the Engine, where `swift test` runs it
//  (`FrontDoor.swift`, `Uncertainty.swift`). This file renders.
//
//  Why the picks stay above the list, and it is a product decision rather than a layout habit: the
//  three picks answer three different questions, and on today's data the score-ordered top 5 for
//  `coding` is four models above $8/1M while `best_value` — 3.5 points off the leader at 84% less —
//  does not appear in it at all. A screen showing only the ranked list would lose the claim the
//  product is making.

import SwiftUI

/// How many ranking rows the home screen previews before "See all".
private let homePreviewCount = 5

struct ContentView: View {
    @State private var state: LoadState = .idle
    /// Fetched from the engine on every load, never listed here. See `EngineClient.categories()`.
    @State private var categories: [Category] = []
    @State private var task = "coding"
    /// What the reader is typing, and what they had typed when they last asked (D-126).
    @State private var question = ""
    @State private var asked = ""
    @State private var routing: RoutingOutcome?
    @State private var routingInFlight = false
    /// REQ-ASK-001. Explicit, because the field used to give no visible response to a tap and never
    /// raised the software keyboard (handover §3.3). The field, its icon and the send button all
    /// act on this one binding.
    @FocusState private var questionFocused: Bool
    /// REQ-ASK-004. Every load takes a ticket, and only the latest may change the screen.
    @State private var gate = RequestGate()
    /// REQ-ASK-004 for the QUESTION (M13-W3 review BLOCKING-2): routing is the slow half of a
    /// question, and a `Change` selection made while it runs retires its ticket.
    @State private var routingGate = RequestGate()
    /// A reload after the first: the answers stay on screen and the progress shows in the card,
    /// rather than the whole screen, question field included, being replaced by a spinner.
    @State private var reloading = false
    /// The `Change` sheet (REQ-ASK-002).
    @State private var choosingSurface = false
    /// REQ-GAP-001/002 (M14-W3). What people asked that nothing here measures, kept on this device.
    @State private var gaps = GapRegisterStore.onDevice.load()
    @State private var showingGaps = false
    /// #260: the Credits screen, every publisher the boards credit.
    @State private var showingCredits = false
    /// #481: the guide behind the Apple Intelligence caption.
    @State private var showingIntelligenceGuide = false
    /// D-167/D-168 (M17-W5). Every board's standings, kept on this device for a day and fetched the
    /// same way whatever the reader asks, and the refinements the reader removed from this question.
    @State private var standings: Standings?
    @State private var standingsInFlight = false
    /// #70: bumped whenever `standings` is replaced, so the plan's memo knows without comparing them.
    @State private var standingsStamp = 0
    /// When the standings on screen reached this phone (review M3, #72).
    @State private var standingsFetchedAt: Date?
    /// #288 (D-202 clause 5): when the answer on screen is one kept from an earlier visit because the
    /// engine could not be reached, the time it arrived; `nil` for an answer the engine just sent.
    @State private var answerKeptAt: Date?
    @State private var planMemo = PlanMemo()
    /// M20-W4 (Ruling A): the second coding surface's family list, planned beside the first.
    @State private var pairedPlanMemo = PlanMemo()
    /// M20-W4 (D-188 clause 5): the primary board's own answer, one tap from the combined list.
    @State private var showingPrimaryAnswer = false
    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    @State private var removedRefinements: Set<Refinement> = []
    @Environment(\.dynamicTypeSize) private var typeSize
    /// New finding A (M18-W2): the surfaces whose combined list shows every row, not its top ten;
    /// one per list, so coding's two expand apart (the W4 review's M7).
    @State private var expandedLists: Set<String> = []
    /// D-188 clause 5 (the W4 review's M4): the reader chose the surface on screen, from "Change" or
    /// an alternative, so it gets its family list too. The launch screen answers no one yet.
    @State private var chosenByReader = false
    /// D-169 (M18-W3): a question read as not a search, or one the app is not sure about, held
    /// for the reader instead of answered.
    @State private var held: HeldReading?
    /// #78: the reader's filter on the combined list. Kept across questions: it is a preference.
    @State private var onlyAPIOrOpenWeights = false
    /// The reader's language. `@AppStorage` so the choice survives a relaunch — a flag switch that
    /// forgets is a flag switch nobody uses twice.
    @AppStorage("language") private var language: Language = .english
    private let router = TieredRouter.forThisLaunch()
    /// Whether the on-device tier can run here, said as quiet help when it cannot. Read again each
    /// time the app comes back to the front (#220): the reader can turn Apple Intelligence on or off,
    /// or its model finish downloading, while the app runs.
    @State private var onDevice = TieredRouter.onDeviceStateForThisLaunch()
    @Environment(\.scenePhase) private var scenePhase
    /// #650 (1.2): the budget the engine is asked at. `unlimited` until a question names one, as every
    /// question was asked since the budget strip went (M13-W3). It is assigned only the routed question's
    /// budget, one of the ids `/v1/budgets` served, or `unlimited` when the reader drops it: never anything
    /// typed (INV-64, held by `make client-decls`).
    @State private var budget = "unlimited"
    /// The budget behind `budget`: its cap and where it came from, for the line under the question and the
    /// phone's own list.
    @State private var appliedBudget: AppliedBudget = .unlimited
    /// `/v1/budgets`, read once a launch. Empty until it is read; a question that names a budget then is
    /// asked at `unlimited`, and the line says why.
    @State private var budgetOptions: [BudgetOption] = []

    enum LoadState {
        case idle, loading
        case loaded([Answer], orderingNote: String)
        case failed(EngineError)
    }

    private let client = EngineClient()

    var body: some View {
        NavigationStack {
            Group {
                switch state {
                case .idle, .loading:
                    ProgressView(UIText.loading(language)).tint(Design.accent)
                case let .loaded(answers, note):
                    home(answers, orderingNote: note)
                case let .failed(error):
                    failure(error)
                }
            }
            .toolbar {
                // REQ-GAP-002: the owner reads the register here, most-asked first.
                ToolbarItem(placement: .topBarLeading) {
                    // #63 finding 14: the icon alone said nothing; it carries a visible label now.
                    // A `Label` shows its icon alone in the bar, so the two are laid out by hand.
                    Button { showingGaps = true } label: {
                        HStack(spacing: 5) {
                            Image(systemName: "tray.full")
                            Text(UIText.gapsButton(language))
                        }
                        .font(.footnote)
                        .padding(.horizontal, 4)
                    }
                    .accessibilityLabel(UIText.gapsTitle(language))
                    .accessibilityIdentifier("gaps")
                }
                ToolbarItem(placement: .topBarTrailing) {
                    // D-136. Two flags, because a flag is the one label that needs no language to
                    // read — which is the whole problem this milestone is about.
                    Picker("", selection: $language) {
                        ForEach(Language.allCases) { option in
                            Text(option.flag).tag(option)
                        }
                    }
                    .pickerStyle(.segmented)
                    .frame(width: 96)
                }
            }
            .background(Design.canvas)
            .toolbarBackground(Design.canvas, for: .navigationBar)
            .toolbarBackground(.visible, for: .navigationBar)
            .navigationTitle(UIText.title(language))
            .navigationBarTitleDisplayMode(.inline)
            // #63 finding 4: the bar repeated the headline under it. The title stays for the back
            // button and VoiceOver; the bar shows nothing in its place.
            .toolbar { ToolbarItem(placement: .principal) { Text("").accessibilityHidden(true) } }
            .sheet(isPresented: $choosingSurface) { surfaceSheet }
            .sheet(isPresented: $showingGaps) { gapSheet }
            .sheet(isPresented: $showingCredits) { creditsSheet }
            .sheet(isPresented: $showingIntelligenceGuide) { intelligenceGuideSheet }
            .task { await load() }
            .onChange(of: scenePhase) { _, phase in
                if phase == .active { onDevice = TieredRouter.onDeviceStateForThisLaunch() }
            }
        }
        .tint(Design.accent)
    }

    // MARK: - Home

    @ViewBuilder
    private func home(_ answers: [Answer], orderingNote: String) -> some View {
        // Computed once here rather than in the `ForEach`, so the footer below can ask "is this the
        // first answer?" of the SAME list the reader is looking at.
        let ordered = orderAnswers(
            surfaces: answers.map(\.surface), selected: task
        ).compactMap { id in answers.first { $0.surface == id } }
        ScrollView {
            LazyVStack(alignment: .leading, spacing: 28) {
                // THE FRONT DOOR (D-126). The router picks the QUESTION; the engine answers it.
                // Nothing here says a model is good, and nothing typed leaves the device.
                VStack(alignment: .leading, spacing: 10) {
                    Text(UIText.heroTitle(language))
                        .font(.system(.largeTitle, design: .serif).weight(.medium))
                        .tracking(-0.7)
                        .foregroundStyle(Design.ink)
                        .fixedSize(horizontal: false, vertical: true)
                        // #63 finding 12: at the largest sizes the headline's last word broke from
                        // its question mark.
                        .minimumScaleFactor(0.6)
                    Text(UIText.heroSubtitle(language))
                        .font(.subheadline).foregroundStyle(Design.muted)
                }
                .padding(.top, 8)
                // ...and the question field started below the first screen. The headline is the one
                // text here that need not keep growing: the field and the answers still do.
                .dynamicTypeSize(...DynamicTypeSize.accessibility1)
                questionCard

                // D-169 (M18-W3): input read as not a search, or held for the reader to say, shows its
                // card and no ranking at all: the previous answer must not read as this one's.
                if let held {
                    readingCard(held)
                } else {
                // #288 (D-202 clause 5): an answer kept from an earlier visit says the day it arrived, so
                // it never reads as today's.
                if let keptAt = answerKeptAt {
                    Text(UIText.keptAnswer(fetchedAt: keptAt, language))
                        .font(.footnote).foregroundStyle(Design.muted)
                        .fixedSize(horizontal: false, vertical: true)
                        .accessibilityIdentifier("keptAnswer")
                }
                // D-168 clause 7 (M17-W5): several boards chosen, the product's combined list is the
                // answer; one board, today's cards below.
                // #70: planned when what it reads changes, not on every render (a keystroke is one).
                // D-188 clause 5: a question asked, or a surface the reader chose (read from no words),
                // gets its family list.
                let shown = plannedOutcome(routed: routing, chosen: chosenByReader ? task : nil,
                                           answers: answers.map(\.surface))
                let words = routing == nil ? nil : asked
                let plan = planMemo.plan(planInputs(for: shown, answers, question: words), standings: standings)
                // Ruling A (M20-W4): a coding question answers on two surfaces, and each gets its own
                // family list; neither leads, and the note under them says so. Both lists or neither
                // (`familyLists`): a paired surface that cannot combine leaves both answers as cards.
                let paired = pairedSurface(routed: shown?.categoryID, answers: ordered.map(\.surface))
                let pairedPlan: AnswerPlan? = paired.flatMap { surface in
                    pairedOutcome(shown, surface: surface).map { outcome in
                        pairedPlanMemo.plan(planInputs(for: outcome, answers, question: words), standings: standings)
                    }
                }
                let lists = familyLists(plan, paired: paired != nil, pairedPlan: pairedPlan)
                if let lists, !showingPrimaryAnswer {
                    combinedSection(lists.first, surface: shown?.categoryID ?? task,
                                    title: paired == nil ? nil : shown.map { surfaceTitle($0.categoryID) })
                    if let paired, let second = lists.second {
                        combinedSection(second, surface: paired, title: surfaceTitle(paired), isPaired: true)
                        if !orderingNote.isEmpty {
                            Text(orderingSentence(language)).font(.footnote).foregroundStyle(.secondary)
                        }
                    }
                    primaryToggle(showingPrimary: false)
                } else {
                if lists != nil {
                    primaryToggle(showingPrimary: true)
                }
                if case let .restorable(removed) = plan {
                    // Every refinement removed: the chips stay, so one tap puts a board back.
                    VStack(alignment: .leading, spacing: 8) {
                        Text(UIText.removedRefinements(language)).font(.footnote).foregroundStyle(Design.muted)
                        refinementChips(removed, removed: Set(removed))
                    }
                }
                // The surface the reader SELECTED speaks first. `task=coding` expands server-side
                // to two answers and `/v1` says in its own payload that their order carries no
                // meaning — so it always arrived alphabetically, and "Agentic coding" answered
                // every question about coding. Ordering ANSWERS is not the re-sorting Trap 1
                // forbids: that rule is about reordering models inside a ranking, which IS the
                // engine's answer.
                ForEach(ordered) { answer in
                    VStack(alignment: .leading, spacing: 12) {
                        // #63 finding 4: the row above already names the first surface ("Showing:
                        // Coding", or the question's echo), so its heading said it twice.
                        if answer.id != ordered.first?.id || answer.surface != (routing?.categoryID ?? task) {
                            SectionTitle(text: UIText.surface(id: answer.surface, engineTitle: answer.title, language))
                        }

                        if answer.picks.isEmpty && answer.ranking.isEmpty {
                            Card { emptyAnswer(answer) }
                        } else {
                            // REQ-UNC-001, the owner's ruling of 2026-09-15: every position is the
                            // RANGE the engine's own margin (D-138) cannot narrow. Computed ONCE per
                            // answer so the picks, the preview and the full list cannot disagree.
                            let info = category(for: answer)
                            let ranges = rankRanges(
                                answer.ranking.map(\.score), margin: info?.closeCallMargin
                            )
                            // D-143: on an anchored Elo surface the card's number is out of 100,
                            // and the line under it says what that 100 means.
                            let scale = anchoredScaleExplanation(
                                for: answer.metric, anchored: info?.scoreAnchor != nil, in: language
                            ) ?? scaleExplanation(for: answer.metric, in: language)
                            // #63 finding 1: one card per model, carrying every label it earned.
                            ForEach(pickCards(answer.picks)) { card in
                                PickRow(
                                    pick: card.lead,
                                    labels: card.labels,
                                    reasons: card.reasons,
                                    ranking: answer.ranking,
                                    scale: scale,
                                    language: language,
                                    ranges: ranges,
                                    secondaryBenchmark: info?.secondaryBenchmark,
                                    secondaryAgeDays: info?.secondaryAgeDays,
                                    anchor: info?.scoreAnchor,
                                    benchmark: answer.primaryBenchmark,
                                    closeCallMargin: info?.closeCallMargin,
                                    minQuality: info?.minQuality,
                                    priceExcludes: info?.priceNote,
                                    withinBudget: appliedBudget.capped && info?.priced != false
                                )
                            }
                            // #63 finding 9: a range said once, under the cards that show one.
                            if let note = rangeNote(
                                ranges: ranges,
                                shown: pickCards(answer.picks).compactMap {
                                    rankOf($0.lead.model, in: answer.ranking, name: \.model).map { $0 - 1 }
                                },
                                language
                            ) {
                                Text(note).font(.footnote).foregroundStyle(.secondary)
                                    .fixedSize(horizontal: false, vertical: true)
                            }
                            rankingPreview(
                                answer,
                                ranges: ranges,
                                leaderNote: leaderSentence(
                                    ranges: ranges, margin: info?.closeCallMargin,
                                    metric: answer.metric, language,
                                    leader: answer.ranking.first?.score,
                                    anchor: info?.scoreAnchor
                                )
                            )
                        }
                        disclosures(answer)

                        // Review K1: the engine sends the note with every answer, and it is about how
                        // TWO answers are ordered, so it is said only where there are two.
                        if answer.id == ordered.first?.id, ordered.count > 1 {
                            // Ruling A's disclosure. It used to open the screen; the question
                            // field took that place, so it moved to where the answers START rather
                            // than being dropped — it is about how the ANSWERS are ordered, and
                            // that is where a reader needs it (REQ-APP-003).
                            // D-176: the engine still decides whether the note is said.
                            if !orderingNote.isEmpty {
                                Text(orderingSentence(language))
                                    .font(.footnote)
                                    .foregroundStyle(.secondary)
                            }
                        }
                        if !answer.ranking.isEmpty {
                            // `ranking_effort` is part of what the number MEANS: agentic-coding
                            // ranks at a named comparable level, and a score shown without it
                            // invites the reader to compare it against one measured elsewhere.
                            Text(rankedOnSentence(
                                count: answer.ranking.count, benchmark: answer.primaryBenchmark,
                                effort: answer.rankingEffort, language
                            ))
                            .font(.footnote)
                            .foregroundStyle(.secondary)
                        }
                    }
                }
                }
                }
                // #260: the publishers, their licences and links, at the end of every answer. Not in
                // the bar, where a third item may not fit a narrow phone in Turkish (the review's M5);
                // the button's text is its accessibility name, so Voice Control finds it (M4).
                Button { showingCredits = true } label: {
                    Label(UIText.creditsTitle(language), systemImage: "info.circle")
                        .font(.footnote)
                }
                .accessibilityIdentifier("credits")
            }
            .padding(.horizontal, 22)
            .padding(.top, 16)
        }
        // The bottom search field this compensated for (`.padding(.bottom, 88)`, handover §3.2) is
        // gone from this screen, and the safe area is the platform's number rather than ours.
        .safeAreaPadding(.bottom)
        .scrollDismissesKeyboard(.interactively)
        .background(Design.canvas)
        .refreshable { await load() }
    }

    // MARK: - The combined list (D-168 clause 7, M17-W5; the default since M20-W4)

    /// What the plan reads (#70), with M20-W4's family, question and day.
    private func planInputs(for routing: RoutingOutcome?, _ answers: [Answer], question: String?) -> PlanMemo.Inputs {
        let info = categories.first { $0.id == routing?.categoryID }
        var inputs = PlanMemo.Inputs(
            outcome: routing, primaryBoard: info?.primaryBoard, standingsStamp: standingsStamp,
            removed: removedRefinements,
            // #72: the surface's own answer says whether its board is stale, and the kept copy's age
            // whether the phone's standings are (review M3).
            primaryHealth: routedSurfaceHealth(answers, routing),
            phoneCopyDays: staleCopyDays(fetchedAt: standingsFetchedAt, now: Date())
        )
        inputs.family = info?.boards
        inputs.refinedBoard = info?.refinedBoard
        inputs.question = question
        inputs.asOf = utcDay(Date())
        return inputs
    }

    /// The day in UTC, which the 90-day line counts in whole days (D-188 clause 4, the W4 review's
    /// R1): a local midnight east of UTC is the day before.
    private func utcDay(_ now: Date) -> Date {
        var calendar = Calendar(identifier: .gregorian)
        calendar.timeZone = TimeZone(identifier: "UTC") ?? .gmt
        return calendar.startOfDay(for: now)
    }

    /// D-188 clause 5: the primary board's own answer, one tap from the combined list, and back.
    private func primaryToggle(showingPrimary: Bool) -> some View {
        Button(showingPrimary ? UIText.backToCombined(language) : UIText.primaryOnItsOwn(language)) {
            showingPrimaryAnswer.toggle()
        }
        .font(.footnote)
        .accessibilityIdentifier("primaryToggle")
    }

    @ViewBuilder
    private func combinedSection(_ view: CombinedView, surface: String, title: String? = nil,
                                 isPaired: Bool = false) -> some View {
        // Ruling A (the W4 review's M7): the second coding list's controls are its own.
        let suffix = isPaired ? ".paired" : ""
        let expanded = expandedLists.contains(surface)
        VStack(alignment: .leading, spacing: 12) {
            // M20-W4, Ruling A: two coding surfaces' lists each name their surface above.
            if let title { SectionTitle(text: title) }
            SectionTitle(text: UIText.combinedTitle(language))
                .accessibilityIdentifier("combinedList" + suffix)
            // Why each board beyond the surface's own was added; nothing to say when none was (M3).
            if !view.refinements.isEmpty {
                Text(UIText.alsoCounting(language)).font(.footnote).foregroundStyle(Design.muted)
                refinementChips(view.refinements, removed: view.removed)
            }
            // #78 (M18-W2 P6): the served accessibility, as a reader filter. It hides rows; every
            // row keeps its place among all the shared models. One switch for both coding lists.
            if !isPaired {
                Toggle(isOn: $onlyAPIOrOpenWeights) {
                    Text(UIText.accessFilter(language)).font(.footnote)
                }
                .tint(Design.accent)
                .accessibilityIdentifier("accessFilter")
            }
            // #650: the phone's own list under the question's budget, as the engine decides who is
            // eligible: over the cap or unpriced left out, unless the surface is ranked on quality only.
            let budgeted = withinBudget(view.list.entries, budget: appliedBudget,
                                        priced: categories.first { $0.id == surface }?.priced)
            if let fit = UIText.budgetFit(budgeted, of: view.list.entries.count, language) {
                Text(fit).font(.footnote).foregroundStyle(.secondary)
                    .fixedSize(horizontal: false, vertical: true)
                    .accessibilityIdentifier("budgetFit" + suffix)
            }
            let rows = filteredEntries(budgeted.entries, onlyAPIOrOpenWeights: onlyAPIOrOpenWeights)
            if onlyAPIOrOpenWeights {
                Text(UIText.accessFilterCount(shown: rows.count, of: view.list.entries.count, language))
                    .font(.footnote).foregroundStyle(.secondary)
                    .accessibilityIdentifier("accessFilterCount" + suffix)
            }
            Card {
                VStack(alignment: .leading, spacing: 0) {
                    if view.list.entries.isEmpty {
                        Text(UIText.combinedEmpty(language)).font(.subheadline)
                            .padding(12)
                    }
                    // New finding A (M18-W2): the top ten, and the rest on request.
                    let shown = Array(rows.prefix(visibleCount(total: rows.count, expanded: expanded)))
                    ForEach(shown, id: \.model.id) { entry in
                        HStack(alignment: .firstTextBaseline, spacing: 12) {
                            // The combination's own place: tied models share it (review M1).
                            Text("\(entry.place)").font(.subheadline.weight(.semibold)).monospacedDigit()
                                .frame(width: 28, alignment: .leading)
                            VStack(alignment: .leading, spacing: 2) {
                                Text(entry.model.display).font(.body.weight(.semibold))
                                Text(entry.model.vendor).font(.caption).foregroundStyle(Design.muted)
                            }
                            Spacer(minLength: 8)
                            // #378: a model only a quality-only board names has no price to show.
                            if let price = entry.model.blendedPerM {
                                Text(priceTag(price)).font(.caption).monospacedDigit()
                                    .foregroundStyle(Design.muted)
                            }
                        }
                        .padding(.vertical, 10).padding(.horizontal, 12)
                        if entry.model.id != shown.last?.model.id {
                            Divider().padding(.leading, 12)
                        }
                    }
                    if rows.count > combinedVisibleRows {
                        Divider().padding(.leading, 12)
                        Button {
                            if expanded { expandedLists.remove(surface) } else { expandedLists.insert(surface) }
                        } label: {
                            Text(expanded ? UIText.showFewer(language)
                                 : UIText.showAll(rows.count, language))
                                .font(.subheadline)
                                .frame(maxWidth: .infinity, alignment: .leading)
                                .padding(12)
                                .contentShape(Rectangle())
                        }
                        .buttonStyle(.plain)
                        .foregroundStyle(Design.accent)
                        .accessibilityIdentifier("showAllCombined" + suffix)
                    }
                    Divider().padding(.leading, 12)
                    NavigationLink {
                        CombinedDetail(view: view, language: language)
                    } label: {
                        HStack {
                            Text(UIText.seeTheBoards(language))
                            Spacer()
                            Image(systemName: "chevron.right").font(.caption)
                        }
                        .font(.subheadline.weight(.semibold))
                        .padding(12)
                        // The whole row answers a tap, not only its text: with the plain style the
                        // space between took none (found on the simulator).
                        .contentShape(Rectangle())
                    }
                    .buttonStyle(.plain)
                    .accessibilityIdentifier("seeTheBoards" + suffix)
                }
            }
            // #67, #72 (M18-W2 P4): what this list must say is a field of its plan, held by a test on
            // the plan: the board's staleness, the product's own order, tied places, the efforts
            // (D-112, review B1). Rendered whole, so no branch can skip one.
            disclosureList(view.disclosures.compactMap { combinedDisclosure($0, language) })
        }
    }

    /// One chip per refinement: a tap removes its board here on the device and nowhere else, and a
    /// removed one stays, to be restored (D-168 clause 7).
    private func refinementChips(_ refinements: [Refinement], removed: Set<Refinement>) -> some View {
        ScrollView(.horizontal, showsIndicators: false) {
            HStack(spacing: 8) {
                ForEach(refinements, id: \.self) { refinement in
                    let off = removed.contains(refinement)
                    Button {
                        if off {
                            removedRefinements.remove(refinement)
                        } else {
                            removedRefinements.insert(refinement)
                        }
                    } label: {
                        HStack(spacing: 4) {
                            Text(UIText.refinementName(refinement, language))
                            Image(systemName: off ? "plus" : "xmark").font(.caption2)
                        }
                        .font(.subheadline)
                        .padding(.horizontal, 12).padding(.vertical, 6)
                        .background(off ? Design.canvas : Design.paper, in: Capsule())
                        // A removed chip sits on the page's own colour: the outline says it is a button.
                        .overlay(Capsule().strokeBorder(Design.muted.opacity(off ? 0.5 : 0), lineWidth: 1))
                        .foregroundStyle(off ? Design.muted : Design.ink)
                    }
                    .buttonStyle(.plain)
                    .accessibilityLabel(UIText.chipAction(refinement, removed: off, language))
                    .accessibilityIdentifier("chip.\(refinement.value)")
                }
            }
        }
    }

    // MARK: - The front door (REQ-ASK-001..003)

    private var questionCard: some View {
        VStack(alignment: .leading, spacing: 12) {
            Card(padding: 20) {
            VStack(alignment: .leading, spacing: 16) {
                Text(UIText.questionEyebrow(language))
                    .font(.caption2.weight(.semibold)).tracking(1.5)
                    .foregroundStyle(Design.muted)
                HStack(alignment: .bottom, spacing: 12) {
                    TextField(UIText.askPlaceholder(language), text: $question, axis: .vertical)
                        .font(.title3)
                        .lineLimit(2...4)
                        .tint(Design.accent)
                        .focused($questionFocused)
                        // #354: the model loads while the person types; a send without focus routes as before.
                        .onChange(of: questionFocused) { wasFocused, focused in
                            if Prewarm.onFocus(from: wasFocused, to: focused, onDevice), !categories.isEmpty {
                                router.prewarm(within: categories.map(\.id))
                            }
                        }
                        .submitLabel(.send)
                        .onSubmit(submit)
                        .frame(maxWidth: .infinity, alignment: .leading)
                        .contentShape(Rectangle())
                        .accessibilityIdentifier("question")  // D-175: the UI tests find it by this
                    // A visible way to send. With a hardware keyboard attached and focus lost,
                    // `.onSubmit` was the ONLY way, which meant no way (handover §3.2).
                    Button(action: submit) {
                        if routingInFlight || reloading {
                            ProgressView().controlSize(.small)
                        } else {
                            Image(systemName: "arrow.up").font(.headline)
                        }
                    }
                    .frame(width: 46, height: 46)
                    // #63 finding 11: an empty field's button looked enabled in light mode and barely
                    // visible in dark. Disabled now reads as disabled in both.
                    .background(sendEnabled ? AnyShapeStyle(Design.forest) : AnyShapeStyle(Color.secondary.opacity(0.18)),
                                in: RoundedRectangle(cornerRadius: 16))
                    .foregroundStyle(sendEnabled ? AnyShapeStyle(Design.lime) : AnyShapeStyle(Color.secondary))
                    .buttonStyle(.plain)
                    // No surfaces, nothing to route to: disabled and SAID (below), rather than a
                    // spinner followed by a question silently dropped (review MINOR-7).
                    .disabled(!canSubmit(question, inFlight: routingInFlight) || categories.isEmpty)
                    .accessibilityLabel(UIText.send(language))
                    .accessibilityIdentifier("send")
                }
                HStack(spacing: 5) {
                    Image(systemName: "lock").font(.caption2)
                    Text(UIText.privateQuestion(language)).font(.caption)
                }
                .foregroundStyle(Design.muted)
                // #208 (the owner's ask): which tier reads the question, said very small. #481: when
                // the model is not running, the caption opens the guide that says what to do.
                if onDevice.hasGuide {
                    Button { showingIntelligenceGuide = true } label: {
                        HStack(spacing: 3) {
                            Text(UIText.onDeviceCaption(onDevice, language))
                            Image(systemName: "info.circle")
                        }
                        .font(.caption2)
                        .foregroundStyle(Design.muted)
                    }
                    .buttonStyle(.plain)
                    // The release Tester's M9 (night-1028): the label stays the caption's own words, as it was
                    // before the caption became a button, so VoiceOver and the UI tests read the same line.
                    .accessibilityLabel(Text(UIText.onDeviceCaption(onDevice, language)))
                    .accessibilityIdentifier("aiCaption")
                } else {
                    Text(UIText.onDeviceCaption(onDevice, language))
                        .font(.caption2)
                        .foregroundStyle(Design.accent)
                        .accessibilityIdentifier("aiCaption")
                }
            }
            }
            // #208, #351: Apple Intelligence's moving glow around the question, livelier while it reads it.
            .overlay {
                if let style = GlowStyle.of(onDevice, reading: routingInFlight) {
                    IntelligenceGlow(style: style, still: reduceMotion).allowsHitTesting(false)
                        .animation(.easeInOut(duration: 0.4), value: routingInFlight)
                }
            }
            matchedSurfaceRow
                .padding(.horizontal, 2)
        }
    }

    /// The send button's look follows the same rule as its `.disabled` (#63 finding 11).
    private var sendEnabled: Bool {
        canSubmit(question, inFlight: routingInFlight) && !categories.isEmpty
    }

    /// What the screen understood, and the one tap that corrects it (REQ-ASK-002).
    @ViewBuilder
    private var matchedSurfaceRow: some View {
        // #63 finding 12: at the accessibility sizes "Change" beside the line squeezed it into a
        // hyphenated column; there it goes underneath.
        let stacked = typeSize.isAccessibilitySize
        let row = stacked ? AnyLayout(VStackLayout(alignment: .leading, spacing: 6))
            : AnyLayout(HStackLayout(alignment: .firstTextBaseline, spacing: 8))
        VStack(alignment: .leading, spacing: 8) {
            row {
                Group {
                    if held != nil {
                        // D-169 clause 4 (review M3): the note and "Change" only; no surface is shown
                        // for a question that was not answered.
                        EmptyView()
                    } else if let outcome = routing,
                       let echo = echoLine(question: asked, surfaceTitle: surfaceTitle(outcome.categoryID))
                    {
                        Text(echo)
                    } else {
                        Text("\(UIText.showing(language)): \(surfaceTitle(task))")
                    }
                }
                .font(.subheadline.weight(.medium))
                if !stacked { Spacer(minLength: 8) }
                Button(UIText.change(language)) { choosingSurface = true }
                    .font(.subheadline)
                    .disabled(categories.isEmpty)
                    .accessibilityIdentifier("change")
            }
            if categories.isEmpty {
                Text(UIText.surfacesUnavailable(language))
                    .font(.footnote)
                    .foregroundStyle(.secondary)
            }
            // #650: the budget the answer was asked at, and from what; one tap asks again without it.
            if held == nil, let line = UIText.budgetLine(appliedBudget, language) {
                Text(line)
                    .font(.footnote.weight(.medium))
                    .foregroundStyle(Design.ink)
                    .fixedSize(horizontal: false, vertical: true)
                    .accessibilityIdentifier("budgetLine")
                if appliedBudget.capped {
                    Button(UIText.dropBudget(language)) { dropBudget() }
                        .font(.footnote)
                        .buttonStyle(.bordered)
                        .controlSize(.small)
                        .accessibilityIdentifier("dropBudget")
                }
            }
            if let outcome = routing {
                // REQ-ASK-003: for an unmeasured question this is the sentence ABOVE the ranking
                // saying what that ranking cannot tell the reader.
                Text(routingNotice(outcome, language))
                    .font(.footnote)
                    .foregroundStyle(outcome.unmeasured ? .orange : .secondary)
                if !outcome.alternatives.isEmpty {
                    ScrollView(.horizontal, showsIndicators: false) {
                        HStack(spacing: 8) {
                            Text(outcome.unmeasured
                                 ? UIText.closestMeasured(language)
                                 : UIText.alternatives(language))
                                .font(.footnote)
                                .foregroundStyle(.secondary)
                            ForEach(outcome.alternatives, id: \.self) { id in
                                Button(surfaceTitle(id)) { select(id) }
                                    .font(.footnote)
                                    .buttonStyle(.bordered)
                                    .controlSize(.small)
                            }
                        }
                    }
                }
                // Quiet help, never an error: the wording tier still routes. Shown only when the
                // question was NOT routed by the model, since that is the only time it explains
                // anything the reader is looking at.
                if outcome.tier != .model, let help = onDevice.help(language) {
                    Button { showingIntelligenceGuide = true } label: {
                        Text(help)
                            .font(.caption)
                            .foregroundStyle(.tertiary)
                            .multilineTextAlignment(.leading)
                    }
                    .buttonStyle(.plain)
                }
            }
        }
    }

    /// Every surface the engine serves, two to a row. The correction reaches all nine.
    private var surfaceSheet: some View {
        NavigationStack {
            ScrollView {
                LazyVGrid(columns: [GridItem(.flexible()), GridItem(.flexible())], spacing: 12) {
                    ForEach(surfaceChoices(categories, selected: task, language)) { choice in
                        Button { select(choice.id) } label: {
                            // #63 finding 13: a line under each name says what the surface is for.
                            VStack(alignment: .leading, spacing: 4) {
                                Text(choice.title)
                                    .font(.subheadline.weight(choice.isSelected ? .semibold : .regular))
                                if let blurb = UIText.surfaceBlurb(choice.id, language) {
                                    Text(blurb).font(.caption).foregroundStyle(.secondary)
                                }
                            }
                                .multilineTextAlignment(.leading)
                                .frame(maxWidth: .infinity, minHeight: 52, alignment: .leading)
                                .padding(12)
                                .background(
                                    RoundedRectangle(cornerRadius: 12, style: .continuous)
                                        .fill(choice.isSelected
                                              ? AnyShapeStyle(Color.accentColor.opacity(0.18))
                                              : AnyShapeStyle(Color(.secondarySystemGroupedBackground)))
                                )
                        }
                        .buttonStyle(.plain)
                        .accessibilityIdentifier("surface.\(choice.id)")  // M18-W2 review M7
                    }
                }
                .padding(16)
            }
            .background(Design.canvas)
            .navigationTitle(UIText.chooseSurface(language))
            .navigationBarTitleDisplayMode(.inline)
        }
        .presentationDetents([.medium, .large])
    }

    /// REQ-GAP-002. The register, most-asked first, with how many times each was asked.
    private var gapSheet: some View {
        NavigationStack {
            List {
                // #63 finding 14: the sheet said what it held and not what it was for.
                Text(UIText.gapsPurpose(language)).font(.footnote).foregroundStyle(.secondary)
                if gaps.entries.isEmpty {
                    Text(UIText.noGaps(language)).foregroundStyle(.secondary)
                } else {
                    ForEach(gaps.ordered) { entry in
                        HStack(alignment: .firstTextBaseline) {
                            Text(entry.question)
                            Spacer(minLength: 8)
                            Text("\(entry.count)")
                                .monospacedDigit()
                                .foregroundStyle(.secondary)
                        }
                    }
                }
            }
            .navigationTitle(UIText.gapsTitle(language))
            .navigationBarTitleDisplayMode(.inline)
            .toolbar {
                ToolbarItem(placement: .topBarTrailing) {
                    Button(UIText.clearGaps(language)) {
                        gaps.clear()
                        GapRegisterStore.onDevice.save(gaps)
                    }
                    .disabled(gaps.entries.isEmpty)
                }
            }
        }
        .presentationDetents([.medium, .large])
    }

    /// #260 (the owner's D-185 ruling): every publisher the served boards credit, with what it
    /// publishes, its licence and both links. The links are selectable text: D-126 keeps every way to
    /// open a URL out of the client, so the reader copies one into a browser.
    /// #481: what the reader can do to turn Apple Intelligence on, from `OnDeviceState.guide`.
    private var intelligenceGuideSheet: some View {
        NavigationStack {
            List {
                if let guide = onDevice.guide(language) {
                    Section {
                        ForEach(Array(guide.steps.enumerated()), id: \.offset) { index, step in
                            HStack(alignment: .firstTextBaseline, spacing: 10) {
                                Text("\(index + 1).").font(.subheadline.monospacedDigit()).foregroundStyle(.secondary)
                                Text(step).font(.subheadline)
                            }
                        }
                    }
                    // #484 (D-230): where Settings holds the remedy, the one door to it.
                    if guide.opensSettings {
                        Section {
                            Button(UIText.openSettings(language)) { SettingsDoor.showSettings() }
                        }
                    }
                    Section {
                        Text(guide.stillWorks).font(.footnote).foregroundStyle(.secondary)
                    }
                } else {
                    Text(UIText.onDeviceCaption(onDevice, language)).foregroundStyle(.secondary)
                }
            }
            .navigationTitle(onDevice.guide(language)?.title ?? UIText.onDeviceCaption(onDevice, language))
            .navigationBarTitleDisplayMode(.inline)
            .toolbar {
                ToolbarItem(placement: .confirmationAction) {
                    Button(UIText.intelligenceGuideDone(language)) { showingIntelligenceGuide = false }
                }
            }
        }
        .presentationDetents([.medium, .large])
    }

    private var creditsSheet: some View {
        NavigationStack {
            List {
                Text(CreditsScreen.notice(language)).font(.footnote).foregroundStyle(.secondary)
                // The Tester's B1: what is shown is `CreditsScreen`'s, held by `swift test`.
                switch CreditsScreen.state(standings, language) {
                case let .listed(rows):
                    ForEach(rows) { row in
                        VStack(alignment: .leading, spacing: 4) {
                            Text(row.publisher).font(.headline)
                            Text(row.data).font(.subheadline)
                            Text(row.dataLabel).font(.caption)
                            Text(row.dataLink).font(.caption).foregroundStyle(.secondary)
                            Text(row.licence).font(.caption)
                            if let licenceLink = row.licenceLink {
                                Text(licenceLink).font(.caption).foregroundStyle(.secondary)
                            }
                            if let notice = row.notice {
                                Text(notice).font(.caption)
                            }
                        }
                        .textSelection(.enabled)
                        .accessibilityElement(children: .combine)
                    }
                case let .notSent(text), let .notLoaded(text):
                    Text(text).foregroundStyle(.secondary)
                }
                // #261: the full text of each licence the credits name that asks for it, once each.
                let texts = CreditsScreen.licenceTexts(standings)
                if !texts.isEmpty {
                    Section(UIText.creditsLicenceTexts(language)) {
                        ForEach(texts) { licence in
                            DisclosureGroup(licence.name) {
                                Text(licence.text).font(.caption2.monospaced()).textSelection(.enabled)
                            }
                        }
                    }
                }
            }
            .navigationTitle(UIText.creditsTitle(language))
            .navigationBarTitleDisplayMode(.inline)
        }
        .presentationDetents([.medium, .large])
    }

    /// A surface's title in the reader's language, from the engine's own list.
    private func surfaceTitle(_ id: String) -> String {
        let title = categories.first { $0.id == id }?.title ?? id
        return UIText.surface(id: id, engineTitle: title, language)
    }

    /// The top of the full ranking, plus the door to the rest.
    @ViewBuilder
    private func rankingPreview(_ answer: Answer, ranges: [RankRange], leaderNote: String?)
        -> some View
    {
        // The picks are already on screen in large type; repeating them four lines below in small
        // type was the first thing the owner pointed at. Five models visible in total, split by
        // however many DISTINCT picks there turned out to be — one model can hold two pick labels.
        let picked = Set(answer.picks.map(\.model))
        let rows = previewRows(
            ranking: answer.ranking,
            pickedModels: answer.ranking.filter { picked.contains($0.model) },
            visibleTotal: homePreviewCount
        )
        if !rows.isEmpty {
            // The remaining models live in ONE card rather than a card each: they are the tail of
            // a list, not three separate answers, and giving them the same weight as the picks
            // would undo the distinction the picks exist to make.
            Card(padding: 4) {
                VStack(spacing: 0) {
                    ForEach(Array(rows.enumerated()), id: \.element.id) { index, row in
                        RankedRow(
                            row: row,
                            rank: rankOf(row.model, in: answer.ranking, name: \.model)
                                .flatMap { shortRankLabel(at: $0 - 1, in: ranges) },
                            language: language,
                            anchor: category(for: answer)?.scoreAnchor
                        )
                            .padding(.horizontal, 12)
                            .padding(.vertical, 10)
                        if index < rows.count - 1 {
                            Divider().padding(.leading, 12)
                        }
                    }
                    // D-153 clause 3 (M16-W2 review MAJOR-2): these rows print prices too, so the
                    // preview says once, under them, what those prices leave out.
                    if let excluded = priceExclusion(
                        category(for: answer)?.priceNote, in: language
                    ) {
                        Text(excluded).font(.caption).foregroundStyle(Design.muted)
                            .frame(maxWidth: .infinity, alignment: .leading)
                            .padding(.horizontal, 12).padding(.vertical, 8)
                    }
                    Divider().padding(.leading, 12)
                    NavigationLink {
                        // The model-name filter lives HERE since M13-W3, on the full list where
                        // narrowing by name is useful, and not on the home screen beside the
                        // question field.
                        RankingList(
                            answer: answer, filter: "", language: language,
                            ranges: ranges, leaderNote: leaderNote,
                            anchor: category(for: answer)?.scoreAnchor,
                            closeCallMargin: category(for: answer)?.closeCallMargin,
                            secondaryBenchmark: category(for: answer)?.secondaryBenchmark,
                            secondaryAgeDays: category(for: answer)?.secondaryAgeDays,
                            minQuality: category(for: answer)?.minQuality,
                            priceExcludes: category(for: answer)?.priceNote
                        )
                    } label: {
                // The full ranking is NOT budget-filtered — D-125 publishes every ranked model
                // beside the three picks, deliberately. `UIText.seeAll` reads as one sentence when
                // the eligible count and the ranking agree and as a disclosure when they do not;
                // at `unlimited` they agree, and the comparison stays for the day they do not.
                        HStack {
                            Text(UIText.seeAll(answer.ranking.count, eligible: answer.eligibleCount, language))
                            .font(.subheadline)
                            Spacer()
                            Image(systemName: "chevron.right")
                                .font(.footnote.weight(.semibold))
                                .foregroundStyle(.tertiary)
                        }
                        .padding(.horizontal, 12)
                        .padding(.vertical, 12)
                        .contentShape(Rectangle())
                    }
                    .buttonStyle(.plain)
                }
            }
        }
    }

    /// The discovery entry for an answer's surface: its margin and its second board (D-138).
    private func category(for answer: Answer) -> Category? {
        categories.first { $0.id == answer.surface }
    }

    @ViewBuilder
    private func emptyAnswer(_ answer: Answer) -> some View {
        VStack(alignment: .leading, spacing: 6) {
            Text(UIText.noPicks(language)).font(.headline)
            if let reason = answer.unavailableReason {
                // D-176 clause 7: which of the engine's three reasons, by its code, in the reader's
                // language; the engine's own sentence where the code is missing or unknown.
                Text(unavailableSentence(
                    code: answer.unavailableReasonCode, benchmark: answer.primaryBenchmark, language
                ) ?? reason)
                .font(.subheadline).foregroundStyle(.secondary)
            }
        }
        .padding(.vertical, 4)
    }

    /// Everything the engine discloses about its own evidence. Each of these sentences cost a
    /// review round to make the server say; a client that drops them undoes the property.
    @ViewBuilder
    private func disclosures(_ answer: Answer) -> some View {
        // D-135. Classified and DEDUPLICATED in the Engine, where it is tested, rather than here
        // where nothing executes. What arrives is already: every fact, each said once, each
        // carrying how loudly it should speak.
        //
        // Before this, five of the nine surfaces printed the same fact twice in the same orange —
        // `source_health.notice` and `evidence_dating_note` both saying the benchmark publishes no
        // evaluation dates — and the one notice that was real and actionable, SWE-bench at 179
        // days, wore exactly the same triangle as the five that can never clear.
        //
        // D-176 (M18-W2): and each in the reader's language, composed from the served facts.
        disclosureList(answerDisclosures(answer, anchor: category(for: answer)?.scoreAnchor, language))
    }

    /// Disclosures as D-135 weighs them, for the cards and the combined list alike (#67).
    private func disclosureList(_ items: [Disclosure]) -> some View {
        VStack(alignment: .leading, spacing: 8) {
            ForEach(items, id: \.text) { item in
                switch item.weight {
                case .state:
                    // Became true, can become false. Worth interrupting for.
                    Label(item.text, systemImage: "exclamationmark.triangle.fill")
                        .font(.caption)
                        .foregroundStyle(.orange)
                case .property:
                    // A fact about the source. Present, readable, and not shouting — no icon,
                    // because five identical triangles is how the real one got lost.
                    Text(item.text)
                        .font(.caption)
                        .foregroundStyle(.secondary)
                }
            }
        }
    }

    // MARK: - Failure

    @ViewBuilder
    private func failure(_ error: EngineError) -> some View {
        ContentUnavailableView {
            Label(UIText.noAnswer(language), systemImage: "exclamationmark.triangle")
        } description: {
            VStack(spacing: 12) {
                Text(error.errorDescription(language) ?? "")
                if let recovery = error.recovery(language) {
                    Text(recovery).font(.footnote).foregroundStyle(.secondary)
                }
                // M18-W1 review B2: the address the app asked, so a wrong one is visible.
                if let address = error.addressNote(client.baseURL, language) {
                    Text(address).font(.footnote).foregroundStyle(.secondary).textSelection(.enabled)
                }
            }
        } actions: {
            Button(UIText.retry(language)) { Task { await load() } }
        }
    }

    // MARK: - Actions

    /// Send the question. Return and the button both come here, and both ask `canSubmit`.
    ///
    /// `routingInFlight` is set HERE, synchronously, before the task starts: set inside `ask()`,
    /// a second tap could land between the tap and the task's first line and route twice.
    private func submit() {
        guard canSubmit(question, inFlight: routingInFlight) else { return }
        routingInFlight = true
        questionFocused = false
        Task { await ask() }
    }

    /// Route the typed question to a surface, then load it.
    ///
    /// REQ-ASK-004 for the question (M13-W3 review BLOCKING-2). Routing is the slow half, and the
    /// reader can pick a surface from `Change` while it runs; the result is applied only if no
    /// selection has been made since. The echo and its sentence appear once the answer they describe
    /// has LOADED, so "Below is the general chat ranking" never sits above the previous surface's
    /// ranking (review MINOR-8).
    private func ask() async {
        defer { routingInFlight = false }
        let typed = question.trimmingCharacters(in: .whitespacesAndNewlines)
        if categories.isEmpty { await load() }
        let known = categories.map(\.id)
        guard !typed.isEmpty, !known.isEmpty else { return }

        let ticket = routingGate.begin()
        let outcome = await router.route(typed, within: known, budgets: budgetOptions)
        guard routingGate.isCurrent(ticket) else { return }
        // D-169 (M18-W3): input that is not a search, or that the app is not sure is one, sends no
        // request: it is held (`HeldReading.holding`, in the Engine since #132), and the reader sees
        // the note or is asked.
        if let reading = HeldReading.holding(outcome, typed: typed) {
            held = reading
            asked = typed
            routing = nil
            return
        }
        await apply(outcome, typed: typed, ticket: ticket)
    }

    /// A question read as a search: its surface loaded, its echo shown, and, where nothing measures
    /// it, kept in the gap register.
    private func apply(_ outcome: RoutingOutcome, typed: String, ticket: Int) async {
        held = nil
        // The engine is asked for a SURFACE and nothing else. What the reader typed never reaches
        // it, and the only thing the router contributes to the request is which of nine ids it is
        // (REQ-RTR-004 — the scoring path is untouched, D-104).
        // #650: a new budget is a new request, as a new surface is.
        if outcome.categoryID != task || outcome.budget.id != budget {
            task = outcome.categoryID
            budget = outcome.budget.id
            await load()
            guard routingGate.isCurrent(ticket) else { return }
        }
        asked = typed
        routing = outcome
        appliedBudget = outcome.budget
        chosenByReader = false
        removedRefinements = []
        expandedLists = []
        showingPrimaryAnswer = false
        // REQ-GAP-001. A question nothing here measures is recorded on THIS device and nowhere
        // else. It goes to the register, never to `client` (REQ-RTR-004).
        if recordsGap(outcome) {
            gaps.record(typed)
            GapRegisterStore.onDevice.save(gaps)
        }
    }

    /// #650: the one tap that drops the question's budget: the same surface, asked again at `unlimited`.
    private func dropBudget() {
        guard appliedBudget.capped else { return }
        budget = AppliedBudget.dropped.id
        appliedBudget = .dropped
        Task { await load() }
    }

    /// D-169 (M18-W3): the reader said it is a model search; it is answered as one, routed as read.
    private func confirm(_ held: HeldReading) {
        // Review M3: one question at a time, as `submit` holds it; a tap while another routes would
        // take a newer question's ticket.
        guard !routingInFlight else { return }
        let outcome = held.confirmed
        routingInFlight = true
        Task {
            defer { routingInFlight = false }
            await apply(outcome, typed: held.typed, ticket: routingGate.begin())
        }
    }

    /// The reader said it is not: the note.
    private func decline(_ held: HeldReading) {
        self.held = held.declined
    }

    /// The note (no ranking, no request) or the question back (two taps, nothing sent until one).
    @ViewBuilder
    private func readingCard(_ held: HeldReading) -> some View {
        Card {
            VStack(alignment: .leading, spacing: 12) {
                if held.asksBack {
                    Text(UIText.askBack(language)).font(.headline)
                        .fixedSize(horizontal: false, vertical: true)
                        .accessibilityIdentifier("askBack")
                    HStack(spacing: 12) {
                        Button(UIText.askBackFind(language)) { confirm(held) }
                            .buttonStyle(.borderedProminent).tint(Design.forest)
                            .accessibilityIdentifier("askBack.find")
                        Button(UIText.askBackNo(language)) { decline(held) }
                            .buttonStyle(.bordered)
                            .accessibilityIdentifier("askBack.no")
                    }
                } else {
                    Text(UIText.notASearchNote(language)).font(.subheadline)
                        .fixedSize(horizontal: false, vertical: true)
                        .accessibilityIdentifier("notASearch")
                }
            }
            .frame(maxWidth: .infinity, alignment: .leading)
        }
    }

    /// The reader corrected the surface: from the sheet, or from an alternative under the echo.
    /// The echo describes the ROUTER's choice, so it goes once the reader has overruled it, and a
    /// question still routing is retired with it.
    private func select(_ id: String) {
        choosingSurface = false
        // Only a surface the engine lists becomes `task` (security pass S1): the sheet lists them,
        // and the alternatives come from them, so this refuses only what nothing should offer.
        guard categories.contains(where: { $0.id == id }) else { return }
        routingGate.invalidate()
        routing = nil
        // D-188 clause 5 (the W4 review's M4): the chosen surface gets its family list.
        chosenByReader = true
        showingPrimaryAnswer = false
        expandedLists = []
        held = nil
        guard id != task else { return }
        task = id
        Task { await load() }
    }

    private func load() async {
        // REQ-ASK-004. The ticket is compared at the moment of APPLYING a result, so a slower
        // answer for a surface the reader has already left is dropped rather than rendered.
        let ticket = gate.begin()
        if case .loaded = state {
            reloading = true
        } else {
            state = .loading
        }
        defer {
            if gate.isCurrent(ticket) { reloading = false }
        }
        // Re-read on every load (M13-W2 review MINOR-1). The second board's age is a fact about
        // the ARTIFACT, which the refresh replaces every twelve hours. A failed re-read keeps the
        // list it had: a discovery call that can blank the product is a worse dependency than the
        // facts it adds.
        // #288 (D-202 clause 5): each answer the engine sends is kept, and a launch that cannot reach it
        // lists the surfaces it kept last.
        // #650: the engine's budgets, once a launch; their caps are what a question's budget applies.
        if budgetOptions.isEmpty, let fresh = await EngineBudgets.read(from: client), gate.isCurrent(ticket) {
            budgetOptions = fresh
        }
        if let fresh = try? await client.categories(), !fresh.isEmpty, gate.isCurrent(ticket) {
            categories = fresh
            StandingsStore.onDevice.keep(fresh)
        } else if categories.isEmpty, gate.isCurrent(ticket),
                  let kept = KeptAnswers.categories(StandingsStore.onDevice.keptAnswers(), now: Date()) {
            categories = kept.categories
        }
        do {
            // One request carries every surface for the coding intent (Ruling A), so the home
            // screen cannot show one answer while another is still loading.
            let recommendation = try await client.recommendation(task: task, budget: budget)
            guard gate.isCurrent(ticket) else { return }
            state = .loaded(recommendation.answers, orderingNote: recommendation.orderingNote)
            answerKeptAt = nil
            StandingsStore.onDevice.keep(recommendation)
        } catch let error as EngineError {
            // #288: an engine that could not be reached is stood in for by the last answer it sent for
            // this surface and budget, dated; otherwise, and for every answer it refused, its sentence.
            let kept = KeptAnswers.shown(after: error, StandingsStore.onDevice.keptAnswers(), task: task, budget: budget, now: Date())
            if let kept {
                guard gate.isCurrent(ticket) else { return }
                state = .loaded(kept.recommendation.answers, orderingNote: kept.recommendation.orderingNote)
                answerKeptAt = kept.fetchedAt
            } else {
                guard gate.isCurrent(ticket) else { return }
                state = .failed(error)
                answerKeptAt = nil
            }
        } catch {
            guard gate.isCurrent(ticket) else { return }
            state = .failed(.undecodable(String(describing: error)))
            answerKeptAt = nil
        }
        // Started, not awaited: neither the answer nor the echo `ask()` sets after this returns
        // waits for the day's first download (code review R3, second review R5).
        if gate.isCurrent(ticket) { refreshStandings() }
    }

    /// D-167 clause 1: every board's standings, fetched the same way whatever the reader asks, at
    /// most once a day. When only this fetch fails, the kept copy still combines; with no
    /// connection at all the answer itself fails first, and the screen says so, or shows the answer
    /// kept for that surface with its day (#288).
    private func refreshStandings() {
        guard !standingsInFlight else { return }
        standingsInFlight = true
        Task {
            defer { standingsInFlight = false }
            if let kept = await StandingsStore.onDevice.currentKept(fetch: { try await client.boards() }) {
                standings = kept.standings
                standingsFetchedAt = kept.fetchedAt
                standingsStamp += 1
            }
        }
    }
}

// MARK: - Rows


// MARK: - The design vocabulary (M11-W3.5)
//
// Three shapes and nothing else: a CARD, a BADGE, and a SECTION TITLE. The owner asked for
// something less plain after using the app, and chose "card-based and breathing" from three
// directions. Kept to three shapes deliberately — a screen whose vocabulary grows past that stops
// being consistent and starts being decorated, and this product's whole claim is that it says
// exactly what it measured.
//
// **Nothing about WHAT is shown changed.** Every disclosure the list carried is still on screen:
// the unmeasured sentence, the ordering note, the stale-evidence notice, the effort-mix notice,
// "See all N — M fit your budget". A design pass that quietly drops one of those would be the
// worst outcome available here, because the disclosures are what make this product honest and not
// one of them is load-bearing to a layout.

/// #208: Apple Intelligence's moving glow, a gradient ring turning around the question card. Still
/// where the reader asked for less motion.
struct IntelligenceGlow: View {
    let style: GlowStyle
    let still: Bool

    var body: some View {
        // The angle is read from the clock, so turning Reduce Motion on stops it at once (the W4
        // review's M5); thirty frames a second is enough for a slow turn.
        TimelineView(.animation(minimumInterval: 1.0 / 30, paused: still)) { context in
            let period = style.secondsPerTurn
            let turn = still ? 0 : context.date.timeIntervalSinceReferenceDate.truncatingRemainder(dividingBy: period)
                * 360 / period
            RoundedRectangle(cornerRadius: 24, style: .continuous)
                .strokeBorder(
                    AngularGradient(colors: [.pink, .purple, .blue, .cyan, .orange, .pink], center: .center,
                                    angle: .degrees(turn)),
                    lineWidth: style.lineWidth
                )
                .blur(radius: style.blur)
                .opacity(style.opacity)
        }
        .accessibilityHidden(true)
    }
}

/// A rounded surface with real padding. The one container everything sits in.
struct Card<Content: View>: View {
    var padding: CGFloat = 20
    @ViewBuilder var content: Content

    var body: some View {
        content
            .padding(padding)
            .frame(maxWidth: .infinity, alignment: .leading)
            .background(
                RoundedRectangle(cornerRadius: 24, style: .continuous)
                    .fill(Design.paper)
            )
            .overlay(RoundedRectangle(cornerRadius: 24).stroke(Design.line, lineWidth: 0.7))
    }
}

/// The pick label — "Best Quality", "Best Value", "Affordable Pick" — as a badge rather than a
/// caption.
///
/// Each pick answers a DIFFERENT question, and the label is the only thing that says which. As a
/// small tinted caption it read as decoration; as a badge it reads as the heading it actually is.
struct PickBadge: View {
    /// Already localised by the caller — `UIText.pickLabel`. The badge renders a word; deciding
    /// WHICH word is a language question and does not belong in a view.
    let label: String

    var body: some View {
        Text(label)
            .font(.caption2.weight(.semibold))
            .tracking(0.6)
            .padding(.horizontal, 10)
            .padding(.vertical, 5)
            .background(Capsule().fill(Color.accentColor.opacity(0.14)))
            .foregroundStyle(Color.accentColor)
    }
}

/// A surface's name, above its cards.
struct SectionTitle: View {
    let text: String

    var body: some View {
        Text(text)
            .font(.title2.weight(.semibold))
            .foregroundStyle(Design.ink)
            .frame(maxWidth: .infinity, alignment: .leading)
            .padding(.top, 2)
    }
}

struct PickRow: View {
    let pick: Pick
    /// #63 finding 1 (M18-W2): every label this model earned, and the picks whose reasons the card
    /// says (`PickCard`). Empty means this pick alone.
    var labels: [String] = []
    var reasons: [Pick] = []
    /// The surface's full ranking, so this row can say WHERE the model sits. Optional because a
    /// surface can serve picks with nothing ranked behind them.
    var ranking: [RankedModel] = []
    /// What the score's scale is, in one line. `nil` when the metric is one we cannot explain —
    /// a missing explanation is a gap, a wrong one is a lie.
    var scale: String?
    /// D-136. The sentences below are composed from the engine's FACTS in this language, and fall
    /// back to the engine's own English when the fact carries a reason this build does not know.
    /// **Falling back is correct**; inventing a Turkish sentence for a reason we do not understand
    /// would be the product speaking without knowing what it is saying.
    var language: Language = .english
    /// REQ-UNC-001. The answer's rank ranges, computed once by the caller from the engine's margin.
    /// `nil` renders the exact positions that shipped before D-138.
    var ranges: [RankRange]?
    /// REQ-UNC-002. The surface's second board and its age, from `/v1/categories` (D-138).
    var secondaryBenchmark: String?
    var secondaryAgeDays: Int?
    /// D-143, D-162: the surface's anchor (its floor), so an Elo score reads out of 100. `nil` keeps the scale.
    var anchor: Double?
    /// M15-W2 (REQ-DTL-001/002): the board this pick was measured on, and the engine's tie margin,
    /// for the detail screen this card opens into.
    var benchmark: String = ""
    var closeCallMargin: Double?
    /// M16-W2 (D-152, D-153): the surface's floor and what its price leaves out, from
    /// `/v1/categories`, for the detail screen and the price line below.
    var minQuality: Double?
    var priceExcludes: String?
    /// #650: the question set a cap the engine applied here, so the best quality is the best within it.
    var withinBudget = false

    private var whyTexts: [String] {
        (reasons.isEmpty ? [pick] : reasons).map {
            whySentence(cardFact($0.whyFactDictionary), in: language, withinBudget: withinBudget) ?? $0.why
        }
    }

    /// REQ-UNC-002: a count a reader can check, and never the word "confidence".
    private var evidenceText: String? {
        evidenceLine(
            verdict: pick.confidence,
            basis: pick.confidenceBasis,
            secondaryScore: pick.secondaryScore,
            secondaryBenchmark: secondaryBenchmark,
            secondaryAgeDays: secondaryAgeDays,
            evidenceDate: pick.evidenceDate,
            language
        )
    }

    private var tradeOffText: String? {
        guard let prose = pick.tradeOff else { return nil }
        return tradeOffSentence(cardFact(pick.tradeOffFactDictionary), in: language) ?? prose
    }

    /// D-143 (review M-1): the sentences speak the card's unit. On an anchored Elo surface that is
    /// points out of 100, measured from the engine's own leader; elsewhere the fact is unchanged.
    private func cardFact(_ fact: [String: Any]) -> [String: Any] {
        anchoredFact(fact, leader: ranking.first?.score, metric: pick.metric, anchor: anchor)
    }

    /// REQ-UNC-001: `#1–27 of 50` where the engine's margin cannot narrow the position, and a single
    /// number only where it can. `nil` when the pick is not in the ranking it came with.
    private var rankText: String? {
        guard let position = rankOf(pick.model, in: ranking, name: \.model) else { return nil }
        return rankLabel(
            at: position - 1,
            in: ranges ?? rankRanges(ranking.map(\.score), margin: nil),
            of: ranking.count,
            language
        )
    }

    private var prominent: Bool { pick.label == "best_quality" }

    var body: some View {
        NavigationLink {
            ModelDetail(
                subject: pick,
                benchmark: benchmark,
                language: language,
                anchor: anchor,
                closeCallMargin: closeCallMargin,
                secondaryBenchmark: secondaryBenchmark,
                secondaryAgeDays: secondaryAgeDays,
                minQuality: minQuality,
                priceExcludes: priceExcludes
            )
        } label: {
            VStack(alignment: .leading, spacing: 14) {
                HStack {
                    Label((labels.isEmpty ? [pick.label] : labels)
                            .map { UIText.pickLabel($0, language) }.joined(separator: " · "),
                          systemImage: prominent ? "sparkle" : (pick.label == "best_value" ? "scale.3d" : "leaf"))
                        .font(.caption2.weight(.bold)).tracking(1)
                        .fixedSize(horizontal: false, vertical: true)
                    Spacer(minLength: 8)
                    Image(systemName: "arrow.up.right").font(.subheadline.weight(.semibold))
                }
                .foregroundStyle(prominent ? Design.lime : Design.accent)
                HStack(alignment: .top, spacing: 12) {
                    ModelMark(vendor: pick.vendor, prominent: prominent)
                    VStack(alignment: .leading, spacing: 4) {
                        Text(pick.model).font(.title2.weight(.semibold))
                            .fixedSize(horizontal: false, vertical: true)
                        Text(pick.vendor).font(.subheadline)
                            .foregroundStyle(prominent ? Color.white.opacity(0.72) : Design.muted)
                    }
                }
                Text(figuresLine(
                    score: pick.score, metric: pick.metric, blendedPerM: pick.blendedPerM, language,
                    ranked: rankText != nil, anchor: anchor
                ))
                    .font(.subheadline.weight(.semibold)).monospacedDigit()
                    .padding(.vertical, 10).padding(.horizontal, 12)
                    .frame(maxWidth: .infinity, alignment: .leading)
                    .background(prominent ? Color.white.opacity(0.09) : Design.canvas,
                                in: RoundedRectangle(cornerRadius: 12))
                VStack(alignment: .leading, spacing: 4) {
                    // #63 finding 8: the chat gloss was cut with "…" on the second card.
                    if let scale { Text(scale).fixedSize(horizontal: false, vertical: true) }
                    if let price = pick.blendedPerM { Text(priceInPages(price, in: language)) }
                    // D-153 clause 3: wherever a search surface shows a price, it says what is not in it.
                    if let excluded = priceExclusion(priceExcludes, in: language) { Text(excluded) }
                }
                .font(.caption)
                .foregroundStyle(prominent ? Color.white.opacity(0.76) : Design.muted)
                ForEach(whyTexts, id: \.self) { why in
                    Text(why).font(.subheadline)
                        .fixedSize(horizontal: false, vertical: true)
                }
                if let tradeOff = tradeOffText {
                    Text(tradeOff).font(.footnote)
                        .foregroundStyle(prominent ? Color.white.opacity(0.76) : Design.muted)
                }
                if let evidence = evidenceText {
                    Text(evidence).font(.caption)
                        .foregroundStyle(prominent ? Color.white.opacity(0.76) : Design.muted)
                }
                Rectangle().fill(prominent ? Color.white.opacity(0.16) : Design.line).frame(height: 1)
                HStack(alignment: .firstTextBaseline) {
                    if let rankText { Text(rankText).font(.caption.monospacedDigit()) }
                    Spacer(minLength: 12)
                    Text(UIText.openEvidence(language)).font(.caption.weight(.semibold))
                }
                .foregroundStyle(prominent ? Design.lime : Design.accent)
            }
            .foregroundStyle(prominent ? Color.white : Design.ink)
            .padding(22)
            .frame(maxWidth: .infinity, alignment: .leading)
            .background(prominent ? Design.forest : Design.paper,
                        in: RoundedRectangle(cornerRadius: 26, style: .continuous))
            .overlay(RoundedRectangle(cornerRadius: 26).stroke(prominent ? Color.clear : Design.line, lineWidth: 0.7))
            .contentShape(RoundedRectangle(cornerRadius: 26))
        }
        .buttonStyle(.plain)
    }
}

struct RankedRow: View {
    let row: RankedModel
    /// `5–13`, `1`: the row's position as the engine's margin allows it (REQ-UNC-001). `nil` shows
    /// none.
    var rank: String?
    /// Passed in, never read from storage here — see `RankingList`: two views on one screen
    /// disagreeing about the reader's language would be worse than one that is untranslated.
    var language: Language = .english
    /// D-143: every row reads out of 100 on an anchored surface, like the cards above it.
    var anchor: Double?

    var body: some View {
        HStack(alignment: .top, spacing: 12) {
            if let rank {
                Text(rank)
                    .font(.caption.weight(.medium).monospacedDigit())
                    .foregroundStyle(Design.accent)
                    .frame(minWidth: 32, minHeight: 32)
                    .padding(.horizontal, 4)
                    .background(Design.accent.opacity(0.08), in: RoundedRectangle(cornerRadius: 10))
            }
            VStack(alignment: .leading, spacing: 5) {
                Text(row.model).font(.subheadline.weight(.semibold)).foregroundStyle(Design.ink)
                Text(row.vendor).font(.caption).foregroundStyle(Design.muted)
                Text(figuresLine(
                    score: row.score, metric: row.metric, blendedPerM: row.blendedPerM, language,
                    ranked: rank != nil, anchor: anchor
                ))
                .font(.caption).monospacedDigit().foregroundStyle(Design.muted)
            }
            Spacer(minLength: 0)
        }
        .frame(maxWidth: .infinity, alignment: .leading)
        .contentShape(Rectangle())
    }
}

/// **Where a number comes from.** M15-W2, REQ-DTL-001/002.
///
/// Opened from a pick or from any row of the ranking. It renders `detailFacts` and nothing else:
/// every line is a served value, the composition is in the Engine where `swift test` runs it, and
/// this view chooses no words of its own. D-143 took the unit off the card; this is where a reader
/// who wants it finds it, with the board it was measured on and the date beside it.
struct ModelDetail: View {
    let subject: DetailSubject
    let benchmark: String
    var language: Language = .english
    var anchor: Double?
    var closeCallMargin: Double?
    var secondaryBenchmark: String?
    var secondaryAgeDays: Int?
    var minQuality: Double?
    var priceExcludes: String?

    private var facts: [DetailFact] {
        detailFacts(
            model: subject,
            benchmark: benchmark,
            anchor: anchor,
            closeCallMargin: closeCallMargin,
            secondaryBenchmark: secondaryBenchmark,
            secondaryAgeDays: secondaryAgeDays,
            minQuality: minQuality,
            priceExcludes: priceExcludes,
            in: language
        )
    }

    var body: some View {
        ScrollView {
            VStack(alignment: .leading, spacing: 22) {
                VStack(alignment: .leading, spacing: 12) {
                    ModelMark(vendor: subject.vendor)
                    Text(subject.model)
                        .font(.system(.largeTitle, design: .serif).weight(.medium))
                        .foregroundStyle(Design.ink)
                        .fixedSize(horizontal: false, vertical: true)
                    Text(subject.vendor).font(.subheadline).foregroundStyle(Design.muted)
                }
                .padding(.vertical, 8)
                ForEach(facts) { fact in
                    Card {
                        VStack(alignment: .leading, spacing: 9) {
                            Text(fact.label).font(.caption.weight(.semibold))
                                .foregroundStyle(Design.accent)
                            Text(fact.value).font(.title3.weight(.medium)).monospacedDigit()
                                .foregroundStyle(Design.ink)
                                .fixedSize(horizontal: false, vertical: true)
                                .textSelection(.enabled)
                            if let note = fact.note {
                                Text(note).font(.subheadline).foregroundStyle(Design.muted)
                                    .fixedSize(horizontal: false, vertical: true)
                            }
                        }
                    }
                }
                Text(UIText.detailCaveat(language))
                    .font(.footnote).foregroundStyle(Design.muted)
            }
            .padding(22)
        }
        .background(Design.canvas)
        .navigationTitle(UIText.detailTitle(language))
        .navigationBarTitleDisplayMode(.inline)
    }
}

/// The whole ranking for one surface.
struct RankingList: View {
    let answer: Answer
    @State var filter: String
    /// Passed in rather than read from storage here: a detail screen that could disagree with the
    /// screen that opened it about what language the reader is in would be worse than one that is
    /// simply not translated.
    var language: Language = .english
    /// Computed by the home screen from the engine's margin, so both screens agree on every range.
    var ranges: [RankRange] = []
    /// How many models the benchmark cannot separate from the leader. Said here, where the ranges
    /// appear in bulk, and not on the home screen, where the engine's `close_call` already says it.
    var leaderNote: String?
    /// D-143: passed from the home screen so both screens print the same score.
    var anchor: Double?
    /// M15-W2: what the detail screen needs, carried rather than re-fetched, so the row, the card
    /// and the detail screen cannot disagree about one surface's facts.
    var closeCallMargin: Double?
    var secondaryBenchmark: String?
    var secondaryAgeDays: Int?
    var minQuality: Double?
    var priceExcludes: String?

    var body: some View {
        ScrollViewReader { proxy in
            List {
                Section {
                    ForEach(rows) { row in
                        NavigationLink {
                            ModelDetail(
                                subject: row,
                                benchmark: answer.primaryBenchmark,
                                language: language,
                                anchor: anchor,
                                closeCallMargin: closeCallMargin,
                                secondaryBenchmark: secondaryBenchmark,
                                secondaryAgeDays: secondaryAgeDays,
                                minQuality: minQuality,
                                priceExcludes: priceExcludes
                            )
                        } label: {
                            RankedRow(
                                row: row, rank: rank(of: row), language: language, anchor: anchor
                            )
                        }
                        .listRowBackground(Design.paper)
                        .id(row.id)
                    }
                } header: {
                    if let leaderNote {
                        Text(leaderNote).textCase(nil)
                    }
                } footer: {
                    // D-153 clause 3: every row prints a price, so the list says once, below them,
                    // what those prices leave out, rather than repeating it on each row.
                    if let excluded = priceExclusion(priceExcludes, in: language) {
                        Text(excluded).textCase(nil)
                    }
                }
            }
            // **Back to the top whenever the filter changes**, and this is the defect the owner
            // reported as "it filters by category, not by model name". It never did: on `coding`,
            // `c` matches 12 of 44 models and the first is Claude Opus 4.7. He was scrolled
            // halfway down a 44-row list; typing shrank it to 12, the offset clamped to the end,
            // and what he was left looking at were the three lowest-scoring matches — GPT-5.2
            // Codex, Qwen3 Coder, GPT-5.1 Codex — which read exactly like a category filter.
            //
            // A list that changes underneath the reader has to take them to the top of what they
            // are now looking at. Anything else shows them an arbitrary slice of a new list and
            // lets them draw a conclusion from it, which is precisely what happened.
            .onChange(of: filter) { _, _ in
                guard let first = rows.first else { return }
                proxy.scrollTo(first.id, anchor: .top)
            }
        }
        .navigationTitle(UIText.surface(id: answer.surface, engineTitle: answer.title, language))
        .searchable(text: $filter, prompt: UIText.filterPlaceholder(language))
        .scrollContentBackground(.hidden)
        .background(Design.canvas)
        .overlay {
            if rows.isEmpty {
                ContentUnavailableView(UIText.noMatches(language), systemImage: "magnifyingglass",
                                       description: Text(UIText.noMatchesHint(language)))
            }
        }
    }

    private var rows: [RankedModel] {
        filterRanking(answer.ranking, by: filter, name: \.model, vendor: \.vendor)
    }

    /// Read from the FULL ranking, never the filtered one. Filtering narrows what is shown; a
    /// model's tie with the leader does not change because the reader typed a letter.
    private func rank(of row: RankedModel) -> String? {
        rankOf(row.model, in: answer.ranking, name: \.model)
            .flatMap { shortRankLabel(at: $0 - 1, in: ranges) }
    }
}

// `Format` moved to the Engine at M13-W4 as `figuresLine` / `priceTag` (`Scores.swift`), where
// `swift test` runs it. The rule it carried is unchanged: numbers are printed in POSIX form,
// never in the reader's locale, because `$2,06` reads as two thousand and six.

/// The combined list's detail (D-160 clause 3, D-168 clause 7): the boards it came from with their
/// dates and attribution, how many models they share (#54), and where each model stands on each.
struct CombinedDetail: View {
    let view: CombinedView
    let language: Language

    var body: some View {
        ScrollView {
            // #219: a family list holds up to about 215 models, so its rows are laid out as they come
            // on screen, not all at once.
            LazyVStack(alignment: .leading, spacing: 16) {
                Text(orderNote(view, language))
                    .font(.subheadline)
                SectionTitle(text: UIText.boardsBehind(language))
                ForEach(view.list.boards) { board in
                    Card {
                        VStack(alignment: .leading, spacing: 4) {
                            Text(boardTitle(board, refinements: view.refinements, language)).font(.headline)
                            Text(UIText.boardDate(boardDate(board), language))
                                .font(.caption).foregroundStyle(Design.muted)
                            if let mixed = view.mixedEfforts.first(where: { $0.board == board.id }) {
                                Text(UIText.boardEfforts(mixed.efforts, language))
                                    .font(.caption).foregroundStyle(Design.muted)
                            }
                            Text(board.attribution).font(.caption2).foregroundStyle(Design.muted)
                        }
                        .frame(maxWidth: .infinity, alignment: .leading)
                    }
                }
                ForEach(view.list.entries, id: \.model.id) { entry in
                    VStack(alignment: .leading, spacing: 2) {
                        Text(entry.model.display).font(.subheadline.weight(.semibold))
                        ForEach(entry.positions, id: \.board) { spot in
                            Text(UIText.placeOn(
                                view.list.boards.first { $0.id == spot.board }
                                    .map { boardTitle($0, refinements: view.refinements, language) } ?? spot.board,
                                place: spot.position, language
                            ))
                            .font(.caption).foregroundStyle(Design.muted)
                        }
                    }
                }
            }
            .padding(22)
        }
        .background(Design.canvas)
        .navigationTitle(UIText.seeTheBoards(language))
        .navigationBarTitleDisplayMode(.inline)
    }
}

