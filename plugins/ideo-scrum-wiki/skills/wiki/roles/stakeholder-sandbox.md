---
name: stakeholder-sandbox
description: "Tier-2 Hands-on Experiencer Stakeholder rules: zero-setup sandbox sub-sessions, optional .claude/agents cards, blind-persona cwd isolation, and 4 hard sandbox redlines."
aliases: ["hands-on experiencer stakeholder", "stakeholder temp sandbox", "four stakeholder sandbox redlines", "Tier-2 stakeholder"]
sources: [RAW-02#1.1, RAW-02#1.2, RAW-02#2, RAW-03#1.2, RAW-06#1.1, RAW-07#1.2, RAW-12#1.2, SGEP-2026.1, S28, S29, S30, S33, S34, S35]
updated: "2026-12-24"
---

# Tier-2 Hands-on Experiencer Stakeholders and Sandbox Redlines

While core `ideo-scrum` ships `agents/stakeholder.md` as a Tier-1 hardware read-only reviewer, interactive and runtime UX changes require a **Tier-2 Hands-on Experiencer** that exercises real user tasks firsthand inside a disposable `%TEMP%`/`$TMPDIR`/`/tmp` sandbox with `0 B` impact on the repository or host home (see [[stakeholder-review]] for `§2.1` role cards, Tier-1 boundaries, and summoning rules).

```mermaid
flowchart TD
    SUM["Summon Stakeholder (one 2.1 role card)"] --> SURF{"Touched surface?"}
    SURF -- "Pure docs / rules / architecture / 2nd opinion" --> T1["Tier-1 Read-Only: 0 Bash calls"]
    SURF -- "CLI / UI / views / hooks / commands / state / install" --> T2["Tier-2 Experiencer: isolated %TEMP% or /tmp sandbox<br/>(zero-setup sub-session or optional .claude/agents card)"]
    T2 --> GUARD["4 Redlines: temp copy + isolated config, 0 B repo & git refs,<br/>0 external writes, 0 real home read/write + clean temp on exit"]
```

## Zero-Setup Universal Path, Optional Project Cards, and Blind `cwd` Isolation

- **Tier-1 baseline (`0 B` hardware read-only)**: shipped `agents/stakeholder.md` on CC, DSH `stakeholder` (`cordis.patch.yml`, [[dsh-runtime]]), and read-only project reader cards (`*reader*`) never run `Bash` ([[stakeholder-review]]). [RAW-02#1.1, RAW-02#2, RAW-06#1.1, RAW-07#1.2]
- **Tier-2 zero-setup universal path (any repo, CC or DSH)**: with zero `.claude/agents/` files required, PO or SM dispatches a fresh isolated `%TEMP%`/`$TMPDIR`/`/tmp` sandbox sub-session embodying one `<track>/scrum/ProductBacklog.md §2.1` role card to trial the product via `Bash`. **Optional reusable CC cards**: projects with recurring personas may define `.claude/agents/<name>.md` cards with `tools: Read, Grep, Glob, Skill, Bash` and `disallowedTools: Write, Edit, NotebookEdit, Agent`. Align `name` with `SubagentStart` ([[context-protection]]): `SubagentStart` injects locked-track commitments into practitioner cards (`veteran-user`) and generic `ideo-scrum:stakeholder` in multi-track CC sessions while skipping blind-test globs (`first-time-*`, `*stranger*`, `*reader*`), so blind stranger/reader reviews in commitment-bearing sessions must use a blind-named `.claude/agents/` card or run in a **public-only `%TEMP%`/`/tmp` copy** (no `scrum/`, `raws/`, `AGENTS.md`, `.git` history, or memory); because CC caches `.claude/agents/` at startup, same-Sprint card edits use a fresh `claude -p` child session (`cwd` on that public-only `%TEMP%`/`/tmp` copy for blind personas so `SessionStart` leaks zero commitments). [RAW-02#2, RAW-03#1.2, RAW-06#1.1, RAW-12#1.2, S30, S34]

## Mode Switch, Mandatory `## 5. Test` Bar, and Four Hard Redlines

- **Automatic mode switch & frozen `Test` bar**: on pure doc, convention, or static architecture summons, Tier-2 cards run `0` `Bash` calls (matching Tier 1); whenever interactive or runtime UX surfaces change (CLI commands, UI/views, hooks/commands, session/state persistence, or install/migration), `§2.2` frozen `## 5. Test` criteria ([[independent-test]], [[team-and-refinement]]) must include at least one Tier-2 hands-on experiencer sandbox run — read-only code reading never substitutes. [RAW-02#1.2, RAW-02#2, RAW-06#1.1, S29, S33, S35]
- **Four hard sandbox redlines** govern every Tier-2 `Bash` call: (1) initialize a disposable workspace strictly under `%TEMP%`, `$TMPDIR`, or `/tmp` with isolated `HOME`/`USERPROFILE`, `XDG_CONFIG_HOME`, `GIT_CONFIG_GLOBAL=/dev/null` (`NUL` on Windows), `GIT_CONFIG_NOSYSTEM=1`, and isolated app/tool/plugin config and data dirs (`CLAUDE_CONFIG_DIR`/`CLAUDE_PLUGIN_DATA` or a temp DSH profile) so child CLIs (`git`, etc.) never read host global Git config or home files; (2) leave the real checkout, worktree, and `.git` refs at `0 B` diff (zero edits, staging, commits, branch creations/deletions, tags, or stashes — parent `SM`/`PO` captures pre/post `git status --porcelain`, `HEAD`, and branch/tag lists so blind personas never touch the real repo); (3) execute zero `git push` or `gh` commands, network publishes, or external side effects; and (4) **never read or modify** the host user's real home configs (real Claude/DSH config dirs, global Git config, host credentials, or project memory), unlinking junctions/symlinks first and deleting the temp sandbox before returning inline command/output summaries (blind personas also bar `Bash` or file reads on internal repo records). [RAW-02#2, RAW-06#1.1, S28, S33]
- Only PO or SM dispatches Tier-2 experiencer runs for `## 5. Test` or Sprint Review (never the builder, [[independent-test]], [[sprint-close-and-retro]]), surfacing lived friction and satisfaction gaps rather than acting as a unit-test runner. [RAW-02#1.2, RAW-02#2, RAW-06#1.1, SGEP-2026.1, S30]

## Related nodes

- [[stakeholder-review]] (`roles/stakeholder-review.md`) — Tier-1 read-only `stakeholder` & `§2.1` cards
- [[independent-test]] (`workflows/independent-test.md`) — frozen `## 5. Test` interactive UX bars
- [[context-protection]] (`roles/context-protection.md`) — SM review routing & `SubagentStart`
- [[five-roles]] (`roles/five-roles.md`) — five roles & subagent boundaries
- [[dsh-runtime]] (`architecture/dsh-runtime.md`) — DSH read-only `stakeholder` mount
