# The Five Modes, `IdeoBacklog.md`, and Prototype Closeout

Covers when to run IDEO methods inline versus opening a top-level `scrum/ideo-<suffix>/` folder, how `2. Define` and the four mode `Gate`s work, and how standalone IDEO explorations close without archive clutter (`open-ideo-log`, `define-pov-and-hmw`, `diverge-first`, `prototype-and-ideo-close`).

```mermaid
flowchart TD
    Q["Unanswered user or quality question"] --> SCALE{"Scope of discovery?"}
    SCALE -- "1-2 methods / Sprint-internal probe" --> INLINE["Record inline in served log<br/>(delete Sprint-internal prototypes at Sprint close)"]
    SCALE -- "Multi-method / multi-session incubation" --> OPEN["Open parallel scrum/ideo-<suffix>/IdeoBacklog.md<br/>(stays in scrum/ for as long as prototypes remain unlanded)"]

    OPEN --> M1["1. Empathize (observe phenomena first, ask PO naturally on blind spots)"]
    M1 --> G1{"Gate (Empathize -> Next/Close)"}
    G1 --> M2["2. Define (2.1 POV table + 4-part statement & 2.2 HMW table)"]
    M2 --> G2{"Gate (Define -> Next/Close)"}
    G2 --> M3["3. Ideate (fresh-subagent isolation + collide taste, do not induce voting)"]
    M3 --> G3{"Gate (Ideate -> Next/Close)"}
    G3 --> PT["4. Prototype <-> 5. Test tandem loop (no gate between them)<br/>build rough single-variable mockup & observe human/AI behavior"]
    PT --> G4{"Gate (Test -> Next/Close)"}
    G4 -. "reframe or diverge again" .-> M2
    G4 -- "not yet landed in Product" --> HOLD["Keep incubating at scrum/ideo-<suffix>/"]
    G4 -- "landed in Product/Sprint or discarded -> Close" --> END["Close IDEO: Review action updates backlogs (no IDEO archive doc)<br/>+ Retro distills insights to memory + no Git tag + delete scrum/ideo-<suffix>/"]
```

## Parallel Placement and Four Non-Linear Mode Gates (`open-ideo-log`, `define-pov-and-hmw`)

- The IDEO five modes (`ideo-kernel`) are the shared discovery toolbox behind `ProductBacklog.md` and every Sprint stage. Read the full mode and method files in `ideo-kernel` before applying any method.
- **Inline vs. top-level `scrum/ideo-<suffix>/`**:
  - When 1–2 single-session methods suffice, record findings directly in `ProductBacklog.md` (`Refinement`) or `SprintBacklog.md` (`2.2` or `4. Increment`).
  - For deeper multi-method or multi-session discovery, instantiate `scrum/ideo-<suffix>/IdeoBacklog.md` from `ideo-scrum`'s `ideo-backlog-template.md` — sitting at the top of `scrum/` in full parallel with `scrum/sprint-NN-<suffix>/` (`For:` links `../ProductBacklog.md` or the served `SprintBacklog.md`).
- **`2. Define` dual outputs and 4 mode `Gate`s**:
  - Fill both `2.1 Point of View` (the `User | Need | Insight` table and the four-part *We met / We were surprised to notice / We wonder if this means / It would be game-changing to* statement) and `2.2 How Might We` (`# | How Might We`).
  - Cross `Empathize`, `Define`, `Ideate`, and `Test` via their explicit `Gate (<Mode> → <Next mode or Close>)` lines (`details/gates.md`), while leaving **`4. Prototype` and `5. Test` unseparated by any gate** so rapid *Design in tandem* experiments run fluidly.

## Empathy, Taste Collision, and Clean Closeout (`diverge-first`, `prototype-and-ideo-close`)

1. **Phenomena before solutions**: capture concrete lived episodes, workarounds, say-vs-do gaps, and quotes across human and AI actors alike, asking the Product Owner directly as a partner on domain or preference blind spots.
2. **Isolate divergence; collide taste without inducing voting**: diverge with at least two methods (including an `ideo-kernel` `Ideate` method); dispatch isolated `fresh-subagent` sketches when competing options risk anchoring each other, then collide concrete proposals directly with the Product Owner's taste without inducing artificial voting rituals.
3. **Long-lived outside incubation, zero-residue closeout**:
   - Prototypes exist strictly to learn and **never** enter formal code Increments or `scrum/sprint/`.
   - While a standalone `scrum/ideo-<suffix>/` still holds unlanded prototypes awaiting adoption, keep the folder right at `scrum/ideo-<suffix>/` for as long as needed.
   - Once its prototype/conclusions land into the Product or a Sprint (or are judged unviable and discarded), close the IDEO folder with the same Review + Retro core as a Sprint: perform the **Review action** (writing conclusions or PBIs back into `ProductBacklog.md` or `SprintBacklog.md`, **leaving no archived IDEO markdown document**), run **Retro** (saving reusable kernel or domain insights as standalone project memory entries), create **no Git tag**, and **delete `scrum/ideo-<suffix>/` completely**.
