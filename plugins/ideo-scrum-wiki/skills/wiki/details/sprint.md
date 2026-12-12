# Running a Sprint

> Source: quotations are from The Scrum Guide 2020 (Ken Schwaber & Jeff Sutherland), named where they appear.
> License: quotations are CC BY-SA 4.0 (© 2020 Ken Schwaber and Jeff Sutherland); the plugin's own text is MIT.

Details for opening, planning, building, and verifying a Sprint (`sprint-folder`, `sprint-splitting`, `sprint-goal`, `lightweight-how`, `checkpoints`, `direct-file-review`, `reviewer-required`).

```mermaid
flowchart TD
    OPEN["1:1 branch & scrum/sprint-NN-<suffix>/SprintBacklog.md"] --> WHY["1. Why: 1.1 Sprint Goal + 1.2 Risk | Question"]
    WHY --> G1{"Gate (Why -> What)<br/>PO, delegated Master, or timed waiting"}
    G1 -- "Master spins up team sessions & git worktrees first" --> WHAT["2. What: 2.1 on-demand pure experience Map (zero HMW)<br/>+ 2.2 free-form Scrum Refinement & frozen Test pass lines"]
    WHAT --> G2{"Gate (What -> How)"}
    G2 --> HOW["3. How: Developer lightweight emergent plan (Ideate when tradeoffs exist)"]
    HOW --> G3{"Gate (How -> Increment)<br/>records granted git & action reach"}
    G3 --> INC["4. Increment: build, disposable prototypes outside Increment, Ch 4 self-checks & handoff notes<br/>(checkpoints & live huddles when stuck; handback out-of-scope discoveries)"]
    INC -- "direct role handoff (no gate)" --> TEST["5. Test: Master routes independent review (direct, review subagent, or stakeholder)<br/>Output Done & ACs + Outcome signals + 1.2 risk answers"]
    TEST -. "fix minor flaws & re-test, or cross Gate to return" .-> INC
    TEST --> G4{"Gate (Test -> Close)"}
    G4 --> CLOSE["Close: Review compresses into scrum/sprint/sprint-NN-<suffix>.md + delete active folder<br/>+ refresh ProductBacklog + Retro to memory + 1 closing commit & tag"]
```

## Opening and Splitting Sprints (`sprint-folder`, `sprint-splitting`)

- **1-to-1 branch binding**: each active Sprint owns one matching Git branch and one `scrum/sprint-NN-<suffix>/SprintBacklog.md` (created from `ideo-scrum`'s `sprint-backlog-template.md`, numbered `01`, `02`, …); at most one active Sprint folder exists on a branch, and the closing Git tag uses the same `sprint-NN-<suffix>` name.
- **Session-paced, split by verification and structure**: AI works by conversation rather than calendar days, so Sprints carry no calendar end date (`no-end-date`), and even half-hour tasks run through a compact Sprint (`small-sprint`). Split work across two Sprints only when an earlier Increment must merge first for live trial-run verification, when single-pass verification would grow chaotic, or when clean review isolation is needed — never out of human two-week fatigue habits. When running two parallel Sprints, separate "changing core conventions" from "adding independent capability" and lock shared-file merge order upfront.

## Mandatory Pre-Reading and Lightweight `How` (`sprint-goal`, `lightweight-how`)

- **Before drafting `1. Why`, `2. What`, or `3. How` (even in chat)**: read in full this `wiki` skill, `details/goal-fixed.md`, `details/gates.md`, `details/refinement.md`, and `scrum-event-sprint-planning.md` in `sprint-kernel`, plus:
  - For **`1. Why`**: `scrum-artifact-sprint-backlog.md` in `scrum-kernel`, `end-state-goal` and `risk-questions` in `sprint-kernel`, and `ProductBacklog.md` `1.2` (`Product Goal`).
  - For **`2. What`**: `scrum-artifact-product-backlog.md` in `scrum-kernel`, `details/product-log.md`, and `sprint-map` in `sprint-kernel` when sketching `2.1 Map`.
  - For **`3. How`**: when genuine multi-route design or technical tradeoffs exist, also read `ideate` mode and `cross-domain-reference-scan` / `independent-solution-sketches` in `ideo-kernel`.
- **Lightweight emergent `How`**: in chapter 3, the Developer shapes an actionable plan sufficient to begin building — key technical choices, tradeoffs, and known risks, with **no** fixed four-column work-item table — and adapts the plan throughout execution as more is learned. Build only within the git and action reach recorded at `Gate (How → Increment)` (`details/gates.md`).

## Checkpoints, Direct File Review, and Independent `Test` (`checkpoints`, `direct-file-review`, `reviewer-required`)

- **Checkpoints and live sync huddles**: inspect progress against `1.1 Sprint Goal` at stage gates, when asked, or when stuck (awaiting an external blocker or decision, failing twice with the same approach, or discovering the current `How` cannot achieve the `Sprint Goal`); interactive live troubleshooting huddles (Daily Scrum style) with the Product Owner and roles remain valuable whenever unblocking benefits from direct dialogue.
- **Direct file drafting and review**: drafts of lasting documents or protocols may be written directly to workspace files first so reviewers inspect and iterate on real files in place; keep already-approved verbatim Product Owner statements and third-party source excerpts untouched.
- **Frozen `Test` criteria and independent verification**:
  - Commit verification focus (linking `../ProductBacklog.md` `1.3`) and `Test` pass lines in `2.2 Refinement` before running `5. Test`, and never lower criteria after seeing results (`tests-criteria-first`).
  - Developer self-checks stay in `4. Increment`; crossing into `5. Test` is a direct handoff to a non-builder reviewer — the Master (routing large or self-built diffs to clean-context `review` subagents and UX critiques to read-only `stakeholder`; `details/roles.md`).
  - When an automated check script produces a false alarm or miss, investigate each case against what the conventions actually require and record why before adjusting the script (`check-script-misses`).
  - In `5. Test`, record fresh or cited evidence (bound to exact commit SHAs) for every applicable `Output Done` guardrail and acceptance criterion, list `Outcome Done` signals separately (`not yet observed` when long-horizon), and answer every `1.2` `Risk | Question` (`yes` / `no` / `not yet observed`).
