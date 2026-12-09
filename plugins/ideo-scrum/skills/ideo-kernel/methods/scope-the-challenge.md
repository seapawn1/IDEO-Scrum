> Source: Plugin author's original method (2026-12-09)
> License: MIT

# Scope the Challenge

> Modes: Empathize
> Read rule: Read this full method document before using the method. Do not invoke it by name alone.
> Text status: Original method text by the plugin author (MIT), not from the Stanford d.school Bootleg or any third-party book. Every section (`Use Before`, `Method`, `Use Notes`, and `Do Not Use When`) is the plugin's own convention.

## Use Before

Use at the start of an open-ended or high-stakes exploration to size the stakes, urgency, and stuckness and anchor discovery on the user-facing surface first.

## Method

### Purpose

Large or unfamiliar initiatives often tempt a solo builder and AI to dive straight into backend architecture, storage schemas, or multi-week plumbing before verifying whether users understand or care about the visible result. Scoping the challenge at the start of discovery establishes why dedicated exploration is worth the effort and focuses early learning on the thin user-facing surface where the product actually meets human judgment. Once that surface holds up, the underlying engineering can be worked out backward with much lower rework risk.

### Steps

1. **Size the stakes, urgency, and stuckness.** Write down in two or three lines why this topic merits structured discovery right now:
   - *Stakes*: What expensive rework, irreversible migration, or user trust loss happens if the team builds the wrong thing?
   - *Urgency*: Is there a decision window or dependency waiting on clear evidence?
   - *Stuckness*: Has the topic stalled because it feels too sprawling or ambiguous to start?
2. **Locate the user-facing surface.** Separate where a person first encounters and judges the solution (a terminal command and its output, a status card, a configuration file, an onboarding screen, a report summary) from the heavy machinery behind it (indexers, sync engines, schedulers, full data pipelines).
3. **Slice the surface into answerable questions.** Ask: *What would a realistic surface artifact need to show or do for a user to react naturally and reveal whether this direction works?* Turn a monolithic build into one or two concrete surface slices that can be explored through interviews (`./interview-for-empathy.md`) or rough disposable mockups before real infrastructure exists.
4. **Defer deep plumbing until the surface holds.** Explicitly list the backend or infrastructural work that stays out of bounds during discovery. Record the scoped boundary, the chosen surface slice, and the deferred plumbing in the active log (`IdeoBacklog.md` or the served log's notes) so subsequent modes stay focused.

### Neutral Example

**Local Note Archiver (personal offline annotation tool):**

- **Initial impulse:** Spend three weeks building an incremental multi-format parser, SQLite FTS index, and bidirectional sync daemon for Markdown and PDF highlights.
- **Stakes & stuckness:** High rework cost — if the daily lookup output feels noisy or loses context around quotes, the indexing schema will have to be redesigned from scratch.
- **User-facing surface chosen first:** The terminal query command (`notes find "<topic>"`) and the static digest snippet it prints (source title, surrounding paragraph, and jump-to-line link).
- **Deferred plumbing:** Full PDF extraction daemon, background file watcher, and incremental index compaction stay untouched until real lookup trials on a static sample confirm the output format is genuinely useful.

## Use Notes

- Pull this method in **on demand** for broad, ambiguous, or heavy initiatives; it is **never** a mandatory entry gate for routine Scrum Sprints whose scope and user value are already clear.
- Keep the output brief (one short block or a four-row summary table in the log). Its job is to aim discovery at the right layer, not to write a project charter.

## Do Not Use When

- Do not use for routine bug fixes, small well-understood feature increments, or pure internal refactors where the user-facing behavior is unchanged and already validated.
- Do not use surface-first scoping as an excuse to ignore hard technical feasibility forever; once user value on the surface is confirmed, technical risks get their own explicit validation or Sprint items.
