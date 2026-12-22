---
name: session-handoff
description: "Markdown logs as the sole cross-session handoff ledger, live Now and Waiting for PO headers, chapter 4 notes, checkpoints, and ad-hoc Daily Scrums."
aliases: ["log-is-the-handoff", "increment-notes", "Now / Waiting for PO", "checkpoints", "ad-hoc Daily Scrum", "post-compaction reread", "ticket-session decoupling", "staggered log writes", "compact-over-handoff"]
sources: [RAW-01#1.1, RAW-01#1.3, RAW-02#1.2, RAW-02#1.3, RAW-04#1.2, RAW-04#1.3, RAW-06#1.1, RAW-07#1.1, RAW-08#1.1, RAW-08#1.4, RAW-08#1.5, SG2020, SGEP-2026.1, S30, S31, S32, S33, S34, S35]
updated: "2026-12-22"
---

# Cross-Session Log Handoff, Checkpoints, and Daily Scrum Huddles

Because AI sessions end, compact, or span tools, the Markdown log on disk is the sole handoff ledger (`log-is-the-handoff`). Live top headers and Chapter 4 notes let any fresh session resume mid-Sprint without chat history, pairing checkpoints with ad-hoc Daily Scrum huddles.

## The Log as Sole Handoff Ledger (`log-is-the-handoff`)

- Treat `SprintBacklog.md` and `IdeoBacklog.md` ([[ideo-discovery-and-prototypes]]) as the single factual ledger across compactions, fresh sessions, and cross-tool runs (`ticket-session decoupling`): decoupling Markdown/Git state from chat windows loses zero state without an external database. [RAW-04#1.3, S35]
- Keep top headers live (`Now / Waiting for PO`): update `> Started | Branch | PO | SM | Dev` (or `> Opened | Question | For | Owner`), `> Now:` (stage and latest decision), and `> Waiting for PO:` (pending questions, or `None`) whenever status changes. [RAW-04#1.3]
- Serialize cross-worktree edits when SM on `main` and a `.claude/worktrees/` Dev share `SprintBacklog.md` (`staggered log writes`): SM confirms the worker is `idle` before writing across directories (or hands verbatim Markdown to commit first), and a woken worker checks `git status`/`git diff` to keep uncommitted SM edits intact. [RAW-02#1.3, RAW-04#1.3, S30, S31, S34, S35]
- After compaction, resumption, or `git merge --ff-only main` (`post-compaction reread`), reread the active log, target source files, pure-skeleton template, and canonical kernel/method files on disk (plus `git status`/`git diff`) before drafting `## 1. Why` commitments, `§1.2` risks, or resuming `## 4. Increment` — summaries lag recent turns and fast-forwards shift baseline counts ([[commitments-and-dod]]). [RAW-01#1.3, RAW-04#1.3, RAW-08#1.5, S30, S32, S33]
- Prefer targeted `/compact` stating what to retain over replacing a deep session (`compact-over-handoff`, paired with `post-compaction reread`), never ping `working` or PO-pairing sibling sessions (wait for reactive `idle` or planned sync, [[context-protection]]), and batch human confirmations into one round with recommended defaults. [RAW-02#1.2, RAW-04#1.3, RAW-08#1.5]

## Chapter 4 Running Record (`increment-notes`)

- Record build changes, empirical plan revisions, intentional convention deviations ([[terms-and-templates]]), resumable breakpoints, and developer self-check outputs inside `SprintBacklog.md ## 4. Increment`. [RAW-01#1.1, RAW-04#1.3]
- During multi-station reviews or `po-as-developer` walkthroughs ([[five-roles]]), flush verbatim PO taste decisions and PO-approved mid-build changes to `§2.2` writable/read-only bounds into `## 4. Increment` with local commits every few stations, preventing compaction loss so [[independent-test]] audits the updated scope. [RAW-04#1.3, RAW-06#1.1, S35]
- Keep developer self-tests inside `## 4. Increment` and stop hard before `Gate (Increment -> Test)` ([[stage-gates]], [[increment-and-handback]]), leaving that Gate pending and `## 5. Test` blank until formal [[independent-test]] opens. [RAW-04#1.2, RAW-04#1.3, RAW-08#1.1, RAW-08#1.4]

## Checkpoints and Synchronous Daily Scrum Huddles

- Because AI work moves in conversation turns rather than 24-hour cycles, trigger `checkpoints` at [[stage-gates]], PO inquiries, and any *stuck* state: waiting on a decision, hitting a blocker, failing twice with the same approach, or seeing `## 3. How` drift from the `Sprint Goal` (an AI operating note, not a Scrum departure, [[departures]]). [RAW-04#1.3, RAW-07#1.1, SG2020]
- Pair checkpoints with on-demand `ad-hoc Daily Scrum` huddles: when knotty blockers or cross-role direction tangles emerge, PO or SM pulls active roles into an immediate short huddle to surface and clear impediments together. [RAW-04#1.3, RAW-07#1.1, SGEP-2026.1]

## Related nodes

- [[context-protection]] (`roles/context-protection.md`) — reactive idle wakeups
- [[increment-and-handback]] (`workflows/increment-and-handback.md`) — Ch 4 pre-Test hard stop
- [[independent-test]] (`workflows/independent-test.md`) — Ch 5 independent audit
- [[stage-gates]] (`workflows/stage-gates.md`) — five Sprint Gates
- [[timed-waiting]] (`workflows/timed-waiting.md`) — 5-min soft-gate timer
- [[stateless-board]] (`artifacts/stateless-board.md`) — live header scan
- [[commitments-and-dod]] (`artifacts/commitments-and-dod.md`) — Goal reread
- [[five-roles]] (`roles/five-roles.md`) — Ch 4 pairing
- [[departures]] (`architecture/departures.md`) — AI notes vs departures
