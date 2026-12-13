---
name: wiki
description: "Use when working as an ideo-scrum role (master, developer, supporter) after loading scrum-kernel or sprint-kernel, when creating or editing ProductBacklog.md, SprintBacklog.md, IdeoBacklog.md, or ScrumBoard.html, or when the user asks for the IDEO-Scrum Wiki (working conventions). Invoke this skill before acting; general Scrum or design questions without ideo-scrum do not summon it."
---

# IDEO-Scrum Knowledge Wiki

Shared working conventions for IDEO-Scrum roles (`master`, `developer`, `supporter`, read-only `stakeholder`). Core methodology and pure-skeleton templates live in `ideo-scrum`; `ideo-scrum-wiki` layers orchestration, delegation, 5-Gate workflows, `scrum/` layout, verification, and board rules with zero reverse coupling.

## How to Use This Knowledge Wiki

- **Open `_index.md` first, then `Read` before acting**: `_index.md` (`<= 6,144` B) is the single complete catalog of all 22 topical nodes across `roles/`, `artifacts/`, `workflows/`, and `architecture/` (each `<= 6,144` B, ending in `## Related nodes`); resolve relative paths against this skill's `Base directory`.
- **Provenance & conflicts**: `L0` `ideo-scrum` > `L1` `RAW-01`..`RAW-10` `§X.Y` > `L2` `S28+`. Bullets cite `[source: <ID> | as-of: YYYY-MM-DD]`; `(was X until YYYY-MM-DD)` marks retired rules; `CONFLICT:` awaits PO ruling.
- **Intentional departures**: When a rule does not fit, depart intentionally and log what and why in `SprintBacklog.md ## 4. Increment` or the active `IdeoBacklog.md` mode.
- **Host toggles**: Toggle via Claude `/plugin` (`ideo-scrum-wiki`) or DSH `config: { "rules": "off" }`; `IDEO_SCRUM_RULES=off` is headless control-arm only.

```mermaid
flowchart TD
    PO(["Product Owner (only required human)"])
    SM["Master (main orchestration, context guard, 100% delegable parity, Test routing)"]
    DEV["Developer (worktree sizing, 2-col Slice How, prototypes, Increment)"]
    SH["Stakeholder (fresh read-only subagent with one 2.1 role card)"]
    SU["Supporter (PO's secretary, 0-decision verbatim relay & board/log chores)"]
    IDEO["Shared toolbox: IDEO 5 modes & 5 mode Gates (1-2 inline, multi-step in scrum/ideo-*/)"]

    PO <--> SM
    PO -. "verbatim" .-> SU -. "PO (via Supporter)" .-> SM
    SM --> PB["scrum/ProductBacklog.md (Product, Goal, 1.3 DoD, 2.1 cards, 2.2 map, 3.1 PBIs)"]
    PB -- "1:1 branch & sprint-NN-*/" --> S1["1. Why: Sprint Goal & 2-5 Risk | Question"]
    S1 -- "Gate (Why -> What) + team/worktrees" --> S2["2. What: optional 2.1 Map + free-form 2.2 Refinement"]
    S2 -- "Gate (What -> How)" --> S3["3. How: minimal 2-col | Slice | Actionable Plan |"]
    S3 -- "Gate (How -> Increment, git reach)" --> S4["4. Increment: build, Ch 4 notes, Dev stops hard"]
    DEV --> S2 & S3 & S4
    S4 -- "Gate (Increment -> Test)" --> S5["5. Test: Master routes independent checks & 3 ledgers"]
    SH -. "critique" .-> S5
    S5 -- "Gate (Test -> Close)" --> CL["Close: Review to scrum/sprint/ + README.md + refresh backlog + Retro memory + 1 commit/tag"]
    CL -. "derived HTML" .-> BD["scrum/ScrumBoard.html (active logs + scrum/sprint/README.md)"]
    IDEO -. "on-demand" .-> PB & S1 & S3
```

## Catalog Entry (`_index.md`)

Read `_index.md` for the full 22-node index and `## Where to start` routing map across the four semantic domains:

- **Roles & Authority (`roles/`)**: five-role loading, SM context guard & tiered Workflows, 100% PO delegation ceiling, PO's secretary Supporter relay, read-only Stakeholder review.
- **Artifacts & Workspace (`artifacts/`)**: clean `scrum/` layout + `scrum/sprint/README.md`, hook commitment/DoD/risk tables, chunked `ProductBacklog.md`, offline `ScrumBoard.html` & extraction rules, pure-skeleton templates.
- **Workflows & Gates (`workflows/`)**: 5 Sprint Gates & 5 IDEO mode Gates, timed waiting, setup/splitting, pre-`What` refinement, minimal 2-col `How` & build hard stop, log handoff, independent `Test`, Review/Retro closeout, IDEO discovery.
- **Architecture & Departures (`architecture/`)**: dual-plugin zero-coupling toggles and our single SGEP departure.
