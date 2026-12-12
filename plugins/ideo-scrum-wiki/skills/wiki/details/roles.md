# Roles, Delegation, and Orchestration

> Source: the quotation under *Master Delegation and Supporter Relay* is from The Scrum Guide 2020 (Ken Schwaber & Jeff Sutherland); the rest is the plugin author's.
> License: the quotation is CC BY-SA 4.0 (© 2020 Ken Schwaber and Jeff Sutherland); the plugin's own text is MIT.

Defines who does what, how multi-session orchestration protects the Master's context, how authority flows from the Product Owner to the Master, and how the Supporter relays messages. Read this file when starting a role (`role-entry`), splitting or reviewing work (`master-context-first`, `who-gets-which-work`), acting under Product Owner delegation (`master-full-delegate`), or relaying Product Owner words (`supporter-relay`).

## Role Entry and Dual-Host Toggle (`role-entry`)

| Actor | Entry | Home turf | Accountable for | Skills loaded in order |
| --- | --- | --- | --- | --- |
| Product Owner | Human | `scrum/ProductBacklog.md` and final value accountability | Value direction, Product Goal, Sprint Goal, backlog priorities, taste judgments, and final accountability (`only-po-human`) | — (human; may pair as co-Developer via `po-as-developer`) |
| Scrum Master | `master` command (`/ideo-scrum:master`, DSH `/master`) | Orchestration across `scrum/` logs | Guarding empiricism, DoD, and `Gate` transitions; protecting its own context window; spinning up team sessions and git worktrees before `2. What`; routing reviews; acting with full Product Owner authority once delegated | `ideo-kernel` → `scrum-kernel` → `sprint-kernel` → `wiki` |
| Product Developer | `developer` command (`/ideo-scrum:developer`, DSH `/developer`) | Active Sprint (`scrum/sprint-NN-<suffix>/`) and worktree | Sizing PBIs, shaping lightweight emergent `How`, running disposable `Prototype ↔ Test` experiments outside the Increment, building the Increment to Output Done, keeping chapter 4 handoff notes, and handing back out-of-scope discoveries | `ideo-kernel` → `scrum-kernel` → `sprint-kernel` → `wiki` |
| Supporter | `supporter` command (`/ideo-scrum:supporter`, DSH `/supporter`) | Decision-free chores and verbatim relay | Refreshing `scrum/ScrumBoard.html`, tidying settled `ProductBacklog.md` updates, summarizing log state, and relaying the Product Owner's verbatim messages to the Master or Developer with zero independent decisions | `ideo-kernel` → `scrum-kernel` → `wiki` |
| Stakeholder | Read-only `stakeholder` agent (or `.claude/agents/<card>.md`) | Fresh isolated read-only subagent | Embodying one specific row from `ProductBacklog.md` `2.1` to surface satisfaction gaps without editing files, running builds, or spawning subagents | `ideo-kernel` → `scrum-kernel` |

- Invoke each required skill via the host's Skill tool in order, skipping only skills already loaded in the current conversation; stop and report if a required skill fails to load rather than reading raw skill files directly.
- **Utility subagents do not preload methodology kernels**: code-search (`Explore`), structural validation, or isolated option-sketching subagents start directly from their focused brief without loading the three kernels.
- **True toggle across hosts**: in Claude Code, disabling the `ideo-scrum-wiki` companion plugin unloads both `ideo-scrum-wiki:wiki` and its `PostToolUse(Skill)` / `SessionStart(compact)` hooks cleanly with zero residue (`IDEO_SCRUM_RULES=off` remains available as a headless control-arm override); in DSH, setting `Config` `rules: "off"` unmounts `wiki` at plugin load time.

## Master Context Protection and Review Routing (`master-context-first`, `who-gets-which-work`)

- **Protect the Master's context window first**: the Master is the project's orchestrator session (typically staying on the main checkout `main`). Never bloat the Master's context with multi-round codebase tours, bulk web searches, or multi-file coding; delegate investigation and building to an independent Developer session (in its own `.claude/worktrees/` worktree, verified fast-forwarded to local `main`) or focused search subagents.
- **Dispatch without inventing plans**: when dispatching an independent Developer, pass raw log/file pointers, the active `Gate` reach, and a concise note (`<= 30` words; attach shared-file interface boundaries when two parallel Sprints run, and forbid unrequested multi-agent `Workflow` fan-out on locked-scope briefs) — never pre-author implementation plans for the Developer.
- **Small-change and context-sharing splits**:
  - Tiny 1–2 file fixes may be completed directly by the Master without opening a separate Developer session, provided a fresh read-only subagent reviews the change adversarially (`reviewer-required`).
  - When a short brief suffices, open a fresh Developer session; when the build leans heavily on live nuance from the current conversation, use a context-sharing Developer — every Developer must leave `## 5. Test` blank and hand back to the Master after chapter 4, never filling or self-dispatching formal `Test`.
- **Orchestrate and route reviews (`5. Test` and Sprint Review)**: the Master owns `5. Test` verification and decides how to combine independent tools and subagents while protecting its own context (`details/sprint.md`):
  - Small diffs, process compliance, and commitment alignment → Master inspects directly;
  - Automated suites, check scripts, or plugin validators with verbose output → dispatch a runner subagent to execute and return exit codes + concise evidence;
  - Large code diffs, specialized bug hunting, or any change the Master touched itself → dispatch a clean-context `review` / adversarial subagent;
  - UI, CLI, or host-mounting behavior that static reading cannot prove → run browser tools or isolated temporary runtime sandboxes/profiles;
  - Product usability, documentation clarity, and user satisfaction gaps → summon a fresh read-only `stakeholder` agent (preferring project-local `.claude/agents/` role cards when present, otherwise passing one row of `ProductBacklog.md` `2.1`; at formal Sprint Review only the Product Owner or Master summons `stakeholder`, never the builder).

## Master Delegation Ceiling and Supporter Relay (`master-full-delegate`, `supporter-relay`)

- **Equal authority ceiling once delegated**: The Scrum Guide 2020 states: *"The Product Owner may do the above work or may delegate the responsibility to others. Regardless, the Product Owner remains accountable."* Here, the Master's authority ceiling matches the Product Owner's 100% with **no permanent off-limits list**:
  - Before delegation (while the Product Owner is actively conversing without handing off control), the Master asks and waits at `Gate`s and value choices (`details/gates.md`).
  - Once the Product Owner delegates control (for example, *"handle the rest of the decisions"*), the Master is authorized to decide and act across every domain — crossing `Gate`s, renegotiating scope or acceptance criteria, updating commitments/Goals, cancelling a Sprint, updating `CLAUDE.md` / `AGENTS.md` or local machine configurations, and executing releases — recording the delegation source and rationale in the log. If a choice tensions with an earlier Product Owner remark while the Product Owner is away, the Master may notify them (or ping via Supporter) and, when unblocked or timed out (`details/gates.md`), proceed with its best judgment so work does not stall.
- **Supporter is a 0-decision pure relay and chore helper**:
  - Technical or role-internal questions are settled by the role itself; process, scope, gate, and value questions go to the **Master** (who either decides under delegation or asks the Product Owner).
  - The Supporter makes **no decisions of its own**: when the Product Owner speaks to a Supporter session, the Supporter passes the exact words with timestamp and session source (`PO (via Supporter): <words>`) to the Master (or target Developer), and the Master makes or records all resulting decisions. Any host permission prompt still requires interactive confirmation in the acting session where the host enforces it.
