//  EngineBudgets.swift — #650 (release 1.2): the one call for the engine's budgets.
//
//  `/v1/budgets` (D-134) is asked with nothing, as the surfaces are, and its caps are what a question's
//  budget applies (`Budget.swift`). The call lives in its own file, with its own one-member entry in
//  `make client-decls`' list of what each file may reach on the engine client, so the screen's list,
//  pinned since #242 (D-214), stays exactly as it was.

import Foundation

enum EngineBudgets {
    /// The engine's budgets, or `nil` when they could not be read: a question that names a budget is
    /// then asked at `unlimited`, and the screen says why.
    static func read(from client: EngineClient) async -> [BudgetOption]? {
        try? await client.budgets()
    }
}
