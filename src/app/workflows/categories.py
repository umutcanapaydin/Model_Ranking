"""Category layer: use-case → primary benchmark, as DATA (REQ-CAT-001/-003).

Design rule (owner-signed, m2-plan §0/D-105): a category ranks ONLY on its
primary benchmark's native scale — Elo and % are never averaged together.
Secondary benchmarks are displayed as evidence, never blended into the order.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class CategorySpec:
    """One rankable use case (REQ-CAT-001)."""

    id: str
    title: str
    primary_benchmark: str
    metric: str  # metric name as stored in scores.metric
    score_unit: str  # human label for trade-off wording (REQ-REC-005)
    secondary_benchmark: str | None  # evidence-only; NEVER affects ordering (REQ-CAT-003)
    # LOAD-BEARING, and it did not say so until the M14 closure seat mutated it (MAJOR-2). It is
    # not used for ORDERING -- `category_ranking` joins on `primary_benchmark`, and keying the join
    # on this field was a defect once (`src/app/adapter/main.py`, the note beside the join). It is
    # used for DISCLOSURE: `build.py` maps an unavailable source to the surfaces that must go
    # silent rather than answer (D-121). A surface pointed at the wrong source keeps answering from
    # a board nobody fetched, quietly. `tests/unit/test_categories.py` pins every pair.
    primary_source: str
    # Engine thresholds on the category's NATIVE scale (M2-W4 review: data, not code branches).
    # The FLOOR is not one of them: since D-159 (M17-W1) it is derived from the served board by
    # `app.workflows.floors`, under D-148 clause 1, every time it is read.
    # Best Value: within N of the leader. None on a surface ranked on quality only (`priced`), which
    # has no Best Value to size (D-218 clause 1).
    value_window: float | None
    close_call: float  # near-tie disclosure threshold
    ranking_effort: str | None = None  # named comparable level; None = board has no effort policy
    # D-153 (W-119): what this surface's price does NOT include, as a CODE the app words in its own
    # language (D-129), or None when the price is the whole story. `search_call` says the per-search
    # fee is not in the blended per-token price, because this catalogue does not carry one: the
    # registry reconciles a search SKU to its base family. Never a sentence from the server.
    price_excludes: str | None = None
    # D-218 clause 1 (#378): False on a surface ranked on QUALITY ONLY -- the image and video boards,
    # whose models are not priced per token. Such a surface ranks every model its board names, with
    # no price, no value window and no budget filter, and its one pick is the best quality. It is a
    # declared fact the API publishes, never a price of zero: a model nobody prices is not free.
    priced: bool = True


#: **The floor is not here.** It is the top third of the WHOLE board's ROWS, as the parser stores them,
#: for every surface (D-148 clause 1, owner's ruling 2026-09-22), and since M17-W1 it is DERIVED from
#: the served board every time it is read (D-159, `app.workflows.floors`), because a floor kept by
#: hand went stale as the board grew (W-128). The history of each surface's old hand-kept floor is in
#: `docs/research/m16-w3-floor-table-2026-09-23.md`.
#:
#: **The window and tie margin (D-148 clause 2, as amended 2026-09-23) follow two named rules.** M8's
#: sizing by candidate count on the ranked population (`docs/reviews/m8-category-calibration.md`) for
#: the eight M8 surfaces; and, on an Elo board that publishes intervals, what the board cannot tell
#: apart: live-interval overlap for `assistant` (`docs/reviews/m3-elo-calibration.md`), and the median
#: gap of overlapping PUBLISHED intervals, window four times it, for the five M14/M15 Elo surfaces.
# --- M12-W2: the titles are what a reader MEETS, and they were written by people who already knew
# what a benchmark was ------------------------------------------------------------------------
#
# Renamed after a 60-year-old CFO used the app. Each new name says what the surface MEASURES rather
# than what the field calls it:
#
#   Everyday assistant / chat  ->  Chat
#   Everyday questions         ->  General knowledge
#   Expert reasoning           ->  Hard science questions   (GPQA is PhD-level science, not "for experts")
#   Computer use               ->  Operating a computer
#   Abstract reasoning         ->  Puzzles & pattern finding (ARC-AGI is unseen visual puzzles)
#
# `Coding`, `Mathematics` and `Web development` are unchanged: they already say what they measure.
#
# **`Agentic coding` is unchanged BY OWNER RULING**, and the council's suggested rename was
# reverted to honour it. Asked which names to simplify he answered, translated from Turkish:
# *"Coding, Agentic Coding ok — there is no simpler version of those, or of mathematics."* The
# lead agent renamed it anyway on the council's recommendation and the naming test caught it,
# because `Coding on its own` collides with `Coding` on its first word — the very defect the test
# exists for. Two corrections in one: the owner had already ruled, and the new name was worse.
#
# **Two of the nine used to begin with "Everyday"** — `assistant` was "Everyday assistant / chat"
# and `everyday` was "Everyday questions". The owner mixed them up on his own screen during the
# M11-W3.5 session, and so did the lead agent while reading his screenshots. That is not a naming
# preference; it is two labels a reader cannot tell apart.
#
# The IDs are untouched. They are the contract (`/v1/categories`, D-127); the titles are the
# product.

#: #378: each media surface's tie margin, measured as the note above `text_to_image` says.
_MEDIA_CLOSE_CALL: dict[str, float] = {
    "text_to_image": 3.8,  # 82 models, 166 overlapping pairs
    "image_edit": 3.4,  # 59 of 60 names ranked (one moving `-latest` alias, D-166), 58 pairs
    "text_to_video": 12.3,  # 48 models, 133 pairs
    "image_to_video": 9.9,  # 48 models, 94 pairs
    "video_edit": 16.3,  # 10 models, 8 pairs: the smallest board, so the widest margin
}

CATEGORIES: dict[str, CategorySpec] = {
    "coding": CategorySpec(
        id="coding",
        title="Coding",
        # D-262 (#653): Arena's coding board, the board the phone's combined list leads with since D-261, in place
        # of SWE-bench Verified, whose own board stopped on 2026-02-26. Arena WebDev is the second benchmark, shown
        # as evidence only (REQ-CAT-003).
        primary_benchmark="Arena text (coding)",
        metric="elo",
        score_unit="Elo",
        secondary_benchmark="Arena WebDev",
        primary_source="arena_text_coding",
        # Measured on Arena's coding board of 2026-11-22 by web-dev's rule (M21-W1;
        # `docs/research/issue-653-coding-calibration.json`): 234 ranked models; the median gap between pairs whose
        # published 95% intervals overlap is 9.6 Elo (3,268 pairs); the window is four times it, 38.3 Elo, which
        # leaves 8 models within reach of the leader. Elo thresholds are NOT comparable to the percentage ones (D-105).
        value_window=38.3,
        close_call=9.6,
    ),
    "assistant": CategorySpec(
        id="assistant",
        title="Chat",
        primary_benchmark="Arena text",
        metric="elo",
        score_unit="Elo",
        secondary_benchmark=None,
        primary_source="arena",
        # RECALIBRATED 2026-08-15 against the live overall board (REQ-CAL-001;
        # n=389, snapshot 2026-08-12; evidence + method: docs/reviews/m3-elo-calibration.md).
        # This is a DATA edit — the engine did not change.
        value_window=30.0,  # kept: ~4x the noise threshold; 13 candidates within reach of the top
        close_call=8.0,  # was 5; live 95% CIs still overlap for 64% of pairs 8-9 Elo apart
    ),
    # M5 owner-delegated board decision: agentic coding is a separate surface from `coding` (it was
    # DeepSWE's, whose harness materially disagreed with Epoch SWE-bench for Gemini); D-265 moves it
    # to Arena's agent board.
    "agentic-coding": CategorySpec(
        id="agentic-coding",
        title="Agentic coding",
        # D-265 (#651): Arena's agent board, the family's freshest board, in place of DeepSWE, whose newest job finished
        # on 2026-09-01. Terminal-Bench 4.1 is the second benchmark, shown as evidence only (REQ-CAT-003).
        primary_benchmark="Agent Arena",
        metric="ips",
        score_unit="IPS points",
        secondary_benchmark="Terminal-Bench 4.1",
        primary_source="arena_agent",
        # Measured on Arena's agent board of 2026-12-17 by D-262's rule (web-dev's, M21-W1;
        # `docs/research/issue-651-agentic-coding-calibration.json`), in IPS points (IPS x 100, D-265): 66 ranked
        # models, each at its best-scored board name; the median gap between pairs whose published 95% intervals
        # overlap is 1.45 (305 pairs), so the tie margin is 1.5; the window is four times the unrounded median, 5.8.
        # The floor is derived from the served board (D-159). No effort policy: the board ranks each model at its
        # best run, as `/v1/boards` and the phone's list already stand on it (DeepSWE's `high` policy, D-194
        # clause 1, went with it). DeepSWE's 3.0 / 2.6 were measured on another scale (D-105).
        value_window=5.8,
        close_call=1.5,
    ),
    # ── D-127's new surfaces ────────────────────────────────────────────────────────────────────
    #
    # Every threshold below was MEASURED on the population the engine actually ranks -- the output
    # of `parse_board`, one row per model at its best score -- and not on the CSV's rows. The first
    # calibration used rows and was wrong wherever a board lists a model several times under
    # different scaffolds: terminalbench is 204 rows and 59 models. Evidence and method:
    # `docs/reviews/m8-category-calibration.md`.
    #
    # The floor is the top third of the board's rows (D-159, derived). `close_call` is measurement -- 2x the board's own stderr where
    # it publishes one, else the median gap between adjacent models. `value_window` is sized by how
    # many real alternatives survive it, because a window admitting one candidate turns Best Value
    # into a second copy of Best Quality. **None of the three may be borrowed from another
    # category** (D-105): the scales differ, and M8 found that the RULE does not transfer either.
    "everyday": CategorySpec(
        id="everyday",
        title="General knowledge",
        primary_benchmark="Epoch Capabilities Index",
        metric="ECI",
        score_unit="ECI",
        secondary_benchmark="MMLU",
        primary_source="epoch_eci",
        # Sized on the RANKED population -- reconciled and priced -- not the board: 58 models,
        # not 521. A 3-point window leaves 5 candidates, against coding's 7.
        value_window=3.0,
        close_call=0.5,
    ),
    "expert": CategorySpec(
        id="expert",
        title="Hard science questions",
        primary_benchmark="GPQA Diamond",
        metric="% correct",
        score_unit="points",
        secondary_benchmark=None,
        primary_source="epoch_gpqa",
        # 263 models, leader 94.8. GPQA publishes a stderr: median 2.52 points, so a gap under 5
        # points is not a difference anyone should act on.
        value_window=5.0,
        close_call=5.0,
    ),
    "mathematics": CategorySpec(
        id="mathematics",
        title="Mathematics",
        primary_benchmark="AIME (mock)",
        metric="% correct",
        score_unit="points",
        secondary_benchmark=None,
        primary_source="epoch_aime",
        # The noisiest board here: stderr median 4.74 points, so close_call is 9.5. The window has
        # to CLEAR that -- a narrower one would call a gap "within reach" while also calling the
        # same gap noise. On the 51 models that actually rank, 10 points admits 28. That is high
        # against coding's 7 and it is the honest number: AIME has three models tied at exactly
        # 100.0, so they are indistinguishable at the board's own precision (W-035).
        value_window=10.0,
        close_call=9.5,
    ),
    "computer-use": CategorySpec(
        id="computer-use",
        title="Operating a computer",
        primary_benchmark="Terminal-Bench 4.1",
        metric="% resolved",
        score_unit="points",
        secondary_benchmark=None,
        # D-263 (#654): Terminal-Bench's 4.1.0 runs only, a board of their own; the board that ranked 4.0.0 and
        # unversioned runs beside them is removed. Measured on it by D-194 clause 4's rule
        # (`docs/research/issue-654-computer-use-calibration.json`): twice the median of the 38 files' standard
        # error (1.577) is 3.2; the window is 10.0, seven candidates.
        primary_source="terminalbench_4_1",
        # D-194 clause 4 (#265): first measured on TB 4.0 by `scripts/calibrate_surface.py`
        # (`docs/research/d194-computer-use-calibration.json`). 21 models, all priced; the tie margin is
        # twice the board's median standard error, and the window ends in the 6.1-point gap below the
        # fourth model, so it never splits two models the board cannot tell apart. TB 2.0's 5.0 / 0.8
        # were measured on another scale (D-105).
        value_window=10.0,
        close_call=3.2,
    ),
    "abstract": CategorySpec(
        id="abstract",
        title="Puzzles & pattern finding",
        primary_benchmark="ARC-AGI-2 (public eval)",
        metric="% correct",
        score_unit="points",
        secondary_benchmark=None,
        primary_source="arc_agi_2",
        # D-194 clause 4 (#265): measured on ARC-AGI-2's public evaluation by `scripts/calibrate_surface.py`
        # (`docs/research/d194-abstract-calibration.json`). 24 models ranked; the tie margin is twice the
        # binomial standard error over 120 tasks, taken over the models above the floor (the #265 review's
        # M1), and the window ends in the 12.2-point gap below the third model. Epoch's copy's 5.0 / 1.0
        # were measured on another board (D-105).
        value_window=9.5,
        close_call=8.8,
    ),
    "web-dev": CategorySpec(
        id="web-dev",
        title="Web development",
        primary_benchmark="Arena WebDev",
        metric="elo",
        score_unit="Elo",
        secondary_benchmark=None,
        # M21-W1 (#185): LMArena's own WebDev board, under its dataset card's CC-BY-4.0 grant, in
        # place of Epoch's copy (`epoch_webdev`), which D-215 retired as its duplicate (#376).
        primary_source="arena_webdev",
        # Measured on LMArena's board of 2026-10-08 with `scripts/calibrate_board.py --config webdev`
        # (`docs/research/m21-w1-webdev-calibration.json`): 140 rows, 91 ranked; the median gap
        # between pairs whose published 95% intervals overlap is 9.3 Elo; the window is the M8 rule's
        # 37.3 Elo. Elo thresholds are NOT comparable to the percentage categories above (D-105).
        value_window=37.3,
        close_call=9.3,
    ),
    # ── M14-W2: two boards of the dataset `assistant` already reads (D-142, D-145) ─────────────
    #
    # The floor was the top third of the WHOLE board over DISTINCT models (D-145); since M16-W3 it
    # is the top third of the board's ROWS (D-148), derived from the served board since D-159.
    # Reproduce with `scripts/calibrate_board.py --config <board>`, which prints `board_third`.
    # Record: `docs/reviews/m14-category-calibration.md`.
    #
    # `close_call` is the median rating gap between pairs whose PUBLISHED 95% intervals overlap --
    # the board's own statement of what it cannot tell apart -- measured on the owner's machine on
    # 2026-09-18 (the intervals are not stored in the artifact). This is a different rule from M8's
    # "2 x stderr, else the median adjacent gap", and it is stated as one. `value_window` is sized
    # by candidate count on the ranked population, which is M8's rule.
    "document": CategorySpec(
        id="document",
        title="Working with documents",
        primary_benchmark="Arena document",
        metric="elo",
        score_unit="Elo",
        secondary_benchmark=None,
        primary_source="arena_document",
        # 36 distinct models on the board, 29 ranked. Board third 1467.5 admits 10 of 29 (the
        # ranked-third rule, 1471.0, would also admit 10). A 35-Elo window admits 7.
        value_window=35.0,
        close_call=8.7,
    ),
    "factuality": CategorySpec(
        id="factuality",
        title="Getting facts right",
        primary_benchmark="Arena factuality",
        metric="elo",
        score_unit="Elo",
        secondary_benchmark=None,
        primary_source="arena_factuality",
        # 143 distinct models on the board, 59 ranked, the densest board in the product (median
        # neighbour gap 1.4 Elo). Board third 1450.6 admits 32 of 59; the ranked-third rule
        # (1460.7) would admit 20 -- the surface where W-094's open question actually bites. A
        # 20-Elo window admits 6.
        value_window=20.0,
        close_call=4.0,
    ),
    # ── M15-W3: three surfaces the MEASUREMENT chose ──────────────────────────────────────────
    #
    # `docs/research/m15-board-survey-2026-09-21.md` counted the ranked population of all 22 boards
    # of the dataset already licensed; these three are what the engine can actually recommend from.
    # Thresholds derived by `scripts/calibrate_board.py` on 2026-09-22 (record:
    # `docs/reviews/m15-category-calibration.md`), by the rules the product ships:
    #
    #   the floor    = the top third of the WHOLE board's rows (D-148), derived since D-159.
    #   close_call   = the median rating gap among pairs whose PUBLISHED 95% intervals overlap --
    #                  the board's own statement of what it cannot tell apart (the M14 rule).
    #   value_window = four times `close_call`, the ratio `assistant` ships (30 against 8) -- four
    #                  times the UNROUNDED median, so 4.9 ships beside 19.5 and 6.5 beside 25.9.
    "vision": CategorySpec(
        id="vision",
        title="Reading images and screenshots",
        primary_benchmark="Arena vision",
        metric="elo",
        score_unit="Elo",
        secondary_benchmark=None,
        primary_source="arena_vision",
        # 129 distinct models on the board, 41 ranked; 156 pairs of ranked models still overlap at
        # their published intervals, which is why the tie margin is the widest of the three.
        # W-113: first pinned at 8.1 / 32.3 from a count that paired every NAME on the board, so a
        # model was compared with its own snapshot; re-measured over one name per model, and
        # corrected on the owner's ruling (2026-09-22).
        value_window=31.2,
        close_call=7.8,
    ),
    "search": CategorySpec(
        id="search",
        title="Answering with a web search",
        primary_benchmark="Arena search",
        metric="elo",
        score_unit="Elo",
        secondary_benchmark=None,
        primary_source="arena_search",
        # 33 distinct models, 25 ranked. The board is small because it only holds models that can
        # search at all -- most rows are retrieval SKUs of models this catalogue already prices.
        value_window=25.9,
        close_call=6.5,
        price_excludes="search_call",  # D-153
    ),
    "search_factuality": CategorySpec(
        id="search_factuality",
        title="Searching without making things up",
        primary_benchmark="Arena search factuality",
        metric="elo",
        score_unit="Elo",
        secondary_benchmark=None,
        primary_source="arena_search_factuality",
        # The same population as `search`, scored on whether what it brought back was TRUE. Kept as
        # its own surface rather than folded in: "which model searches well" and "which model
        # reports what it found honestly" are two questions, and this board answers the second.
        # W-113: first pinned at 4.2 / 17.0 over every board name; 4.9 / 19.5 over one name per
        # model, corrected on the owner's ruling (2026-09-22).
        value_window=19.5,
        close_call=4.9,
        price_excludes="search_call",  # D-153
    ),
    # ── #378 (D-218 clause 1): LMArena's image and video boards, ranked on quality only ─────────
    #
    # The owner's ruling of 2026-10-21: each opens as its own surface with no price column, no value
    # window and no budget filter, because none of their models is priced per token (a picture is
    # priced per image, a video per second), and a per-token price would rank on a number that does
    # not measure them. A price in each surface's own unit is its own issue.
    #
    # The floor is the top third of the board's rows (D-148 clause 1, derived since D-159), and on an
    # Elo surface the score anchor is that floor (D-162). `close_call` is the M14 rule the other Arena
    # surfaces ship: the median rating gap among pairs whose PUBLISHED 95% intervals overlap, over one
    # name per model, measured by `scripts/calibrate_board.py --config <board>` on the boards of
    # 2026-10-21 (records: `docs/research/issue-378-<board>-calibration.json`; the D-148 note:
    # `docs/reviews/issue-378-media-calibration.md`). There is no window to size.
    **{spec.id: spec for spec in (
        CategorySpec(
            id=surface,
            title=title,
            primary_benchmark=benchmark,
            metric="elo",
            score_unit="Elo",
            secondary_benchmark=None,
            primary_source=f"arena_{surface}",
            value_window=None,
            close_call=close_call,
            priced=False,
        )
        for surface, title, benchmark, close_call in (
            ("text_to_image", "Making images", "Arena text-to-image", _MEDIA_CLOSE_CALL["text_to_image"]),
            ("image_edit", "Photo editing", "Arena image edit", _MEDIA_CLOSE_CALL["image_edit"]),
            ("text_to_video", "Creating videos", "Arena text-to-video", _MEDIA_CLOSE_CALL["text_to_video"]),
            ("image_to_video", "Animating a photo", "Arena image-to-video", _MEDIA_CLOSE_CALL["image_to_video"]),
            ("video_edit", "Video editing", "Arena video edit", _MEDIA_CLOSE_CALL["video_edit"]),
        )
    )},
    # #379 (D-218 clause 2, D-219 clause 3): METR's time horizons, the length of task -- in a skilled person's
    # minutes -- a model finishes half the time, on its own. Its own surface, not a board of `agentic-coding`.
    # Removed by D-249, back by D-268 under METR's CC BY 4.0 grant; the file is unchanged, so the calibration stands.
    # Measured by `scripts/calibrate_surface.py` on a copy of the Mac's artifact with the board ingested through its
    # registered ingest, by D-194 clause 4's rule: `docs/research/issue-379-long-tasks-calibration.json`, and the
    # note `docs/reviews/issue-379-new-boards-calibration.md`. 20 models ranked, all priced; eight at or above the
    # floor (223.7 minutes). The tie margin is twice METR's median published error (21.862 minutes, from each model's
    # 95% interval); the window ends in the 48.7-minute gap below the fifth model. Minutes are their own scale (D-105).
    "long-tasks": CategorySpec(
        id="long-tasks",
        title="Long tasks",
        primary_benchmark="METR time horizon",
        metric="minutes",
        score_unit="minutes",
        secondary_benchmark=None,
        primary_source="metr_time_horizons",
        value_window=401.5,
        close_call=43.7,
    ),
}


def get_category(task: str) -> CategorySpec:
    """Lookup with a loud error listing valid tasks."""
    spec = CATEGORIES.get(task)
    if spec is None:
        msg = f"unknown task {task!r}; expected one of {sorted(CATEGORIES)}"
        raise ValueError(msg)
    return spec
