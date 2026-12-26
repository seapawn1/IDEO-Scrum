# Quick start

One page, from an installed plugin to your first closed Sprint. You work in one Claude Code or DeepSeek Harness (DSH) session as the Product Owner, with the Scrum Master at your side. It assumes you know Scrum; the [glossary](glossary.md) explains the plugin's own terms.

## Before you start

- The plugin is installed ([README](../README.md#install), including optional `ideo-scrum-wiki` if you want the working conventions); if you already have an older version, follow the [upgrade instructions](../README.md#upgrade).
- Your project is a git repository (strongly recommended): without in-repo Sprint archive files or automatic Sprint tags, Sprint history lookup and non-reused PBI/Sprint numbering rely on Git commit history (plus any retained `sprint-*` tags). If it is not initialized yet, ask the Scrum Master to run `git init` for you.

## 1. Call the Scrum Master

In a Claude Code session:

```text
/ideo-scrum:master
```

This Claude Code command calls the IDEO, Scrum, and Sprint kernels in order (and loads `ideo-scrum-wiki:wiki` when the companion plugin is enabled) before starting work; you don't need to call them yourself. In a Git Monorepo with multiple product `scrum/` folders (or a single non-root sub-product), pass the target product's relative path on your first call (for example `/ideo-scrum:master packages/foo`, or `.` for the root product) or name the product in natural language to lock that session's track. See the [role rules](../plugins/ideo-scrum-wiki/skills/wiki/roles/five-roles.md) for the other roles.

In a new DSH **Standard** session opened in your project directory:

```text
/master
```

Say what you are building. In DSH, you can put the request after `/master` in the same message. You are the Product Owner: you decide the value and the direction, and the Scrum Master serves you.

## 2. Write the product log

The Scrum Master writes `scrum/ProductBacklog.md` with you: the product, the Product Goal, section 1.3 Definition of Done, and a few items. Usually it looks up the facts itself and puts what only you can decide into one numbered message, each question with a recommended answer. The top of chapter 1 looks like this:

```markdown
### 1.1 Product

| Commitment | Daily Quote: a small command that prints one quote a day. |
| --- | --- |

### 1.2 Product Goal

| Commitment | A morning ritual: a command you enjoy running every day. |
| --- | --- |
```

The Commitment rows hold your product statement and your goal word for word. They stay fixed unless empirical evidence invalidates them. An optional explanation below the table is not part of the commitment. If you cannot say yet what the product is or what its Product Goal should be, Empathize has not gone far enough: the Scrum Master works with you through the IDEO five modes (Empathize and Define) to fill the product log.

## 3. Open a Sprint

Ask the Scrum Master to open a Sprint and start Why. It gets a 1-to-1 branch and folder, `scrum/sprint-01-<name>/`, and moves across five stages governed by five explicit Gates (`Why → What`, `What → How`, `How → Increment`, `Increment → Test`, and `Test → Close`). Unless you delegate authority to the Master, each Gate waits for your explicit stage permission:

| Stage | What happens | Gate / Handoff |
| --- | --- | --- |
| Why | The Sprint Goal (`1.1`) and `Risk \| Question` pairs (`1.2`) are framed; the product log's `1.3` DoD applies | `Gate (Why → What)` (Master then spins up needed team sessions & worktrees) |
| What | An on-demand pure experience Map (`2.1`, zero HMW) and free-form Scrum Refinement (`2.2`, with frozen Test pass lines) settle scope | `Gate (What → How)` |
| How | The Developer shapes a lightweight 3-column `\| Done \| Slice \| Actionable Plan \|` plan sufficient to start building (1–2 crisp sentences in `Actionable Plan`, inline `(PBI-xxx)` tags in `Slice` on multi-PBI Sprints, sinking micro-decisions and file/pipe details to bullets below, pulling brainstorm-first IDEO Ideate on multi-route tradeoffs, and leaving column 1 `Done` blank while pending) | `Gate (How → Increment)` (records go-ahead and granted git reach) |
| Increment | The work is built (marking `How` column 1 `Done` strictly with `✓` as slices finish — blank when pending, never `[x]` — and keeping disposable prototypes outside the Increment) with chapter 4 self-checks and handoff notes; Developer stops here | `Gate (Increment → Test)` (hands off to non-builder verification) |
| Test | A non-builder reviews Output Done, ACs, Outcome signals, and `1.2` risk answers | `Gate (Test → Close)` (close, or return to rework) |

Read the lightweight plan in chapter 3, then sign `Gate (How → Increment)` stating the allowed git reach (such as local branch commits). Approving a plan alone is not stage permission: building starts only once the Gate is signed. Your first Sprint can be small; even half an hour's work gets one, with each step shrunk to a line or two.

## 4. Build and test

A Developer session (`/ideo-scrum:developer` in Claude Code, `/developer` in DSH) builds, or the Scrum Master does for tiny changes. Whoever builds, someone else reviews chapter 5 (`Test`): when the Master built or the diff is large, the Master dispatches a fresh read-only review subagent. Freeze the Test method and pass lines in `2.2` before running `Test` (pure documentation or convention reviews use Tier-1 read-only `stakeholder`, whereas changes touching interactive UX surfaces — CLI commands, UI/views, hooks/commands, session/state persistence, or install/migration — must include at least one Tier-2 hands-on experiencer trial inside an isolated `%TEMP%`/`/tmp` sandbox via a zero-setup sandbox sub-session embodying a section 2.1 role card, or an optional project `.claude/agents/` experience card); developer self-checks stay in chapter 4, and the Developer stops before `Gate (Increment → Test)` leaving chapter 5 blank until `Gate (Increment → Test)` opens independent `Test`. Chapter 5 traces every applicable Output Done guardrail and item criterion to evidence, records Outcome Done signals separately, and answers section `1.2` risk questions.

## 5. Close

A Sprint enters closeout once `Test` passes and `Gate (Test → Close)` is signed; a standalone `scrum/ideo-<name>/` discovery folder (initialized from `ideo-backlog-template.md` on `main`, the current branch, or an `ideo-<name>` branch, recording concise outer brainstorm takeaways and competing-option comparisons under `## 3. Ideate`, the settled proposal in unnumbered `### Proposal`, test evidence, and five mode Gates inline in `IdeoBacklog.md` alongside co-equal `prototype/` assets) enters closeout directly once its direction is landed or discarded, without needing a Sprint `Test` stage. Both share the exact same lightweight closeout actions: Review deletes the active `scrum/sprint-01-<name>/` folder whole (cleaning up any Sprint-internal disposable prototypes) or deletes closed `scrum/ideo-<name>/IdeoBacklog.md` and its merged branch while allowing unadopted or deferred unapplied `prototype/*` assets to remain in `ideo-<name>/` until a later Sprint lands or retires them (leaving no archive file or index), routes lasting specs to repo-root `docs/`, and refreshes `scrum/ProductBacklog.md` (recording outcomes or removing done cards from section `3`). Retro saves only high-leverage reusable lessons — plus negative results of rejected or abandoned items to avoid repeat dead ends — as standalone entries in project memory, never in an instruction file or a per-Sprint summary (with nothing reusable, save zero entries). One closing commit holds all repository changes from Review and Retro and merges directly into `main` with no automatic `sprint-*` tag by default (annotated tags are created only when you explicitly request one for a release or milestone, and any existing `sprint-*` tags are permanently retained — never run `git tag -d`); pushing waits for explicit authorization.

## Rules worth keeping

1. Cross or return through a `Gate` only on explicit stage permission from you, a delegated Master, or an opt-in timed-waiting expiry ([workflows/stage-gates.md](../plugins/ideo-scrum-wiki/skills/wiki/workflows/stage-gates.md), [workflows/timed-waiting.md](../plugins/ideo-scrum-wiki/skills/wiki/workflows/timed-waiting.md)).
2. `Gate (How → Increment)` records the build go-ahead and exact git reach ([workflows/lightweight-how-and-build.md](../plugins/ideo-scrum-wiki/skills/wiki/workflows/lightweight-how-and-build.md)).
3. Commitments stay fixed while plans stay lightweight and adaptable ([artifacts/commitments-and-dod.md](../plugins/ideo-scrum-wiki/skills/wiki/artifacts/commitments-and-dod.md)).
4. The Developer stops before `Gate (Increment → Test)` with chapter 5 blank, and the builder never reviews formal `Test` ([workflows/independent-test.md](../plugins/ideo-scrum-wiki/skills/wiki/workflows/independent-test.md)).
5. The log is the handoff: `Now` and `Waiting for PO` at the top of the sprint log plus chapter 4 notes let a fresh session resume without guesswork ([workflows/session-handoff.md](../plugins/ideo-scrum-wiki/skills/wiki/workflows/session-handoff.md)).

## Delegating to the Master

Once you trust the direction, you can delegate authority to the Master in writing: the Master's delegable ceiling matches yours 100% across Gates, scope, commitments, and closeout under human value accountability, governed by L1/L2/L3 escalation bounds ([roles/escalation-tiers.md](../plugins/ideo-scrum-wiki/skills/wiki/roles/escalation-tiers.md)): when you are present without delegation (L1), the Master asks you directly; when you are away under delegation on uncertain in-mandate tradeoffs (L2), the Master obtains a bias-free counter-view via companion `second-opinion` (dispatching read-only `advisor` at max reasoning effort, or Tier-1 read-only `stakeholder` with an explicit `2.1` card, `Subject matter expert (SME)`, or `Governance` identity) and decides with logged rationale; on L3 redlines (`git push`, public releases, deleting unmerged work, external writes, `Product`/`Product Goal` changes, overturning explicit taste rulings or vetoes, or major pivots, unless waived item-by-item in writing), the Master packages pros/cons and hard-stops for your approval — silence or timeout never authorizes L3. Separately, you can enable opt-in 5-minute timed-waiting mode, where the Master states a recommended default before waiting and auto-advances only that stated default after 5 minutes if no override arrives (never auto-executing irreversible outward or L3 actions). Record the delegation in the log, for example:

```text
Delegation, 2026-12-12: the Product Owner delegates stage Gates and scope/plan decisions for Sprint 01 to the Master; git push and public release wait for explicit Product Owner confirmation.
```

## When you are lost

- Ask "Where are we?": the Scrum Master reads `Now` and `Waiting for PO` and tells you.
- Open the board: ask the Scrum Master or Supporter to start the live read-only board (or add a `.claude/launch.json` preview), or run Python 3 (`python` or `python3`) from your project root with `python -I -X utf8 <plugin-root>/board/scrum-board-server.py --project .` (from your installed Claude plugin cache or DSH clone path; `plugins/ideo-scrum/board/scrum-board-server.py` inside this repository) and open `http://127.0.0.1:8765` (`--port <port>` changes the port) — it auto-discovers single-root or multi-`scrum/` Monorepo projects, updates automatically in place as logs or branches change, and holds the last clean view during mid-save edits with zero AI intervention. For a one-shot offline `file://` snapshot without a running server, pass `--write-static scrum/ScrumBoard.html` (omitting the path also defaults to `scrum/ScrumBoard.html` and exits immediately after writing), or let a separate `supporter` session (`/ideo-scrum:supporter` in Claude Code, `/supporter` in DSH) or an on-demand helper subagent in a single Scrum Master session write single-root `scrum/ScrumBoard.html` (following [`artifacts/stateless-board.md`](../plugins/ideo-scrum-wiki/skills/wiki/artifacts/stateless-board.md) and [`artifacts/board-extraction.md`](../plugins/ideo-scrum-wiki/skills/wiki/artifacts/board-extraction.md) without switching roles or interrupting mid-Sprint work; gitignored or tracked on `main` per repository policy, kept unchanged in Developer worktrees, and making zero network requests on `file://`).
- To find out what people want or explore solution options, use the IDEO five modes with the Scrum Master or Developer — or ask directly for `ideo-kernel` (multi-method or multi-session discovery opens `scrum/ideo-<name>/IdeoBacklog.md` on `main`, the current branch, or an `ideo-<name>` branch).
- To bring in an outside stakeholder view, summon a fresh Tier-1 read-only [`stakeholder`](../plugins/ideo-scrum/agents/stakeholder.md) subagent (or DSH `stakeholder` tool) with one role card from `scrum/ProductBacklog.md` section 2.1 for pure docs or rules, or dispatch a Tier-2 hands-on experiencer sub-session embodying that section 2.1 role card (or an optional project `.claude/agents/` experience card) inside an isolated `%TEMP%`/`/tmp` sandbox on interactive UX changes ([roles/stakeholder-sandbox.md](../plugins/ideo-scrum-wiki/skills/wiki/roles/stakeholder-sandbox.md)).
- For an unbiased independent second opinion on an open decision while `ideo-scrum-wiki` is enabled, ask explicitly in natural language or run `/second-opinion` (`/ideo-scrum-wiki:second-opinion` in Claude Code): [`second-opinion`](../plugins/ideo-scrum-wiki/skills/second-opinion/SKILL.md) strips prior discussion leanings and dispatches a fresh read-only [`advisor`](../plugins/ideo-scrum-wiki/agents/advisor.md) subagent at the host's highest available reasoning tier and `max` thinking effort.
