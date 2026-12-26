---
name: timed-waiting
description: "Opt-in 5-minute CronCreate soft-gate approval workflow, jitter offset off :00/:30, CronDelete cancellation, and irreversible action circuit-breaker."
aliases: ["5-minute soft gate", "CronCreate fallback", "timed PO approval", "irreversible action circuit-breaker", "when not to arm CronCreate", "keep-awake vs CronCreate", "no in-place CronCreate re-arm"]
sources: [RAW-01#1.2, RAW-02#1.4, RAW-04#1.2, RAW-05#1.2, RAW-06#1.1, RAW-06#2.2, RAW-07#1.2]
updated: "2026-12-26"
---

# Opt-In Timed-Waiting Soft-Gate Mode

Timed Waiting is an opt-in 5-minute soft-gate protocol (off by default) pairing a concrete recommendation with a single-shot `CronCreate` wake timer while hard-blocking irreversible outward actions.

```mermaid
flowchart TD
    WAIT["Checkpoint/Gate ready:<br/>check circuit-breaker"] --> IRR{"git push, release, delete<br/>unmerged work, external write?"}
    IRR -- "Yes (circuit-breaker)" --> HARD["Stop for explicit human OK<br/>(never arm timer)"]
    IRR -- "No & clear default" --> ARM["State default + trigger time;<br/>CronCreate(recurring: false) +5m (+1m if :00/:30)"]
    ARM --> REPLY{"PO replies first?"}
    REPLY -- "Yes (direct / Supporter)" --> DEL["CronDelete first;<br/>follow PO instruction"]
    REPLY -- "No (timer fires)" --> AUTO["Log 5m no-objection;<br/>apply default & proceed"]
```

## Opt-In Activation and Timer Arming

- Keep Timed Waiting disabled by default; activate it only when the human PO explicitly opts in. [RAW-01#1.2]
- Enable Timed Waiting directly on the active orchestrating session: once this Wiki loads, a one-line PO opt-in naming `timed-waiting` and any hard-stop Gate suffices, whereas side-chat remarks never implicitly toggle an unnotified main session. Keep host keep-awake leases (`keep-awake vs CronCreate`, preventing OS idle-sleep) separate from `CronCreate` wake timers. [RAW-01#1.2, RAW-04#1.2]
- When pausing at [[stage-gates]] (Sprint or IDEO) or a checkpoint and setting `Waiting for PO` ([[session-handoff]]), state a concrete recommended default and scheduled auto-trigger timestamp, optionally pinging an active [[supporter-relay]] notification channel if PO is away; never arm a blind countdown without a clear recommendation. [RAW-01#1.2, RAW-02#1.4, RAW-04#1.2, RAW-05#1.2]
- Before ending the turn on Claude Code, schedule `CronCreate` (`recurring: false`) for 5 minutes ahead, shifting `:00` or `:30` targets forward by 1 minute to avoid up to 90s early-fire jitter; on hosts without native single-shot wake timers such as DeepSeek Harness ([[dual-host-architecture]], [[dsh-runtime]]), skip timer arming and wait normally with zero polling loops. [RAW-01#1.2, RAW-07#1.2]
- Never arm `CronCreate` while a delegated Developer or background subagent is working (host completion wakes SM reactively and `Waiting for PO` is unset) or across intermediate Gates already delegated under [[delegation-and-authority]] (`when not to arm CronCreate`, arming during a delegated run only on an unplanned blocker with a safe default); omit auto-advance timers when PO asks to inspect deliverables before `Gate (Test -> Close)`. [RAW-01#1.2, RAW-04#1.2, RAW-06#1.1]

## Early Reply Cancellation vs Timeout Auto-Advance

- If PO replies during the 5-minute window — directly or relayed verbatim via [[supporter-relay]] — call `CronDelete` as the very first step to cancel the pending wake timer, then follow PO's instruction. [RAW-01#1.2]
- If the timer fires with no PO reply, the awakened SM applies the stated default, logs the decision in the active log (noting 5-minute timed-waiting expiry with no objection), clears `Waiting for PO`, and proceeds. [RAW-01#1.2]

## Hard Circuit-Breaker on Irreversible Actions

- Permanently exclude `git push`, formal releases, deleting unmerged branches or work, external write requests, and L3 escalations (`Product`/`Product Goal` edits, overturning explicit PO taste/vetoes, or major pivots unless waived item-by-item in writing, [[escalation-tiers]]) from timed-waiting auto-advancement; silence or timer expiry never authorizes irreversible or L3 actions ([[delegation-and-authority]], [[sprint-close-and-retro]]). [RAW-01#1.2, RAW-06#2.2]
- Prevent 5-minute wake loops (`no in-place CronCreate re-arm`): always use `recurring: false`, never arm `CronCreate` at an explicit hard-stop checkpoint (such as batch review before `Gate (Test -> Close)`) or circuit-breaker lacking an auto-advance default, and never re-arm `CronCreate` in place if a wake fires without advancing. [RAW-01#1.2, RAW-04#1.2, RAW-06#2.2]

## Related nodes

- [[stage-gates]] (`workflows/stage-gates.md`) — Sprint & IDEO Gates
- [[delegation-and-authority]] (`roles/delegation-and-authority.md`) — delegation vs timed waiting
- [[escalation-tiers]] (`roles/escalation-tiers.md`) — L3 hard-stop escalation bounds
- [[supporter-relay]] (`roles/supporter-relay.md`) — verbatim PO reply relay
- [[session-handoff]] (`workflows/session-handoff.md`) — `Waiting for PO` lifecycle
- [[dual-host-architecture]] (`architecture/dual-host-architecture.md`) — host split
- [[dsh-runtime]] (`architecture/dsh-runtime.md`) — DSH timer constraints
- [[sprint-close-and-retro]] (`workflows/sprint-close-and-retro.md`) — release guards
