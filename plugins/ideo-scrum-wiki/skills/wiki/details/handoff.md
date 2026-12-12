# Handoff Through the Log

Explains how a Sprint or standalone IDEO run hands off cleanly across sessions, compactions, or tools (`increment-notes`, `log-is-the-handoff`, `developer-elsewhere`).

## The Log Is the Handoff (`log-is-the-handoff`)

- Active `SprintBacklog.md` and `IdeoBacklog.md` files maintain `> Now:` (current stage/mode and latest gate decision) and `> Waiting for PO:` (semicolon-separated pending questions, or `None`) at the top (`ProductBacklog.md` has neither). Update those lines whenever log state changes.
- Before ending a session or compacting context, record what changed, key decisions and cognitive revisions, verification status, and the exact next resumption step in chapter 4 (`Increment`) of `SprintBacklog.md` (or the active mode chapter of `IdeoBacklog.md`) — never create separate out-of-band handoff files.
- A resuming session reads `> Now:`, `> Waiting for PO:`, and the latest signed `Gate` line (`details/gates.md`) before acting; commit changes only within the git reach already granted.

## Collaborating Across Separate Sessions or Tools (`developer-elsewhere`)

- Regardless of whether the Developer runs in another session of the same host or in a different tool altogether, `SprintBacklog.md` remains the single source of truth.
- When sessions can message each other directly, communicate directly and pass file paths for long review findings; when working across separate tools without direct messaging, take turns on the shared workspace and record whose turn is next in chapter 4.
