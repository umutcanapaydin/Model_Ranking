# App Store listing — Model Ranking 1.2.0

The text and answers App Store Connect asks for the first submission (D-252). The owner pastes each field
in App Store Connect → the app → the 1.2.0 version (1.1.0 was the first), and its App Information and App Privacy pages. The Turkish
localisation of the same fields is `docs/app-store-listing.tr.md`. Character limits are App Store Connect's;
each field below is within its limit.

## App Information

| Field | Value |
|---|---|
| Name (30) | `Model Ranking` |
| Subtitle (30) | `AI models, ranked by evidence` |
| Primary category | Developer Tools |
| Secondary category | Productivity |
| Content rights | Does not contain, show or access third-party content it lacks the rights to: every number is a published measurement shown with its publisher's credit, under an open licence or terms that do not forbid it (D-215, D-252 clause 2) |
| Age rating | 4+ (every questionnaire answer: None / No) |
| Price | Free, every territory but mainland China (174 of 175; D-254) |

**Age rating questionnaire:** every content descriptor is **None**. Unrestricted web access: **No** (the app opens no web page; the Credits screen shows each publisher's link as text). Gambling, contests, user-generated content, messaging: **No**.

## Version 1.2.0

**What's New (4,000):**

```
• Say your budget in the question, like "cheapest model for coding" or "under $2 per million tokens", and the list keeps only the models that fit. One tap shows every price again.
• One list per task: Web development and Operating a computer showed the same lists as Coding and Agentic coding, so they are now part of them.
• Fresh data and small fixes.
```


**Promotional text (170):**

```
Ask which AI model fits a job and your budget, and get a ranked list built only from published benchmark results, each with its source.
```

**Description (4,000):**

```
Which AI model is best for writing code? For reading a document? For math, search or images, and which of them fits your budget?

Model Ranking answers with evidence, not opinion. Type your question in your own words. The app works out which task you mean and shows a ranked list for it, built only from published benchmark results and published prices.

WHAT YOU GET
• A ranked list for the task you asked about: coding (websites too), agentic coding, mathematics, expert questions, everyday chat, documents, factual answers, search, vision, image and video generation, and puzzles.
• Your budget, from your question: ask for a cheap model or name a price per million tokens, and the list keeps only the models that fit.
• Honest uncertainty: when two models are within the margin of error, the app says so. When the evidence is old, missing or mixed, it says that too, instead of hiding it.
• The source of every number: each list names the benchmark it comes from, and the Credits screen lists every publisher.

HOW IT WORKS
• Your question is understood on your device. On iPhones with Apple Intelligence, the on-device model reads it; elsewhere, the app reads it by its words.
• The rankings come from public leaderboards and price lists, refreshed every night: LMArena, SWE-bench, Terminal-Bench, OSWorld-Verified, ARC-AGI, LiveBench, Epoch AI, SimpleBench, Aider, DeepSWE and others, credited in the app.
• Every number on a list is a published measurement. No number is made up or estimated by an AI.

PRIVACY
No account, no sign-in, no tracking, no ads. Your questions stay on your device: the app only downloads the public rankings. The privacy policy is at https://model-ranking.fly.dev/privacy.

Model Ranking is an independent app. It is not affiliated with any model provider or benchmark publisher.
```

**Keywords (100, comma-separated, no spaces):**

```
AI,LLM,benchmark,leaderboard,ranking,compare,model,coding,chatbot,price,budget,evaluation,agent
```

**Support URL:** `https://github.com/umutcanapaydin/Model_Ranking/issues`

**Marketing URL:** leave empty.

**Copyright:** `2026 Umut Can Apaydın`

**What's New:** not shown for a first version.

## Screenshots

**Accepted size: 1206 × 2622** (iPhone 6.3" display). In the owner's 1.1.0 submission, App Store Connect refused
the simulator's 1320 × 2868 captures (iPhone 6.9"), and took the same shots resized to 1206 × 2622.

The sets for 1.2.0 are in `build/appstore-shots/upload-1.2/` (1.1.0's are in `build/appstore-shots/upload/`). That
folder is gitignored, so a new version captures them again. 1.2.0 replaces every shot, because the task chooser lost
Web development and Operating a computer, and it adds one shot of the budget line:

| Localisation | Folder | Shots, in order |
|---|---|---|
| English | `en-6.3` | `1-en-home-0`, `2-en-home-1`, `3-en-evidence-0`, `4-en-budget-0` |
| Turkish | `tr-6.3` | `1-tr-home-0`, `2-tr-ask-web-1`, `3-tr-ranking-0`, `4-tr-chooser-0`, `5-tr-evidence-0`, `6-tr-budget-0` |

An iPhone 17 Pro simulator (iOS 27.2) captures 1206 × 2622 directly, with no resize. The budget shots come from a
scratch UI test that asks "cheapest good model for coding" and "kodlama için ucuz bir model".

**Capturing them.** `ScreenAuditTests` captures every flow in both languages, against a local engine
(`scripts/ui_test.sh`). Two things made the capture run (the owner's 1.1.0 run):
- boot the simulator first with `bootstatus -b`;
- append `,OS=26.5` to the device name, so the destination names one runtime.

```
xcrun simctl bootstatus "iPhone 17 Pro Max" -b
UI_TEST_DEVICE="iPhone 17 Pro Max,OS=26.5" UI_TEST_ONLY=ScreenAuditTests MODEL_RANKING_DB=<a served artifact> make ui-test
xcrun xcresulttool export attachments --path build/ui-test/only.xcresult --output-path build/appstore-shots
```

Then pick the shots from `build/appstore-shots` by the attachment names in the manifest the export writes beside them, and resize each one to
1206 × 2622, for example with `sips -z 2622 1206 <in>.png --out <out>.png`. Upload the English set under the
English localisation and the Turkish set under Turkish.

## App Privacy

- **Privacy Policy URL:** `https://model-ranking.fly.dev/privacy`
- **Data collection:** "No, we do not collect data from this app" → **Data Not Collected** (D-248; the app's
  `PrivacyInfo.xcprivacy` declares no tracking and no collected data).

## Export compliance

The app uses only the encryption built into iOS (HTTPS through `URLSession`). Its Info plist
(`ios/Config/Info.plist`) sets `ITSAppUsesNonExemptEncryption` to `NO`, so App Store Connect does not ask; if
it does, the answer is **No** (only exempt, operating-system encryption).

## App Review information

- **Sign-in required:** No.
- **Contact:** the owner's name, phone and email, entered in App Store Connect (not committed here).
- **Notes:**

```
Model Ranking shows ranked lists of AI models for a task the user types, built from public benchmark leaderboards and price lists. No account or sign-in is needed.

To try it: type "which AI is best for coding" or "cheapest model for coding" in the box and tap the answer; the second shows the budget line, and "Show every price" removes it. "Change" picks another task; the Credits screen lists every data source.

Data sources: every number is a published measurement, shown with its publisher's name and link (Credits screen). Each source is used under an open licence (for example Apache-2.0, MIT, CC BY) or under terms that do not forbid showing attributed results in a free app; a source whose page reserves all rights was removed before this submission.

On-device AI: on iPhones with Apple Intelligence (iOS 26), the question is understood by Apple's on-device Foundation Models framework; on other devices the app reads it by its words. No question leaves the device; the app only downloads public ranking data from its own server (model-ranking.fly.dev).
```

## The build

Build **10** of version **1.2.0** (`MARKETING_VERSION`, `CURRENT_PROJECT_VERSION`), archived and uploaded by
`docs/release-testflight.md` §2. Select it under the version's **Build** section before **Submit for Review**.
