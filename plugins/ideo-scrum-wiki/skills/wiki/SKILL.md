---
name: wiki
description: "Use when working as an ideo-scrum role (master, developer, supporter) after loading scrum-kernel or sprint-kernel, when creating or editing ProductBacklog.md, SprintBacklog.md, IdeoBacklog.md, or ScrumBoard.html, or when the user asks for the IDEO-Scrum Wiki (working conventions). Invoke this skill before acting; general Scrum or design questions without ideo-scrum do not summon it."
---

# IDEO-Scrum Knowledge Wiki

Shared working conventions for IDEO-Scrum roles (`master`, `developer`, `supporter`, read-only `stakeholder` — plus optional isolated sandbox experiencer Stakeholder cards). Core methodology and pure-skeleton templates live in `ideo-scrum`; `ideo-scrum-wiki` layers orchestration, delegation, 5-Gate workflows, `scrum/` layout, verification, board rules, and on-demand bias-free `second-opinion` (`advisor`, `effort: max`) with zero reverse coupling.

## How to Use This Knowledge Wiki

- **Open `_index.md` first, then `Read` before acting**: `_index.md` (`<= 6,144` B) is the single complete catalog of all topical nodes across `roles/`, `artifacts/`, `workflows/`, and `architecture/` (each `<= 6,144` B, ending in `## Related nodes`); resolve relative paths against this skill's `Base directory`.
- **Provenance & conflicts**: `L0` `ideo-scrum` > `L1` `RAW-01`..`RAW-12#X.Y` > `L2` `S28+`. Bullets end with compact `[<ID>, ...]` (e.g., `[RAW-04#1.2, SG2020]`; freshness in frontmatter `updated`); `(was X until YYYY-MM-DD)` marks high-risk retired rules; `CONFLICT:` awaits PO ruling.
- **Intentional departures**: When a rule does not fit, depart intentionally and log what and why in `SprintBacklog.md ## 4. Increment` or the active `IdeoBacklog.md` mode.
- **Host toggles**: Toggle via Claude `/plugin` (`ideo-scrum-wiki`) or DSH `config: { "rules": "off" }`; `IDEO_SCRUM_RULES=off` is headless control-arm only.

```mermaid
flowchart TD
    PO(["Product Owner (only required human)"])
    SM["Master (main orchestration, context guard, 100% delegable parity, Test routing)"]
    DEV["Developer (worktree sizing, 3-col Done | Slice How, prototypes, Increment)"]
    SH["Stakeholder (Tier-1 read-only reviewer or Tier-2 temp-sandbox experiencer, one 2.1 card)"]
    SU["Supporter (PO's secretary, 0-decision verbatim relay & routine board/log chores)"]
    IDEO["Shared toolbox: IDEO 5 modes & 5 mode Gates (1-2 inline, multi-step in <track>/scrum/ideo-*/)"]

    PO <--> SM
    PO -. "verbatim" .-> SU -. "PO (via Supporter)" .-> SM
    SM --> PB["<track>/scrum/ProductBacklog.md (scrum/ on single-root/.; Product, Goal, 1.3 DoD, 2.1 cards, 2.2 map, ## 3 PBIs)"]
    PB -- "1:1 branch & sprint-NN-*/" --> S1["1. Why: Sprint Goal & 2-5 Risk | Question"]
    S1 -- "Gate (Why -> What) + team/worktrees" --> S2["2. What: optional 2.1 Map + free-form 2.2 Refinement"]
    S2 -- "Gate (What -> How)" --> S3["3. How: minimal 3-col | Done | Slice | Actionable Plan |"]
    S3 -- "Gate (How -> Increment, git reach)" --> S4["4. Increment: build, Ch 4 notes, Dev stops hard"]
    DEV --> S2 & S3 & S4
    S4 -- "Gate (Increment -> Test)" --> S5["5. Test: Master routes independent checks & 3 ledgers"]
    SH -. "critique / sandbox run" .-> S5
    S5 -- "Gate (Test -> Close)" --> CL["Close: Review (del Sprint dir or closed IdeoBacklog+branch, keep unapplied ideo-*/ prototypes, refresh PB & docs/) + Retro memory + 1 commit to main"]
    SU -. "optional static HTML; live server auto-refreshes" .-> BD["scrum-board-server.py (live 1/N tracks) & scrum/ScrumBoard.html"]
    IDEO -. "on-demand" .-> PB & S1 & S3
```

## Catalog Entry (`_index.md`)

Read `_index.md` for the complete topical-node index and `## Where to start` routing map across the four semantic domains:

- **Roles & Authority (`roles/`)**: five-role loading & two-lane Monorepo track entry, SM context guard & tiered Workflows, 100% PO delegation ceiling, L1/L2/L3 escalation bounds & companion `second-opinion` (`advisor`) routing, PO's secretary Supporter relay (optional static board & log chores), two-tier Stakeholder review (read-only reviewer vs isolated sandbox experiencer).
- **Artifacts & Workspace (`artifacts/`)**: clean `<track>/scrum/` layout (zero Sprint archive files, `.ideo-scrum-tracks`), hook commitment/DoD/risk tables & out-of-repo `.track`/`.fp` lock, flat `## 3` `ProductBacklog.md`, live single/multi-track `scrum-board-server.py` & offline `ScrumBoard.html` + extraction rules, pure-skeleton templates.
- **Workflows & Gates (`workflows/`)**: 5 Sprint Gates & 5 IDEO mode Gates, timed waiting, setup/splitting, pre-`What` refinement, minimal 3-col `How`, Ch 4 build/handback & hard stop, log handoff, independent `Test`, Review/Retro closeout, IDEO discovery.
- **Architecture & Departures (`architecture/`)**: dual-plugin zero-coupling toggles, DSH runtime/chunking, and our single SGEP departure.
