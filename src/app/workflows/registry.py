"""Canonical model registry: alias → canonical model (REQ-CAN-001/-002).

The rule table is ORDERED and first-match-wins. Sub-variant rules
(mini/nano/codex/chat…) MUST precede their parent-family rules so a variant's
price or score never leaks into the parent (REQ-CAN-002 — the spike bug,
2026-08-06: GPT-5-nano's price surfaced as GPT-5's). Unmatched names are
dropped WITH a count, never guessed (REQ-CAN-001).

This table is curated data — the project's core IP. Review at every closure.
"""

from __future__ import annotations

import datetime as dt
import json
import re
import sqlite3
from dataclasses import dataclass, field

from app.workflows import model_age
from app.workflows.schema import EFFORT_LEVELS, EFFORT_UNSPECIFIED

#: The harness of a SWE-bench entry that names none (REQ-ING-002). Here, not in the client, so the
#: server can canonicalize a name without loading the client (W-125, M18-W6).
UNKNOWN_HARNESS = "unknown-agent"


def split_harness(entry_name: str) -> tuple[str, str]:
    """Split a leaderboard entry into (harness, model-ish remainder).

    Entries look like ``"live-SWE-agent + Claude 4.5 Opus medium"``; an entry
    without a ``+`` keeps the full name and gets UNKNOWN_HARNESS
    (REQ-ING-002: harness is never silently dropped).
    """
    if "+" in entry_name:
        harness, _, rest = entry_name.partition("+")
        return harness.strip(), rest.strip()
    return UNKNOWN_HARNESS, entry_name.strip()


@dataclass(frozen=True)
class ModelRule:
    """One ordered alias rule: first regex match wins."""

    canonical_id: str
    display: str
    vendor: str
    pattern: str
    #: What this model PRODUCES, declared by whoever writes the rule. Every rule in the table
    #: below is `"text"`; an image-editing or audio model states its own. `modality_mismatch`
    #: compares an alias's modality token against THIS field.
    #:
    #: **It is a declared field and not a substring of `canonical_id` on purpose, and the
    #: independent seat is why.** The first version of the guard asked whether the canonical id
    #: contained the token, which works for `gpt-image-1` and silently fails for every image
    #: model named after something else: `nano-banana-pro`, `seedream-4`, `flux-1-kontext`. Under
    #: that version a correctly-ordered `nano-banana-pro` rule dropped its own live pricing
    #: aliases — `gemini-3-pro-image`, `google/gemini-3-pro-image-preview` — as a modality
    #: mismatch against itself, and the test that claimed to prove the guard was future-proof
    #: used `gpt-image-1` as its fixture, so it pinned the one naming convention under which the
    #: bug is invisible. That is the fixture-blindness shape this repository has recorded three
    #: times. The rule now states what it is instead of being guessed at by its name.
    modality: str = "text"


# fmt: off
#: The W1 review's B2: after a DeepSeek release, a distill, a base it was distilled into, or a small size
#: names another model (`DeepSeek-R1-0528-Qwen3-8B`); 671B is the release itself.
_NOT_A_DISTILL = r"(?!.*(?:distill|qwen|llama|(?<![\d.])(?:1\.5|7|8|14|32|70)b(?![a-z])))"


MODEL_RULES: tuple[ModelRule, ...] = (
    # ── Anthropic (variants before parents) ─────────────────────────────
    # M4-W1: families added from a LIVE drop-list probe (LiteLLM pricing + SWE-bench +
    # Arena overall board, 2026-08-15). A family is only added when live data carries
    # BOTH a score and a price for it — a rule for a model that cannot rank is dead code.
    # Effort suffixes (-max/-xhigh/-high/-medium/-low) map to the same priced model,
    # but M5 resolves and stores the suffix BEFORE this table is consulted. They are
    # never allowed to disappear as score dimensions. Preview/date tokens remain aliases.
    # M16-W4: the parent rule had no version guard, so Fable 5.1's prices folded into Fable 5.
    ModelRule("claude-fable-5.1",  "Claude Fable 5.1",  "Anthropic", r"claude[-_ ]?fable[-_ ]?5[.\-]1(?!\d)"),
    ModelRule("claude-fable-5",    "Claude Fable 5",    "Anthropic", r"claude[-_ ]?fable[-_ ]?5(?![.\-]?\d)"),
    ModelRule("claude-5-opus",     "Claude Opus 5",     "Anthropic", r"claude[-_ ]?opus[-_ ]?5(?![.\-]?\d)|claude[-_ ]?5[-_ ]?opus"),
    # M4-W2: named by Perplexity's documented plan roster, and live in both pricing
    # (claude-sonnet-5) and Arena (claude-sonnet-5-high).
    ModelRule("claude-5-sonnet",   "Claude Sonnet 5",   "Anthropic", r"claude[-_ ]?sonnet[-_ ]?5(?![.\-]?\d)|claude[-_ ]?5[-_ ]?sonnet"),
    # M21-W1: Anthropic's Haiku 5.5 arrived on the 2026-10-08 boards and prices; derived, it was served
    # under its raw id (`claude-haiku5.5`), so it is named here as Anthropic spells it.
    ModelRule("claude-5.5-haiku",  "Claude Haiku 5.5",  "Anthropic", r"claude[-_ ]?5[.\-]5[-_ ]?haiku|claude[-_ ]?haiku[-_ ]?5[.\-]5(?!\d)"),
    ModelRule("claude-4.8-opus",   "Claude Opus 4.8",   "Anthropic", r"claude[-_ ]?4[.\-]8[-_ ]?opus|claude[-_ ]?opus[-_ ]?4[.\-]8"),
    ModelRule("claude-4.7-opus",   "Claude Opus 4.7",   "Anthropic", r"claude[-_ ]?4[.\-]7[-_ ]?opus|claude[-_ ]?opus[-_ ]?4[.\-]7"),
    ModelRule("claude-4.6-opus",   "Claude Opus 4.6",   "Anthropic", r"claude[-_ ]?4[.\-]6[-_ ]?opus|claude[-_ ]?opus[-_ ]?4[.\-]6"),
    ModelRule("claude-4.5-opus",   "Claude Opus 4.5",   "Anthropic", r"claude[-_ ]?4[.\-]?5[-_ ]?opus|claude[-_ ]?opus[-_ ]?4[.\-]?5"),
    ModelRule("claude-4.5-sonnet", "Claude Sonnet 4.5", "Anthropic", r"claude[-_ ]?4[.\-]?5[-_ ]?sonnet|claude[-_ ]?sonnet[-_ ]?4[.\-]?5"),
    ModelRule("claude-4.5-haiku",  "Claude Haiku 4.5",  "Anthropic", r"claude[-_ ]?4[.\-]?5[-_ ]?haiku|claude[-_ ]?haiku[-_ ]?4[.\-]?5"),
    ModelRule("claude-4.1-opus",   "Claude Opus 4.1",   "Anthropic", r"claude[-_ ]?4[.\-]1[-_ ]?opus|claude[-_ ]?opus[-_ ]?4[.\-]1"),
    ModelRule("claude-4-opus",     "Claude Opus 4",     "Anthropic", r"claude[-_ ]?4[-_ ]?opus|claude[-_ ]?opus[-_ ]?4(?![.\-]?[15])"),
    # The W1 review's B3: four boards ranked Sonnet 4.6 as Sonnet 4. A minor version after `4` (one digit,
    # not a date) is another release.
    ModelRule("claude-4.6-sonnet", "Claude Sonnet 4.6", "Anthropic", r"claude[-_ ]?4[.\-]6[-_ ]?sonnet|claude[-_ ]?sonnet[-_ ]?4[.\-]6(?!\d)"),
    ModelRule("claude-4-sonnet",   "Claude Sonnet 4",   "Anthropic", r"claude[-_ ]?4[-_ ]?sonnet|claude[-_ ]?sonnet[-_ ]?4(?![.\-]?[1-9](?!\d))"),
    ModelRule("claude-3.7-sonnet", "Claude 3.7 Sonnet", "Anthropic", r"claude[-_ ]?3[.\-]?7[-_ ]?sonnet"),
    # #129: a release whose dated id is its only snapshot (Anthropic's model deprecations page,
    # read 2026-10-06) is one model, dated or not. Claude 3.5 Sonnet had two snapshots and stays two.
    ModelRule("claude-3.5-haiku",  "Claude 3.5 Haiku",  "Anthropic", r"claude[-_ ]?3[.\-]5[-_ ]?haiku|claude[-_ ]?haiku[-_ ]?3[.\-]5"),
    ModelRule("claude-3-opus",     "Claude 3 Opus",     "Anthropic", r"claude[-_ ]?3[-_ ]?opus|claude[-_ ]?opus[-_ ]?3(?![.\-]?\d)"),
    ModelRule("claude-3-sonnet",   "Claude 3 Sonnet",   "Anthropic", r"claude[-_ ]?3[-_ ]?sonnet|claude[-_ ]?sonnet[-_ ]?3(?![.\-]?\d)"),
    ModelRule("claude-3-haiku",    "Claude 3 Haiku",    "Anthropic", r"claude[-_ ]?3[-_ ]?haiku|claude[-_ ]?haiku[-_ ]?3(?![.\-]?\d)"),
    # ── OpenAI: variant rules BEFORE parent-family rules (REQ-CAN-002) ──
    ModelRule("gpt-5-pro",         "GPT-5 Pro",         "OpenAI",    r"gpt[-_ ]?5[-_ ]?pro"),
    # #129: one snapshot each (OpenAI's model pages, read 2026-10-06): one model, dated or not.
    ModelRule("gpt-5.4-pro",       "GPT-5.4 Pro",       "OpenAI",    r"gpt[-_ ]?5[.\-]4[-_ ]?pro"),
    ModelRule("gpt-5.2-pro",       "GPT-5.2 Pro",       "OpenAI",    r"gpt[-_ ]?5[.\-]2[-_ ]?pro"),
    # "Thinking" is ChatGPT's name for a reasoning mode; ChatGPT's plan table writes the variant
    # after it ("GPT-5 Thinking Mini", 2026-09-23), past the parent rule's lookahead.
    # #162: each minor release is a model of its own, ahead of GPT-5's rules, which take GPT-5 only.
    # They had taken any minor version, so GPT-5 mini held GPT-5.4 mini's and GPT-5.1 Codex mini's
    # prices and scores. A minor release not named here derives a model of its own (D-157).
    ModelRule("gpt-5.4-nano",       "GPT-5.4 nano",       "OpenAI", r"gpt[-_ ]?5[.\-]4[-_ ]?nano"),
    ModelRule("gpt-5.4-mini",       "GPT-5.4 mini",       "OpenAI", r"gpt[-_ ]?5[.\-]4[-_ ]?mini"),
    ModelRule("gpt-5.1-codex-mini", "GPT-5.1 Codex mini", "OpenAI", r"gpt[-_ ]?5[.\-]1[-_ ]?codex[-_ ]?mini"),
    ModelRule("gpt-5.3-chat",       "GPT-5.3 chat",       "OpenAI", r"gpt[-_ ]?5[.\-]3[-_ ]?chat"),
    ModelRule("gpt-5.2-chat",       "GPT-5.2 chat",       "OpenAI", r"gpt[-_ ]?5[.\-]2[-_ ]?chat"),
    ModelRule("gpt-5.1-chat",       "GPT-5.1 chat",       "OpenAI", r"gpt[-_ ]?5[.\-]1[-_ ]?chat"),
    ModelRule("gpt-5-nano",        "GPT-5 nano",        "OpenAI",    r"gpt[-_ ]?5[-_ ]?(?:thinking[-_ ]?)?nano"),
    # The review's M4: a Codex mini is not GPT-5 mini, nor GPT-5 Codex; no rule names one for GPT-5, so
    # it derives a model of its own (D-157), as #162 left any unnamed variant.
    ModelRule("gpt-5-mini",        "GPT-5 mini",        "OpenAI",    r"gpt[-_ ]?5[-_ ]?(?:thinking[-_ ]?)?mini"),
    ModelRule("gpt-5-chat",        "GPT-5 chat",        "OpenAI",    r"gpt[-_ ]?5[-_ ]?chat"),
    ModelRule("gpt-5.2-codex",     "GPT-5.2 Codex",     "OpenAI",    r"gpt[-_ ]?5[.\-]?2[-_ ]?codex(?![-_ ]?(?:max|mini))"),
    ModelRule("gpt-5.1-codex",     "GPT-5.1 Codex",     "OpenAI",    r"gpt[-_ ]?5[.\-]?1[-_ ]?codex(?![-_ ]?(?:max|mini))"),
    ModelRule("gpt-5-codex",       "GPT-5 Codex",       "OpenAI",    r"gpt[-_ ]?5[-_ ]?codex(?![-_ ]?(?:max|mini))"),
    # GPT-5.6 ships three named variants (luna/sol/terra, live in both pricing and
    # Arena) — distinct models, so they precede the bare 5.6 rule.
    ModelRule("gpt-5.6-sol",       "GPT-5.6 Sol",       "OpenAI",    r"gpt[-_ ]?5[.\-]6[-_ ]?sol(?![-_ ]?cyber)"),
    ModelRule("gpt-5.6-luna",      "GPT-5.6 Luna",      "OpenAI",    r"gpt[-_ ]?5[.\-]6[-_ ]?luna(?![-_ ]?cyber)"),
    ModelRule("gpt-5.6-terra",     "GPT-5.6 Terra",     "OpenAI",    r"gpt[-_ ]?5[.\-]6[-_ ]?terra(?![-_ ]?cyber)"),
    ModelRule("gpt-5.6",           "GPT-5.6",           "OpenAI",    r"gpt[-_ ]?5[.\-]6(?!\d)(?![-_ ]?(?:sol|luna|terra|codex|pro|cyber|(?:thinking[-_ ]?)?(?:mini|nano|chat)))"),
    ModelRule("gpt-5.5",           "GPT-5.5",           "OpenAI",    r"gpt[-_ ]?5[.\-]5(?!\d)(?![-_ ]?(?:codex|pro|cyber|(?:thinking[-_ ]?)?(?:mini|nano|chat)))"),
    ModelRule("gpt-5.4",           "GPT-5.4",           "OpenAI",    r"gpt[-_ ]?5[.\-]4(?!\d)(?![-_ ]?(?:codex|pro|cyber|(?:thinking[-_ ]?)?(?:mini|nano|chat)))"),
    ModelRule("gpt-5.2",           "GPT-5.2",           "OpenAI",    r"gpt[-_ ]?5[.\-]2(?!\d)(?![-_ ]?(?:codex|pro|(?:thinking[-_ ]?)?(?:mini|nano|chat)))"),
    ModelRule("gpt-5.1",           "GPT-5.1",           "OpenAI",    r"gpt[-_ ]?5[.\-]1(?!\d)(?![-_ ]?(?:codex|pro|(?:thinking[-_ ]?)?(?:mini|nano|chat)))"),
    # #129: GPT-5's only snapshot is `gpt-5-2025-08-07` (OpenAI's model page, read 2026-10-06), so
    # its dated id is GPT-5 too.
    ModelRule("gpt-5",             "GPT-5",             "OpenAI",    r"gpt[-_ ]?5(?![.\-]?\d|[-_ ]?mini|[-_ ]?nano|[-_ ]?chat|[-_ ]?codex|[-_ ]?pro)|gpt[-_ ]?5[-_ ]2025[-_ ]?08[-_ ]?07"),
    # #129: o3, o3-mini and o3-pro have one snapshot each (OpenAI's model pages, read 2026-10-06), so
    # each is one model, dated or not; o3-mini and o3-pro come first, so "O3 Mini" never reaches o3.
    ModelRule("o3-mini",           "o3-mini",           "OpenAI",    r"\bo3[-_ ]?mini"),
    ModelRule("o3-pro",            "o3-pro",            "OpenAI",    r"\bo3[-_ ]?pro"),
    ModelRule("o3",                "o3",                "OpenAI",    r"\bo3(?![-\w])|\bo3[-_ ](?:high|medium|low)|\bo3[-_ ]2025[-_ ]?04[-_ ]?16"),
    ModelRule("o4-mini",           "o4-mini",           "OpenAI",    r"\bo4[-_ ]?mini"),
    # #129: one snapshot each (OpenAI's model pages, read 2026-10-06): one model, dated or not.
    ModelRule("gpt-4.1-mini",      "GPT-4.1 mini",      "OpenAI",    r"gpt[-_ ]?4\.1[-_ ]?mini"),
    ModelRule("gpt-4.1-nano",      "GPT-4.1 nano",      "OpenAI",    r"gpt[-_ ]?4\.1[-_ ]?nano"),
    ModelRule("gpt-4.1",           "GPT-4.1",           "OpenAI",    r"gpt[-_ ]?4\.1(?![-_ ]?(mini|nano))"),
    ModelRule("gpt-4o",            "GPT-4o",            "OpenAI",    r"gpt[-_ ]?4o(?![-_ ]?mini)"),
    # ── Google ──────────────────────────────────────────────────────────
    # M4-W1 FIX (swallow defect found by the new self-consistency test): the old
    # `gemini-3(?:[.\-]?\d+)?-pro` matched 3.1/3.5/3.6 too, so Gemini 3.1 Pro and
    # Gemini 3 Pro shared one canonical id — one price and one score for two models.
    # Dotted versions now rank on their own evidence and precede the bare rule.
    ModelRule("gemini-3.1-pro",    "Gemini 3.1 Pro",    "Google",    r"gemini[-_ ]?3[.\-]1[-_ ]?pro(?![-_ ]?image)"),
    ModelRule("gemini-3-pro",      "Gemini 3 Pro",      "Google",    r"gemini[-_ ]?3[-_ ]?pro(?![.\-]\d(?!\d))(?![-_ ]?image)"),
    ModelRule("gemini-3.6-flash",  "Gemini 3.6 Flash",  "Google",    r"gemini[-_ ]?3[.\-]6[-_ ]?flash(?![-_ ]?lite)"),
    ModelRule("gemini-3.5-flash",  "Gemini 3.5 Flash",  "Google",    r"gemini[-_ ]?3[.\-]5[-_ ]?flash(?![-_ ]?lite)"),
    ModelRule("gemini-3-flash",    "Gemini 3 Flash",    "Google",    r"gemini[-_ ]?3[-_ ]?flash(?![-_ ]?(?:lite|image))(?![.\-]\d(?!\d))"),
    ModelRule("gemini-2.5-pro",    "Gemini 2.5 Pro",    "Google",    r"gemini[-_ ]?2[.\-]?5[-_ ]?pro"),
    ModelRule("gemini-2.5-flash-lite", "Gemini 2.5 Flash-Lite", "Google", r"gemini[-_ ]?2[.\-]?5[-_ ]?flash[-_ ]?lite"),
    ModelRule("gemini-2.5-flash",  "Gemini 2.5 Flash",  "Google",    r"gemini[-_ ]?2[.\-]?5[-_ ]?flash(?![-_ ]?lite)"),
    # ── xAI (newest/dotted before bare 4) ───────────────────────────────
    ModelRule("grok-4.20",         "Grok 4.20",         "xAI",       r"grok[-_ ]?4[.\-]20(?!\d)(?![-_ ]?multi)"),
    ModelRule("grok-4.6",          "Grok 4.6",          "xAI",       r"grok[-_ ]?4[.\-]6(?!\d)"),
    ModelRule("grok-4.5",          "Grok 4.5",          "xAI",       r"grok[-_ ]?4[.\-]5(?!\d)"),
    ModelRule("grok-4-fast",       "Grok 4 Fast",       "xAI",       r"grok[-_ ]?4[-_ ]?fast"),
    ModelRule("grok-4",            "Grok 4",            "xAI",       r"grok[-_ ]?4(?!\.\d)(?![-_ ]\d{1,2}(?!\d))(?![-_ ]?fast)"),
    # ── DeepSeek (dotted versions before bare v3) ───────────────────────
    ModelRule("deepseek-v4-pro",   "DeepSeek V4 Pro",   "DeepSeek",  r"deepseek[-_ ]?(?:chat[-_ ]?)?v?4[-_ ]?pro"),
    ModelRule("deepseek-v4-flash", "DeepSeek V4 Flash", "DeepSeek",  r"deepseek[-_ ]?(?:chat[-_ ]?)?v?4[-_ ]?flash"),
    ModelRule("deepseek-v4",       "DeepSeek V4",       "DeepSeek",  r"deepseek[-_ ]?(?:chat[-_ ]?)?v?4(?![.\-p]\d(?!\d))(?![-_ ]?(?:pro|flash))"),
    # #232 (D-189 clause 1): DeepSeek announced V3.1-Terminus, V3.2-Exp and V3.2-Speciale apart.
    ModelRule("deepseek-v3.2-speciale", "DeepSeek V3.2-Speciale", "DeepSeek",
              r"deepseek[-_ ]?(?:chat[-_ ]?)?v?3[.\-p]2[-_ ]?speciale"),
    ModelRule("deepseek-v3.2-exp", "DeepSeek V3.2-Exp", "DeepSeek",  r"deepseek[-_ ]?(?:chat[-_ ]?)?v?3[.\-p]2[-_ ]?exp"),
    ModelRule("deepseek-v3.1-terminus", "DeepSeek V3.1-Terminus", "DeepSeek",
              r"deepseek[-_ ]?(?:chat[-_ ]?)?v?3[.\-p]1[-_ ]?terminus"),
    ModelRule("deepseek-v3.2",     "DeepSeek V3.2",     "DeepSeek",  r"deepseek[-_ ]?(?:chat[-_ ]?)?v?3[.\-p]2(?!\d)"),
    ModelRule("deepseek-v3.1",     "DeepSeek V3.1",     "DeepSeek",  r"deepseek[-_ ]?(?:chat[-_ ]?)?v?3[.\-p]1(?!\d)"),
    # #163 (D-189): DeepSeek publishes V3-0324 and R1-0528 as releases of their own, and boards rank
    # them beside V3 and R1; a board spells the date `-0324`, `(0324)` or `(Mar 2025)`.
    ModelRule("deepseek-v3-0324",  "DeepSeek V3-0324",  "DeepSeek",
              r"deepseek[-_ ]?(?:chat[-_ ]?)?v?3[-_ ]?(?:0324|\(0324\)|\(mar(?:ch)?[-_ ]?2025\))"),
    ModelRule("deepseek-v3",       "DeepSeek V3",       "DeepSeek",
              r"deepseek[-_ ]?(?:chat[-_ ]?)?v?3(?![.\-p]?\d)(?![-_ ]?\((?:0324|mar(?:ch)?[-_ ]?2025)\))"),
    # Epoch spells R1-0528 `DeepSeek-R1 (May 2025)` (the W1 review's B1). A distill, or a small size,
    # after the release is another model: `DeepSeek-R1-0528-Qwen3-8B` is an 8B Qwen (B2).
    ModelRule("deepseek-r1-0528-qwen3-8b", "DeepSeek-R1-0528-Qwen3-8B", "DeepSeek",
              r"deepseek[-_ ]?r1[-_ ]?0528[-_ ]?(?:distill[-_ ]?)?qwen3[-_ ]?8b"),
    ModelRule("deepseek-r1-0528",  "DeepSeek R1-0528",  "DeepSeek",
              r"deepseek[-_ ]?r1[-_ ]?(?:(?:25)?0528|\(0528\)|\(may[-_ ]?2025\))" + _NOT_A_DISTILL),
    # A letter after `r1` (R1T, the Chimeras), R1-Zero and R1-Lite-Preview are models of their own (the
    # second W1 review's K2); Volcengine spells R1-0528 `deepseek-r1-250528`.
    ModelRule("deepseek-r1",       "DeepSeek R1",       "DeepSeek",
              r"deepseek[-_ ]?r1(?![a-z])(?![-_ ]?(?:zero|lite))"
              r"(?![-_ ]?\(?(?:25)?0528|[-_ ]?\(may[-_ ]?2025\))" + _NOT_A_DISTILL),
    # ── Others (dotted versions before bare families) ───────────────────
    ModelRule("qwen3.8-max",       "Qwen3.8 Max",       "Alibaba",   r"qwen[-_ ]?3[.\-]8[-_ ]?max"),
    ModelRule("qwen3.7-max",       "Qwen3.7 Max",       "Alibaba",   r"qwen[-_ ]?3[.\-]7[-_ ]?max"),
    ModelRule("qwen3.6-max",       "Qwen3.6 Max",       "Alibaba",   r"qwen[-_ ]?3[.\-]6[-_ ]?max"),
    ModelRule("qwen3.5-max",       "Qwen3.5 Max",       "Alibaba",   r"qwen[-_ ]?3[.\-]5[-_ ]?max"),
    # #232: Qwen3-Coder's 30B-A3B size has its own card and price, and Qwen3-Coder-Next is another
    # architecture; the bare name is the 480B-A35B flagship its boards rank.
    ModelRule("qwen3-coder-30b-a3b", "Qwen3 Coder 30B A3B", "Alibaba", r"qwen[-_ ]?3[-_ ]?coder[-_ ]?30b"),
    ModelRule("qwen3-coder-next",  "Qwen3 Coder Next",  "Alibaba",   r"qwen[-_ ]?3[-_ ]?coder[-_ ]?next"),
    ModelRule("qwen3-coder",       "Qwen3 Coder",       "Alibaba",   r"qwen[-_ ]?3[-_ ]?coder(?![-_ ]?(?:flash|plus|next|30b))"),
    ModelRule("qwen3-max",         "Qwen3 Max",         "Alibaba",   r"qwen[-_ ]?3[-_ ]?max"),
    # Kimi K2.x are DISTINCT models, not effort variants of K2. The unguarded
    # `kimi[-_ ]?k2` rule swallowed both (M5 closure, live Epoch SWE-bench: k2.5=73.8
    # and k2.6=76.7 collapsed onto one id and MAX() published 76.7 as "Kimi K2") — the
    # same swallow class M4-W1 fixed for the GPT-5.x Pro family, recurring on a new
    # source because the live-name corpus had never seen these names.
    # #232: Kimi K2.7 Code ("built upon Kimi K2.6") and K2 Thinking have cards and API ids of their own.
    # A speed tier's price is refused on the price path (`SPEED_TIERED`, D-195 clause 4).
    ModelRule("kimi-k2.7-code",    "Kimi K2.7 Code",    "Moonshot",  r"kimi[-_ ]?k2[.\-p]7[-_ ]?code"),
    ModelRule("kimi-k2-thinking",  "Kimi K2 Thinking",  "Moonshot",  r"kimi[-_ ]?k2[-_ ]?thinking"),
    ModelRule("kimi-k2.6",         "Kimi K2.6",         "Moonshot",  r"kimi[-_ ]?k2[.\-p]6(?!\d)"),
    ModelRule("kimi-k2.5",         "Kimi K2.5",         "Moonshot",  r"kimi[-_ ]?k2[.\-p]5(?!\d)"),
    # A date after K2 (`-0905-preview`) is a snapshot, not a point release (the review's K1).
    ModelRule("kimi-k2",           "Kimi K2",           "Moonshot",
              r"kimi[-_ ]?k2(?![.\-p]\d(?!\d))(?![-_ ]?thinking)"),
    ModelRule("glm-5.2",           "GLM-5.2",           "Zhipu",     r"glm[-_ ]?5[.\-p]2(?!\d)"),
    ModelRule("glm-5.1",           "GLM-5.1",           "Zhipu",     r"glm[-_ ]?5[.\-p]1(?!\d)"),
    ModelRule("glm-5",             "GLM-5",             "Zhipu",     r"glm[-_ ]?5(?![.\-p]\d(?!\d))(?!v)(?![-_ ]?code)"),
    # GLM-4.6V is the vision model, not GLM-4.6 (the W1 review's K2), and GLM-4.6V-Flash the small one
    # beside it; Epoch's `glm-4.6v_32K` is GLM-4.6V (the second review's M1).
    ModelRule("glm-4.6v-flash",    "GLM-4.6V-Flash",    "Zhipu",     r"glm[-_ ]?4[.\-]?6v[-_ ]?flash"),
    ModelRule("glm-4.6v",          "GLM-4.6V",          "Zhipu",     r"glm[-_ ]?4[.\-]?6v(?![a-z\d])"),
    ModelRule("glm-4.6",           "GLM-4.6",           "Zhipu",     r"glm[-_ ]?4[.\-]?6(?!v)"),
    ModelRule("glm-4.5",           "GLM-4.5",           "Zhipu",     r"glm[-_ ]?4[.\-]?5(?!v|[-_ ]?air)"),
    # The W1 review's B3 (D-189 clause 1): Mistral names each Large release apart (Large 1.0 is 24.02,
    # 2.0 is 24.07, 2.1 is 24.11, 3 is 25.12, then 4; docs.mistral.ai/getting-started/models, read
    # 2026-10-09), and Arena ranks all five. The undated `mistral-large` moves (D-166).
    # A one-digit minor version after the major is another release, as Sonnet 4's rule reads it (the
    # second review's R2); Mistral's API names Large 4 `mistral-large-4-0`.
    ModelRule("mistral-large-4",   "Mistral Large 4",   "Mistral",
              r"mistral[-_ ]?large[-_ ]?4(?!\d)(?![.\-][1-9](?!\d))"),
    ModelRule("mistral-large-3",   "Mistral Large 3",   "Mistral",
              r"mistral[-_ ]?large[-_ ]?(?:3(?!\d)(?![.\-][1-9](?!\d))|2512)"),
    ModelRule("mistral-large-2.1", "Mistral Large 2.1", "Mistral",
              r"mistral[-_ ]?large[-_ @]?2411|mistral[-_ ]?large[-_ ]?2[.\-]1(?!\d)"
              r"|mistral[-_ ]?large[-_ ]?2[-_ ]?\(nov(?:ember)?[-_ ]?2024\)"),
    ModelRule("mistral-large-2",   "Mistral Large 2",   "Mistral",
              r"mistral[-_ ]?large[-_ @]?2407|mistral[-_ ]?large[-_ ]?2(?:[.\-]0)?(?![.\-]?\d)"),
    ModelRule("mistral-large-1",   "Mistral Large 1.0", "Mistral",
              r"mistral[-_ ]?large[-_ @]?2402|mistral[-_ ]?large[-_ ]?1(?:\.0)?(?![.\d])"),
    # #129: Mistral Medium 3.5 has one version, v26.04 (Mistral's model page, read 2026-10-06), whether
    # served as `mistral-medium-3.5` or `mistral-medium-2604`.
    ModelRule("mistral-medium-3.5", "Mistral Medium 3.5", "Mistral", r"mistral[-_ ]?medium[-_ ]?(?:3[.\-]5(?!\d)|2604(?!\d))"),
    # #129: Mistral's page gives `mistral-small-2503` as Mistral Small 3.1's API name (v25.03), and its
    # card names the weights "Mistral Small 3.1 (2503)" (read 2026-10-06): one release, one model.
    ModelRule("mistral-small-3.1", "Mistral Small 3.1", "Mistral",   r"mistral[-_ ]?small[-_ ]?(?:3[.\-]1(?!\d)|2503(?!\d))"),
    ModelRule("devstral",          "Devstral",          "Mistral",   r"devstral(?![-_ ]?(?:small|medium))"),
    ModelRule("doubao-seed-code",  "Doubao Seed Code",  "ByteDance", r"doubao[-_ ]?seed[-_ ]?code"),
    ModelRule("minimax-m3",        "MiniMax M3",        "MiniMax",   r"minimax[-_ ]?m3(?![.\-p]\d(?!\d))"),
    ModelRule("minimax-m2.7",      "MiniMax M2.7",      "MiniMax",   r"minimax[-_ ]?m2[.\-p]7"),
    ModelRule("minimax-m2.5",      "MiniMax M2.5",      "MiniMax",   r"minimax[-_ ]?m2[.\-p]5"),
    ModelRule("minimax-m2.1",      "MiniMax M2.1",      "MiniMax",   r"minimax[-_ ]?m2[.\-p]1(?!\d)"),
    ModelRule("minimax-m2",        "MiniMax M2",        "MiniMax",   r"minimax[-_ ]?m2(?![.\-p]\d(?!\d))"),
)
# fmt: on

_COMPILED: tuple[tuple[ModelRule, re.Pattern[str]], ...] = tuple(
    (rule, re.compile(rule.pattern, re.IGNORECASE)) for rule in MODEL_RULES
)


#: **REQ-CAN-002's defect class, on the axis nobody enumerated.** The module docstring already
#: states the rule: a variant's price or score may never leak into its parent family, and the rule
#: table orders sub-variants first so `gpt-5-nano` cannot be read as `gpt-5`. That ordering defends
#: the SIZE axis. It does nothing on the MODALITY axis, because there is no `gpt-5-image` rule for
#: `openai/gpt-5-image` to match first — so it fell through to the `gpt-5` family rule and an image
#: model's price became the text model's price.
#:
#: **Measured on `advisor.db` built 2026-08-27, and the figures below are the INDEPENDENT SEAT's,
#: not the author's.** The author's first write-up of this block undercounted three of them, in a
#: file its own docstring calls the project's core IP; the numbers here are the ones that survived
#: re-measurement, and the correction is recorded in `docs/warnings.ledger.md` rather than quietly
#: overwritten.
#:
#: Of 2,661 distinct pricing aliases, **19 carrying five modality tokens were reconciled to six
#: text models** (`gpt-4o`, `gpt-5`, `gpt-5.4`, `gemini-2.5-flash`, `gemini-2.5-pro`,
#: `deepseek-v4-flash`). **Four of those models published an inflated price:**
#: `gpt-5` input `1.562` where the text-only rows give `1.094` (**+43%**), `gpt-5.4` `2.5/15.0`
#: against `2.188/13.125`, `gemini-2.5-flash` `0.3/2.5` against `0.262/2.188`, and
#: `deepseek-v4-flash` `0.105/0.21` against `0.1/0.2`.
#:
#: **It did not stop at a printed number, and the first version of this comment said it did.**
#: 72 price cells moved across eight of the nine surfaces, and **the comparative sentences moved
#: with them**: `trade_off` and its D-136 `trade_off_fact` differ on **16 of 27** (surface, budget)
#: answers — `computer-use` / Best Value went from `cheaper_by_percent: 20` to `9`, a 2.2x swing in
#: a claim the product composes a sentence from. What did NOT move, verified across all 27
#: answers: the model order, the identity of every pick, `eligible_count` and `frontier_size`.
#: Nobody was recommended the wrong model. Everybody was told the wrong price, and some were told
#: the wrong saving.
#:
#: A modality token makes an alias a DIFFERENT PRODUCT, priced on a different basis — an image
#: model per image, an audio model per second, a transcription SKU per minute. The guard is
#: deliberately NOT "drop anything containing these words": it refuses only when the alias carries
#: a modality the matched rule does not DECLARE, so a rule that states `modality="image"` keeps its
#: own aliases whatever it is named.
#:
#: **What this does not cover, stated rather than implied.** A retrieval SKU of a text model is
#: still a different product at a different price, and the tokens below catch `gpt-4o-search-preview`
#: while leaving `gpt-5-search-api` and `o4-mini-deep-research` reconciled to their families
#: (measured: no price effect today, the two-stage median absorbs them). That is a naming-fashion
#: boundary, not a principled one. The principled fix is a declared SKU axis, which is larger than
#: this wave; it is ledgered, not hidden.
# fmt: off
_MODALITY_TOKENS: tuple[str, ...] = (
    "image", "video", "audio", "speech", "tts", "transcribe", "transcription",
    "embed", "embedding", "rerank", "moderation", "vision", "search-preview",
)
# fmt: on

_MODALITY_RX: tuple[tuple[str, re.Pattern[str]], ...] = tuple(
    # #419: a parenthesis bounds a token too -- LMArena's display names write `GPT-4o (image)`.
    (token, re.compile(rf"(^|[-_/. (]){re.escape(token)}([-_/. )]|\d|$)", re.IGNORECASE))
    for token in _MODALITY_TOKENS
)


def modality_mismatch(name: str, rule: ModelRule) -> str | None:
    """The modality token that makes ``name`` a different product from ``rule``, if any.

    Returns the offending token so the caller can COUNT the drop by reason rather than record an
    anonymous miss. `None` means the alias and the matched model agree on modality.
    """
    for token, rx in _MODALITY_RX:
        if rx.search(name) and token != rule.modality:
            return token
    return None


#: #165: the reason a fine-tune's name is refused, counted beside the modality guard's refusals.
FINE_TUNE = "fine-tune"
#: D-195 clause 4: a speed tier (Moonshot's `-highspeed` and `-turbo`, Fireworks' `-fast` routers, MiniMax's
#: `-highspeed` and `-lightning`, DeepInfra's `-Turbo`) is its model's weights served faster, at about twice
#: the price. Its score is the model's; its price is refused for this reason, in the families whose makers'
#: tiers were read.
SPEED_TIER = "speed-tier"
SPEED_TIERED = frozenset({"kimi-k2.7-code", "kimi-k2-thinking", "kimi-k2.6", "kimi-k2.5", "kimi-k2",
                          "minimax-m2.7", "minimax-m2.5", "minimax-m2.1"})
_SPEED_TIER_WORD = re.compile(r"[-_ ](?:highspeed|turbo|fast|lightning)(?![a-z])", re.IGNORECASE)


def price_refusal(alias: str, rule: ModelRule) -> str | None:
    """Why a price alias that ``rule`` matched is not that model's price, or None (D-195 clause 4)."""
    last = alias.rsplit("/", 1)[-1]
    return SPEED_TIER if rule.canonical_id in SPEED_TIERED and _SPEED_TIER_WORD.search(last) else None


def canonicalize_with_reason(name: str) -> tuple[ModelRule | None, str | None]:
    """The lookup plus WHY it failed: ``(rule, None)``, ``(None, token)`` or ``(None, None)``.

    Two refusals are not the same fact and REQ-CAN-001 counts drops for a reason:

    * ``(None, None)`` — no rule matched. That is **registry drift**: a model we do not know
      about yet, and the drop list is the triage queue for it.
    * ``(None, token)`` — a rule matched and was refused, because the name carries a modality
      this model does not produce. That is **not drift**; it is the guard working, and a name
      that lands here must never be triaged as a missing rule.

    The seat that reviewed the first version of this wave found the reason computed and then
    thrown away: nineteen refusals went into the same flat list as 2,393 genuine blind spots, in
    a list whose stated purpose is to find drift at closure. Returning the reason is what makes
    the two countable apart.
    """
    # #165: a fine-tune is its owner's model, priced as one; D-157 refuses it on the derive path, and
    # the curated rules, which match by search, refuse it here. Refused for its reason, not as drift.
    if name.strip().rsplit("/", 1)[-1].lower().startswith("ft:"):
        return (None, FINE_TUNE)
    found = _lookup(name)
    # #415 (D-220 clause 2): LMArena's display name of a curated alias (`Mistral Large (2411)`).
    unbracketed = _unbracketed(name)
    return _lookup(unbracketed) if found == (None, None) and unbracketed != name else found


def _lookup(name: str) -> tuple[ModelRule | None, str | None]:
    for rule, rx in _COMPILED:
        if rx.search(name):
            token = modality_mismatch(name, rule)
            return (None, token) if token else (rule, None)
    return (None, None)


#: #415 (D-220 clause 2): LMArena's display names (2026-10-13) bracket what its slugs dashed:
#: `Claude 3.5 Sonnet (20240620)` was `claude-3-5-sonnet-20240620`.
#: #417: `(?<!\s)` starts a match only where a whitespace run begins, so a long run is scanned once, not
#: once per position in it.
_TEXT_BRACKET = re.compile(r"(?<!\s)\s*\(([^()]*)\)")


def _unbracketed(name: str) -> str:
    """``name`` with each parenthesis read as a dash token; ``name`` itself when it has none, or when its
    one parenthesis is a run's effort (#38 reads that)."""
    if "(" not in name or _PAREN_EFFORT.search(name):
        return name
    return _TEXT_BRACKET.sub(lambda m: "-" + m.group(1).strip().replace(" ", "-"), name).strip()


def canonicalize(name: str) -> ModelRule | None:
    """First-match-wins lookup; None = unmatched (caller counts drops).

    A match is refused when the name carries a modality the matched model does not produce
    (`modality_mismatch`): an image, audio or transcription variant is a different product and
    its price is not this model's price. Callers that need to know WHICH refusal happened use
    `canonicalize_with_reason`.
    """
    return canonicalize_with_reason(name)[0]


_EFFORT_SUFFIX = re.compile(r"(?P<separator>[-_])(?P<effort>max|xhigh|high|medium|low)\Z", re.I)
#: #38: the Agent Arena boards, Aider and SWE-bench write a run's effort in a TRAILING parenthesis
#: (`GPT 6 Astra (Max)`, `gpt-5 (high)`), where Epoch writes `_max`. Only a schema effort level counts:
#: `(no thinking)`, `(default)`, `(May 2024)` and a parenthesis before another one stay name text.
_PAREN_EFFORT = re.compile(r"(?<!\s)\s*\((?P<effort>max|xhigh|high|medium|low)\)\Z", re.I)  # #417


@dataclass(frozen=True)
class EffortResolution:
    """Explicit score effort plus the model name with a true effort suffix removed."""

    model_name: str
    effort: str | None
    conflict: bool = False
    invalid_explicit: bool = False
    #: W-010. The raw name ends in an effort-looking token that could NOT be confirmed as an
    #: effort, because the base name has no registry rule to compare against. The row is not
    #: wrong to store as `unspecified` — it is wrong to store it SILENTLY. REQ-CAN-005 says an
    #: undeterminable effort is counted and disclosed, never defaulted.
    unclassified_suffix: bool = False


def resolve_effort(model_name: str, explicit: str | None = None) -> EffortResolution:
    """Resolve score effort without mistaking model-family names for settings.

    A terminal token is an effort suffix only when removing it leaves the same
    canonical model. Thus ``claude-opus-5_max`` resolves to Claude Opus 5 at max,
    while the model family ``qwen3.7-max`` remains intact. A valid explicit column
    wins a suffix disagreement and the caller can disclose the conflict.
    """
    explicit_value = explicit.strip().lower() if isinstance(explicit, str) else ""
    explicit_effort = explicit_value if explicit_value in EFFORT_LEVELS else None
    invalid_explicit = bool(explicit_value and explicit_effort is None)

    suffix_effort: str | None = None
    full_refused_for: str | None = None
    base_name = model_name
    match = _EFFORT_SUFFIX.search(model_name.strip()) or _PAREN_EFFORT.search(model_name.strip())
    if match:
        candidate_base = model_name.strip()[: match.start()]
        full_rule, full_refused_for = canonicalize_with_reason(model_name)
        base_rule = canonicalize(candidate_base)
        if (
            full_rule is not None
            and base_rule is not None
            and full_rule.canonical_id == base_rule.canonical_id
        ):
            suffix_effort = match.group("effort").lower()
            base_name = candidate_base

    effort = explicit_effort or suffix_effort
    if effort == EFFORT_UNSPECIFIED:  # defensive; not a valid explicit parser value
        effort = None
    return EffortResolution(
        model_name=base_name,
        effort=effort,
        conflict=bool(explicit_effort and suffix_effort and explicit_effort != suffix_effort),
        invalid_explicit=invalid_explicit,
        # REQ-CAN-005 counts a suffix it could not classify BECAUSE the base name has no rule to
        # compare against. A name the modality guard refused is a different fact: the registry
        # knows this family perfectly well and is declining a different product from it. Counting
        # that as an undeterminable effort would put a working control's output into a register
        # that exists to measure our blind spots (M14-W1 review, MINOR-4).
        unclassified_suffix=bool(
            match and suffix_effort is None and effort is None and full_refused_for is None
        ),
    )


# ── D-157: identities DERIVED from the data, for names no curated rule matches ─────────────────────
#
# The owner (2026-09-23, translated from Turkish): "if it is on a list, the list wins; but when we
# cannot give anything, [...] we will present the list we derived from the data." The curated table
# above still wins. A name it does not match is normalised by the fixed grammar below and registered
# when the derived id has BOTH a price and a score -- what it needs to rank, and nothing it does not.
#
# The grammar removes DECORATION only, from a CLOSED list: the route a price feed puts in front of a
# model; `:batch`, `:free`, `:nitro`, `:floor`, `:exacto`; `@default`, `@latest`; a region head; a
# vendor head only before that vendor's own family word; Bedrock's `-v1:0` only after such a
# head; Epoch's underscore effort; and separator spelling. Every other token stays -- `-v2`, `@002`,
# `:thinking`, `:high`, a date -- so the failure it can have is a SPLIT (the ADR's stated cost).
# The first version stripped any `-vN` and anything after `:` or `@`, and merged deepseek-coder-v2
# into deepseek-coder and three Mistral 7B versions into one (M16-W4 review BLOCKING-1).
# What it cannot see: two sources spelling a name IDENTICALLY are one model to it, even where a
# vendor reused the name for two releases; only a curated rule can split those.

#: Region heads a price feed puts before a model (`us.`, `global.`): always decoration.
_REGION_PREFIXES = frozenset({"us", "eu", "au", "jp", "apac", "global", "us-gov", "ca", "sa"})
#: A VENDOR head (`anthropic.`) is decoration only before that vendor's own family word:
#: `anthropic.claude-...` is Claude, but `deepseek.r1` is a model called R1 at DeepSeek, and dropping
#: the head there left a bare `r1` (M16-W4 review BLOCKING-1).
_VENDOR_FAMILIES: dict[str, tuple[str, ...]] = {
    "anthropic": ("claude",), "meta": ("llama",), "amazon": ("nova", "titan", "ergo"),
    "mistral": ("mistral", "mixtral", "ministral", "pixtral", "codestral", "magistral", "devstral"),
    "cohere": ("command",), "ai21": ("jamba",), "deepseek": ("deepseek",), "qwen": ("qwen", "qwq"),
    "openai": ("gpt", "o1", "o3", "o4"), "google": ("gemini", "gemma"), "xai": ("grok",),
    "writer": ("palmyra",), "moonshotai": ("kimi",), "minimax": ("minimax",),
}
#: After `:`, the route decorations price feeds append. Anything else names a variant and STAYS:
#: `:thinking` is a different product, `:1` is Claude 2.1, `:high` is an effort (review BLOCKING-1).
_COLON_DECORATION = frozenset({"batch", "free", "nitro", "floor", "exacto"})
#: After `@`, only these are decoration; `@001` and `@20240620` are releases.
_AT_DECORATION = frozenset({"default", "latest"})
#: Epoch writes a run's effort after an underscore (`gpt-6-astra_high`). `none`, `minimal`,
#: `promax` and `unknown` are not efforts this schema stores; they are removed and read as unspecified.
_UNDERSCORE_EFFORT = re.compile(r"_(none|minimal|low|medium|high|xhigh|max|promax|unknown)\Z", re.I)
#: #130: OpenRouter and Arena write a run's effort after a dash (`o3-mini-high`, `grok-4.7-xhigh`).
#: Only `high` and `xhigh`: `-medium` and `-max` end product names (Magistral Medium, Qwen3 Max, Codex
#: Max), and no product ends in `-high`.
_DASH_EFFORT = re.compile(r"-(xhigh|high)\Z", re.I)
#: The review's R2 (M19-W1): on Perplexity's Sonar names `-high` is the search-context size
#: (`ppl-sonar-pro-high`), not an effort, so the dash grammar leaves them whole.
_SEARCH_CONTEXT_NAME = re.compile(r"sonar", re.I)


def _dash_effort(text: str) -> re.Match[str] | None:
    """A trailing `-high` or `-xhigh` that is an effort, and not a Sonar name's search context."""
    return None if _SEARCH_CONTEXT_NAME.search(text) else _DASH_EFFORT.search(text)
#: The route segment before a model name, as price feeds write it, to the vendor it names.
_VENDOR_SLUGS: dict[str, str] = {
    "openai": "OpenAI", "anthropic": "Anthropic", "google": "Google", "gemini": "Google",
    "meta-llama": "Meta", "meta": "Meta", "mistralai": "Mistral", "mistral": "Mistral",
    "qwen": "Alibaba", "alibaba": "Alibaba", "deepseek": "DeepSeek", "deepseek-ai": "DeepSeek",
    "x-ai": "xAI", "xai": "xAI", "moonshotai": "Moonshot", "z-ai": "Zhipu", "zai-org": "Zhipu",
    "amazon": "Amazon", "microsoft": "Microsoft", "nvidia": "NVIDIA", "minimax": "MiniMax",
    "cohere": "Cohere", "ai21": "AI21", "xiaomi": "Xiaomi", "baidu": "Baidu", "tencent": "Tencent",
    # #265: makers models.dev lists, whose models only OpenRouter priced before D-194.
    "upstage": "Upstage", "stepfun": "StepFun", "arcee-ai": "Arcee",
}
#: When no route names a vendor, the family word a derived id starts with.
_FAMILY_VENDORS: tuple[tuple[str, str], ...] = (
    ("gpt", "OpenAI"), ("o1", "OpenAI"), ("o3", "OpenAI"), ("o4", "OpenAI"), ("claude", "Anthropic"),
    ("gemini", "Google"), ("gemma", "Google"), ("llama", "Meta"), ("qwen", "Alibaba"),
    ("qwq", "Alibaba"), ("grok", "xAI"), ("mistral", "Mistral"), ("ministral", "Mistral"),
    ("magistral", "Mistral"), ("codestral", "Mistral"), ("devstral", "Mistral"),
    ("deepseek", "DeepSeek"), ("kimi", "Moonshot"), ("glm", "Zhipu"), ("nova", "Amazon"),
    ("phi", "Microsoft"), ("nemotron", "NVIDIA"), ("nvidia", "NVIDIA"), ("minimax", "MiniMax"),
    ("mimo", "Xiaomi"), ("command", "Cohere"), ("jamba", "AI21"),
    # The #265 review's M5: only OpenRouter's `tencent/` route named Hunyuan's maker.
    ("hy4", "Tencent"), ("hunyuan", "Tencent"),
)



def route_vendor(slug: str) -> str | None:
    """The vendor a price feed's route segment names (`x-ai` is xAI), or None for one this registry
    does not know."""
    return _VENDOR_SLUGS.get(slug.lower())


def named_vendors(name: str) -> frozenset[str]:
    """The vendors whose family words begin a word of ``name`` (D-194, #265): a maker's catalogue also
    lists other makers' models (`zai-glm-5-2` under Mistral), and its price for one is a reseller's."""
    words = re.split(r"[^a-z0-9]+", name.lower())
    return frozenset(vendor for word in words for prefix, vendor in _FAMILY_VENDORS if word.startswith(prefix))


_FIRST_WORD = re.compile(r"[A-Za-z]+")


def family_words() -> frozenset[str]:
    """The family words of the models this registry ranks, in lower case (#206, M21-W2): every family
    word a derived id starts with or a vendor head names, and the first word of every display name. The
    phone reads a question made only of these and particles as a comparison of model names;
    `scripts/model_family_words.py` writes them to `ios/ModelRanking/Engine/ModelFamilies.swift`."""
    words = {word for word, _ in _FAMILY_VENDORS} | {word for heads in _VENDOR_FAMILIES.values() for word in heads}
    for name in [rule.display for rule in MODEL_RULES] + list(DISPLAY_NAMES.values()):
        first = _FIRST_WORD.match(name)
        if first and len(first.group(0)) > 1:
            words.add(first.group(0).lower())
    return frozenset(words)


@dataclass(frozen=True)
class DerivedIdentity:
    """A derived model id, and the effort Epoch's underscore suffix stated, if any."""

    model_id: str
    effort: str | None


def _decorated(text: str, mark: str, decoration: frozenset[str]) -> str:
    """Drop `mark` + a known decoration; keep any other suffix as a name token."""
    base, sep, suffix = text.partition(mark)
    if not sep:
        return text
    return base if suffix in decoration else f"{base}-{suffix.replace(mark, '-')}"


def _without_heads(text: str) -> tuple[str, bool]:
    """Region and vendor dotted heads removed (a vendor only before its own family word), and
    whether any was: Bedrock's `-v1:0` API tag is decoration only on such a routed name."""
    routed = False
    while True:
        head, dot, rest = text.partition(".")
        family = _VENDOR_FAMILIES.get(head, ())
        if dot and rest and (head in _REGION_PREFIXES or (bool(family) and rest.startswith(family))):
            text, routed = rest, True
            continue
        return text, routed


#: D-166 (owner ruling 2026-09-25): undated API aliases whose meaning MOVES, as the grammar spells
#: them. A score under one was measured on whatever release the alias meant on its run date; the
#: price is what it means today; so they never create a derived model. The list only stops
#: derivation: a curated rule that names one still takes it (the list wins, D-157). The thirteen
#: are the M16-W4 re-review's (MINOR-1); an alias a vendor repoints is added here with its reason.
MOVING_ALIASES: dict[str, str] = {
    "claude3.5-sonnet": "Anthropic moved the undated name from 2024-06-20 to 2024-10-22",
    "mistral7b-instruct": "hosts serve v0.1, v0.2 or v0.3 under the undated name",
    "deepseek-chat": "DeepSeek repoints its API alias at each V3.x release",
    "deepseek-reasoner": "DeepSeek repoints its API alias at each R1 / V3.x reasoning release",
    "command-r": "Cohere repointed the alias (2024-03 to 2024-08)",
    "command-r-plus": "Cohere repointed the alias (2024-04 to 2024-08)",
    "mistral-medium": "Mistral reused the name for a different generation",
    # M19-W1: Mistral Medium 3.5's page lists `mistral-medium-3` among its API names (2026-10-06).
    "mistral-medium3": "Mistral moved the alias from Medium 3 (25.05) to Medium 3.5 (26.04)",
    "gpt4-turbo": "OpenAI moved the alias across the preview and 2024-04-09 releases",
    "gpt4o-mini": "an undated OpenAI alias, pinned only by its dated snapshot",
    "o1": "OpenAI moved the alias from the preview to 2024-12-17",
    "o1-mini": "an undated OpenAI alias, pinned only by its dated snapshot",
    "yi-large": "01.AI's alias, served by hosts from different dates",
    "claude-instant": "Anthropic served 1.0 and 1.2 under the undated name",
    # #40 (M17-W3 Tester K1): two more spellings of listed aliases, as the grammar derives them.
    "command-r+": "Cohere's `Command R+`, the alias `command-r-plus` spelled with its plus sign",
    "claude-instant-v1": "Bedrock's name for the undated Claude Instant alias",
    # The W1 review's B3: the undated name has meant Large 1.0, 2.0, 2.1, 3 and 4 in turn.
    "mistral-large": "Mistral moved the undated name across Large 1.0, 2, 2.1, 3 and 4",
    # #164 (D-189): a retired id its maker reroutes to a newer model moves as these do: its scores are
    # the old model's, its prices the new one's (https://docs.x.ai/developers/migration/may-15-retirement).
    "grok-code-fast1": "xAI retired it on 2026-05-15 and routes it to grok-build-0.1",
    "grok4.1-fast-reasoning": "xAI retired it on 2026-05-15 and routes it to grok-4.3 at low effort",
}
#: #40: an undated name ending in `-latest` moves by definition, whichever family it names. A date
#: after it (`chatgpt-4o-latest-20250326`) names one release and still derives.
_LATEST_SUFFIX = "-latest"
#: #48: a `-latest` TOKEN followed by a word (`grok-4.20-beta-latest-reasoning`) moves just as much.
#: By here a dated release reads `latest20250326`: the normalisation above joins a letter to the
#: digit after a dash. A version (`-latest-v2`) names one release too, as a date does (W4 review R3).
_LATEST_TOKEN = re.compile(re.escape(_LATEST_SUFFIX) + r"(?:-(?!v\d)|\Z)")


#: #378: a media board's name brackets a variant (`FLUX.2 [max]`, `Seedream 4.0 (2K)`); the media
#: grammar reads each bracket as one more name token, and the text grammar refuses the name.
_MEDIA_BRACKETS = re.compile(r"\s*[\[\](),]+\s*")


def derive_identity(name: str, *, media: bool = False) -> DerivedIdentity | None:
    """The grammar's id for ``name``; None for a different product (the modality guard).

    ``media`` (#378, D-218 clause 1) reads a name from an image or video board: the modality guard
    does not apply, since the product IS the image or video model, and a bracketed variant is kept as
    a name token. No price is ever linked through it (`reconcile_media`). A text name the grammar refuses
    is read once more with its parentheses as dash tokens (#415, D-220 clause 2)."""
    derived = _derive(name, media=media)
    unbracketed = name if media else _unbracketed(name)
    return _derive(unbracketed, media=False) if derived is None and unbracketed != name else derived


#: D-258 clause 5 (#642): why the grammar derived no id, for the build report.
WHY_MODALITY = "a different product (the modality guard)"
WHY_FINE_TUNE = "a fine-tune, its owner's model (D-157)"
WHY_UNREADABLE = "the grammar reads no product id in it"
WHY_NO_LETTER = "an id with no letter names no product"
WHY_MOVING = "a moving alias names no one release (D-166)"


def underivable_reason(name: str) -> str:
    """Why `derive_identity` derives nothing for a text name: the reason of its last reading."""
    why: list[str] = []
    _derive(name, media=False, why=why)
    if (unbracketed := _unbracketed(name)) != name:
        _derive(unbracketed, media=False, why=why)
    return why[-1] if why else WHY_UNREADABLE


def _derive(name: str, *, media: bool, why: list[str] | None = None) -> DerivedIdentity | None:
    why = [] if why is None else why
    if not media and any(rx.search(name) for _, rx in _MODALITY_RX):
        why.append(WHY_MODALITY)
        return None
    text = name.strip()
    effort: str | None = None
    suffix = _UNDERSCORE_EFFORT.search(text) or _PAREN_EFFORT.search(text) or _dash_effort(text)
    if suffix:
        token = suffix.group(1).lower()
        effort = token if token in EFFORT_LEVELS else None
        text = text[: suffix.start()]
    if media:
        text = _MEDIA_BRACKETS.sub("-", text).strip("-")
    text = text.rsplit("/", 1)[-1].lower()         # the route: `openrouter/openai/...`
    if text.startswith("ft:"):
        why.append(WHY_FINE_TUNE)
        return None                                # a fine-tune is its owner's model, not the base
    text = _decorated(text, "@", _AT_DECORATION)
    text, routed = _without_heads(text)
    if routed:
        text = re.sub(r"-v1:0\Z", "", text)          # Bedrock's API tag, only after its prefix;
        # a bare `-v1` there is a model version (`anthropic.claude-v1`, Claude 1: re-review NIT-1)
    text = _decorated(text, ":", _COLON_DECORATION)
    text = re.sub(r"[\s_]+", "-", text).strip("-")
    text = re.sub(r"(?<=\d)-(\d)(?=-|\Z)", r".\1", text)  # `opus-5-5` is 5.5; `3-235b` is not
    text = re.sub(r"([a-z])-(\d)", r"\1\2", text)     # `gpt-6` and `gpt6` are one spelling
    if not text or not re.fullmatch(r"[a-z0-9][a-z0-9.+\-]*", text):
        why.append(WHY_UNREADABLE)
        return None
    if not re.search(r"[a-z]", text):
        # D-258 (#642): an id with no letter names no product. `Command R+ (08-2024)` split at its `+` as an
        # agent and a model leaves `08-2024`, which a score alone would otherwise register.
        why.append(WHY_NO_LETTER)
        return None
    if text in MOVING_ALIASES or _LATEST_TOKEN.search(text):
        why.append(WHY_MOVING)
        return None                                # D-166: a moving alias names no one release
    return DerivedIdentity(model_id=text, effort=effort)


def _derived_vendor(model_id: str, aliases: list[str]) -> str:
    for alias in sorted(aliases):
        parts = alias.lower().split("/")
        candidates = [parts[-2]] if len(parts) > 1 else []
        candidates += parts[-1].split(".")[:-1]
        for slug in candidates:
            if slug in _VENDOR_SLUGS:
                return _VENDOR_SLUGS[slug]
    for prefix, vendor in _FAMILY_VENDORS:
        if model_id.startswith(prefix):
            return vendor
    return "Other"


#: What a display name may look like. It reaches `/v1` and the app as a model's name, so it is a
#: SPELLING of the model and nothing else (M16 Stage 4.0 security review, MAJOR-1).
_DISPLAY = re.compile(r"[A-Za-z0-9][A-Za-z0-9 .+()\-]{0,63}")


#: #112 (M18-W7): the product name of a derived model whose sources give only its id, so a reader
#: is never shown `mimo-v2.6-flash` or `o3-2025-04-16`. Each is its maker's own spelling, in the
#: word order the curated rules use; Claude in Anthropic's (`test_display_names.py`). OpenAI's
#: reasoning models are named as their ids (`o3`, `o4-mini`) and need no entry.
DISPLAY_NAMES: dict[str, str] = {
    "claude3.5-sonnet20240620": "Claude 3.5 Sonnet (2024-06-20)",
    "claude3.5-sonnet20241022": "Claude 3.5 Sonnet (2024-10-22)",
    "dbrx-instruct": "DBRX Instruct",
    # The W7 review's M4 test: served under a lower-case spelling of the id, not the id itself.
    "gemma2-9b-it": "Gemma 2 9B IT",
    "llama3-8b-instruct": "Llama 3 8B Instruct",
    "llama3.1-405b-instruct-fp8": "Llama 3.1 405B Instruct (FP8)",
    "llama3.1-8b-instruct": "Llama 3.1 8B Instruct",
    "llama3.2-3b-instruct": "Llama 3.2 3B Instruct",
    "llama3.3-70b-instruct": "Llama 3.3 70B Instruct",
    "mimo-v2-flash": "MiMo V2 Flash",
    "mimo-v2-omni": "MiMo V2 Omni",
    "mimo-v2-pro": "MiMo V2 Pro",
    "mimo-v2.5": "MiMo V2.5",
    "mimo-v2.6-flash": "MiMo V2.6 Flash",
    "mimo-v2.6-pro": "MiMo V2.6 Pro",
    "minimax-m1": "MiniMax M1",
    "nova-lite": "Nova Lite",
    "nova-micro": "Nova Micro",
    "nova-pro": "Nova Pro",
    "o1-2024-12-17": "o1 (2024-12-17)",
    "qwen2-72b-instruct": "Qwen2 72B Instruct",
    "qwen2.5-14b-instruct": "Qwen2.5 14B Instruct",
    "qwen2.5-32b-instruct": "Qwen2.5 32B Instruct",
    "qwen2.5-72b-instruct": "Qwen2.5 72B Instruct",
    "qwen2.5-7b-instruct": "Qwen2.5 7B Instruct",
    "qwen3-4b": "Qwen3 4B",
    "qwen3.5-122b-a10b": "Qwen3.5 122B A10B",
    "qwen3-235b-a22b-instruct2507": "Qwen3 235B A22B Instruct 2507",  # #265: ranked by ARC-AGI-2 since D-194
    "qwen3.5-flash": "Qwen3.5 Flash",  # #265: priced by models.dev since D-194, so served
    "qwen3.5-plus": "Qwen3.5 Plus",
    "qwen3.5-4b": "Qwen3.5 4B",        # #624: Epoch's boards give only the id; as `qwen3-4b` is named
    "qwen3.7-flash": "Qwen3.7 Flash",  # #624: Epoch's boards give only the id; as `qwen3.5-flash` is named
    # #624's remainder: served under a lower-case spelling of the id on the 2026-11-24 artifact. Each
    # source gives only the id; named as the nearest precedent is, a snapshot's date in brackets.
    "doubao-seed2.0-lite260428": "Doubao Seed 2.0 Lite (260428)",    # Epoch; as `doubao-seed-code`
    "doubao-seed2.1-pro260628": "Doubao Seed 2.1 Pro (260628)",      # Epoch
    "doubao-seed2.1-turbo260628": "Doubao Seed 2.1 Turbo (260628)",  # Epoch
    "ember1": "Ember 1",                                             # Terminal-Bench 4.0 `fireworks/ember-1`
    "gpt5.3-codex": "GPT-5.3 Codex",                                 # Epoch; as `gpt-5.2-codex` is named
    "muse-ember1.0": "Muse Ember 1.0",                               # Epoch, TB 4.0; as `muse-wonder1.0`
    "nemotron3.5-super-vl": "Nemotron 3.5 Super VL",                 # Terminal-Bench 4.0 `nvidia/...`
    "qwq-plus": "QwQ Plus",
    "trinity-large-thinking": "Trinity Large Thinking",
    # #112's remainder (M19-W1): served under a lower-case spelling of the id. Each name is its maker's,
    # from the page beside it (read 2026-10-06), in this table's form: words spaced as the maker writes
    # them in prose, a snapshot's date in brackets where the maker's name carries none.
    # Cohere
    "c4ai-aya-expanse32b": "Aya Expanse 32B",                    # docs.cohere.com/docs/aya-expanse
    "command-a03-2025": "Command A (03-2025)",                   # docs.cohere.com/docs/command-a
    "command-r-plus08-2024": "Command R+ 08-2024",               # docs.cohere.com/docs/command-r-plus
    "command-r08-2024": "Command R 08-2024",                     # docs.cohere.com/docs/command-r
    # Mistral (#265: priced by models.dev since D-194, so served), as docs.mistral.ai/getting-started/models
    # names each (read 2026-10-13)
    "devstral-medium2507": "Devstral Medium 1.0",
    "mistral-medium2508": "Mistral Medium 3.1",
    "mistral-small2506": "Mistral Small 3.2",
    "open-mistral7b": "Mistral 7B",
    "open-mixtral8x22b": "Mixtral 8x22B",
    "open-mixtral8x7b": "Mixtral 8x7B",
    # Meta: its cards name the family "Code Llama" and the variant "Instruct" ("CodeLlama 70B Instruct")
    "codellama34b-instruct": "Code Llama 34B Instruct",  # huggingface.co/meta-llama/CodeLlama-34b-Instruct-hf
    "codellama70b-instruct": "Code Llama 70B Instruct",  # huggingface.co/meta-llama/CodeLlama-70b-Instruct-hf
    "llama2-7b-chat": "Llama 2 7B Chat",                 # huggingface.co/meta-llama/Llama-2-7b-chat-hf
    "llama4-maverick17b128e-instruct": "Llama 4 Maverick 17B 128E Instruct",  # #265: ranked by ARC-AGI-2
    "llama3-70b-instruct": "Llama 3 70B Instruct",       # huggingface.co/meta-llama/Meta-Llama-3-70B-Instruct
    # Mistral: the names its model list gives each version (docs.mistral.ai/models)
    "devstral-small2505": "Devstral Small 1.0",                  # .../models/devstral-small-1-0-25-05
    "magistral-small2509": "Magistral Small 1.2",                # .../models/magistral-small-1-2-25-09
    "mistral-medium2505": "Mistral Medium 3",                    # .../models/mistral-medium-3-25-05
    "mistral-small2402": "Mistral Small 1.0",                    # .../models/mistral-small-1-0-24-02
    "pixtral12b2409": "Pixtral 12B",                             # .../models/pixtral-12b-24-09
    # Baidu
    "ernie5.1": "ERNIE 5.1",                                     # ernie.baidu.com/blog/posts/ernie-5.1-0508-release
    # Google: Gemma sizes as DeepMind writes "Gemma 3 27B IT" (ai.google.dev/gemma/docs/core/model_card_3)
    "gemini-exp1206": "Gemini Exp-1206",                         # blog.google/feed/gemini-exp-1206
    "gemini3.1-flash-lite-preview": "Gemini 3.1 Flash-Lite Preview",  # ai.google.dev/gemini-api/docs/models
    "gemma2-27b-it": "Gemma 2 27B IT",                           # huggingface.co/google/gemma-2-27b-it
    "gemma2b-it": "Gemma 2B IT",                                 # huggingface.co/google/gemma-2b-it
    "gemma3-12b-it": "Gemma 3 12B IT",                           # ai.google.dev/gemma/docs/core/model_card_3
    "gemma3-27b-it": "Gemma 3 27B IT",                           # ai.google.dev/gemma/docs/core/model_card_3
    "gemma3-4b-it": "Gemma 3 4B IT",                             # ai.google.dev/gemma/docs/core/model_card_3
    "gemma4-31b": "Gemma 4 31B",                                 # ai.google.dev/gemma/docs/core/model_card_4
    "gemma7b-it": "Gemma 7B IT",                                 # huggingface.co/google/gemma-7b-it
    # Z.ai
    "glm4.5-air": "GLM-4.5-Air",                                 # docs.z.ai/guides/llm/glm-4.5
    "glm4.5v": "GLM-4.5V",                                       # docs.z.ai/guides/vlm/glm-4.5v
    "glm5v-turbo": "GLM-5V-Turbo",                               # docs.z.ai/guides/vlm/glm-5v-turbo
    # OpenAI: its model pages, developers.openai.com/api/docs/models/<model>, which list each snapshot;
    # it writes gpt-oss, o1-mini and o1-pro in lower case. 0613 and 1106-preview are named only in its
    # 2023 announcements (openai.com/index/function-calling-and-other-api-updates, .../devday).
    "gpt-oss120b": "gpt-oss-120b",                               # .../models/gpt-oss-120b
    "gpt-oss20b": "gpt-oss-20b",                                 # .../models/gpt-oss-20b
    "gpt3.5-turbo0125": "GPT-3.5 Turbo (0125)",                  # .../models/gpt-3.5-turbo
    "gpt3.5-turbo0613": "GPT-3.5 Turbo (0613)",                  # the June 2023 announcement
    "gpt3.5-turbo1106": "GPT-3.5 Turbo (1106)",                  # .../models/gpt-3.5-turbo
    "gpt4-0125-preview": "GPT-4 Turbo Preview (0125)",           # .../models/gpt-4-turbo-preview
    "gpt4-0613": "GPT-4 (0613)",                                 # .../models/gpt-4
    "gpt4-1106-preview": "GPT-4 Turbo Preview (1106)",           # the DevDay announcement
    "gpt4-turbo2024-04-09": "GPT-4 Turbo (2024-04-09)",          # .../models/gpt-4-turbo
    "gpt4.5-preview": "GPT-4.5 Preview",                         # .../models/gpt-4.5-preview
    "gpt4o-mini2024-07-18": "GPT-4o mini (2024-07-18)",          # .../models/gpt-4o-mini
    "gpt5.1-codex-max": "GPT-5.1-Codex-Max",                     # .../models/gpt-5.1-codex-max
    "o1-mini2024-09-12": "o1-mini (2024-09-12)",                 # .../models/o1-mini
    "o1-pro2025-03-19": "o1-pro (2025-03-19)",                   # .../models/o1-pro
    # IBM
    "granite4.1-8b": "Granite 4.1 8B",                   # research.ibm.com/blog/granite-4-1-ai-foundation-models
    "granite4.2-8b": "Granite 4.2 8B",                           # huggingface.co/ibm-granite/granite-4.2-8b
    # xAI
    "grok-code-fast1": "Grok Code Fast 1",                       # x.ai/news/grok-code-fast-1
    "grok4.1-fast-reasoning": "Grok 4.1 Fast (reasoning)",       # x.ai/news/grok-4-1-fast
    "grok4.20-multi-agent-beta0309": "Grok 4.20 Multi-Agent Beta (0309)",  # docs.x.ai/developers/models
    "grok4.3": "Grok 4.3",                                       # docs.x.ai/developers/models/grok-4.3
    # AI21, Inception, Amazon
    "jamba1.5-large": "Jamba 1.5 Large",                         # huggingface.co/ai21labs/AI21-Jamba-1.5-Large
    "jamba1.5-mini": "Jamba 1.5 Mini",                           # huggingface.co/ai21labs/AI21-Jamba-1.5-Mini
    "mercury2": "Mercury 2",                                     # inceptionlabs.ai/blog/introducing-mercury-2
    "nova2-lite": "Nova 2 Lite",                         # docs.aws.amazon.com/bedrock (model-card-amazon-nova-2-lite)
    # Alibaba: its notice names the snapshots "Qwen-Plus-2025-01-25" and "Qwen-Turbo-2024-11-01"
    # (alibabacloud.com/en/notice/model_studio_update_of_qwenplusturbo_4f8); Qwen3's cards on huggingface.co/Qwen
    "qwen-plus2025-01-25": "Qwen-Plus-2025-01-25",
    "qwen-turbo2024-11-01": "Qwen-Turbo-2024-11-01",
    "qwen3-30b-a3b-thinking2507": "Qwen3-30B-A3B-Thinking-2507",
    "qwen3-4b-instruct2507": "Qwen3-4B-Instruct-2507",
    "qwen3-vl235b-a22b-thinking": "Qwen3-VL-235B-A22B-Thinking",
    # StepFun, Hugging Face H4 (whose card writes "Zephyr 7B β"; a served name is ASCII, D-157)
    "step3.5-flash": "Step 3.5 Flash",                           # huggingface.co/stepfun-ai/Step-3.5-Flash
    "zephyr7b-beta": "Zephyr 7B Beta",                           # huggingface.co/HuggingFaceH4/zephyr-7b-beta
    # Found by the artifact test once it named models by `reconcile` (M19-W1): each name is the one its
    # maker's model card opens with, on huggingface.co/<maker>/<repo> (read 2026-10-06).
    "gemma4-26b-a4b-it": "Gemma 4 26B A4B IT",                   # google/gemma-4-26B-A4B-it
    "glm4.7-flash": "GLM-4.7-Flash",                             # zai-org/GLM-4.7-Flash
    "llama3.1-nemotron-ultra253b-v1": "Llama-3.1-Nemotron-Ultra-253B-v1",  # nvidia/Llama-3_1-Nemotron-Ultra-253B-v1
    "llama3.1-nemotron70b-instruct": "Llama-3.1-Nemotron-70B-Instruct",    # nvidia/Llama-3.1-Nemotron-70B-Instruct-HF
    "nvidia-nemotron3-super120b-a12b": "NVIDIA-Nemotron-3-Super-120B-A12B",  # nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16
    "mistral-small24b-instruct2501": "Mistral Small 3 (2501)",   # mistralai/Mistral-Small-24B-Instruct-2501
    "mixtral8x22b-instruct-v0.1": "Mixtral-8x22B-Instruct-v0.1",  # mistralai/Mixtral-8x22B-Instruct-v0.1
    "nous-hermes2-mixtral8x7b-dpo": "Nous Hermes 2 Mixtral 8x7B DPO",  # NousResearch/Nous-Hermes-2-Mixtral-8x7B-DPO
    "phi3-medium4k-instruct": "Phi-3-Medium-4K-Instruct",        # microsoft/Phi-3-medium-4k-instruct
    "phi3-mini128k-instruct": "Phi-3-Mini-128K-Instruct",        # microsoft/Phi-3-mini-128k-instruct
    "qwen2-vl7b-instruct": "Qwen2-VL-7B-Instruct",               # Qwen/Qwen2-VL-7B-Instruct
    "qwen2.5-vl32b-instruct": "Qwen2.5-VL-32B-Instruct",         # Qwen/Qwen2.5-VL-32B-Instruct
    "qwen2.5-vl72b-instruct": "Qwen2.5-VL-72B-Instruct",         # Qwen/Qwen2.5-VL-72B-Instruct
    "qwen3-30b-a3b-instruct2507": "Qwen3-30B-A3B-Instruct-2507",  # Qwen/Qwen3-30B-A3B-Instruct-2507
    "qwen3-next80b-a3b-instruct": "Qwen3-Next-80B-A3B-Instruct",  # Qwen/Qwen3-Next-80B-A3B-Instruct
    "qwen3-next80b-a3b-thinking": "Qwen3-Next-80B-A3B-Thinking",  # Qwen/Qwen3-Next-80B-A3B-Thinking
    "qwen3-vl235b-a22b-instruct": "Qwen3-VL-235B-A22B-Instruct",  # Qwen/Qwen3-VL-235B-A22B-Instruct
    # #544: served under a lower-case spelling of the id on the 2026-10-30 artifact. Each is the source's
    # own words, capitalised as this table already spells the family; no word is added.
    "gpt3.5-turbo-instruct": "GPT-3.5 Turbo Instruct",           # METR `gpt-3-5-turbo-instruct`
    "gpt4": "GPT-4",                                             # METR `gpt-4`
    "muse-wonder1.0": "Muse Wonder 1.0",                         # LiveBench `muse-wonder-1.0`
    "qwen3.8-flash": "Qwen3.8 Flash",                            # LiveBench `qwen3.8-flash`
}


_CLAUDE_OLD_ORDER = re.compile(r"^Claude (\d+(?:\.\d+)?) (Opus|Sonnet|Haiku)\b")
_CLAUDE_NEW_ORDER = re.compile(r"^Claude (Opus|Sonnet|Haiku) (\d+(?:\.\d+)?)\b")


def claude_word_order(name: str) -> str:
    """Anthropic's own order: the version first up to Claude 3.7 ("Claude 3.5 Sonnet"), the tier first
    from Claude 4 on ("Claude Opus 4.5"). A board's spelling in the other order is turned round
    (#112, the W7 review's M4); any other name is returned as it is."""
    if (old := _CLAUDE_OLD_ORDER.match(name)) and float(old.group(1)) >= 4:
        return f"Claude {old.group(2)} {old.group(1)}{name[old.end():]}"
    if (new := _CLAUDE_NEW_ORDER.match(name)) and float(new.group(2)) < 4:
        return f"Claude {new.group(2)} {new.group(1)}{name[new.end():]}"
    return name


#: D-258 clause 3: the date a board writes after a joined release's name -- ` (2411)`, `-2506`, ` (2025-08-13)`.
#: Possessive (`*+`): a run of blanks is read once, never re-split (#642's security review, M1).
_SPELLED_DATE_TAIL = re.compile(r"[\s\-_]*+\(?\s*+(?:20\d{2}-\d{2}-\d{2}|\d{8}|\d{6}|\d{4})(?:-rc\d+)?\s*+\)?\s*+\Z")


def _undated(written: str, model_id: str) -> str:
    """A dated release's spelling read as its parent's name (D-258 clause 3): `Pixtral Large (2411)` is `Pixtral
    Large` when that names `model_id`; any other spelling is returned unchanged."""
    undated = _SPELLED_DATE_TAIL.sub("", written)
    bare = derive_identity(undated) if undated != written else None
    return undated if bare is not None and bare.model_id == model_id else written


def _capitalised(chosen: str, model_id: str, *, media: bool, priced: bool) -> str:
    """A lower-case name, capitalised word by word for a media model (#544) or a priced one (#647); else as it is."""
    if chosen == chosen.lower() and (media or (priced and not _DOTTED_WORDS.search(chosen))):
        return _media_words(chosen, model_id)
    return chosen


#: #647: a slug whose words are joined by dots (`global.amazon.ergo-1.0`, a host's route) is not capitalised into a
#: name: it would read `Global.amazon.ergo 1.0`. It keeps its spelling (#657 joined that one to Ergo 1.0).
_DOTTED_WORDS = re.compile(r"[a-z]\.[a-z]", re.IGNORECASE)


def _derived_display(model_id: str, names: list[str], *, media: bool = False, priced: bool = False,
                     joined: set[str] | frozenset[str] = frozenset()) -> str:
    """The table's name when it has one (#112); else a board's own spelling when one has it
    (`GPT-6 Astra`), else the shortest, else the id.

    A candidate is only the name's last route segment, bounded to 64 characters of a closed
    alphabet, and it must READ AS THE SAME MODEL through the grammar. Taken verbatim, a score's
    name served "Visit evil.example ... /zeta 9" as a model name, with no length bound (MAJOR-1).

    #647: a priced model whose every spelling is a lower-case slug (`openrouter/tencent/hy4-flash`) is served under
    its own words capitalised (`Hy4 Flash`), as a media id is (#544). A model with no price keeps its board's own
    spelling (D-258 clause 2)."""
    if model_id in DISPLAY_NAMES:
        return DISPLAY_NAMES[model_id]
    # D-258 clause 3: a name joined to this model because it only lacks the version this id adds (`Muse Ember`
    # for `muse-ember1.0`) reads as this model.
    reads_as = {model_id} | {child for child in joined if model_id.startswith(child)}
    candidates = set()
    for name in names:
        bare = _PAREN_EFFORT.sub("", _UNDERSCORE_EFFORT.sub("", name.rsplit("/", 1)[-1]))
        if dash := _dash_effort(bare):
            bare = bare[: dash.start()]
        bare = written = _undated(bare.strip(), model_id) if joined else bare.strip()
        if media and not _DISPLAY.fullmatch(bare):
            # `FLUX.2 [max]` reads as `FLUX.2 max` (#378). It is the name as written that must read as
            # the model: `FLUX.1 [dev] (FP8)` is `flux.1-dev--fp8`, and its two brackets side by side,
            # spaced twice, read as another id, so the id was served (#544).
            bare = " ".join(_MEDIA_BRACKETS.sub(" ", bare).split())
        derived = derive_identity(written, media=media)
        if joined and not media and (derived is None or derived.model_id not in reads_as):
            # D-258 clause 3: a name joined by an affix reads as this model without it (`NVIDIA-Nemotron-3-Ultra
            # (NVFP4)` is `Nemotron-3-Ultra`); that form is the name served.
            for form in _affix_forms(written):
                if (stripped := derive_identity(form)) is not None and stripped.model_id == model_id:
                    bare = written = form.strip()
                    derived = stripped
                    break
        if _DISPLAY.fullmatch(bare) and derived is not None and derived.model_id in reads_as:
            candidates.add(bare)
    spaced = sorted(n for n in candidates if " " in n)
    if spaced:
        return claude_word_order(spaced[0])
    chosen = min(candidates, key=lambda n: (len(n), n)) if candidates else model_id
    return _capitalised(chosen, model_id, media=media, priced=priced) if candidates else chosen


#: The words the registry's own names capitalise other than as a plain capitalised word (`MiniMax`,
#: `DeepSeek`, `GPT`), each where they capitalise it one way only: derived from the names, so a rule
#: that spells a family so is the only source (#544). A lower-case spelling (`gpt-oss`) is no capital.
def _mixed_case_words() -> dict[str, str]:
    spellings: dict[str, set[str]] = {}
    for name in [rule.display for rule in MODEL_RULES] + list(DISPLAY_NAMES.values()):
        for word in re.split(r"[^A-Za-z0-9]+", name):
            if word.isalpha() and word != word.lower():
                spellings.setdefault(word.lower(), set()).add(word)
    return {word: spelled for word, (spelled, *more) in ((w, sorted(s)) for w, s in spellings.items())
            if not more and spelled != word.capitalize()}


_MIXED_CASE_WORDS = _mixed_case_words()


def _media_words(spelling: str, model_id: str) -> str:
    """#544: a media board that gives only the model's id as its name (Arena's video boards write
    `kling-v2.1-master`) is named from that id's own words: each word capitalised (`MiniMax` as the
    registry spells it), every other character as the board writes it, so a version stays `v2.1` →
    `V2.1` and `02` stays `02`. No word is added: Luma's `ray2` is `Ray2`, never `Luma Ray2`. The name
    must still be a bounded spelling that reads as the same model, or the board's spelling stays."""
    words = [_MIXED_CASE_WORDS.get(word, word[:1].upper() + word[1:]) for word in re.split(r"[-\s]+", spelling) if word]
    name = " ".join(words)
    derived = derive_identity(name, media=True)
    if _DISPLAY.fullmatch(name) and derived is not None and derived.model_id == model_id:
        return name
    return spelling


@dataclass(frozen=True)
class ReconcileReport:
    """Reconciliation outcome (REQ-CAN-001: drops are counted, never guessed)."""

    pricing_matched: int
    pricing_dropped: int
    scores_matched: int
    scores_dropped: int
    models_registered: int
    dropped_names: tuple[str, ...] = ()  # reviewed at closure — blind spots stay visible
    #: The subset of `dropped_names` refused by the modality guard, each with the token that
    #: refused it. These are NOT registry drift and must be subtracted before the drop list is
    #: read as a list of models we are missing (M14-W1 review, MAJOR-2).
    modality_drops: tuple[tuple[str, str], ...] = ()
    #: D-157: the models registered from the data by the grammar, not by a curated rule.
    derived: tuple[str, ...] = ()
    #: D-258 clause 5 (#642): every dropped name with its reason; the derived models registered with no price;
    #: and each score-only model beside a registered priced one it differs from only by a date or version tail.
    drop_reasons: tuple[tuple[str, str], ...] = ()
    score_only: tuple[str, ...] = ()
    duplicates: tuple[str, ...] = ()

    @property
    def drift_dropped(self) -> int:
        """Drops that really do mean "no rule for this model" — the triage number."""
        return self.pricing_dropped + self.scores_dropped - len(self.modality_drops)


@dataclass(frozen=True)
class PlanReconcileReport:
    """Plan-model linkage outcome (REQ-SUB-001; drops counted, never guessed)."""

    matched: int
    dropped: int
    dropped_names: tuple[str, ...] = ()


def reconcile_plans(conn: sqlite3.Connection) -> PlanReconcileReport:
    """Map plan_models.raw_name (page-stated names) to canonical models.

    A plan's included-model name that no registry rule matches stays NULL and
    is COUNTED — the drop list is the visibility mechanism for registry drift
    (M1 rule 4), exactly as with pricing aliases and score raw_names.
    """
    matched = dropped = 0
    dropped_names: list[str] = []
    with conn:
        for (raw_name,) in conn.execute("SELECT DISTINCT raw_name FROM plan_models").fetchall():
            rule = canonicalize(raw_name)
            if rule is None:
                dropped += 1
                dropped_names.append(raw_name)
                continue
            matched += 1
            conn.execute(
                "UPDATE plan_models SET model_id = ? WHERE raw_name = ?",
                (rule.canonical_id, raw_name),
            )
            conn.execute(
                "INSERT OR REPLACE INTO models (id, display, vendor) VALUES (?,?,?)",
                (rule.canonical_id, rule.display, rule.vendor),
            )
    return PlanReconcileReport(matched, dropped, tuple(sorted(dropped_names)))


#: D-258 (#642): a model no rule matches and no price source carries is still registered when one of its
#: score rows is dated within this many days of the build. One constant, the owner's twelve months. A row
#: with no date does not count.
SCORE_ONLY_WINDOW_DAYS = 365
_ROW_DATE = re.compile(r"\d{4}-\d{2}-\d{2}")


def recent(run_date: str | None, today: dt.date) -> bool:
    """Whether a row's own date falls in the score-only window: from `SCORE_ONLY_WINDOW_DAYS` before `today`
    to one day after it (a publisher a timezone ahead). An undated or unreadable date is not recent."""
    text = (run_date or "")[:10]
    if not _ROW_DATE.fullmatch(text):
        return False
    try:
        day = dt.date.fromisoformat(text)
    except ValueError:
        return False
    return today - dt.timedelta(days=SCORE_ONLY_WINDOW_DAYS) <= day <= today + dt.timedelta(days=1)


def _inside(day: str | None, today: dt.date) -> bool:
    """Whether a model's age date (a release, or a first night) falls in the score-only window."""
    return recent(day, today)


#: D-258 clause 2 (the owner, 2026-12-11): a name that says it is no release is no model to rank, whatever board
#: lists it -- whole words only, so `Internalis` is a name and `nvila-internal-15b` is not a release.
_NOT_A_RELEASE = re.compile(r"(?<![a-z])(internal|experimental|pre-?release|fallback)(?![a-z])", re.IGNORECASE)


class _Ages:
    """What the sources and the history say of each derived id's age and kind (D-258 clause 2): the earliest
    release date any source gives under a name deriving to it, the flags a source sets, and each board name's
    first night."""

    def __init__(self, conn: sqlite3.Connection) -> None:
        self.released: dict[str, str] = {}
        self.flags: dict[str, set[str]] = {}
        derived: dict[str, str | None] = {}
        for name, released, flag in model_age.facts(conn):
            if name not in derived:
                identity = derive_identity(resolve_effort(name).model_name)
                derived[name] = identity.model_id if identity is not None else None
            model_id = derived[name]
            if model_id is None:
                continue
            if released and (model_id not in self.released or released < self.released[model_id]):
                self.released[model_id] = released
            if flag:
                self.flags.setdefault(model_id, set()).add(flag)
        self.first_seen = model_age.first_seen(conn)

    def refusal(self, ids: set[str], names: list[tuple[str, str, str | None, str]], today: dt.date) -> str | None:
        """Why the model these ids and board names make may not register from a score alone, or None."""
        for *_, part in names:
            if word := _NOT_A_RELEASE.search(part):
                return f"not a model: its name says {word.group(1).lower()} (D-258)"
        flags = set().union(*(self.flags.get(i, set()) for i in ids))
        if model_age.UNRELEASED in flags:
            return "not a model: its source marks it unreleased (D-258)"
        if model_age.ROUTER in flags:
            return "not a model: models.dev files it as a router (D-258)"
        dates = [self.released[i] for i in ids if i in self.released]
        if dates:
            released = min(dates)
            return None if _inside(released, today) else (
                f"released {released}, outside the {SCORE_ONLY_WINDOW_DAYS}-day window (D-258)")
        firsts = [self.first_seen.get(raw_name) for raw_name, *_ in names]
        if not firsts or any(first is None for first in firsts):
            return "no release date, and on a board before D-258's first night: the backlog (D-258)"
        first = min(f for f in firsts if f)
        return None if _inside(first, today) else (
            f"no release date, and first seen {first}, over {SCORE_ONLY_WINDOW_DAYS} days ago (D-258)")


@dataclass
class _Pending:
    """Names no curated rule matched, grouped by derived id until both halves are known."""

    prices: dict[str, list[str]]
    scores: dict[str, list[tuple[str, str, str | None, str]]]
    #: D-258: the ids with a score row dated inside the window.
    recent: set[str] = field(default_factory=set)
    #: D-258 clause 3: each parent's joined ids, so its name can be read from their spellings.
    joined: dict[str, set[str]] = field(default_factory=dict)

    def ready(self, curated: set[str]) -> list[str]:
        """D-258's threshold (superseding D-157 clause 2's): a score with a price, or a score dated inside the
        window -- and never an id a curated rule owns."""
        scored = set(self.scores)
        return sorted(((scored & set(self.prices)) | (scored & self.recent)) - curated)


#: D-258 clause 3 (#642): a date a release adds to its undated id -- `20261017`, `2025-01-25`, `260215`, `0613`,
#: `2506` -- with a release candidate's `-rc17` after it, as the grammar spells them.
_DATE_TAIL = re.compile(r"-?(?:20\d{2}-\d{2}-\d{2}|\d{8}|\d{6}|\d{4})(?:-rc\d+)?\Z")
#: And a version a priced id adds to a bare name: `muse-ember` and `muse-ember1.0`.
_VERSION_TAIL = re.compile(r"-?\d+(?:\.\d+)*\Z")


def _tail_parent(model_id: str, parents: set[str], priced: set[str]) -> str | None:
    """The parent a price-less score id differs from only by a tail, or None: its undated id when it adds a date to
    one, else the only priced id that adds a version to it. Every priced id counts as a version, curated or not, so
    `claude-fable` with three priced versions names none; only one of `parents` is returned. A moving alias (D-166)
    is never a parent."""
    if (dated := _DATE_TAIL.search(model_id)) and (parent := model_id[: dated.start()]) in priced:
        return parent if parent in parents and parent not in MOVING_ALIASES else None
    versions = [p for p in priced if p.startswith(model_id) and _VERSION_TAIL.fullmatch(p[len(model_id):])]
    if len(versions) == 1 and versions[0] in parents and versions[0] not in MOVING_ALIASES:
        return versions[0]
    return None


def _join_tails(conn: sqlite3.Connection, pending: _Pending, curated: set[str]) -> list[tuple[str, str]]:
    """D-258 clause 3: move each price-less score id's names onto the derived priced id it differs from only by a
    date or version tail. Returns the (id, parent) pairs joined. A curated id is never a parent here (its rule
    names its own releases), but it is a priced version all the same."""
    parents = set(pending.prices) - curated
    priced = parents | {row[0] for row in conn.execute("SELECT DISTINCT model_id FROM pricing WHERE model_id IS NOT NULL")}
    joined: list[tuple[str, str]] = []
    for model_id in sorted(set(pending.scores) - set(pending.prices) - curated):
        if (parent := _tail_parent(model_id, parents, priced)) is not None:
            pending.scores.setdefault(parent, []).extend(pending.scores.pop(model_id))
            pending.joined.setdefault(parent, set()).add(model_id)
            joined.append((model_id, parent))
    return joined


#: D-258 clause 3 (the owner's correction C, 2026-12-11): a quantization or a host added to a model's name is the same
#: model -- `(NVFP4)`, `-bf16`, `-int4-gguf`, `-together`, `fw-`, `-self-hosted` -- as is a maker's name before its
#: own family word (`NVIDIA-Nemotron-3-Ultra`). A parameter size (`-550B-A55B`) is the same model only when no other
#: size of it is on a board or priced: the sized name joins the bare one, or the bare score-only name joins the one
#: priced size. Otherwise the pair is a possible duplicate, listed and never joined.
_QUANT_WORD = r"(?:nv|mx)?fp(?:4|8|16)|bf16|int[48]|awq|gptq|gguf|w4a16|w8a8"
_HOST_WORD = r"together|fireworks|fw|self-hosted"
_QUANT_BRACKET = re.compile(rf"\s*+\(\s*+(?:{_QUANT_WORD})\s*+\)", re.IGNORECASE)
_AFFIX_WORD = re.compile(rf"[-_\s]++(?:{_QUANT_WORD}|{_HOST_WORD})(?=[-_\s(]|\Z)", re.IGNORECASE)
_HOST_HEAD = re.compile(rf"\A(?:{_HOST_WORD})[-_\s/]++", re.IGNORECASE)
#: #648 (the owner's rule, 2026-12-14): whatever follows a quantization word is a host's affix -- `hy4-fp8-modal`, a
#: host no list names -- so the name up to that word is the model, when that model is registered. No host word is
#: added for it: a host list is a list nobody keeps. With no registered model there, the name stands as itself and
#: the pair is listed as a possible duplicate.
_QUANT_THEN_MORE = re.compile(rf"[-_\s]++(?:{_QUANT_WORD})[-_\s]++(?=\S)", re.IGNORECASE)
_SIZE_WORD = re.compile(r"[-_\s]++\d++(?:\.\d+)?[bm](?:[-_\s]++a\d+(?:\.\d+)?b)?(?=[-_\s(]|\Z)", re.IGNORECASE)
_HEAD_WORD = re.compile(r"\A([A-Za-z][A-Za-z0-9]*+)[-_\s]++(?=\S)")
#: #662: the words after a quantization word that are a parameter size, so the cut there joins nothing: a dense size
#: (`70b`, `7.5b`, `600m`), a mixture of experts (`8x7b`, `8x22b`) and an active-parameter word (`a3b`, `a22b`).
_CUT_SIZE = re.compile(r"\d+(?:\.\d+)?[bm]|\d+x\d+(?:\.\d+)?[bm]|a\d+(?:\.\d+)?b", re.IGNORECASE)
#: R50, the owner's answer of 2026-12-18 (translated): "variant words such as mini, nano, flash, pro, lite, max, turbo
#: are not host suffixes; like a size they stop the join, the name stays as itself, and it goes on the possible-duplicate
#: list." A named entry with its reason (AGENTS.md 3.5): the owner's seven words, and five more of the same kind that
#: models on our boards are sold under (`plus`, `ultra`, `air`, `small`, `large`). A word missed here joins a variant
#: onto its base model only when it follows a quantization word, and the report lists every such join's pair.
_VARIANT_WORDS = frozenset({"mini", "nano", "flash", "pro", "lite", "max", "turbo", "plus", "ultra", "air", "small",
                            "large"})
#: The words after a quantization word are split on anything that is not a letter or a digit, keeping a dot only
#: between digits (`7.5b` is one word): a size or variant word behind `(`, `:`, `/` or `.` still stops the join (the
#: release Security delta 2026-12-18f's M39).
_WORD_BREAK = re.compile(r"(?:(?<!\d)\.|\.(?!\d)|[^A-Za-z0-9.])+")
#: A maker's other name for its own models, a named entry with its reason (AGENTS.md 3.5): the one brand pair a
#: board spells both ways. Adding a pair here is a curation decision, made with the maker's own page.
BRAND_NAMES: dict[str, tuple[str, str]] = {
    "dola": ("doubao", "ByteDance names its Seed models Dola outside China and Doubao in it (Dola Seed 2.0 Pro)"),
}


def _affix_forms(part: str) -> tuple[str, str]:
    """`part` without its quantization, host and maker affixes, and that form without a parameter size too."""
    text = _HOST_HEAD.sub("", _QUANT_BRACKET.sub("", part))
    while (shorter := _AFFIX_WORD.sub("", text)) != text:
        text = shorter
    if head := _HEAD_WORD.match(text):
        word, rest = head.group(1).lower(), text[head.end():]
        if (vendor := _VENDOR_SLUGS.get(word)) is not None and vendor in named_vendors(rest):
            text = rest
        elif word in BRAND_NAMES:
            brand = BRAND_NAMES[word][0]
            text = (brand.capitalize() if head.group(1)[:1].isupper() else brand) + text[len(head.group(1)):]
    return text, _SIZE_WORD.sub("", text)


def _before_quantization(part: str) -> tuple[str, bool] | None:
    """#648: `part` up to a quantization word that has more words after it, or None when it has none; with whether
    the cut may join. It may not when those words hold a parameter size (`zeta-9-fp8-70b`, `-8x7b`, `-a3b`: two sizes
    are two models, D-258 clause 3; the #648 delta's M36, #662) or a variant word (`o3-fp8-mini`, R50): the name then
    stands as itself, a possible duplicate never joined."""
    text = _HOST_HEAD.sub("", _QUANT_BRACKET.sub("", part))
    found = _QUANT_THEN_MORE.search(text)
    if found is None:
        return None
    after = [word for word in _WORD_BREAK.split(text[found.end():]) if word]
    stops = any(_CUT_SIZE.fullmatch(word) or word.lower() in _VARIANT_WORDS for word in after)
    return text[:found.start()], not stops


def _size_key(form: str) -> str:
    """A parameter size's total, as a key: `-550B-A55B` and `-550b` are both `550b`."""
    found = _SIZE_WORD.search(form)
    total = re.search(r"\d+(?:\.\d+)?[bm]", found.group(0).lower()) if found else None
    return total.group(0) if total else ""


def _affix_targets(pending: _Pending, targets: set[str]) -> tuple[dict[str, str], dict[str, dict[str, str]], list[str]]:
    """Each staged score id's certain affix parent; for each target the staged ids -- scored or priced, read from
    their board names and their price aliases' last segments -- that reach it only by dropping a size, each with
    that size; and (#648) each score id a host after a quantization word leaves with no registered model, beside
    the id it would reduce to."""
    certain: dict[str, str] = {}
    sized: dict[str, dict[str, str]] = {}
    hosted: list[str] = []
    spellings = [(model_id, part, True) for model_id, names in pending.scores.items() for *_, part in names]
    spellings += [(model_id, alias.rsplit("/", 1)[-1], False) for model_id, aliases in pending.prices.items()
                  for alias in aliases]
    for model_id, part, scored in spellings:
        plain, bare = _affix_forms(part)
        for form, by_size in ((plain, False), (bare, True)):
            if form == part or (by_size and bare == plain) or (not by_size and not scored):
                continue
            derived = derive_identity(form)
            if derived is None or derived.model_id == model_id or derived.model_id not in targets:
                continue
            if by_size:
                sized.setdefault(derived.model_id, {})[model_id] = _size_key(plain)
            else:
                certain.setdefault(model_id, derived.model_id)
        if scored and (cut := _before_quantization(part)) is not None:
            derived = derive_identity(cut[0])
            if derived is None or derived.model_id == model_id:
                continue
            if cut[1] and derived.model_id in targets:
                certain.setdefault(model_id, derived.model_id)
            else:
                hosted.append(f"{model_id} ~ {derived.model_id}")
    return certain, sized, hosted


def _sized_joins(pending: _Pending, certain: dict[str, str], sized: dict[str, dict[str, str]]) -> list[str]:
    """Add to `certain` the joins a parameter size makes when the model comes in one size only: a sized score-only
    name joins the bare model, or, when the bare name has no price, the bare name and every sized score-only name
    join the priced size that has a score. Returns the possible duplicates: a model in two sizes or more."""
    unpriced = set(pending.scores) - set(pending.prices)
    scored = set(pending.scores) | set(certain.values())
    possible: list[str] = []
    for target, members in sized.items():
        if len(set(members.values())) != 1:
            possible += [f"{certain.get(m, m)} ~ {target}" for m in members]
            continue
        priced = sorted((m for m in members if m in pending.prices), key=lambda m: (m not in scored, m))
        anchor = priced[0] if target in unpriced and priced and target not in certain else target
        if anchor != target:
            certain[target] = anchor
        for member in members:
            if member in unpriced and member not in certain and member != anchor:
                certain[member] = anchor
            elif member in pending.prices and target in pending.prices and member != anchor:
                possible.append(f"{member} ~ {target}")
    return possible


def _join_affixes(conn: sqlite3.Connection, pending: _Pending, curated: set[str],
                  seen: dict[str, ModelRule]) -> tuple[int, list[str], list[str]]:
    """D-258 clause 3: join each price-less score id onto the model it differs from only by an affix. Returns the
    score names linked to a curated model, the possible duplicates (a model in several sizes), and (#648) the names
    a host after a quantization word left with no registered model to join."""
    targets = set(pending.scores) | set(pending.prices) | set(seen)
    certain, sized, hosted = _affix_targets(pending, targets)
    possible = _sized_joins(pending, certain, sized)
    linked = 0
    for child in sorted(set(certain) & (set(pending.scores) - set(pending.prices) - curated)):
        parent, hops = certain[child], 0
        while parent in certain and parent != child and hops < len(certain):
            parent, hops = certain[parent], hops + 1
        if parent == child or child not in pending.scores:
            continue
        names = pending.scores.pop(child)
        if parent in seen:
            for raw_name, effort, *_ in names:
                conn.execute("UPDATE scores SET model_id = ? WHERE raw_name = ? AND effort = ? AND model_id IS NULL",
                             (parent, raw_name, effort))
            linked += len(names)
            continue
        pending.scores.setdefault(parent, []).extend(names)
        pending.joined.setdefault(parent, set()).add(child)
    return linked, sorted(set(possible)), sorted(set(hosted) - {f"{c} ~ {p}" for c, p in certain.items()})


def _register_derived(conn: sqlite3.Connection, pending: _Pending, model_id: str) -> tuple[int, int] | None:
    """Link one derived model's rows and register it. Returns (aliases, score names) linked, or None when
    the model has no name it may be served under (#631): then nothing is linked."""
    aliases = pending.prices.get(model_id, [])
    names = pending.scores[model_id]
    display = _derived_display(model_id, [part for *_, part in names], priced=bool(aliases),
                               joined=pending.joined.get(model_id, set()))
    if not _DISPLAY.fullmatch(display):
        # #631: no spelling passed the display bound, and the id is no display either.
        return None
    for alias in aliases:
        conn.execute("UPDATE pricing SET model_id = ? WHERE alias = ?", (model_id, alias))
    for raw_name, effort, stated, _ in names:
        if effort == EFFORT_UNSPECIFIED and stated:
            # The effort the name states becomes the row's, so an effort-ranked surface can see it.
            # OR IGNORE: a row already stored at that effort under the same name keeps its own.
            conn.execute(
                "UPDATE OR IGNORE scores SET model_id = ?, effort = ? WHERE raw_name = ? AND effort = ?",
                (model_id, stated, raw_name, effort),
            )
        conn.execute(
            "UPDATE scores SET model_id = ? WHERE raw_name = ? AND effort = ? AND model_id IS NULL",
            (model_id, raw_name, effort),
        )
    conn.execute(
        "INSERT OR REPLACE INTO models (id, display, vendor) VALUES (?,?,?)",
        (model_id, display, _derived_vendor(model_id, aliases)),
    )
    return len(aliases), len(names)


def _unmatched(
    name: str, grammar_name: str, refused_for: str | None,
    dropped: list[str], modality_drops: list[tuple[str, str]], why: dict[str, str] | None = None,
) -> DerivedIdentity | None:
    """A name no curated rule took: the modality guard's refusal is dropped for its reason; anything
    else is derived, or dropped when the grammar cannot read it -- each drop's reason in `why` (D-258)."""
    why = {} if why is None else why
    if refused_for:
        modality_drops.append((name, refused_for))
        dropped.append(name)
        why.setdefault(name, f"{WHY_MODALITY}: {refused_for}")
        return None
    derived = derive_identity(grammar_name)
    if derived is None:
        dropped.append(name)
        why.setdefault(name, underivable_reason(grammar_name))
    return derived


def _media_sources() -> str:
    """The sources of the surfaces ranked on quality only (D-218 clause 1), as a JSON list for SQL."""
    from app.workflows.categories import CATEGORIES

    return json.dumps(sorted(spec.primary_source for spec in CATEGORIES.values() if not spec.priced))


def _reconcile_media(conn: sqlite3.Connection, dropped: list[str]) -> tuple[int, set[str]]:
    """#378 (D-218 clause 1): link an image or video board's rows to models, on the score alone.

    These boards' models are priced per image or per second, never per token, so D-157's threshold
    (a price AND a score) would register none of them; the owner ruled that they rank on quality
    only. A curated rule wins only when it declares a media modality: every rule that declares
    `text` names a text model, and a search over a media name can match one (`kling-o3-pro` would
    read as OpenAI's `o3-pro`). Any other name is read by the media grammar (`derive_identity`,
    `media=True`), and a model the text pass already registered under the same id keeps its row.
    Returns (score names linked, the model ids they link to); a name the grammar cannot read is
    dropped and counted, as every unreadable name is (REQ-CAN-001).
    """
    linked = 0
    models: set[str] = set()
    names: dict[str, list[str]] = {}
    for raw_name, effort in conn.execute(
        "SELECT DISTINCT raw_name, effort FROM scores WHERE source IN (SELECT value FROM json_each(?))",
        (_media_sources(),),
    ).fetchall():
        explicit = None if effort == EFFORT_UNSPECIFIED else effort
        identity = resolve_effort(split_harness(raw_name)[1], explicit)
        rule = canonicalize(identity.model_name)
        if rule is not None and rule.modality != "text":
            model_id = rule.canonical_id
            conn.execute("INSERT OR IGNORE INTO models (id, display, vendor) VALUES (?,?,?)",
                         (rule.canonical_id, rule.display, rule.vendor))
        else:
            derived = derive_identity(identity.model_name, media=True)
            if derived is None:
                dropped.append(raw_name)
                continue
            model_id = derived.model_id
            names.setdefault(model_id, []).append(identity.model_name)
        conn.execute(
            "UPDATE scores SET model_id = ? WHERE raw_name = ? AND effort = ?"
            " AND source IN (SELECT value FROM json_each(?))",
            (model_id, raw_name, effort, _media_sources()),
        )
        linked += 1
        models.add(model_id)
    for model_id, spellings in names.items():
        conn.execute(
            "INSERT OR IGNORE INTO models (id, display, vendor) VALUES (?,?,?)",
            (model_id, _derived_display(model_id, spellings, media=True), _derived_vendor(model_id, [])),
        )
    return linked, models


def _stage_prices(conn: sqlite3.Connection, seen: dict[str, ModelRule], pending: _Pending,
                  dropped: list[str], modality_drops: list[tuple[str, str]], why: dict[str, str]) -> int:
    """Link each price alias a curated rule takes; stage the rest under their derived id. Returns the
    aliases linked."""
    matched = 0
    for (alias,) in conn.execute("SELECT DISTINCT alias FROM pricing").fetchall():
        rule, refused_for = canonicalize_with_reason(alias)
        if rule is not None and (refusal := price_refusal(alias, rule)) is not None:
            rule, refused_for = None, refusal
        if rule is None:
            derived = _unmatched(alias, alias, refused_for, dropped, modality_drops, why)
            if derived is not None:
                pending.prices.setdefault(derived.model_id, []).append(alias)
            continue
        matched += 1
        seen[rule.canonical_id] = rule
        conn.execute("UPDATE pricing SET model_id = ? WHERE alias = ?", (rule.canonical_id, alias))
    return matched


def _stage_scores(conn: sqlite3.Connection, seen: dict[str, ModelRule], pending: _Pending,
                  dropped: list[str], modality_drops: list[tuple[str, str]], today: dt.date,
                  why: dict[str, str]) -> int:
    """Link each score name a curated rule takes; stage the rest under their derived id, marking the ids
    with a row dated inside the score-only window (D-258). Returns the (name, effort) pairs linked."""
    matched = 0
    for raw_name, effort, run_date in conn.execute(
        "SELECT raw_name, effort, MAX(run_date) FROM scores"
        " WHERE source NOT IN (SELECT value FROM json_each(?)) GROUP BY raw_name, effort", (_media_sources(),)
    ).fetchall():
        _, model_part = split_harness(raw_name)
        explicit = None if effort == EFFORT_UNSPECIFIED else effort
        identity = resolve_effort(model_part, explicit)
        rule, refused_for = canonicalize_with_reason(identity.model_name)
        if rule is None:
            derived = _unmatched(raw_name, identity.model_name, refused_for, dropped, modality_drops, why)
            if derived is not None:
                pending.scores.setdefault(derived.model_id, []).append(
                    (raw_name, effort, derived.effort, identity.model_name))
                if recent(run_date, today):
                    pending.recent.add(derived.model_id)
            continue
        matched += 1
        seen[rule.canonical_id] = rule
        conn.execute("UPDATE scores SET model_id = ? WHERE raw_name = ? AND effort = ?",
                     (rule.canonical_id, raw_name, effort))
    return matched


def _drop_unregistered(pending: _Pending, linked: set[str], curated: set[str], unnamed: set[str],
                       dropped: list[str], why: dict[str, str], refused: dict[str, str]) -> None:
    """Every staged name whose id was not registered is dropped, with the reason its id was not (D-258 clause 5)."""
    for mid, aliases in pending.prices.items():
        for alias in aliases if mid not in linked else ():
            dropped.append(alias)
            why.setdefault(alias, "a price with no score on any board")
    for mid, names in pending.scores.items():
        if mid in linked:
            continue
        fallback = ("no name it may be served under (#631)" if mid in unnamed
                    else f"no price, and no row dated within {SCORE_ONLY_WINDOW_DAYS} days (D-258)")
        reason = "a curated rule owns its id (D-157 clause 1)" if mid in curated else refused.get(mid, fallback)
        for name in names:
            dropped.append(name[0])
            why.setdefault(name[0], reason)


def _duplicates(score_only: tuple[str, ...], priced: set[str], possible: list[str] = (),  # type: ignore[assignment]
                registered: set[str] = frozenset(), hosted: list[str] = ()) -> tuple[str, ...]:  # type: ignore[assignment]
    """D-258 clause 5: each score-only model beside a registered model it differs from only by a date or version
    tail -- the pairs a tail join left apart, because several versions named no one parent -- each possible
    affix duplicate (a parameter size two models share) whose two sides both registered, and (#648) each model
    registered under a name a host after a quantization word left, beside the name it reduces to."""
    pairs = {pair for pair in possible if set(pair.split(" ~ ")) <= registered}
    pairs |= {pair for pair in hosted if pair.split(" ~ ")[0] in registered
              and pair.split(" ~ ")[0] != pair.split(" ~ ")[1]}
    for mid in score_only:
        for other in priced:
            if (other.startswith(mid) and _VERSION_TAIL.fullmatch(other[len(mid):])) or (
                    mid.startswith(other) and _DATE_TAIL.fullmatch(mid[len(other):])):
                pairs.add(f"{mid} ~ {other}")
    return tuple(sorted(pairs))


def score_only_models(conn: sqlite3.Connection) -> list[str]:
    """D-258 clause 5: the models an artifact serves from a score alone -- no curated rule, no price median, and a
    score on a board ranked on price (an image or video board's model has no price by D-218 clause 1)."""
    curated = {rule.canonical_id for rule in MODEL_RULES}
    rows = conn.execute(
        "SELECT m.id FROM models m WHERE m.id NOT IN (SELECT model_id FROM px_median)"
        " AND EXISTS (SELECT 1 FROM scores s WHERE s.model_id = m.id"
        " AND s.source NOT IN (SELECT value FROM json_each(?)))", (_media_sources(),))
    return sorted(model_id for (model_id,) in rows if model_id not in curated)


def reconcile(conn: sqlite3.Connection, *, today: dt.date | None = None) -> ReconcileReport:
    """Map pricing aliases + score raw_names to canonical models.

    Score names embed the harness ("agent + model") — the model-ish remainder
    from split_harness is what gets canonicalized (W2 review carry-over).
    A name no curated rule matches is staged under its derived id (D-157) and linked when that id has a
    score and either a price or a score row dated within `SCORE_ONLY_WINDOW_DAYS` of `today` (D-258, #642;
    the build's date, today when none is given); every other unmatched row keeps model_id NULL and is counted.
    """
    today = today or dt.datetime.now(tz=dt.UTC).date()
    seen: dict[str, ModelRule] = {}
    dropped: list[str] = []
    modality_drops: list[tuple[str, str]] = []
    pending = _Pending(prices={}, scores={})
    # Counted BEFORE any row changes: linking a derived model can rewrite a row's effort, which
    # merges two (name, effort) pairs into one, and a total taken after that went negative (M16-W4
    # review MINOR-1). Matches are counted over the same pairs, at the same moment.
    p_total = conn.execute("SELECT COUNT(DISTINCT alias) FROM pricing").fetchone()[0]
    s_total = conn.execute("SELECT COUNT(*) FROM (SELECT DISTINCT raw_name, effort FROM scores)"
                           ).fetchone()[0]

    why: dict[str, str] = {}
    with conn:
        p_matched = _stage_prices(conn, seen, pending, dropped, modality_drops, why)
        s_matched = _stage_scores(conn, seen, pending, dropped, modality_drops, today, why)
        for rule in seen.values():
            conn.execute(
                "INSERT OR REPLACE INTO models (id, display, vendor) VALUES (?,?,?)",
                (rule.canonical_id, rule.display, rule.vendor),
            )
        curated = {rule.canonical_id for rule in MODEL_RULES}
        # D-258 clause 1: the ids with a board name of their own. A priced id that gets its only score through a
        # join comes in by D-258, not by D-157's price AND score, and is judged by its age as a score-only one is.
        own_scored = set(pending.scores)
        _join_tails(conn, pending, curated)
        affixed, possible, hosted = _join_affixes(conn, pending, curated, seen)
        s_matched += affixed
        ages = _Ages(conn)
        derived_ids: list[str] = []
        unnamed: set[str] = set()
        refused: dict[str, str] = {}
        for model_id in pending.ready(curated):
            if (model_id not in pending.prices or model_id not in own_scored) and (refusal := ages.refusal(
                    {model_id} | pending.joined.get(model_id, set()), pending.scores[model_id], today)) is not None:
                refused[model_id] = refusal
                continue
            linked_counts = _register_derived(conn, pending, model_id)
            if linked_counts is None:
                unnamed.add(model_id)
                continue
            derived_ids.append(model_id)
            p_matched += linked_counts[0]
            s_matched += linked_counts[1]
        _drop_unregistered(pending, set(derived_ids), curated, unnamed, dropped, why, refused)
        media_matched, media_models = _reconcile_media(conn, dropped)
        s_matched += media_matched
        registered = set(seen) | set(derived_ids)
        score_only = tuple(sorted(mid for mid in derived_ids if mid not in pending.prices))
    return ReconcileReport(
        p_matched,
        p_total - p_matched,
        s_matched,
        s_total - s_matched,
        len(seen) + len(derived_ids) + len(media_models - {rule.canonical_id for rule in seen.values()}
                                            - set(derived_ids)),
        tuple(sorted(dropped)),
        tuple(sorted(modality_drops)),
        tuple(derived_ids),
        tuple(sorted((name, why.get(name, WHY_UNREADABLE)) for name in set(dropped))),
        score_only,
        _duplicates(score_only, registered - set(score_only), possible, registered, hosted),
    )
