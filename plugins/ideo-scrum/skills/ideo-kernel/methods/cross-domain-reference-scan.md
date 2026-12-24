> Source: Plugin author's original method (2026-12-09)
> License: MIT

# Cross-Domain Reference Scan

> Modes: Ideate
> Read rule: Read this full method document before using the method. Do not invoke it by name alone.
> Text status: Original method text by the plugin author (MIT), not from the Stanford d.school Bootleg or any third-party book. Every section (`Use Before`, `Method`, `Use Notes`, and `Do Not Use When`) is the plugin's own convention.

## Use Before

Use before generating or sketching options when a problem has mature precedents in your domain or adjacent fields — scan 3–5 strong examples to extract transferable mechanisms instead of inventing from a blank page or copying one competitor. It fills the catalog gap between field interviews and blank-page brainstorming with a fast, disciplined desk scan of existing solutions.

## Method

### Why This Matters and When to Trigger It

Brainstorming from a blank page often yields generic median-probability clichés, while staring at one direct competitor leads to copying its surface UI along with its hidden baggage. Scanning strong precedents across boundaries supplies proven structural building blocks while keeping your design original. Trigger it proactively before sketching whenever:
1. **Mature precedents exist** in your field or adjacent fields for the friction at hand (rollback, onboarding, conflict prompts, status views);
2. **Blank-page ideas feel repetitive**, circling around one obvious pattern and needing structural cross-pollination;
3. **Internal prior art exists** in your own codebase, past Sprint history, or shelved experiments worth salvaging;
4. **The Product Owner names outside tools** they admire or dislike and wants transferable lessons distilled before choosing a route.

### Steps

1. **Pick 3–5 strong precedents across boundaries**: mix 1–2 standout same-domain tools, 2–3 adjacent-domain solutions facing the same structural tension, and optional internal prior art. Scan only examples that do something genuinely well.
2. **Extract transferable mechanisms, strip surface skin**: ask what underlying rule resolves the friction; strip brand styling, domain jargon, and heavy runtime dependencies down to a 1–2 sentence reusable contract or flow.
3. **Write 4-field `Borrow` / `Leave behind` cards**: record `Reference & domain`, `Core mechanism`, `Borrow` (the exact transferable piece), and `Leave behind` (baggage or complexity that does not fit your product).
4. **Align outer taste baselines — never feed precedent cards to sketch subagents**: pair story-grounded precedent cards with outer `methods/brainstorming.md` in the lead session to collide and confirm Product Owner taste baselines, then pass **100% only the pure problem frame** (`POV`, `HMW`, `Design Guidelines`, confirmed taste baselines/non-goals, and objective host bounds — zero precedent cards, digests, or pre-filtered brainstorm pools) to isolated `methods/independent-solution-sketches.md` subagents, running any targeted single-mechanism experiments separately *after* independent proposals return.

### Neutral Example — CLI Backup Recovery Prompt

| # | Reference & domain | Core mechanism | Borrow | Leave behind |
| --- | --- | --- | --- | --- |
| 1 | Schema migration CLI (databases) | Pre-flight dry-run mutation diff | Compact `overwrite / keep / new` path preview before restore | Distributed lock tables and version ledger |
| 2 | Static site builder (frontend) | Error card ending in one recovery command | Print exact copy-pasteable rollback command on failure | Full-screen interactive TUI animations |
| 3 | Desktop mail client (productivity) | Time-bounded undo buffer before deletion | Move displaced files to a size-capped `.quarantine/` for 7 days | Always-on background timer daemon |
| 4 | Archived repo script (`git log`) | Deterministic short run ID | UTC timestamp + 6-char content hash for snapshot IDs | Legacy tar-wrapper flags |

## Use Notes

- **Solo + AI workflow**: pair web/doc search (public docs, CLI help, open-source READMEs) with local search (`Grep`, `git log`, `sprint-*` tags, `docs/`) to build 3–5 compact cards in the active log or `IdeoBacklog.md` §3 — never a sprawling market report. Prioritize references the Product Owner mentions.
- **Vs. `methods/analogous-empathy.md`**: use that method to observe or interview real people in analogous lived settings; use this method in `Ideate` to dissect existing artifacts for solution mechanisms.

## Do Not Use When

- **Never use as a substitute for real user interviews or empathy**: when user pain and motivation are still unknown, return to `modes/empathize.md` and `methods/interview-for-empathy.md` first.
- Do not force a scan for trivial one-path fixes, pixel-clone one competitor, or stitch multiple competitors into an overloaded wish list.
