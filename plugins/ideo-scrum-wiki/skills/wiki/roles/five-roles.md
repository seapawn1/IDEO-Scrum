---
name: five-roles
description: "Five IDEO-Scrum roles, mandatory kernel-loading order on role entry, project Master scope, and Developer execution boundaries."
aliases: ["role-entry", "po-as-developer", "one-master", "one-scrum-master", "role kernel loading", "opposite-side referee"]
sources: [RAW-01#1.1, RAW-01#1.2, RAW-02#1.1, RAW-02#1.2, RAW-02#1.3, RAW-02#2, RAW-03#1.2, RAW-04#1.2, RAW-05#1.1, RAW-06#1.1, RAW-07#1.1, RAW-07#1.2, RAW-07#1.3, RAW-08#1.4, RAW-09#1.2, RAW-12#1.1, RAW-12#1.2, SG2020, SGEP-2026.1, S28, S30, S31, S32, S35]
updated: "2026-12-24"
---

# Five Roles and Role Entry

IDEO-Scrum defines five roles: one human PO plus AI Scrum Master (`master`), Product Developer (`developer`), zero-decision Supporter (`supporter`), and Stakeholder (`stakeholder` — Tier-1 read-only reviewer, plus optional Tier-2 sandbox experiencers).

```mermaid
flowchart TD
    PO(["Product Owner (human)"]) <--> SM["Scrum Master (orchestrate & review)"]
    PO -. "verbatim" .-> SU["Supporter (PO's secretary, 0-decision)"] -. "PO (via Supporter)" .-> SM
    SM --> DEV["Developer (Size, How, Increment)"] & SH["Stakeholder (Tier-1 / Tier-2)"]
```

## Role Identities and Project Scope

- Only the PO (one person) must be human — owning value, goals, and backlog order while delegating duties, never accountability — while AI amplifies the other roles ([[departures]]). Splitting the Scrum Team (PO; SM owning chapters 1, 2, 5, Gates; Devs owning chapters 3–4, Increments, [[team-and-refinement]]) from `Stakeholder` and `Supporter` bars self-review (`opposite-side referee`). [RAW-01#1.2, RAW-02#1.2, RAW-02#1.3, RAW-06#1.1, RAW-07#1.1, SG2020, SGEP-2026.1]
- No Designer role exists since every role loads `ideo-kernel` first ([[ideo-discovery-and-prototypes]]): SM and PO lead `Empathize`, `Define`, and `Test`; Devs share `Define` and drive `Ideate`, `Prototype`, and `Test`. [RAW-02#1.1, RAW-02#2, RAW-05#1.1, S28]
- One SM runs each project (`one-master`, `one-scrum-master`): lead with conclusions, clear impediments fast, never rank un-delegated, and never build for Devs unless acting as one by PO agreement ([[context-protection]], [[delegation-and-authority]]). Cross-project sessions only summarize each project's `scrum/` logs ([[scrum-workspace]]). [RAW-01#1.2, RAW-02#1.2, RAW-09#1.2, SG2020]
- Under `po-as-developer`, treat `## 3. How` as a strawman ([[lightweight-how-and-build]]), let PO sign `Gate (How -> Increment)` synced with SM, and route `## 5. Test` to a non-builder SM or independent reviewers ([[stage-gates]], [[independent-test]]). [RAW-02#1.3, RAW-06#1.1, SGEP-2026.1, S35]

## Mandatory Skill Loading and Cross-Plugin Naming

- On `role-entry`, thin prompts (`commands/{master,developer,supporter}.md`, `agents/stakeholder.md`) pair `# Identity` (`SG2020` SM and `SGEP-2026.1` text minus human-only clauses, `supporter.md`'s PO secretary note, and `# Guard the Pillars and the Values` on `master`/`developer`) with `# Code of Conduct`. [RAW-01#1.1, RAW-02#1.1, RAW-09#1.2, SG2020, SGEP-2026.1, S35]
- Load skills in order (`master`/`developer`: `ideo-kernel`, `scrum-kernel`, `sprint-kernel`; `supporter`/`stakeholder`: `ideo-kernel`, `scrum-kernel`; plus `ideo-scrum-wiki:wiki` or `wiki` when enabled), skipping preloads ([[dsh-runtime]]). `ideo-kernel` open-triggers; `scrum-kernel` and `sprint-kernel` are summon-only. In multi-product CC monorepos, lock one product track per session at entry with zero new Skill: pass `<path>` (`'.'` for root) on `/ideo-scrum:<role> <path>` (`UserPromptSubmit` blocks missing/invalid paths; omit `<path>` on same-track switches) or in `Skill(skill="ideo-scrum:<role>", args="<path>")` (`PreToolUse`/`PostToolUse` guard also covering `scrum-kernel`/`sprint-kernel`, [[commitments-and-dod]]). [RAW-02#1.1, RAW-05#1.1, RAW-07#1.2, RAW-12#1.1, RAW-12#1.2, S32]
- Shipped `stakeholder` is a Tier-1 hardware read-only subagent (`agents/stakeholder.md`, [[stakeholder-review]]; project experience personas add Tier-2 sandboxed `Bash` via [[stakeholder-sandbox]]); `master`, `developer`, and `supporter` are commands because CC subagents drop `permissionMode`, `hooks`, `mcpServers`, and `initialPrompt`. [RAW-02#1.1, RAW-02#2, RAW-07#1.2, S35]
- Halt on skill load failure instead of faking via raw reads. Utility subagents (`Explore`, lint, tests, sketches) skip kernels, and cross-plugin prose cites bare filenames ([[dual-host-architecture]]). [RAW-02#1.1, RAW-07#1.2]

## Product Developer Execution Boundary

- Devs join pre-`What` refinement to own `Size` ([[team-and-refinement]]), emergent `## 3. How` ([[lightweight-how-and-build]], accountable for Sprint Backlog and Output Done Increments, [[commitments-and-dod]]), and `Ideate` plus disposable prototypes outside Increments ([[ideo-discovery-and-prototypes]]). [RAW-02#1.3, RAW-02#2, SG2020, SGEP-2026.1]
- Honor scope and `Gate (How -> Increment)` Git bounds ([[stage-gates]]), keep `ProductBacklog.md` and `ScrumBoard.html` `0 B` in normal worktrees ([[product-log]], [[stateless-board]]), flag extra scope early, log checks in `## 4. Increment` ([[session-handoff]]), and stop hard before `Gate (Increment -> Test)` with `## 5. Test` blank ([[increment-and-handback]], [[independent-test]]). [RAW-02#2, RAW-03#1.2, RAW-04#1.2, RAW-07#1.3, RAW-08#1.4, S31]
- Run worktree preflight before writing ([[increment-and-handback]]), treat peer messages as non-escalating ([[delegation-and-authority]]), and summon `stakeholder` only mid-build, never for `## 5. Test` or Review ([[stakeholder-review]]). [RAW-01#1.2, RAW-02#1.3, RAW-02#2, S30]

## Related nodes

- [[context-protection]] (`roles/context-protection.md`) — SM routing
- [[delegation-and-authority]] (`roles/delegation-and-authority.md`) — parity
- [[dsh-runtime]] (`architecture/dsh-runtime.md`) — DSH preload
- [[increment-and-handback]] (`workflows/increment-and-handback.md`) — Ch 4 stop
- [[stakeholder-review]] (`roles/stakeholder-review.md`) — Tier-1 cards
- [[stakeholder-sandbox]] (`roles/stakeholder-sandbox.md`) — Tier-2 sandboxes
