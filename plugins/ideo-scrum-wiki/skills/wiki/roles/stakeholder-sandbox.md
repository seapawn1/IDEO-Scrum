---
name: stakeholder-sandbox
description: "Tier-2 Hands-on Experiencer Stakeholder rules, mode switching, mandatory Chapter 5 interactive UX bars, and four hard temp-sandbox redlines."
aliases: ["hands-on experiencer stakeholder", "stakeholder temp sandbox", "four stakeholder sandbox redlines", "Tier-2 stakeholder"]
sources: [RAW-02#1.1, RAW-02#1.2, RAW-02#2, RAW-03#1.2, RAW-06#1.1, RAW-07#1.2, RAW-12#1.2, SGEP-2026.1, S28, S29, S30, S33, S34, S35]
updated: "2026-12-24"
---

# Tier-2 Hands-on Experiencer Stakeholders and Sandbox Redlines

While core `ideo-scrum` ships `agents/stakeholder.md` as a Tier-1 hardware read-only reviewer, interactive and runtime UX changes require a **Tier-2 Hands-on Experiencer** that tries the workflow firsthand inside a disposable `%TEMP%`/`$TMPDIR`/`/tmp` sandbox with `0 B` impact on the real repository or host home (see [[stakeholder-review]] for `§2.1` role cards, Tier-1 boundaries, and summoning rules).

```mermaid
flowchart TD
    SUM["Summon Stakeholder (one 2.1 card)"] --> SURF{"Touched surface?"}
    SURF -- "Pure docs / rules / architecture / 2nd opinion" --> T1["Tier-1 Read-Only: 0 Bash calls"]
    SURF -- "Hooks / commands / compact / tracks / UI / CLI / install" --> T2["Tier-2 Experiencer: Bash in %TEMP% or /tmp sandbox"]
    T2 --> GUARD["4 Redlines: temp copy + isolated config,<br/>0 B real repo diff, 0 external writes, 0 real home touch"]
```

## Two-Tier Carrier Split and Startup Cache Rule

- Keep shipped `plugins/ideo-scrum/agents/stakeholder.md`, DSH `stakeholder` (`cordis.patch.yml`, [[dsh-runtime]]), and pure reader cards (`public-reader`) at `0 B` hardware read-only (`Read, Grep, Glob, Skill` only; barring `Write, Edit, NotebookEdit, Bash, Agent`) as **Tier-1 Read-Only Reviewers**. [RAW-02#1.1, RAW-02#2, RAW-06#1.1, RAW-07#1.2]
- Upgrade project-root `.claude/agents/<name>.md` experience personas (such as `veteran-user` and `first-time-user`, keeping their exact `name` so `SubagentStart` commitment injection into practitioners vs blind-test skip on stranger/reader cards stays intact, [[context-protection]]) to **Tier-2 Hands-on Experiencers**: `tools: Read, Grep, Glob, Skill, Bash` and `disallowedTools: Write, Edit, NotebookEdit, Agent`. Repositories without project `.claude/agents/` cards, or DSH runs, dispatch an isolated sandbox experiencer sub-session carrying one `<track>/scrum/ProductBacklog.md §2.1` card. Because Claude Code caches `.claude/agents/` definitions at session startup, same-Sprint edits to `.claude/agents/*.md` must be exercised in a freshly spawned `claude` child session rather than in-process parent `Agent` calls. [RAW-02#2, RAW-03#1.2, RAW-06#1.1, RAW-12#1.2, S30, S34]

## Mode Switch, Mandatory `## 5. Test` Bar, and Four Hard Redlines

- **Automatic mode switch**: when summoned on pure documentation, convention prose, or static architecture questions, a Tier-2 card executes `0` `Bash` calls (behaving identically to Tier 1); whenever hooks, commands/skill triggers, `/compact` continuation, multi-track selection, `ScrumBoard.html`/UI, CLI scripts, or install/migration flows change, `§2.2` frozen `## 5. Test` criteria ([[independent-test]], [[team-and-refinement]]) must include at least one Tier-2 hands-on experiencer sandbox run — pure read-only code inspection never substitutes. [RAW-02#1.2, RAW-02#2, RAW-06#1.1, S29, S33, S35]
- **Four hard sandbox redlines** govern every Tier-2 `Bash` call: (1) copy or initialize a disposable workspace strictly under `%TEMP%`, `$TMPDIR`, or `/tmp` with isolated `CLAUDE_CONFIG_DIR`/`CLAUDE_PLUGIN_DATA` (or a temporary DSH profile) and walk realistic user tasks firsthand; (2) leave the real checkout and worktree at `0 B` diff (`git status` clean, zero commits, branches, or tags); (3) execute zero `git push`, `gh`, network publishes, or external side effects; and (4) never read or mutate the host user's real home configs (real Claude config directory, real DSH `desktop` profile, or credentials), cleaning up temporary sandboxes before returning (`first-time-user` additionally bars `Bash` or file reads against internal `scrum/`, `raws/`, `AGENTS.md`, git history, or memory). [RAW-02#2, RAW-06#1.1, S28, S33]
- Only PO or SM dispatches Tier-2 experiencer runs for `## 5. Test` or Sprint Review (never the builder, [[independent-test]], [[sprint-close-and-retro]]), reporting concrete friction, unexpected outputs, and satisfaction gaps rather than acting as a unit-test runner. [RAW-02#1.2, RAW-02#2, RAW-06#1.1, SGEP-2026.1, S30]

## Related nodes

- [[stakeholder-review]] (`roles/stakeholder-review.md`) — Tier-1 read-only `stakeholder` & `§2.1` cards
- [[independent-test]] (`workflows/independent-test.md`) — frozen `## 5. Test` interactive UX bars
- [[context-protection]] (`roles/context-protection.md`) — SM review routing & `SubagentStart`
- [[five-roles]] (`roles/five-roles.md`) — five roles & subagent boundaries
- [[dsh-runtime]] (`architecture/dsh-runtime.md`) — DSH read-only `stakeholder` mount
