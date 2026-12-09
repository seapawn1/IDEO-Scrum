> Source: Plugin author's original method (2026-12-09)
> License: MIT

# Cross-Domain Reference Scan

> Modes: Ideate
> Read rule: Read this full method document before using the method. Do not invoke it by name alone.
> Text status: Original method text by the plugin author (MIT), not from the Stanford d.school Bootleg or any third-party book. Every section (`Use Before`, `Method`, `Use Notes`, and `Do Not Use When`) is the plugin's own convention.

## Use Before

Use before generating or sketching options when a problem has mature precedents in your domain or adjacent fields — scan 3–5 strong examples to extract transferable mechanisms instead of inventing from a blank page or copying one competitor. It fills a key gap in the method catalog between live user interviews and blank-page brainstorming by giving solo + AI teams a fast, disciplined desk scan of existing solutions before ideation begins.

## Method

### Why This Matters and When to Trigger It

**Why this matters.** Very few workflow, interaction, or developer-experience problems are being solved for the first time. Asking an AI (or yourself) to brainstorm from a blank page usually yields generic, median-probability clichés; staring at a single direct competitor usually leads to copying its surface UI along with its hidden baggage. A focused scan across strong precedents — especially from adjacent domains that solved the same structural friction under different constraints, plus forgotten assets in your own repository — supplies concrete, proven building blocks while keeping the final design original.

**When to trigger it (call this method proactively before sketching whenever any of these hold):**

1. **Mature precedents exist:** You are entering `Ideate` (or multi-route solution design in Sprint `How`) on a problem — such as safe rollback, progressive disclosure, conflict resolution, onboarding, or status visualization — where strong tools in your field or neighboring fields already handle similar friction well.
2. **Blank-page ideation feels repetitive:** Initial ideas all look like minor tweaks on the same obvious pattern and need structural cross-pollination from outside the immediate category.
3. **Internal prior art may exist:** Your own codebase, archived branches, or unfinished experiments already solved an adjacent piece of the problem worth salvaging before inventing anew.
4. **The Product Owner points to outside inspiration:** The Product Owner names external tools, workflows, or examples they admire (or dislike) and wants transferable lessons distilled before choosing an approach.

### Steps

1. **Pick 3–5 strong precedents across boundaries.** Assemble a short list around your active How Might We question or core friction:
   - *1–2 strong tools in the same domain* that handle a specific sub-problem unusually well;
   - *2–3 solutions from different domains* that face the same structural tension (for example, looking at database migrations or mail clients when designing file-backup recovery, or looking at parcel tracking when designing background job progress);
   - *Optional internal prior art* from earlier commits, archived logs, or shelved prototypes in your own repository.
   Only scan examples that do something genuinely well; dissecting weak products wastes attention without supplying usable mechanisms.
2. **Extract transferable mechanisms, strip surface skin.** Keep each scan brief. Ask: *What underlying mechanism makes this work?* Strip away brand styling, domain jargon, and heavy runtime dependencies until you can state the reusable rule in one or two sentences (an interaction contract, a state transition, a feedback rhythm, or a copy structure).
3. **Write `Borrow` vs. `Leave behind` mechanism cards.** Record four fields for every scanned reference so inspiration never turns into uncritical copying:
   - **Reference & domain**: What was scanned and the context it serves;
   - **Core mechanism**: The structural pattern that resolves the friction;
   - **Borrow**: The exact transferable piece worth trying in your context;
   - **Leave behind**: The surrounding complexity, assumptions, or surface details that do *not* fit your product.
4. **Distribute references separately to downstream sketches — never one shared summary.** When handing off to `./independent-solution-sketches.md` across multiple isolated fresh subagents, **assign different mechanism cards to different sketching subagents (for example, Subagent A gets Card 1, Subagent B gets Card 2, Subagent C gets no external card as a clean baseline). Never bundle all 3–5 cards into one combined summary shared across every drafter** — a shared summary pulls independent AI subagents toward the same blended compromise and destroys divergence.

### Neutral Example

**CLI Scheduled Backup Tool — Recovery Prompt After an Interrupted Run:**

| # | Reference & domain | Core mechanism | Borrow | Leave behind |
| --- | --- | --- | --- | --- |
| 1 | Schema migration CLI (database tooling) | Pre-flight dry-run diff showing exact mutations before execution | Print a compact path-level change list (`overwrite / keep / new`) before restoring files | Distributed lock tables and version-ledger database state |
| 2 | Static site build runner (frontend tooling) | Actionable error card ending with one copy-pasteable recovery command | End interrupted-run output with the exact single command needed to resume or roll back | Full-screen interactive terminal dashboard and color animations |
| 3 | Desktop mail client (consumer productivity) | Time-bounded quarantine buffer ("undo" window) before permanent deletion | Move displaced local files into a size-capped `.quarantine/` folder for 7 days instead of unlinking immediately | Always-on background daemon waiting on timers |
| 4 | Archived snapshot script in this repository (`git log`) | Deterministic short run identifier | Name recovery points with a UTC timestamp plus a 6-character content hash to prevent collisions | Legacy tar-wrapper flags no longer used by the current CLI |

*Downstream handoff to `./independent-solution-sketches.md`:* Subagent A receives problem context + Card 1; Subagent B receives problem context + Card 3; Subagent C receives problem context alone (with Cards 2 and 4 held by the lead session or paired individually if a fourth variant is wanted) — no combined reference digest is shared.

## Use Notes

- **Solo + AI workflow:** Combine web search or documentation-fetching tools (to inspect public docs, CLI help pages, and open-source READMEs) with local repository search (`Grep`, `git log`, `scrum/documents/`) to assemble 3–5 grounded cards in minutes. Prioritize any concrete reference the Product Owner mentions.
- **Keep it lightweight:** The deliverable is 3–5 compact mechanism cards recorded in the active log (or chapter 3 of `IdeoBacklog.md`), never a sprawling market-research deck.
- **Relation to `./analogous-empathy.md`:** Use `./analogous-empathy.md` when you need to observe or interview real people living through an analogous human emotion or high-pressure setting; use `Cross-Domain Reference Scan` when you are entering ideation and want to dissect existing artifacts and workflows for transferable solution mechanisms.

## Do Not Use When

- **Never use as a substitute for real user empathy or interviews.** When you still do not know what users actually struggle with, care about, or do today, desk scanning existing tools cannot tell you — return to `../IDEO-modes/empathize.md` and run `./interview-for-empathy.md` or observation first.
- Do not force a 3–5 example scan for a straightforward one-path fix whose design is already settled.
- Do not use the scan to clone one competitor pixel-for-pixel or to stitch every competitor's features into an overloaded wish list.
