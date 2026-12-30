> Source: Plugin author's original method (2026-12-09)
> License: MIT

# Scope the Challenge

> Modes: Empathize
> Read rule: Read this full method document before using the method. Do not invoke it by name alone.
> Text status: Original method text by the plugin author (MIT), not from the Stanford d.school Bootleg or any third-party book. Every section (`Use Before`, `Method`, `Use Notes`, and `Do Not Use When`) is the plugin's own convention.

## Use Before

At the opening of an unfamiliar, multi-layer initiative or Sprint `Refinement` discovery before committing time to backend schemas, indexers, or deep plumbing.

## Method

### Purpose

Broad or unfamiliar initiatives often tempt a solo builder and AI to build backend schemas or multi-week plumbing before checking whether users understand or care about the visible result. Scoping the challenge focuses early discovery on the thin user-facing surface where the product meets human judgment, working backward to engineering only after that surface holds up.

### Steps

1. **Size the stakes, urgency, and stuckness**: note in 2–3 lines what costly rework or trust loss happens if you build the wrong thing (*stakes*), what decision window awaits evidence (*urgency*), or why the work stalled (*stuckness*).
2. **Locate the user-facing surface**: separate where a person first encounters and judges the solution (a CLI output, status card, config file, or onboarding screen) from heavy machinery behind it (indexers, sync daemons, full pipelines).
3. **Slice the surface into answerable questions**: turn a monolithic build into 1–2 surface slices testable via interviews (`methods/interview-for-empathy.md`) or rough mockups before infrastructure exists.
4. **Defer deep plumbing**: explicitly list backend work kept out of bounds during discovery and record the scoped boundary in `IdeoBacklog.md` or the served log's notes.

### Neutral Example

**Local Note Archiver (offline annotation tool)**:
- **Initial impulse**: spend weeks building a multi-format parser, SQLite FTS index, and background sync daemon.
- **Stakes & surface chosen first**: if lookup output feels noisy, the schema must be redone — test the terminal query (`notes find "<topic>"`) and static digest snippet first.
- **Deferred plumbing**: PDF daemon, file watcher, and index compaction wait until static lookup trials confirm the snippet format works.

## Use Notes

- Pull in **on demand** for heavy or ambiguous initiatives; never treat it as a mandatory entry gate for routine Scrum Sprints with clear scope.
- Keep the record to one short block or 4-row table aiming discovery at the right layer, not a project charter.

## Do Not Use When

- Do not use for routine bug fixes, small well-understood increments, or internal refactors with unchanged user-facing behavior.
- Do not use surface-first scoping to ignore hard technical feasibility forever; validate technical risks explicitly once surface value holds.
