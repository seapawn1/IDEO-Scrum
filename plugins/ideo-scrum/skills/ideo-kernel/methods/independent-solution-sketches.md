> Source: Plugin author's original method (2026-12-09)
> License: MIT

# Independent Solution Sketches

> Modes: Ideate
> Read rule: Read this full method document before using the method. Do not invoke it by name alone.
> Text status: Original method text by the plugin author (MIT), not from the Stanford d.school Bootleg or any third-party book. Every section (`Use Before`, `Method`, `Use Notes`, and `Do Not Use When`) is the plugin's own convention.

## Use Before

Use when moving from raw ideas or reference mechanisms to concrete, self-contained solution proposals — developing multiple variants step by step, or dispatching isolated fresh subagents with separate inputs so options do not converge.

## Method

### Steps for Each Drafter (No Voting)

One-line brainstorm bullets hide real tradeoffs, while drafting together in one shared context anchors everyone on the first plausible example. Each drafter (your current session or an isolated subagent) works progressively — with **no dot-voting, sticker scoring, anonymous scoring, or tally rituals**:

1. **Gather constraints and assigned input**: read only the goal, active risk questions or HMW, hard boundaries, and the single reference card assigned to this sketch (if any).
2. **Rough out structural approaches**: sketch raw data flow, UI/CLI sequence, or state boundaries before polishing prose.
3. **Push 3–4 rapid variations**: take the strongest skeleton and vary it (invert who initiates, halve the steps, swap state for an explicit preview flag) to break first-draft anchoring.
4. **Write one self-explanatory proposal card**: converge on one standalone page another reader can evaluate cold — descriptive title, 3-step concrete walkthrough, **real UI/CLI copy (never placeholders like "message here")**, key tradeoffs, and open risk.

### Multi-Agent Anti-Convergence Protocol & Handover

When two or more genuinely distinct approaches are wanted, enforce strict context isolation:
1. **Isolated fresh subagents**: dispatch fresh subagents (`../memory/SKILL.md` `fresh-subagent`) that cannot see one another; never fork or copy the lead session's reasoning history.
2. **Separate inspiration — or none**: give each the problem context plus **its own single mechanism card** (from `methods/cross-domain-reference-scan.md`), or **no external card** as an unanchored baseline.
3. **Never one shared example summary**: never pass a combined digest of all examples or brainstorm bullets to every subagent, which pulls them into the same hybrid compromise.
4. **Do not copy the current implementation**: explicitly tell each subagent not to replicate or merely tweak the repository's existing implementation.
5. **Log host-injected shared instructions**: if the host still injects shared project instructions (`CLAUDE.md`, `AGENTS.md`, or commitment reminders) into subagents, note that boundary in the log.

**Handover**: summarize objective tradeoffs side by side and hand the cards straight to the **Product Owner** to decide — or to pick 2–3 candidates for `methods/prototype-to-decide.md` (and lay out a chosen flow with `methods/interaction-storyboard.md`). Never hold a vote.

### Neutral Example — CLI Backup Recovery

- **Brief to 3 fresh subagents**: safe interrupted-restore recovery, no background daemons, *do not copy current `backup.sh --force`* (log note: host auto-loads `AGENTS.md`).
- **Subagent A (Card 1: dry-run diff)** → *"Manifest Diff Gate"*: `backup restore --preview` prints a mutation table and requires `--apply <hash>`.
- **Subagent B (Card 3: local quarantine)** → *"7-Day Swap-and-Undo"*: swaps files atomically into `.quarantine/<id>/` and prints `backup undo <id>`.
- **Subagent C (no external card)** → *"Read-Only Sibling Snapshot"*: extracts to `restored-<timestamp>/` for manual diff and promotion. All three cards go directly to the Product Owner without voting.

## Use Notes

- Run the 4 progressive steps in one session to deepen a single route; dispatch 2–4 isolated fresh subagents when competing architectures or UX paradigms are needed. Plain Markdown boxes and real copy beat visual polish.

## Do Not Use When

- Do not use at the start of wide-open ideation when dozens of quick raw angles are needed first (`methods/brainstorming.md`), or for trivial one-path changes with no real design tradeoff.
