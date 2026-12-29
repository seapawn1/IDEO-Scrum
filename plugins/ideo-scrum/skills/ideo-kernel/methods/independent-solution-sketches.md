> Source: Plugin author's original method (2026-12-09)
> License: MIT

# Independent Solution Sketches

> Modes: Ideate
> Read rule: Read this full method document before using the method. Do not invoke it by name alone.
> Text status: Original method text by the plugin author (MIT), not from the Stanford d.school Bootleg or any third-party book. Every section (`Use Before`, `Method`, `Use Notes`, and `Do Not Use When`) is the plugin's own convention.

## Use Before

After framing the POV, HMWs, Design Guidelines, and Product Owner taste baselines (via story-grounded `methods/cross-domain-reference-scan.md` or direct PO conversation) when `Ideate` or Sprint `How` needs genuinely distinct, cold-readable competing proposals.

## Method

### Embedded Method Chain per Drafter (No Voting)

Skipping brainstorming jumps straight to median compromises, while feeding a shared brainstorm pool anchors every drafter. Each drafter (or isolated clean-context subagent) executes the native three-method chain with **no dot-voting, sticker scoring, or tally rituals**:

1. **Read only the pure problem frame**: take `POV`, `HMW`, `Design Guidelines`, confirmed PO taste baselines/non-goals, and objective host bounds — never a pre-filtered brainstorm pool or precedent digest.
2. **Run internal `methods/brainstorming.md` (12–15 unjudged ideas)**: generate 12–15 structurally varied raw angles (including bold seeds) strictly before evaluating feasibility.
3. **Select and vary via `methods/brainstorm-selection.md`**: pick the strongest seed under your assigned selection lens (and push 2–3 quick structural variations to break first-draft anchoring).
4. **Write one cold-readable proposal card**: deliver a standalone card — descriptive title, 3-step concrete walkthrough, **real UI/CLI copy (never placeholders)**, key tradeoffs, open risk, plus the 12–15 internal brainstorm list and seed-selection rationale.

### Multi-Agent Anti-Convergence Protocol & Handover

When dispatching two or more parallel subagents for competing routes, enforce strict isolation:
1. **Pure problem-frame brief in fresh subagents**: dispatch clean-context read-only subagents that cannot see one another or the lead session's chat history, brainstorm pool, or precedent summary.
2. **Stagger selection poles across same-model lanes**: assign distinct `methods/brainstorm-selection.md` lenses across parallel subagents — *Rational choice*, *Most likely to delight*, and *Long shot* (plus an optional unrestricted high-reasoning control lane) — so lanes never collapse onto one middle ground.
3. **Never read or copy existing implementation source**: forbid reading or tweaking the repository's current implementation code so proposals are designed from user needs rather than code inertia.
4. **Treat host-injected instructions as outer shell only**: if the host auto-loads `AGENTS.md`/`CLAUDE.md` or commitment reminders, treat them solely as outer shell boundaries and note that in the log.

**Handover**: bring the proposal cards back to collide with the **Product Owner** on tradeoffs and tacit taste so the PO decides directly — or picks 2–3 candidates for `methods/prototype-to-decide.md` (and `methods/interaction-storyboard.md`), summarizing the settled direction inline (`### Proposal` in `IdeoBacklog.md`). Never hold a vote.

### Neutral Example — CLI Backup Recovery

- **Pure frame to 3 fresh subagents**: POV/HMW on interrupted-restore safety, PO baseline (zero daemons), *do not read/copy current `backup.sh`* (host `AGENTS.md` is outer shell only).
- **Subagent A (*Rational choice*, 14 raw ideas)** → *"Manifest Diff Gate"*: `backup restore --preview` prints a mutation table and requires `--apply <hash>` (attaches 14-idea pool + rationale).
- **Subagent B (*Most likely to delight*, 13 raw ideas)** → *"Instant Swap-and-Undo"*: atomic `.quarantine/<id>/` swap printing `backup undo <id>` (attaches 13-idea pool + rationale).
- **Subagent C (*Long shot*, 15 raw ideas)** → *"Mountable Read-Only Sibling"*: zero-overwrite sibling tree promoted by one rename (attaches 15-idea pool + rationale); PO collides taste directly.

## Use Notes

- Run all 4 steps in one session when deepening a single route; dispatch 3 lens-staggered (+1 optional unrestricted) fresh subagents on multi-route tradeoffs. Real copy beats visual polish.

## Do Not Use When

- Do not skip aligning Product Owner taste baselines (via `methods/cross-domain-reference-scan.md` or direct PO conversation) before dispatching sketches, and do not run multi-agent sketches for trivial one-path changes with no real tradeoff.
