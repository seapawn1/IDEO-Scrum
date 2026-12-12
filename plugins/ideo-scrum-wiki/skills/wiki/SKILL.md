---
name: wiki
description: "Use when working as an ideo-scrum role (master, developer, supporter) after loading scrum-kernel or sprint-kernel, when creating or editing ProductBacklog.md, SprintBacklog.md, IdeoBacklog.md, or ScrumBoard.html, or when the user asks for the IDEO-Scrum Wiki (working conventions). Invoke this skill before acting; general Scrum or design questions without ideo-scrum do not summon it."
---

# IDEO-Scrum Wiki

> Working conventions shared across IDEO-Scrum roles. A line ending in `Read details/<file>.md first.` has its full rules in that file: read it before acting on that topic. Follow what fits; when a convention does not fit the case at hand, depart from it intentionally and record what you did and why in chapter 4 (`Increment`) of `SprintBacklog.md` or the active chapter of `IdeoBacklog.md`.

```mermaid
flowchart TD
    PO(["Product Owner (only required human)"])
    SM["Master (orchestration, context protection, full delegate when authorized, review routing)"]
    DEV["Developer (sizing, lightweight How, disposable prototypes, Increment)"]
    SH["Stakeholder (fresh read-only agent: role-card satisfaction gaps)"]
    SU["Supporter (standing 0-decision relay & log/board chores)"]
    IDEO["Shared toolbox: IDEO five modes (1-2 methods inline, multi-step in scrum/ideo-*/)"]

    PO <--> SM
    PO -. "verbatim relay" .-> SU -. "hands to Master to decide" .-> SM
    SM --> PB["scrum/ProductBacklog.md (Product, Product Goal, DoD, 7-column PBIs)"]
    PB -- "1:1 branch & scrum/sprint-NN-*/" --> S1["1. Why: Sprint Goal & Risk | Question"]
    S1 -- "Gate (Why -> What) + Master opens team & worktrees" --> S2["2. What: on-demand Map + free-form Scrum Refinement"]
    S2 -- "Gate (What -> How)" --> S3["3. How: lightweight emergent plan"]
    S3 -- "Gate (How -> Increment, with git reach)" --> S4["4. Increment: build, prototype outside Increment, Ch 4 notes"]
    DEV --> S2
    DEV --> S3
    DEV --> S4
    S4 -- "direct role handoff (no gate)" --> S5["5. Test: Master routes review (direct, review subagent, or stakeholder)"]
    SH -. "outside critique" .-> S5
    S5 -- "Gate (Test -> Close)" --> CL["Close: Review archives to scrum/sprint/ + refresh ProductBacklog + Retro to memory + 1 commit & tag"]
    IDEO -. "on-demand discovery" .-> PB
    IDEO -. "on-demand discovery" .-> S1
    IDEO -. "on-demand discovery" .-> S3
```

## Who does what, and who decides

- **role-entry** On a role command (`master`, `developer`, `supporter`), load that role's core kernels in order and then this `wiki` skill before starting work; utility subagents (`Explore`, validators, option sketchers) are not forced to preload the methodology kernels. Read `details/roles.md` first.
- **only-po-human** Only the Product Owner must be human; the Scrum Master, Product Developers, Supporter, and Stakeholders may all be AI (our single intentional departure from SGEP). Read `details/departures.md` first.
- **master-context-first** The Master is the orchestrator session and must guard its own context window above all — delegate deep codebase tours, multi-file builds, and heavy reviews instead of bloating the main context, and dispatch Developers with raw log pointers plus a brief note (`<= 30` words) without inventing implementation plans for them. Read `details/roles.md` first.
- **master-full-delegate** The Master's authority ceiling equals the Product Owner's with zero permanent off-limits zones: ask and wait at decision points by default, and once the Product Owner delegates authority ("handle the rest"), decide and execute across gates, scope, commitments, instruction files, and releases while recording the basis. Read `details/roles.md` first.
- **timed-waiting** When the Product Owner explicitly enables timed-waiting mode, state a concrete recommended default and schedule a one-shot 5-minute wakeup (`CronCreate` with `recurring: false`, cancelling via `CronDelete` on early reply) before ending a `Waiting for PO` turn; auto-advance on timeout except for irreversible or outward actions (`git push`, releases, deleting unmerged work, external writes). Read `details/gates.md` first.
- **po-as-developer** When the Product Owner builds directly, they participate as a co-Developer and `How` is shaped together.
- **stage-gates** Cross or return through a `Gate` only on explicit stage permission from the Product Owner, an authorized Master, or an active timed-waiting expiry; approving an output alone is not stage permission. Read `details/gates.md` first.
- **one-master** One Master session per project orchestrates its roles; any cross-project umbrella session only summarizes while facts stay in each project's `scrum/` logs.
- **who-gets-which-work** The Master owns orchestration and review — routing large or self-built diffs to clean-context `review` subagents and UX critiques to the read-only `stakeholder` agent, while `supporter` keeps the board and a Developer never reviews its own formal `Test`. Read `details/roles.md` first.
- **supporter-relay** The Supporter makes zero decisions: it performs requested non-source chores and passes the Product Owner's verbatim words (`PO (via Supporter): <words>` with date and session source) to the Master or Developer, with all decisions handled by the Master or Product Owner. Read `details/roles.md` first.
- **goal-fixed** Commitments (`Product`, `Product Goal`, `Definition of Done`, `Sprint Goal`) stay fixed unless empirical evidence justifies changing them; read the required `scrum-kernel` and `sprint-kernel` sources in full before drafting any Goal even in chat. Read `details/goal-fixed.md` first.
- **commitment-table** Keep each `Product`, `Product Goal`, and `Sprint Goal` in its single-row `Commitment` (`承诺`) table, `1.3` DoD guardrails in `Guardrail | Signal` and `Guardrail | Standard` tables, and `1.2` Sprint risks in `Risk | Question` so dual-host hooks inject them verbatim. Read `details/goal-fixed.md` first.

## The product log

- **one-product-log** Start every project, new or existing, from one `scrum/ProductBacklog.md` built with `ideo-scrum`'s `product-backlog-template.md` (no top metadata `>` line and no stage gates; leave past history to Git).
- **blank-page** If the Product statement or first Product Goal cannot yet be stated clearly, use `ideo-kernel` (`Empathize` and `Define`) rather than writing `TBD` (`no-tbd`). Read `details/product-log.md` first.
- **facts-then-questions** Look up repository facts yourself first; batch genuine questions in one numbered message, each with a recommended answer.
- **dod-in-product-log** Keep product-wide `Outcome Done` and `Output Done` standards in `1.3` of `ProductBacklog.md` (item-specific checks belong in acceptance criteria); each Sprint links `1.3` in `2.2` and names verification focus without weakening any guardrail.
- **stakeholder-table** Maintain stakeholder role cards in `2.1` (`Who | What they want | When to summon`) so the read-only `stakeholder` agent (or project-specific `.claude/agents/` cards) can inhabit one row per review; ask if empty.
- **architecture-map** Keep a top-level `flowchart TD` map in `2.2` including both human and AI actors; keep module/interface technical design out of `ProductBacklog.md` (`no-technical-design`).
- **numbers-not-ranks** `PBI-xxx` IDs only enumerate items uniquely and never encode priority; the Product Owner (or authorized Master) orders items, Developers estimate `Size`, and item `Status` lives exclusively in `ProductBacklog.md` `3.1` (`status-lives-here`). Read `details/product-log.md` first.
- **refine-in-sprint** Keep brief origins and draft criteria in `ProductBacklog.md` `Refinement`, finish refinement in `SprintBacklog.md` `2.2` without repeating criteria already written (`acceptance-written-once`), and place large lasting reference docs under repo-root `docs/` rather than inside `scrum/`.
- **fresh-at-review** At every Sprint Review move done items to `3.2` (linking `scrum/sprint/sprint-NN-<suffix>.md`), return unfinished ones to `3.1`, and delete stale prose (leaving change history to Git). Read `details/closing.md` first.

## Running a Sprint

- **sprint-folder** Bind each active Sprint 1-to-1 with its Git branch and `scrum/sprint-NN-<suffix>/SprintBacklog.md` (from `ideo-scrum`'s `sprint-backlog-template.md`); only one active Sprint folder exists on a branch, and the closing Git tag uses the same `sprint-NN-<suffix>` name. Read `details/sprint.md` first.
- **sprint-splitting** Split Sprints by serial trial-run contracts, verification complexity, and anti-chaos boundaries — never by human two-week fatigue habits; Sprints carry no calendar end date (`no-end-date`), and even half-hour changes use a brief Sprint (`small-sprint`). Read `details/sprint.md` first.
- **sprint-goal** Frame one observable end-state value `Sprint Goal` in `1.1` and `2-5` checkable `Risk | Question` pairs in `1.2` after reading the required `sprint-kernel` planning and method sources in full, then sign `Gate (Why → What)`. Read `details/sprint.md` first.
- **team-before-what** Whenever independent role sessions or isolated git worktrees are needed, the Master spins up the full team and their worktrees right after `Gate (Why → What)` and before opening `2. What`. Read `details/refinement.md` first.
- **sprint-what** In `2.1 Map`, draw a pure target-state experience `flowchart TD` only when needed (tagging `(PBI-xxx)` on affected steps, with zero Sprint `HMW`); in `2.2 Refinement`, freely record selected PBIs, Developer `Size`, scope redlines, `1.3` DoD verification focus, and frozen `Test` pass lines (`tests-criteria-first`) before `Gate (What → How)`. Read `details/refinement.md` first.
- **lightweight-how** In `3. How`, the Developer shapes a lightweight emergent plan sufficient to start building (diverging via `ideo-kernel` `Ideate` only when real multi-route tradeoffs exist, with no fixed work-item table), and builds within the git/action reach recorded at `Gate (How → Increment)`. Read `details/sprint.md` first.
- **increment-notes** Keep `4. Increment` (plus header `Now` and `Waiting for PO`) complete enough for a fresh session to resume from the log alone (`log-is-the-handoff`); keep developer self-checks in chapter 4, leave `## 5. Test` blank and stop at the end of chapter 4 to hand back to the Master, and explicitly `handback` out-of-scope discoveries to register as new PBIs first (`new-work-registered`). Read `details/handoff.md` first.
- **checkpoints** Inspect against the `Sprint Goal` at gates, when asked, or when stuck — and pull a live sync troubleshooting huddle (Daily Scrum style) whenever interactive unblocking helps. Read `details/sprint.md` first.
- **direct-file-review** Lasting documents and drafts may be written directly to disk files first so reviewers inspect and iterate on actual files, while preserving approved verbatim Product Owner words and third-party excerpts unchanged. Read `details/sprint.md` first.
- **reviewer-required** Having no gate between `4. Increment` and `5. Test` means the Master starts verification without pausing for permission — never that the Developer may cross into chapter 5 or self-dispatch formal `Test`; the Master protects its context by combining test/validator runners, clean-context code-review/adversarial subagents, live runtime/sandbox/browser probes, and read-only `stakeholder` critiques, recording fresh `Output Done` & AC evidence, `Outcome Done` signals, and `1.2` risk answers (`yes` / `no` / `not yet observed`; `check-script-misses`) before `Gate (Test → Close)`. Read `details/sprint.md` first.
- **close-the-sprint** At `Gate (Test → Close)`, compress the sprint log into `scrum/sprint/sprint-NN-<suffix>.md`, delete `scrum/sprint-NN-<suffix>/`, refresh `ProductBacklog.md`, save only high-leverage reusable Retro lessons as standalone memory entries (`retro-in-memory`, `disputed-points`), land Review + Retro in one closing commit, tag, fast-forward merge to `main`, and keep `git push` / releases behind explicit authorization (`outward-needs-consent`). Read `details/closing.md` first.

## The five modes and the IDEO log

- **open-ideo-log** Pull in `ideo-kernel` modes whenever user needs or quality criteria lack ready answers (observing concrete episodes first and asking the Product Owner naturally on blind spots): record 1–2 methods inline in the served log, or open `scrum/ideo-<suffix>/IdeoBacklog.md` (from `ideo-scrum`'s `ideo-backlog-template.md`) in parallel with Sprints at the top of `scrum/`, governed by 4 mode `Gate`s with no gate interrupting the `Prototype ↔ Test` tandem loop. Read `details/ideo-ending.md` first.
- **define-pov-and-hmw** In `IdeoBacklog.md` `2. Define`, capture both the `User | Need | Insight` table and four-part Point of View statement (`2.1`) plus `How Might We` launchpads (`2.2`). Read `details/ideo-ending.md` first.
- **diverge-first** Diverge with at least two methods (including an `ideo-kernel` `Ideate` method) when exploring competing concepts; isolate wide option sketches in fresh subagents and collide concrete shapes with the Product Owner's taste without inducing artificial voting. Read `details/ideo-ending.md` first.
- **prototype-and-ideo-close** Keep prototypes rough, quick, and strictly out of formal code Increments; an unlanded `scrum/ideo-<suffix>/` with prototypes stays at `scrum/ideo-<suffix>/` for as long as needed, and once landed or discarded closes via Review action (updating backlogs, leaving no archived IDEO doc) + Retro into project memory + deleting `scrum/ideo-<suffix>/` completely (no Git tag). Read `details/ideo-ending.md` first.

## The Scrum board

- **stateless-board** `scrum/ScrumBoard.html` is a stateless read-only view copied from `ideo-scrum`'s `scrum-board-template.html` and populated mechanically from live logs (`ProductBacklog.md`, `scrum/sprint-*/SprintBacklog.md`, `scrum/ideo-*/IdeoBacklog.md`, ignoring archived `scrum/sprint/`) by a cheap model or `supporter`. Read `details/board.md` first.

## About these rules

- **scrum-layout** `scrum/` holds only `ProductBacklog.md`, `ScrumBoard.html`, permanent Sprint archive folder `scrum/sprint/`, branch-bound active `scrum/sprint-NN-<suffix>/`, and parallel active `scrum/ideo-<suffix>/`; lasting large reference documents belong in repo-root `docs/`. Read `details/folders.md` first.
- **names-and-subagents** Use canonical terms (`product log`, `sprint log`, `IDEO log`, `PBI`, `role card`, `Gate`), ensure a `fresh-subagent` starts from its brief alone (not a fork), and consult `details/names.md` and `details/departures.md` when explaining terms or our single intentional departure from SGEP.
