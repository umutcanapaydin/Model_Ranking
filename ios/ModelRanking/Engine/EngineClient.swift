//  EngineClient.swift — the only thing in this app that talks to the engine.
//
//  D-116 ships the engine as a service and D-123 keeps it on `localhost` until the app needs an
//  endpoint off this machine. So the base URL is configuration, not a constant: the simulator
//  reaches the developer's Mac at 127.0.0.1, and a build on a phone with no address of its own
//  reaches the hosted engine (#288, D-202 clause 4).

import Foundation

/// Every way this app can fail to get an answer, named.
///
/// **The engine already writes an honest sentence for most of these** — a 503 says the evidence
/// database is unavailable, an empty answer says why it is empty. The client's job is to SHOW that
/// sentence, not to replace it with "Something went wrong", which is how a server's honesty gets
/// undone at the last step (M8 plan, Trap 2).
enum EngineError: LocalizedError, Equatable {
    /// Nothing is listening. Almost always: the engine is not running.
    case unreachable(String)
    /// The engine accepted the connection and did not answer in time. NOT the same as unreachable,
    /// and telling them apart is the point: "start the engine" is wrong advice for a running one.
    case timedOut(seconds: Int)
    /// The connection was refused because it is not encrypted (App Transport Security).
    ///
    /// Separate from `unreachable` for one specific reason: this is the ONE moment the platform's
    /// cleartext protection actually fires, and reporting it as "the engine is not running" sends
    /// the developer to restart a healthy server. The shortest path from that wrong diagnosis is
    /// `NSAllowsArbitraryLoads`, which would ship this product's first real network call in the
    /// clear. Naming it is the whole mitigation.
    case insecureTransport
    /// The device has no network at all. Irrelevant on `localhost` and not once D-116 puts the
    /// engine on a host, which is why it is named now rather than discovered then.
    case offline
    /// The engine answered, and refused. Its own message is carried through unchanged.
    case refused(status: Int, code: String, message: String)
    /// The engine answered with something this app could not read — a contract mismatch.
    /// Under D-124 this is a finding against `/v1` BEFORE it is a client-side workaround.
    case undecodable(String)

    var errorDescription: String? {
        switch self {
        case .unreachable:
            return "The engine is not answering."
        case let .timedOut(seconds):
            return "The engine did not answer within \(seconds) seconds."
        case .insecureTransport:
            return "The connection was refused because it is not encrypted."
        case .offline:
            return "This device has no network connection."
        case let .refused(_, _, message):
            // The engine's own English. The screen words a code this app knows in the reader's
            // language (`errorDescription(_:)`, #223); this file is a sink and calls no wording.
            return message
        case .undecodable:
            return "The engine's answer was not in a shape this app understands."
        }
    }

    /// What the person holding the phone can actually DO about it. Empty when there is nothing.
    /// What the PERSON HOLDING THE PHONE can do. Not what a developer would do.
    ///
    /// **Rewritten at M12-W2.** These strings told an end user to *"start it with `make run` in the
    /// engine repository"* and lectured them about `NSAllowsArbitraryLoads` and the `/v1` contract.
    /// They were written when the only reader was the person who built it, which was true for
    /// eleven milestones and stopped being true the week a 60-year-old CFO opened the app.
    ///
    /// The developer detail is not deleted — it moves to `diagnostic`, which the app can show
    /// behind a disclosure and a log can carry. **Losing it would be the opposite mistake:** the
    /// `unreachable` detail is what tells whoever is debugging that this is a refused connection
    /// rather than a DNS failure.
    var recovery: String? {
        switch self {
        case .unreachable:
            return "The service that answers these questions is not reachable right now. "
                + "Try again in a moment."
        case .timedOut:
            return "It answered too slowly. Trying again usually works."
        case .insecureTransport:
            return "This connection was refused because it is not encrypted. That is the phone "
                + "protecting you, not a fault you can fix here."
        case .offline:
            return "This device has no internet connection. Reconnect and try again."
        case .refused:
            // The engine's message is the recovery; repeating it here would say it twice.
            return nil
        case .undecodable:
            return "This version of the app could not read the answer it was sent. Updating the "
                + "app is the fix."
        }
    }

    /// The half a developer needs, kept out of the sentence a reader sees.
    ///
    /// `nil` where there is nothing a developer would not already know from the case itself.
    var diagnostic: String? {
        switch self {
        case let .unreachable(detail):
            return "Engine unreachable: \(detail). If this is a development build, start it with "
                + "`make run` in the engine repository."
        case .insecureTransport:
            return "App Transport Security refused cleartext to a named host. Point the app at an "
                + "https:// engine. Do NOT add NSAllowsArbitraryLoads — that permits cleartext to "
                + "every host, not just this one."
        case let .undecodable(detail):
            return "Payload did not match the /v1 contract: \(detail). Under D-124 this is a "
                + "finding against /v1 before it is a client-side workaround."
        case let .refused(status, code, message):
            return "The engine refused (\(status) \(code)): \(message)"
        case .timedOut, .offline:
            return nil
        }
    }
}

/// Refuses any redirect that leaves the host the app was configured to talk to.
///
/// `URLSession` follows up to twenty redirects by default, so a `302 Location:` from the engine —
/// or injected on a cleartext hop — decides the next host this app contacts, credentials and all.
/// An M8 security review found the client had no delegate and that the review before it had
/// claimed, wrongly, that "nothing in a response can redirect the app at another host."
///
/// Same-host redirects are still followed: those are the engine's own business (a trailing slash,
/// a version prefix) and refusing them would break a deploy for no security gain.
final class SameHostOnly: NSObject, URLSessionTaskDelegate {
    private let host: String?

    init(host: String?) {
        self.host = host
    }

    func urlSession(
        _ session: URLSession,
        task: URLSessionTask,
        willPerformHTTPRedirection response: HTTPURLResponse,
        newRequest request: URLRequest,
        completionHandler: @escaping (URLRequest?) -> Void
    ) {
        // W1 second review K3: DNS names are not case-sensitive, and URLSession lower-cases the host.
        completionHandler(request.url?.host?.lowercased() == host?.lowercased() ? request : nil)
    }
}

extension EngineError {
    /// The line the failure screen shows under a failure to reach the engine (M18-W1 review B2).
    ///
    /// On a phone, a mistyped `ENGINE_URL` once fell back to loopback, which the phone can never reach
    /// (it asks the hosted engine since #288), and a refused local-network permission can read as no
    /// connection at all. The address the app
    /// asked is what tells those apart from an engine that is down. So does the engine's own refusal
    /// of a name not on its list (D-171), and the platform's refusal of a cleartext name (W1 third
    /// review M10): there the address IS the cause. Any other answer the engine gave carries none.
    func addressNote(_ address: URL, _ language: Language) -> String? {
        switch self {
        case .unreachable, .timedOut, .offline, .insecureTransport:
            return UIText.engineAddress(language, address.absoluteString)
        case let .refused(_, code, _):
            return code == "unknown_host" ? UIText.engineAddress(language, address.absoluteString) : nil
        case .undecodable:
            return nil
        }
    }
}

/// Reads answers from the engine. Holds no state and computes nothing.
struct EngineClient {
    let baseURL: URL
    private let session: URLSession

    /// Where the engine lives: this build's `EngineURL` (the `ENGINE_URL` build setting, D-171),
    /// or loopback, where the engine runs on the Mac and the iOS Simulator shares its loopback.
    static let localDefault = engineURL(from: Bundle.main.object(forInfoDictionaryKey: "EngineURL") as? String)

    /// An http(s) URL with a host, or loopback. A build without the setting, or with a value that
    /// is not an engine address, talks to the Mac it was built on, as every build did before M18.
    static func engineURL(from raw: String?) -> URL {
        let loopback = URL(string: "http://127.0.0.1:8080")!
        guard let raw, let url = URL(string: raw), let scheme = url.scheme?.lowercased(),
              scheme == "http" || scheme == "https", let host = url.host, !host.isEmpty
        else { return loopback }
        return url
    }

    /// How long a person will stare at a spinner before the app owes them a sentence.
    ///
    /// `URLSession.shared` defaults to SIXTY seconds, which on a phone is the "spinner that never
    /// ends" the M8 plan names as a failure state in its own right. Ten is long enough for a cold
    /// artifact read and short enough to still be an app.
    static let requestTimeout = 10

    /// The largest standings payload the phone will decode (D-167). About 500 KB was measured on
    /// 2026-09-25; the ceiling is about eight times that, so growth fails loudly instead of silently
    /// costing every phone a bigger download each day.
    static let maxStandingsBytes = 4 * 1024 * 1024

    /// The most this app reads from one route (#56, M17-W4 security S3). Measured on 2026-10-04: the
    /// categories 4,300 bytes, the largest recommendation 47,920, the boards 513,532. A route nobody
    /// sized gets the smallest ceiling, never none.
    static func byteCeiling(for path: String) -> Int {
        switch path {
        case "v1/boards": return maxStandingsBytes
        case "v1/recommendations": return 1024 * 1024
        default: return 256 * 1024
        }
    }

    /// The hosted engine (D-116, D-185): the address a Release build is given (`Engine.xcconfig`, held
    /// to it by `test_engine_address.py`), and the one a build on a phone asks when it was given no
    /// address of its own (#288, D-202 clause 4).
    static let hosted = URL(string: "https://model-ranking.fly.dev")!

    /// Whether this build runs on a phone rather than in the simulator, as the build says it
    /// (`ENGINE_ON_DEVICE`, set for the `iphoneos` SDK only). Read from the Info plist rather than
    /// decided by `#if`, so the Engine compiles the same way for `swift test` and for the app
    /// (`test_ios_platform_drift.py`); `swift test` has no such key, so it reads as the simulator.
    static let runsOnDevice = Bundle.main.object(forInfoDictionaryKey: "EngineOnDevice") as? String == "YES"

    /// #288 (D-202 clause 4): the address the app asks. The simulator shares the Mac's loopback, so it
    /// keeps whatever its build was given. A phone can never reach loopback, so a build on one that was
    /// given loopback, which is what the tracked xcconfig gives a Debug build and what an address that
    /// is not one falls back to, asks the hosted engine instead; an address of its own, the owner's
    /// Mac in `Engine.local.xcconfig`, is kept.
    static func address(configured: URL, onDevice: Bool) -> URL {
        guard onDevice, isLoopback(configured) else { return configured }
        return hosted
    }

    /// The names a phone resolves to itself: `localhost`, the IPv6 loopback, and 127.0.0.0/8.
    private static func isLoopback(_ address: URL) -> Bool {
        guard let host = address.host?.lowercased() else { return true }
        return host == "localhost" || host == "::1" || host == "[::1]" || host.hasPrefix("127.")
    }

    /// The app's client: this build's engine address, and a session that keeps nothing (#144).
    init() {
        self.init(onDevice: EngineClient.runsOnDevice)
    }

    /// The app's client, with the device-or-simulator flag given rather than read, so a test can ask
    /// for either (#288).
    init(onDevice: Bool) {
        self.init(baseURL: EngineClient.address(configured: EngineClient.localDefault, onDevice: onDevice))
    }

    /// A client on a given address. Only this file builds one (D-180, the W2 review's B2): another
    /// file building a client on an address of its own could point every request wherever it liked.
    /// The tests build one on their stub.
    init(baseURL: URL, session: URLSession? = nil) {
        self.baseURL = baseURL
        if let session {
            self.session = session
        } else {
            let configuration = URLSessionConfiguration.ephemeral
            configuration.timeoutIntervalForRequest = TimeInterval(EngineClient.requestTimeout)
            configuration.timeoutIntervalForResource = TimeInterval(EngineClient.requestTimeout)
            configuration.requestCachePolicy = .reloadIgnoringLocalCacheData
            // #144: no cookie is kept or sent. A cookie set by the engine's host, or by anyone on the
            // home network's cleartext path, would otherwise ride on every later request, the
            // parameterless `/v1/boards` included.
            configuration.httpShouldSetCookies = false
            configuration.httpCookieAcceptPolicy = .never
            configuration.httpCookieStorage = nil
            self.session = URLSession(configuration: configuration)
        }
    }

    /// Ask for a recommendation. `task` and `budget` are the engine's vocabulary (D-118), passed
    /// straight through — the app does not translate them, because two vocabularies is how one run
    /// acquires two spellings.
    func recommendation(task: String, budget: String) async throws -> Recommendation {
        try await get(
            "v1/recommendations",
            query: [
                URLQueryItem(name: "task", value: task),
                URLQueryItem(name: "budget", value: budget),
            ]
        )
    }

    /// The surfaces this engine can rank, asked rather than assumed.
    ///
    /// The app has no list of its own. Nine categories shipped in one build and more will follow;
    /// a Swift copy would be a roster that drifts silently, which is the defect this project keeps
    /// paying for in other forms.
    func categories() async throws -> [Category] {
        let list: CategoryList = try await get("v1/categories", query: [])
        return list.categories
    }

    /// The engine's budgets and their caps (D-134), asked with nothing, as the surfaces are. #650 (1.2):
    /// a budget the question names is one of these ids, and the cap it applies is read from here, never
    /// from the on-device model. Deleted at M13-W3 with the budget strip; back for the question's budget.
    func budgets() async throws -> [BudgetOption] {
        let list: BudgetList = try await get("v1/budgets", query: [])
        return list.budgets
    }

    /// Every board's standings (D-167). Asked with no query at all and the same way every time, so
    /// the request can say nothing about what the reader asked (D-160 clause 1). The size ceiling is
    /// `FetchedStandings`'s own, checked before anything is decoded.
    func boards() async throws -> FetchedStandings {
        let data = try await fetch("v1/boards", query: [])
        do {
            return try FetchedStandings(payload: data)
        } catch let error as EngineError {
            throw error
        } catch {
            throw EngineError.undecodable(String(describing: error))
        }
    }

    /// One request shape for every endpoint, so the error vocabulary cannot diverge between them.
    private func get<T: Decodable>(_ path: String, query: [URLQueryItem]) async throws -> T {
        let data = try await fetch(path, query: query)
        do {
            return try JSONDecoder().decode(T.self, from: data)
        } catch {
            throw EngineError.undecodable(String(describing: error))
        }
    }

    /// The transport half of `get`: the request, its failure vocabulary and the refusal body.
    private func fetch(_ path: String, query: [URLQueryItem]) async throws -> Data {
        var components = URLComponents(
            url: baseURL.appendingPathComponent(path),
            resolvingAgainstBaseURL: false
        )!
        components.queryItems = query.isEmpty ? nil : query

        let data: Data
        let response: URLResponse
        do {
            // #56: streamed, and stopped at the route's ceiling, rather than read whole first.
            let (bytes, answered) = try await session.bytes(
                from: components.url!, delegate: SameHostOnly(host: baseURL.host)
            )
            response = answered
            data = try await EngineClient.read(bytes, declared: answered.expectedContentLength,
                                               upTo: EngineClient.byteCeiling(for: path))
        } catch let error as EngineError {
            throw error
        } catch let error as URLError {
            // Mapped rather than flattened. All three arrive here as one thrown URLError, and all
            // three deserve different advice — the M8 plan's Trap 2 is the client replacing the
            // real condition with one generic sentence.
            switch error.code {
            case .timedOut:
                throw EngineError.timedOut(seconds: EngineClient.requestTimeout)
            case .appTransportSecurityRequiresSecureConnection, .secureConnectionFailed:
                throw EngineError.insecureTransport
            case .notConnectedToInternet, .networkConnectionLost, .dataNotAllowed:
                throw EngineError.offline
            default:
                throw EngineError.unreachable("\(baseURL.absoluteString): \(error.localizedDescription)")
            }
        } catch {
            throw EngineError.unreachable("\(baseURL.absoluteString): \(error.localizedDescription)")
        }

        let status = (response as? HTTPURLResponse)?.statusCode ?? 0
        guard status == 200 else {
            // Carry the ENGINE's words. It distinguishes an unavailable database from an unknown
            // task, and flattening them here would discard the distinction it was built to make.
            if let body = try? JSONDecoder().decode(EngineErrorBody.self, from: data) {
                throw EngineError.refused(
                    status: status, code: body.error.code, message: body.error.message
                )
            }
            throw EngineError.refused(
                status: status, code: "unexpected",
                message: "The engine answered \(status) in a shape this app did not recognise."
            )
        }

        return data
    }

    /// At most `ceiling` bytes of a response (#56). A declared length over the ceiling is refused
    /// before a byte is read, and the transfer is cancelled at the first byte beyond it, so no
    /// response sits in memory whole before its size is known. Refused as `undecodable`, the case a
    /// payload this app will not read already is (`FetchedStandings`), whatever the status was: an
    /// oversized refusal loses the engine's status and words, and the screen says the answer could
    /// not be read. That is the closed direction, and deliberate (review M1).
    private static func read(_ bytes: URLSession.AsyncBytes, declared: Int64, upTo ceiling: Int) async throws -> Data {
        let tooLarge = EngineError.undecodable("the response is larger than the \(ceiling) bytes this app accepts")
        guard declared <= Int64(ceiling) else {
            bytes.task.cancel()
            throw tooLarge
        }
        var data = Data()
        data.reserveCapacity(min(ceiling, 64 * 1024))
        for try await byte in bytes {
            guard data.count < ceiling else {
                bytes.task.cancel()
                throw tooLarge
            }
            data.append(byte)
        }
        return data
    }
}
