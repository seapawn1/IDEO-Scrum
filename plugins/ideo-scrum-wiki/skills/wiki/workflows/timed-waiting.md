---
name: timed-waiting
description: "Opt-in 5-minute CronCreate soft-gate approval workflow, jitter offset off :00/:30, CronDelete cancellation, and irreversible action circuit-breaker."
aliases: ["5-minute soft gate", "CronCreate fallback", "timed PO approval", "irreversible action circuit-breaker", "when not to arm CronCreate", "keep-awake vs CronCreate", "no in-place CronCreate re-arm"]
sources: [RAW-01#1.2, RAW-02#1.4, RAW-04#1.2, RAW-05#1.2, RAW-06#1.1, RAW-06#2.2, RAW-07#1.2, S36]
updated: "2026-12-12"
---

# Opt-In Timed-Waiting Soft-Gate Mode

Timed Waiting is an opt-in 5-minute soft-gate authorization protocol (off by default) activated only when the Product Owner explicitly turns it on. It pairs a concrete recommended decision with a single-shot 5-minute `CronCreate` wake timer so the Product Owner only needs to type when redirecting, while permanently blocking irreversible outward operations behind a hard circuit-breaker.

```mermaid
flowchart TD
    WAIT["Checkpoint or Gate ready:<br/>check irreversible circuit-breaker"] --> IRR{"git push, release, delete<br/>unmerged work, or external write?"}
    IRR -- "Yes (hard circuit-breaker)" --> HARD["Stop for explicit human authorization<br/>(never arm auto-expiry timer)"]
    IRR -- "No & clear recommendation exists" --> ARM["State recommended default + trigger time;<br/>CronCreate(recurring: false) at +5m (+1m if :00/:30)"]
    ARM --> REPLY{"PO replies before expiry?"}
    REPLY -- "Yes (direct or via Supporter)" --> DEL["Call CronDelete first;<br/>execute PO instruction"]
    REPLY -- "No (timer wakes session)" --> AUTO["Log 5m no-objection auto-advance;<br/>apply default recommendation & proceed"]
```

## Opt-In Activation and Timer Arming

- Keep Timed Waiting disabled by default; activate it only when the human PO explicitly opts into timed-waiting mode for the work. [source: RAW-01 §1.2 | as-of: 2026-12-12]
- Enable Timed Waiting directly on the active orchestrating session (once this Wiki loads, a one-line PO opt-in naming `timed-waiting` and any hard-stop Gate suffices; side-chat remarks never implicitly toggle an unnotified main session), and separate host keep-awake leases (`keep-awake vs CronCreate`, preventing OS idle-sleep while workers run) from `CronCreate` wake timers. [source: RAW-01 §1.2, RAW-04 §1.2 | as-of: 2026-12-12]
- Whenever pausing at [[stage-gates]] (in Sprint or IDEO logs) or a checkpoint and setting `Waiting for PO` ([[session-handoff]]), state a concrete recommended default plus its scheduled auto-trigger timestamp (optionally pinging an active [[supporter-relay]] notification channel if PO is away); never arm a blind countdown without a clear recommendation. [source: RAW-01 §1.2, RAW-02 §1.4, RAW-04 §1.2, RAW-05 §1.2, S36 | as-of: 2026-12-12]
- Before ending the turn on Claude Code, schedule `CronCreate` (`recurring: false`) for 5 minutes ahead, shifting `:00` or `:30` targets forward by 1 minute to avoid up to 90s early-fire jitter; on hosts without native single-shot wake timers (like DeepSeek Harness, [[dual-host-architecture]]), skip timer arming and wait normally without polling loops. [source: RAW-01 §1.2, RAW-07 §1.2 | as-of: 2026-12-12]
- Never arm `CronCreate` while a delegated Developer session or background subagent is working (host completion events wake SM reactively, and `Waiting for PO` is unset) or across intermediate Gates already delegated under [[delegation-and-authority]] (`when not to arm CronCreate`, arming during a delegated run only on an unplanned blocker with a safe default), and omit auto-advance timers when PO explicitly asks to inspect deliverables before `Gate (Test -> Close)`. [source: RAW-01 §1.2, RAW-04 §1.2, RAW-06 §1.1 | as-of: 2026-12-12]

## Early Reply Cancellation vs Timeout Auto-Advance

- If PO replies during the 5-minute window — directly or relayed verbatim via [[supporter-relay]] — call `CronDelete` as the very first step to cancel the pending wake timer, then follow PO's instruction. [source: RAW-01 §1.2 | as-of: 2026-12-12]
- If the timer fires with no PO reply, the awakened SM applies the stated default recommendation, logs the decision in the active log (noting 5-minute timed-waiting expiry with no objection), clears `Waiting for PO`, and continues into the next stage. [source: RAW-01 §1.2 | as-of: 2026-12-12]

## Hard Circuit-Breaker on Irreversible Actions

- Permanently exclude `git push`, formal releases, deleting unmerged branches or work, and any write request to external services from timed-waiting auto-advancement; irreversible or outward actions always wait for explicit confirmation ([[delegation-and-authority]], [[sprint-close-and-retro]]). [source: RAW-01 §1.2, RAW-06 §2.2 | as-of: 2026-12-12]
- Prevent 5-minute wake loops (`no in-place CronCreate re-arm`): always use single-shot `recurring: false`, never arm `CronCreate` at an explicit hard-stop checkpoint (such as pausing before `Gate (Test -> Close)` for batch review) or circuit-breaker lacking an auto-advance default, and never re-arm `CronCreate` in place if a wake fires without advancing. [source: RAW-01 §1.2, RAW-04 §1.2, RAW-06 §2.2 | as-of: 2026-12-12]

## Related nodes

- [[stage-gates]] (`workflows/stage-gates.md`) — Sprint and IDEO stage Gates
- [[delegation-and-authority]] (`roles/delegation-and-authority.md`) — Master delegation vs timed waiting
- [[supporter-relay]] (`roles/supporter-relay.md`) — verbatim PO reply via Supporter
- [[session-handoff]] (`workflows/session-handoff.md`) — `Waiting for PO` header lifecycle
- [[dual-host-architecture]] (`architecture/dual-host-architecture.md`) — Claude Code vs DSH timer support
- [[sprint-close-and-retro]] (`workflows/sprint-close-and-retro.md`) — irreversible release guards
