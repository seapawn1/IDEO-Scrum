> Source: Plugin author's original method (2026-12-09)
> License: MIT

# Independent Solution Sketches

> Modes: Ideate
> Read rule: Read this full method document before using the method. Do not invoke it by name alone.
> Text status: Original method text by the plugin author (MIT), not from the Stanford d.school Bootleg or any third-party book. Every section (`Use Before`, `Method`, `Use Notes`, and `Do Not Use When`) is the plugin's own convention.

## Use Before

Use when moving from raw ideas or reference mechanisms to concrete, self-contained solution proposals — developing multiple variants step by step, or dispatching isolated fresh subagents with separate inputs so options do not converge.

## Method

### Purpose

One-line brainstorm bullets are too vague to expose real design tradeoffs, yet developing options together in a single shared context causes people and AI sessions alike to anchor on the first plausible example. Independent Solution Sketches bridges raw ideation and concrete selection: each drafter works step by step from constraints through rapid structural variations into one self-explanatory proposal card, and when genuinely distinct routes are needed, isolated fresh subagents draft in parallel without seeing one another.

### Steps for Each Independent Sketch

Every drafter (either the current session exploring one route deeply, or each isolated subagent exploring its own route) follows four progressive steps — with **no group voting, dot-voting, or tallying ceremony**:

1. **Gather key constraints and assigned input.** Read only the problem statement, goal, active risk questions or How Might We prompt, hard technical boundaries, and the single reference mechanism assigned to this sketch (if any). List the non-negotiable constraints in three to five lines.
2. **Rough out structural approaches.** Sketch rough structural skeletons — data flow, command/UI sequence, or state boundaries — without polishing prose. Focus on how the pieces connect to solve the core friction.
3. **Push rapid variations before settling.** Take the most promising skeleton and quickly generate 3–4 distinct variations (for example: invert who initiates the action, cut the step count in half, swap stateful configuration for an explicit preview flag, or change how failure is surfaced). Pushing past the first idea breaks premature anchoring.
4. **Write one self-explanatory proposal card.** Converge on your strongest variation and lay it out as a standalone, single-page proposal that another reader can evaluate cold without verbal explanation:
   - **Descriptive title**: Names the core mechanism clearly;
   - **Concrete walkthrough (3 frames or step sequence)**: Shows what the user actually sees and does;
   - **Real words, never placeholders**: Write actual UI labels, CLI flags, prompts, or error lines rather than vague stubs like "message goes here";
   - **Key tradeoffs & open risk**: States what this approach deliberately sacrifices and which assumption it bets on.

### Multi-Agent Anti-Convergence Protocol

When two or more solutions that genuinely differ in approach are wanted in a solo + AI team, run the sketches under strict context isolation:

1. **Dispatch isolated fresh subagents.** Launch fresh subagents (`../../memory/SKILL.md` `fresh-subagent`) that cannot see one another's work to sketch independently. Each starts from its brief alone — never fork or duplicate the lead session's ongoing reasoning history.
2. **Give each its own inspiration — or none.** Supply every subagent with the same problem context and hard constraints, plus **its own separate inspiration card** (for instance, one `Borrow / Leave behind` card from `./cross-domain-reference-scan.md`), or give one subagent **no external inspiration** as an unanchored baseline.
3. **Never share one combined example summary.** Do not pass a unified digest of all scanned examples or prior brainstorm bullets to every subagent; a shared summary causes independent AI subagents to converge on the same middle-of-the-road hybrid.
4. **Tell them not to copy the current implementation.** Explicitly instruct each subagent not to replicate or merely tweak the repository's existing implementation so that structural alternatives can surface.
5. **Note host-injected shared instructions.** If the host environment still injects shared project-level instructions (such as `CLAUDE.md`, `AGENTS.md`, or automatic commitment reminders) into every subagent, note that shared context boundary in the log.

### Handover for Decision (No Voting)

Do **not** run dot-voting, sticker scoring, anonymous scoring, or multi-person tally rituals. Once the independent proposal cards are collected, the lead session checks that each card is self-contained, summarizes the objective tradeoffs side by side (core mechanism, risk questions addressed, and build/test cost), and presents the options directly to the **Product Owner** to choose a direction — or to pick two or three candidates for empirical comparison via `./prototype-to-decide.md`. When a single direction is chosen and needs end-to-end flow alignment before prototyping, continue to `./interaction-storyboard.md`.

### Neutral Example

**CLI Scheduled Backup Tool — Three Isolated Recovery Proposals:**

- **Shared problem context given to all three fresh subagents:** Interrupted backup restores can leave partial files; users need a safe, low-friction recovery flow without adding background services. Explicit rule: *Do not copy the current `backup.sh --force` overwrite flow.* (Log note: host automatically loads project `AGENTS.md`.)
- **Subagent A (given only Card 1: dry-run diff mechanism)** → produces **"Manifest Diff Gate"**: `backup restore --preview` prints a 3-column mutation table and requires a matching `--apply <hash>` token.
- **Subagent B (given only Card 3: bounded local quarantine)** → produces **"7-Day Swap-and-Undo"**: `backup restore` swaps target files atomically while moving displaced files to `.quarantine/<run-id>/` and printing `backup undo <run-id>`.
- **Subagent C (given no external reference)** → produces **"Read-Only Mount Snapshot"**: writes restored files into a sibling `restored-<timestamp>/` directory first and lets the user diff or promote it manually.
- **Decision:** All three self-explanatory cards go straight to the Product Owner with a 3-row tradeoff table; no voting ritual is used.

## Use Notes

- **Single-session vs. multi-subagent:** When you only need to flesh out one chosen direction past its obvious first draft, run the four progressive steps inside your current session. When you need genuinely competing architectures or UX paradigms, use the Multi-Agent Anti-Convergence Protocol with 2–4 fresh subagents.
- **Clarity over polish:** Plain Markdown boxes, ASCII wireframes, and exact copy beat decorative formatting.

## Do Not Use When

- Do not use at the very start of wide-open ideation when you first need dozens of fast, raw angles to loosen up framing — run `./brainstorming.md` first.
- Do not dispatch multiple isolated subagents for trivial, single-path changes where no real design tradeoff exists.
