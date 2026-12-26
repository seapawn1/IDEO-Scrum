---
name: second-opinion
description: "Use ONLY when the user explicitly asks for an independent second opinion, second view, or fresh outside check (in natural language such as 'get a second opinion', '帮我找第二意见', '用 second-opinion 看看', or via /second-opinion or /ideo-scrum-wiki:second-opinion). Automatically packages only the pending decision, constraints, and clean primary materials from the current conversation (stripping prior opinions, answer drafts, and leanings) and dispatches a fresh read-only advisor subagent requesting the host's highest available reasoning tier and max thinking effort by default (ideo-scrum-wiki:advisor with model 'fable' and effort 'max' on Claude Code, or advisor via host modelSelection on DSH, honoring explicit single-call overrides). NEVER invoke proactively for routine discussion, ordinary 'what do you think?' questions, code review, or decisions the user has not explicitly asked to send for a second opinion."
argument-hint: "[question, optional files, optional model or effort override]"
---

# Second Opinion

The user explicitly asked for an independent second view (in natural language or via `/second-opinion` / `/ideo-scrum-wiki:second-opinion`). Assemble a clean, bias-free brief from the current conversation and `$ARGUMENTS`, dispatch one fresh read-only advisor (`ideo-scrum-wiki:advisor` via `Agent` on Claude Code, or `advisor` on DeepSeek Harness), and return its verdict unchanged.

## 1. Package the brief from the conversation

Keep **only** these four elements from the conversation and `$ARGUMENTS`:

- **The question**: the open decision, phrased neutrally in 1–2 sentences with zero hint of a favored side.
- **The constraints**: the concrete requirements or boundaries the user stated the answer must respect.
- **The primary materials** (follow this order):
  1. **Prefer on-disk primary source absolute paths** (code, specs, configs, docs, logs already named or discussed). Pass minimal original **absolute paths** so the advisor reads them directly via `Read` (`read` on DSH) — never rewrite on-disk file contents into the brief, and **exclude** session-generated summaries or drafts carrying conclusions or leanings.
  2. **Inline objective materials (chat-only or hybrid)**: when discussion lives purely in chat — or in a **hybrid** case where background sources sit on disk while candidate options live only in chat — combine on-disk **absolute paths** (still never rewriting those files inline) with explicitly labeled, neutral **inline primary materials** holding only objective facts, excerpts, or candidate specifications stripped of prior debate, pros/cons commentary, and leanings.
  3. **Stop if objective materials are missing**: if neither on-disk paths nor sufficient objective inline facts exist, stop and ask the user which originals or facts the advisor should examine rather than guessing.
- **Optional single-call model or effort override**, only when explicitly requested by the user (`model: <name>`, `effort: <level>`, or natural language).

## 2. Keep the brief clean

- **Leave out everything said as opinion or conclusion earlier in this conversation**: earlier answer or rationale drafts, your own view, the user's leanings, emerging consensus, and who argued what. Strip any session-drafted proposal down to its **objective specification** only.
- Do not tell the advisor what answer is expected, which option is preferred, or that a prior answer existed.

## 3. Summon the advisor

By default, always request the **host's highest available reasoning model tier** paired with **`max` thinking / reasoning effort** for one **fresh single instance** (never resume, continue, or fork an earlier advisor), honoring explicit single-call user overrides without altering session or saved settings. Pass `prompt` containing ONLY the neutral question, constraints, and primary materials (on-disk **absolute paths**, labeled **inline primary materials**, or both in a **hybrid** case — never rewriting on-disk file contents inline).

### On Claude Code (`Agent` tool)

- `subagent_type`: `"ideo-scrum-wiki:advisor"`
- **`model` (explicit native alias required)**:
  - **Default to `model: "fable"`** whenever the user did not explicitly request another native alias; do not omit it, because `ideo-scrum-wiki:advisor` defines `model: inherit` and omitting `model` would silently inherit the parent model instead of `fable`.
  - If the user explicitly asked for **`opus`**, **`sonnet`**, **`haiku`**, or **`fable`**, pass that exact alias for this single call only.
  - **Strict 4-alias boundary — stop honestly, never substitute**: only `fable`, `opus`, `sonnet`, and `haiku` are supported here. For any request outside those four aliases, **stop immediately without calling `Agent`**, explain that only `fable`, `opus`, `sonnet`, and `haiku` are supported, and ask which of the four they want. Never silently downgrade to `fable`, fall back to the parent model, or map a full model ID or parent model name onto one of the four aliases.
- **`effort` (explicit `"max"` default, single-call override allowed)**:
  - **Default to `effort: "max"`** on every `Agent` call unless the user explicitly requested **`low`**, **`medium`**, **`high`**, **`xhigh`**, or **`max`** for this call (reinforcing `effort: max` in `agents/advisor.md` so cross-model calls never drop to `medium`). On an unrecognized effort level, **stop immediately without calling `Agent`** and ask which valid level to use.
- **Unavailable model — stop honestly**: if the requested alias (including default `fable`) fails or is unavailable on the account, report that plainly and ask which of the four aliases to try. Never silently swap to another model or answer in the advisor's place.

### On DeepSeek Harness (`advisor` subagent tool)

- Call `advisor` with a neutral 3–5 word `description` and the clean `prompt`. Never pass Claude-specific model aliases (`fable`, `opus`, `sonnet`, `haiku`).
- **Host `modelSelection` & `UNSUPPORTED_REASONING_EFFORT` guard**: when `list_subagent_models` is available, inspect authorized `provider`/`model` routes and advertised `reasoning_effort` IDs first — pick the highest-capability authorized reasoning route and its highest advertised `reasoning_effort` (`"max"` when advertised, else its top advertised level), passing `provider`, `model`, and `reasoning_effort` together; if a user-requested route or effort is unauthorized or unsupported, **stop immediately without calling `advisor`** and report valid options without silent substitution. When `list_subagent_models` is unavailable and the user requested **no** custom model or effort override, omit `provider`, `model`, and `reasoning_effort` so `advisor` runs cleanly on the host's active default route rather than guessing an unsupported effort ID; however, if `list_subagent_models` is unavailable and the user **explicitly specified an unverifiable model route or `reasoning_effort` override**, **stop immediately without calling `advisor`** and state plainly that available routes/efforts cannot be verified — never silently discard the user's override or guess.

## 4. Deliver the answer honestly

- **Return the advisor's verdict with its evidence** in its own terms; format for clarity without softening, extending, or overruling it.
- **Say what you actually got**: if the call failed or a named file was unreadable, report that plainly and stop — never answer in its place.
- **Do not claim unverified underlying model execution**: if asked for backend certainty, state plainly that underlying backend model execution is unverified.
- **The decision stays with the user**: close with the advisor's conclusion and stated gaps, not your own recommendation.

## When not to use this entry

- Routine discussion, ordinary "what do you think?" or "which option is better?" questions, general code review, or completed-work review — never summon `second-opinion` proactively without an explicit user request.
- Reusing an earlier advisor answer instead of spawning a fresh instance.
