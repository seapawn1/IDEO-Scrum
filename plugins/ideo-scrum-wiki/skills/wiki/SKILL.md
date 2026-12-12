---
name: wiki
description: "Use when working as an ideo-scrum role (master, developer, supporter) after loading scrum-kernel or sprint-kernel, when creating or editing ProductBacklog.md, SprintBacklog.md, IdeoBacklog.md, or ScrumBoard.html, or when the user asks for the IDEO-Scrum Wiki (working conventions). Invoke this skill before acting; general Scrum or design questions without ideo-scrum do not summon it."
---

# IDEO-Scrum Knowledge Wiki

Working conventions shared across IDEO-Scrum roles (`master`, `developer`, `supporter`, and read-only `stakeholder`). Core methodology and zero-comment templates live in `ideo-scrum`; this companion Wiki (`ideo-scrum-wiki`) layers orchestration, delegation, stage Gates, `scrum/` layout, verification, and board rules on top with zero reverse coupling into the core plugin.

## How to Use This Knowledge Wiki

- **Start at `_index.md` or route below, then `Read` before acting**: Locate the target `<domain>/<slug>.md` node (relative to this skill's `Base directory`) in `_index.md` or below, and `Read` it before acting on that topic (`<= 6,144` B per node, ending in `## Related nodes` with `[[<slug>]]` + `<domain>/<slug>.md`).
- **Interpret provenance, history, and conflicts**: `L0` core `ideo-scrum` files outrank `L1` raw decisions (`RAW-01`..`RAW-07` `§X.Y`), which outrank `L2` Sprint archives (`S28`..`S37`). Bullets end in `[source: <ID> | as-of: YYYY-MM-DD]`; `(was X until YYYY-MM-DD)` marks retired rules never to revive; `CONFLICT:` flags unresolved tensions for Product Owner resolution.
- **Depart intentionally when needed**: Follow what fits; when a convention does not fit the case at hand, depart intentionally and record what you did and why in Chapter 4 (`## 4. Increment`) of `SprintBacklog.md` or the active mode chapter of `IdeoBacklog.md`.
- **Use physical host toggles**: Switch conventions via Claude Code `/plugin` (`ideo-scrum-wiki`) or DeepSeek Harness (DSH) `config: { "rules": "off" }`; `IDEO_SCRUM_RULES=off` is reserved solely as a headless control-arm override.

```mermaid
flowchart TD
    PO(["Product Owner (only required human)"])
    SM["Master (main orchestration, context guard, 100% delegable parity, Test routing)"]
    DEV["Developer (worktree sizing, lightweight How, prototypes, Increment)"]
    SH["Stakeholder (fresh read-only subagent with one 2.1 role card)"]
    SU["Supporter (standing 0-decision verbatim relay & board/log chores)"]
    IDEO["Shared toolbox: IDEO five modes (1-2 inline, multi-step in scrum/ideo-*/)"]

    PO <--> SM
    PO -. "verbatim" .-> SU -. "PO (via Supporter)" .-> SM
    SM --> PB["scrum/ProductBacklog.md (Product, Goal, 1.3 DoD, 2.1 cards, 2.2 map, 3.1 PBIs)"]
    PB -- "1:1 branch & sprint-NN-*/" --> S1["1. Why: Sprint Goal & 2-5 Risk | Question"]
    S1 -- "Gate (Why -> What) + team/worktrees" --> S2["2. What: optional 2.1 Map + free-form 2.2 Refinement"]
    S2 -- "Gate (What -> How)" --> S3["3. How: lightweight table-free emergent plan"]
    S3 -- "Gate (How -> Increment, git reach)" --> S4["4. Increment: build, prototypes outside, Ch 4 notes"]
    DEV --> S2 & S3 & S4
    S4 -- "no Gate (Dev stops, Ch 5 blank)" --> S5["5. Test: Master routes independent checks & 3 ledgers"]
    SH -. "critique" .-> S5
    S5 -- "Gate (Test -> Close)" --> CL["Close: Review to scrum/sprint/ + refresh backlog + Retro memory + 1 commit/tag"]
    CL -. "derived HTML" .-> BD["scrum/ScrumBoard.html (active logs, ignoring scrum/sprint/)"]
    IDEO -. "on-demand" .-> PB & S1 & S3
```

## Roles & Authority (`roles/`)

- [[five-roles]] (`roles/five-roles.md`) — **Five roles & skill loading**: One human PO owns value/rank; AI plays `master`, `developer`, `supporter`, and read-only `stakeholder` (all load `ideo-kernel` first; utility subagents skip kernels). One SM runs each project (`one-master`, ch 1, 2, 5, Gates); Devs own ch 3–4, check worktree `cwd`, keep `ProductBacklog.md` at `0 B` diff, and co-shape `How` under `po-as-developer`.
- [[context-protection]] (`roles/context-protection.md`) — **Master context protection**: Guard SM's window on `main` (`master-context-first`) by delegating bulk reads, builds, suites, and diff reviews; brief Devs via log anchors + a `<= 30`-word note (`artifact-led handoff`) with locked shared files and no unrequested `Workflow` fan-out. SM audits 1–2 file self-edits via a fresh reviewer across five modes (`who-gets-which-work`).
- [[delegation-and-authority]] (`roles/delegation-and-authority.md`) — **100% delegable ceiling**: SM's ceiling equals PO's 100% (`master-full-delegate`, zero permanent off-limits zones). Pause at Gates by default (`candor on principle`); when delegated, log verbatim dated words in `SprintBacklog.md ## 4. Increment` or `IdeoBacklog.md` (`written handover`) and keep all checks. `git push`/releases/deletes/external writes need explicit consent (`outward-needs-po`).
- [[supporter-relay]] (`roles/supporter-relay.md`) — **Zero-decision Supporter**: `supporter` makes zero ranking, refinement, sizing, Gate, or review calls and touches no Product source; it handles chores (`ScrumBoard.html`, settled `ProductBacklog.md` edits, `Waiting for PO` batches, summaries) and relays PO words verbatim as `PO (via Supporter): <words>`.
- [[stakeholder-review]] (`roles/stakeholder-review.md`) — **Read-only Stakeholder**: Fresh read-only `stakeholder` subagent (`Read, Grep, Glob, Skill`; DSH `write: false, edit: false, maxDepth: 1`) embodying one `ProductBacklog.md §2.1` or `.claude/agents/<name>.md` card within visibility limits; any role summons mid-build, only PO or SM at `## 5. Test` or Review.

## Artifacts & Workspace (`artifacts/`)

- [[scrum-workspace]] (`artifacts/scrum-workspace.md`) — **Clean `scrum/` topology**: Tracked `scrum/ProductBacklog.md`, gitignored `scrum/ScrumBoard.html`, archive `scrum/sprint/sprint-NN-<suffix>.md` (`scrum/sprint-*/` isolates hooks/boards while ignoring legacy `scrum/documents/`), 1-to-1 active `scrum/sprint-NN-<suffix>/`, and peer `scrum/ideo-<suffix>/` deleted on closeout; lasting docs go in `docs/`, provenance in `raws/`, Retro in memory.
- [[commitments-and-dod]] (`artifacts/commitments-and-dod.md`) — **Commitments & dual-DoD hooks**: Hold `Product`, `Product Goal`, dual `DoD`, and `Sprint Goal` fixed per cycle (`goal-fixed`), reading canonical `scrum-kernel` files and `end-state-goal.md`/`risk-questions.md` first. Use one-row `Commitment` (`承诺`), `§1.3` `Guardrail | Signal`/`Standard` (`护栏 | 信号`/`标准`), and `§1.2` `Risk | Question` (`风险 | 验证问题`) tables (`IDEO_SCRUM_COMMITMENTS=off` disables).
- [[product-log]] (`artifacts/product-log.md`) — **`ProductBacklog.md` invariants**: From `product-backlog-template.md` (no top `>` line or Gates). Never write `TBD` (`no-tbd`; run `Empathize` + `Define`), check repo facts first (`facts-then-questions`), keep `§2.1` cards and a `§2.2` actor `flowchart TD`, treat `PBI-xxx` as non-priority IDs (`numbers-not-ranks`), store `Status` solely in `§3.1` (`status-lives-here`), and link closed items in `§3.2`.
- [[stateless-board]] (`artifacts/stateless-board.md`) — **Stateless `ScrumBoard.html`**: Copy `scrum-board-template.html` verbatim to gitignored `scrum/ScrumBoard.html` and inject backslash+`u003c`-escaped `board-data` JSON (`board-owns-nothing`, offline `file://`) from active workspace and local `refs/heads/` logs (ignoring `scrum/sprint/` and ignoring legacy `scrum/documents/`), reading `What` PBIs from a `PBI` table or `Selected PBIs:` (`选中条目：`) line.
- [[terms-and-templates]] (`artifacts/terms-and-templates.md`) — **Pure templates & file-first review**: Core templates carry zero HTML comments (`pure-skeleton templates`), plain names (*product log*, *sprint log*, *IDEO log*), 3-line live `>` headers, portable frontmatter, and zero `#heading-hash` links. Draft to disk (`file-first review`), hold PO words/quotes at `0 B` diff, keep MIT methods `<= 50` LF lines, and cap nodes at `<= 6,144` B.

## Workflows & Gates (`workflows/`)

- [[stage-gates]] (`workflows/stage-gates.md`) — **Stage Gates & `Increment -> Test`**: Pause with `Waiting for PO` at each `Gate` until PO, delegated SM, or timed waiting grants entry (draft approval never crosses a Gate). Reread `§1.1 Sprint Goal` (`read-the-goal`) and canonical sources first; hold source at `0 B` diff through `How` until `Gate (How -> Increment)` locks Git reach, with ungated `4. Increment -> 5. Test` and 4 IDEO mode Gates.
- [[timed-waiting]] (`workflows/timed-waiting.md`) — **Opt-in 5-minute Timed Waiting**: Off unless PO opts in on the active session. At a reversible `Waiting for PO` pause, state a default + trigger time and arm single-shot `CronCreate` (`recurring: false`, `+5m`, `+1m` off `:00`/`:30`; skip without wake timers or while workers run). Call `CronDelete` first on early reply; never auto-advance `git push`, releases, deletes, or external writes.
- [[sprint-setup-and-splitting]] (`workflows/sprint-setup-and-splitting.md`) — **Branch binding & splitting**: Bind each Sprint 1-to-1 to branch `sprint-NN-<suffix>` and `scrum/sprint-NN-<suffix>/SprintBacklog.md` (30-min tasks use a `small Sprint`), with no end date (`no-end-date`) and zero mid-Sprint `§1.1` Goal rewrites; check PBI origins first and split sequentially only for live trial-run merges, `Test` clarity, or collisions.
- [[team-and-refinement]] (`workflows/team-and-refinement.md`) — **Pre-`What` worktrees, `Map` & `Refinement`**: After `Gate (Why -> What)`, SM stays on `main` and opens Dev `.claude/worktrees/` (`--worktree`/`EnterWorktree`, fast-forwarding local `main` and checking `cwd`/branch/`HEAD`). Commit PO+SM `Why`+`What` on the idle worktree, draw an optional `§2.1 Map` `flowchart TD` tagged `(PBI-xxx)` (zero Sprint `HMW`), and refine freely in `§2.2` (PBIs, `Size`, non-copied AC, focal `§1.3` DoD, frozen `Test` bars).
- [[lightweight-how-and-build]] (`workflows/lightweight-how-and-build.md`) — **Lightweight `How` & Ch 4 stop**: Write `## 3. How` as a table-free emergent plan, pulling `ideo-kernel` `Ideate` only for tradeoffs. In `## 4. Increment`, preflight tools/`cwd`, stage per file (separating `scrum/` log and product commits), hand back new scope to `ProductBacklog.md`, keep prototypes out of Increments, and stop hard at Ch 4 leaving `## 5. Test` blank.
- [[session-handoff]] (`workflows/session-handoff.md`) — **Log handoff & Daily Scrums**: Disk logs are the sole cross-session ledger (`log-is-the-handoff`). Keep `Now`, `Waiting for PO`, and `## 4. Increment` notes (self-checks, deviations, paired choices) complete for cold resumption; serialize cross-directory `SprintBacklog.md` writes while Devs are `idle` (`staggered log writes`), reread disk files post-compaction, and pair `checkpoints` with ad-hoc Daily Scrums.
- [[independent-test]] (`workflows/independent-test.md`) — **Non-builder `## 5. Test`**: Builders never write or self-dispatch `## 5. Test` (`reviewer-required`). SM checks frozen `§2.2` bars (`tests-criteria-first`) via deterministic gates (`red-light gate self-test` on script edits), clean-context `review`/CLI Code Reviewers on frozen SHAs, runtime/DOM/log probes, and `stakeholder` critiques — logging `Output Done`/AC, `Outcome Done`, and `§1.2` risk (`Yes`/`No`/`Not yet observed`) ledgers.
- [[sprint-close-and-retro]] (`workflows/sprint-close-and-retro.md`) — **Review archival, Retro & close**: After `Gate (Test -> Close)` (no ch 6/7), compress the Sprint log (verbatim commitments/Gates) to `scrum/sprint/sprint-NN-<suffix>.md`, delete `scrum/sprint-NN-<suffix>/` and temp prototypes, refresh `ProductBacklog.md` (`fresh-at-review`), triage `disputed-points`, save reusable Retro lessons as standalone project-memory files (`retro-in-memory`), and land Review + Retro in one closing commit before merge, tag, cleanup, and board refresh.
- [[ideo-discovery-and-prototypes]] (`workflows/ideo-discovery-and-prototypes.md`) — **Five-mode discovery & closeout**: Pull `ideo-kernel`'s 42 methods (38 *Bootleg* `CC BY-NC-SA 4.0` + 4 `MIT`) on open questions — 1–2 inline or in peer `scrum/ideo-<suffix>/IdeoBacklog.md` (`For: ../ProductBacklog.md` or `For: ../sprint-NN-<suffix>/SprintBacklog.md`). Frame `§2.1 POV` + `§2.2 HMW`, diverge via `>= 2` methods in brief-only subagents colliding options with PO taste, run `Prototype <-> Test` ungated outside Increments, and delete `scrum/ideo-<suffix>/` on close.

## Architecture & Departures (`architecture/`)

- [[dual-host-architecture]] (`architecture/dual-host-architecture.md`) — **Unidirectional boundary & toggles**: Core `ideo-scrum` holds zero reverse references to `ideo-scrum-wiki`, `skills/wiki`, `skills/memory`, or `rules-layer`, isolates `CC BY-NC-SA` in `ideo-kernel`, anchors subdoc links to `Base directory`, and excludes `raws/` from bundles. Claude Code toggles via `/plugin`; DSH toggles `Config.rules`, maps `<= 480`-unit descriptions, preloads unsplit kernels + `wiki` turn 1, and splits `> 8,192` cp skills into `< 8,192` cp chunks.
- [[departures]] (`architecture/departures.md`) — **Single departure (`only-po-human`)**: Preserves `# Departures from the Official Guides`, `> Source:`/`> License:` (`SGEP v2026.1`/`SG2020`, `CC BY-SA 4.0`), and the `Here | Official guide | Why | See` table matching `README.md` word for word (`Only the Product Owner must be human` / `One person works with AI, and keeps the value decisions`), detailing why delegation, Gates, non-builder `Test`, checkpoints, no end date, and taste collision fit official Scrum.
