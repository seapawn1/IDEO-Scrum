# Stage Gates and Timed-Waiting Mode

Read this file before crossing or returning through a `Gate` in `SprintBacklog.md` or `IdeoBacklog.md`, or when running under timed-waiting authorization (`stage-gates`, `timed-waiting`). `ProductBacklog.md` is a continuous living ledger and carries no stage gates.

## Four Sprint Gates and Four IDEO Mode Gates (`stage-gates`)

- **Sprint logs (`SprintBacklog.md`) carry four explicit gates**:
  1. `Gate (Why → What)` at the end of chapter 1 (`1. Why`) — confirms `1.1 Sprint Goal` and `1.2 Risk & Fear Questions`; right after this gate and before `2. What`, the Master spins up any needed team sessions and git worktrees (`details/refinement.md`).
  2. `Gate (What → How)` at the end of chapter 2 (`2. What`) — locks refined scope, `1.3` DoD verification focus, and frozen `Test` pass lines (`tests-criteria-first`).
  3. `Gate (How → Increment)` at the end of chapter 3 (`3. How`) — authorizes building and explicitly states the granted git/action reach on the same line (for example, local branch `commit` only, excluding `merge`, `tag`, `release`, or `push`).
  4. `Gate (Test → Close)` at the end of chapter 5 (`5. Test`) — accepts the verified Increment to enter Review/Retro closeout (`details/closing.md`), or explicitly authorizes returning to an earlier stage for rework.
  - **No gate between `4. Increment` and `5. Test`**: moving from finished implementation and chapter 4 developer self-checks into independent chapter 5 `Test` verification is a direct separation-of-duties handoff (`Developer → Master / independent reviewer`), never a stop to ask permission to test.
- **IDEO logs (`IdeoBacklog.md`) carry four non-linear mode gates**:
  - `Gate (Empathize → <Next mode or Close>)`, `Gate (Define → <Next mode or Close>)`, `Gate (Ideate → <Next mode or Close>)`, and `Gate (Test → <Next mode or Close>)`.
  - **No gate between `4. Prototype` and `5. Test`**: disposable low-fidelity prototyping and behavioral variable testing run together as one tight *Design in tandem* loop (`Prototype ↔ Test`), pausing at `Gate (Test → <Next mode or Close>)` once evidence is gathered.
- **Who signs a Gate and how**:
  - Approving a stage's output alone does not cross the gate unless the same message clearly authorizes moving on; prior stage permissions do not carry over when returning to rework an earlier stage.
  - A `Gate` may be signed by the **Product Owner**, by the **Master acting within Product Owner delegation** (`details/roles.md`, recording the delegation source — never hardcode parsers or scripts to reject Master-signed gates), or via **timed-waiting expiry** below.
  - Before recording any Sprint `Gate`, re-read the exact `Sprint Goal` text from `1.1` (and `Product Goal` when product direction is touched); stop if the goal text is still an unfilled placeholder.

## Optional Product Owner Timed-Waiting Mode (`timed-waiting`)

- **Opt-in activation**: inactive by default; active only when the Product Owner explicitly turns on timed-waiting authorization for the session or Sprint.
- **Execution loop**:
  1. Whenever the Master (or single active controller) reaches a `Waiting for PO` decision point or `Gate`, present the options and **explicitly state the concrete default recommended action plus the scheduled fire time** at the end of the reply (never set a blind timer without a stated recommended default).
  2. In the same turn before stopping, schedule a native one-shot 5-minute wakeup via `CronCreate` (`recurring: false`; because Claude Code one-shot crons at `:00` or `:30` can fire up to 90 seconds early, add `+1` minute when the target lands on `:00` or `:30` so the full 5-minute window holds).
  3. **Early reply**: if the Product Owner replies before expiry (directly or relayed via `Supporter`), immediately cancel the pending timer with `CronDelete` and follow the Product Owner's instruction.
  4. **Timeout auto-advance**: if the wakeup fires with no override from the Product Owner, record the decision in the log (`Timed go-ahead after 5m without override: <recommended default>`) and continue cleanly without stalling.
- **Irreversibility hard circuit-breaker**: **irreversible or outward actions — `git push`, publishing a release, deleting unmerged work or branches, and external service writes — are strictly excluded from timeout auto-advance and must wait for explicit authorization.**
