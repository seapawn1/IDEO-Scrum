# Team Setup, `2.1 Map`, and `2.2 Refinement`

Covers spinning up the team before `2. What`, on-demand pure experience mapping in `2.1`, and free-form Scrum refinement in `2.2` (`team-before-what`, `sprint-what`).

## Spin Up the Team and Worktrees Before `2. What` (`team-before-what`)

- Right after `Gate (Why → What)` is signed and **before** opening `2. What`, if independent role sessions (such as a dedicated Developer) are needed for the Sprint, the Master launches the team sessions and sets up their isolated git worktrees (`.claude/worktrees/`, verified fast-forwarded to local `main`) while the Master stays on the main checkout.
- Having the Developer present from the start of `2. What` eliminates second-hand telephone distortion during refinement and keeps sizing (`Size`) in Developer hands. Small Sprints handled directly by the Master skip extra session setup.

## `2.1 Map` and Free-Form `2.2 Refinement` (`sprint-what`)

- **`2.1 Map` (on-demand pure target-state experience map, zero Sprint `HMW`)**:
  - When the Sprint changes user or actor experience flows, sketch a top-down target-state `flowchart TD` (consulting `sprint-map` in `sprint-kernel`) and optionally tag `(PBI-xxx)` on affected steps; omit or keep minimal for purely internal plumbing Sprints.
  - Standing `HMW` tables do **not** belong in `SprintBacklog.md` (`HMW` lives in `ideo-kernel` and `IdeoBacklog.md` `2.2`; `details/ideo-ending.md`).
- **`2.2 Refinement` (intentionally blank template, structured freely by Scrum theory)**:
  - The template imposes no rigid table in `2.2` so refinement never degenerates into filling four cells and skipping real boundaries.
  - Record selected PBIs (as a clean table with a `PBI` column, a `Selected PBIs:` line, or clear item headings), Developer `Size` estimates, item-level acceptance criteria (without repeating criteria already in `ProductBacklog.md`), explicit out-of-scope redlines and cross-item dependencies, a link to `../ProductBacklog.md` (`1.3` Definition of Done) with verification focus, and frozen `5. Test` methods and pass lines (`tests-criteria-first`).
  - Route any unresolved question about what users want into `ideo-kernel` discovery (`details/ideo-ending.md`), confirm zero ambiguity remains between Product Owner and Developer, and sign `Gate (What → How)` (`details/gates.md`).
