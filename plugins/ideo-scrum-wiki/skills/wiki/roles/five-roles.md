---
name: five-roles
description: "Five IDEO-Scrum roles, mandatory kernel-loading order on role entry, project Master scope, and Developer execution boundaries."
aliases: ["role-entry", "po-as-developer", "one-master", "one-scrum-master", "role kernel loading", "opposite-side referee"]
sources: [RAW-01#1.1, RAW-01#1.2, RAW-01#2, RAW-02#1.1, RAW-02#1.2, RAW-02#1.3, RAW-02#2, RAW-03#1.2, RAW-04#1.2, RAW-05#1.1, RAW-06#1.1, RAW-07#1.1, RAW-07#1.2, RAW-08#1.4, SG2020, SGEP-2026.1, S28, S30, S31, S32, S33, S35, S36]
updated: "2026-12-12"
---

# Five Roles and Role Entry

Five roles divide IDEO-Scrum: one human Product Owner plus AI Scrum Master (`master`), Product Developer (`developer`), 0-decision Supporter (`supporter`), and read-only Stakeholder (`stakeholder`).

```mermaid
flowchart TD
    PO(["Product Owner (human)"]) <--> SM["Scrum Master (orchestrate & review)"]
    PO -. "verbatim" .-> SU["Supporter (0-decision)"] -. "PO (via Supporter)" .-> SM
    SM --> DEV["Developer (Size, How, Increment)"] & SH["Stakeholder (read-only card)"]
```

## Role Identities and Project Scope

- Only the PO (one person, no committee) must be human—owning value, goals, and rank (delegating duties, not accountability)—while AI amplifies other roles ([[departures]]); separating the Scrum Team (PO; SM writing `SprintBacklog.md` ch 1, 2, 5, Gates; Devs writing ch 3–4/Increments, [[team-and-refinement]]) from `Stakeholder`/`Supporter` bars self-checks (`opposite-side referee`). [source: RAW-01 §1.2, RAW-02 §1.2, RAW-02 §1.3, RAW-07 §1.1, SG2020, SGEP-2026.1, S35, S36 | as-of: 2026-12-12]
- No Designer role exists since all roles load `ideo-kernel` ([[ideo-discovery-and-prototypes]]) first: SM+PO lead `Empathize`/`Define`/`Test`; Devs share `Define` and drive `Ideate`/`Prototype`/`Test`. [source: RAW-02 §1.2, RAW-02 §2, RAW-05 §1.1, S28, S35 | as-of: 2026-12-12]
- One SM runs each project (`one-master`, `one-scrum-master`: conclusions first, fast impediments, no un-delegated ranking or building past audited 1–2 file edits, [[context-protection]], 100% PO parity, [[delegation-and-authority]]); cross-project sessions only summarize `scrum/` ([[scrum-workspace]]). [source: RAW-01 §1.2, RAW-02 §1.2, SG2020 | as-of: 2026-12-12]
- Under `po-as-developer`, treat `## 3. How` as a strawman (facts first, taste before plumbing, ch 4 station notes), let PO sign `Gate (How -> Increment)` syncing SM, and route `## 5. Test` to non-builder SM/reviewers ([[stage-gates]], [[independent-test]]). [source: RAW-02 §1.3, RAW-06 §1.1, SGEP-2026.1, S35, S36 | as-of: 2026-12-12]

## Mandatory Skill Loading and Cross-Plugin Naming

- On `role-entry`, thin host-agnostic prompts (`commands/master.md`, `commands/developer.md`, `commands/supporter.md`, `agents/stakeholder.md`) pair `# Identity` (`SG2020` SM + `SGEP-2026.1` roles minus human-only clauses, plus `# Guard the Pillars and the Values` on `master`/`developer`) with `# Code of Conduct` (was `commands/scrum-master.md` until 2026-12-12). [source: RAW-01 §1.1, RAW-02 §1.1, SG2020, SGEP-2026.1, S35, S36 | as-of: 2026-12-12]
- Load skills in order (`master`/`developer`: `ideo-kernel`, `scrum-kernel`, `sprint-kernel`; `supporter`/`stakeholder`: `ideo-kernel`, `scrum-kernel`; plus `ideo-scrum-wiki:wiki`/`wiki`), skipping preloads (DSH `/role` preloads `ideo-kernel`, `scrum-kernel`, `wiki` turn 1, `sprint-kernel` on demand, [[dual-host-architecture]]); `ideo-kernel` open-triggers while `scrum-kernel`/`sprint-kernel` are summon-only. [source: RAW-02 §1.1, RAW-05 §1.1, RAW-07 §1.2, S32, S35, S36 | as-of: 2026-12-12]
- Only `stakeholder` is a read-only subagent (`agents/stakeholder.md`, [[stakeholder-review]]); `master`, `developer`, `supporter` are commands (subagents drop `permissionMode`, `hooks`, `mcpServers`, `initialPrompt`). [source: RAW-02 §1.1, RAW-02 §2, RAW-07 §1.2, S35, S36 | as-of: 2026-12-12]
- Halt on skill load failure (never fake via raw reads); utility subagents (`Explore`, lint, tests, sketches) skip kernels (was all subagents until 2026-12-12); cross-plugin prose cites bare filenames (`product-backlog-template.md`, [[dual-host-architecture]]). [source: RAW-02 §1.1, RAW-07 §1.2, S31 | as-of: 2026-12-12]

## Product Developer Execution Boundary

- Devs join pre-`What` refinement to own `Size` ([[team-and-refinement]]), emergent `How` ([[lightweight-how-and-build]], accountable for Sprint Backlog and Output Done Increments, not the Sprint overall, [[commitments-and-dod]]), and `Ideate` plus disposable prototypes outside Increments ([[ideo-discovery-and-prototypes]]). [source: RAW-02 §1.3, RAW-02 §2, SG2020, SGEP-2026.1, S28, S35 | as-of: 2026-12-12]
- Honor scope and `Gate (How -> Increment)` Git bounds ([[stage-gates]]), keep `ProductBacklog.md` at `0 B` diff in normal worktrees ([[product-log]]), flag extra scope early, log ch 4 self-checks ([[session-handoff]]), and stop hard before `Gate (Increment -> Test)` leaving `Gate (Increment -> Test)` pending and `## 5. Test` blank ([[independent-test]]). [source: RAW-02 §2, RAW-03 §1.2, RAW-04 §1.2, RAW-08 §1.4, S31, S33 | as-of: 2026-12-12]
- Verify tools and worktree `cwd`/branch/`HEAD` before writing (`0 B` diff on `main`, no turn-end `cwd` switch; keep uncommitted SM edits on wakeup), treat peer messages as non-escalating ([[delegation-and-authority]]), and summon `stakeholder` only mid-build, not for `## 5. Test` or Review ([[stakeholder-review]]). [source: RAW-01 §1.2, RAW-02 §1.3, RAW-02 §2, S30, S31 | as-of: 2026-12-12]

## Related nodes

- [[context-protection]] (`roles/context-protection.md`) — SM routing
- [[delegation-and-authority]] (`roles/delegation-and-authority.md`) — parity
- [[team-and-refinement]] (`workflows/team-and-refinement.md`) — pre-What
- [[session-handoff]] (`workflows/session-handoff.md`) — ch 4 notes
- [[supporter-relay]] (`roles/supporter-relay.md`) — relay
- [[stakeholder-review]] (`roles/stakeholder-review.md`) — cards
- [[ideo-discovery-and-prototypes]] (`workflows/ideo-discovery-and-prototypes.md`) — modes
- [[departures]] (`architecture/departures.md`) — `only-po-human`
