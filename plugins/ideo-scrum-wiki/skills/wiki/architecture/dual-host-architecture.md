---
name: dual-host-architecture
description: "Unidirectional zero-coupling split between core ideo-scrum and optional ideo-scrum-wiki, plus physical zero-residue toggles on Claude Code and DSH."
aliases: ["unidirectional plugin decoupling", "ideo-scrum-wiki toggle", "DSH Config.rules", "zero reverse-reference", "DSH continuation chunks", "IDEO_SCRUM_RULES"]
sources: [RAW-01#1.1, RAW-02#1.1, RAW-07#1.2, S29, S30, S31, S32, S33, S35, S36, S37]
updated: "2026-12-12"
---

# Dual-Plugin Unidirectional Boundary and Dual-Host True Toggle

IDEO-Scrum splits canonical methodology (`ideo-scrum`) from optional conventions (`ideo-scrum-wiki`). Core `ideo-scrum` holds zero Wiki references, `raws/` stays out of bundles, and Claude Code and DeepSeek Harness (DSH) provide zero-residue toggles.

## Unidirectional Two-Plugin Split (`zero reverse-reference`)

- Core `ideo-scrum` ships canonical sources and skeletons (`SG2020`, `SGEP 2026.1`, d.school modes plus 42 `ideo-kernel` methods — 38 *Bootleg* `CC BY-NC-SA 4.0` + 4 `MIT` — isolating `CC BY-NC-SA` in `ideo-kernel`, except `ideo-backlog-template.md` `§2.1`'s *We met...* POV prompt, so `scrum-kernel` and `sprint-kernel`'s 3 `MIT` methods hold zero `CC BY-NC-SA`, [[ideo-discovery-and-prototypes]]), thin commands (`master`, `developer`, `supporter`), read-only `agents/stakeholder.md`, zero-comment Markdown templates, the board template, and commitment hooks; conventions live solely in `ideo-scrum-wiki` (`ideo-scrum-wiki:wiki`). [source: RAW-01 §1.1, RAW-07 §1.2, S31, S35, S36, S37 | as-of: 2026-12-12]
- Enforce unidirectional decoupling (`zero reverse-reference`): `plugins/ideo-scrum/` (including skill `description` frontmatter) and `dsh/chunks.js` hold zero mentions of `ideo-scrum-wiki`, `skills/wiki`, `skills/memory`, or `rules-layer` — touching zero core bytes when toggling conventions; every `skills/*/**/*.md` subdoc anchors intra-skill (`methods/<peer>.md`, `modes/<mode>.md`, never `./<peer>.md`) and `<= 2`-hop cross-kernel links to `skills/<skill>/` (`Base directory` / `resourceBase`); and `ideo-scrum-wiki` cites bare `ideo-scrum` filenames without cross-plugin paths ([[five-roles]], [[terms-and-templates]]). [source: RAW-02 §1.1, RAW-07 §1.2, S31, S35, S36, S37 | as-of: 2026-12-12]
- Keep repo-root `raws/` (`_schema.md`, `_log.md`, `active-raw` `01..NN-*.md`) out of bundles: humans own `_schema.md`, `raws/` rationale (why, rejected options, counterexamples), and `git diff` review while AI and lint maintain links, `_index.md`, `_log.md`, and provenance/size caps. [source: RAW-01 §1.1, RAW-07 §1.2, S36 | as-of: 2026-12-12]

## Claude Code Physical Toggle and Hook Summoning (`ideo-scrum-wiki toggle`)

- In Claude Code, `ideo-scrum-wiki`'s `wiki` description plus `PostToolUse` hook (`matcher: "Skill"` on `scrum-kernel`/`sprint-kernel`, active even before `scrum/` exists on blank-page repos, [[product-log]]) and `SessionStart` `compact` recovery (inside `.git`-bounded non-symlink `scrum/ProductBacklog.md` workspaces; exit `0` outside) summon `ideo-scrum-wiki:wiki` with zero general-task noise. [source: RAW-07 §1.2, S33 | as-of: 2026-12-12]
- Disabling `ideo-scrum-wiki` in `/plugin` unmounts its skill and hooks with zero `/` menu residue; in headless control runs, `IDEO_SCRUM_RULES=off` (on fresh or `--resume` sessions) suppresses `PostToolUse` hints and emits a `SessionStart` opt-out with zero L0 soft-skip prose. [source: RAW-02 §1.1, RAW-07 §1.2, S29, S33, S36 | as-of: 2026-12-12]
- Separate `.claude-plugin/marketplace.json` packaging avoids static `skills/` scan residue; distinct plugin cache roots require bare filenames, never cross-plugin paths. [source: RAW-02 §1.1, RAW-07 §1.2, S35, S36, S37 | as-of: 2026-12-12]

## DeepSeek Harness Physical Toggle and Safe Chunking (`DSH Config.rules`)

- On DSH, `dsh/index.js` resolves non-volatile Schemastery `Config` at mount/reload (`rules: 'wiki' | 'memory' | 'off'`, trimmed `IDEO_SCRUM_RULES` env overriding `config.rules`, default `'wiki'`, `'memory'` alias); `'off'` restarts and unmounts `wiki`, while invalid values fail safe to `'wiki'` (or `'off'` if uninstalled) with one sanitized `[A-Za-z0-9._-]` (`<= 32` char) `ideo-scrum:rules` diagnostic. [source: RAW-07 §1.2, S29 | as-of: 2026-12-12]
- Keep Claude skills full-length (`description <= 1,024` chars; never trim shared Markdown or fork a drifting `dsh/` branch) without `cordis.patch.yml` preset overrides or `systemPrompt.section()`/`runtime-context` body dumps: `dsh/` maps `<= 480` UTF-16 code-unit catalog descriptions (throwing on unmapped `> 500` `modelInvocable` skills while `/role` keeps full text) and splits `> 8,192` cp skills into `*-2`/`*-3` parts (`userInvocable: false, modelInvocable: true`, `< 8,192` cp *after* XML + path overhead, co-locating attribution/table headers and `resourceBase`) against compaction `ToolResultPruner` (`DSH continuation chunks`). [source: RAW-07 §1.2, S30, S32 | as-of: 2026-12-12]
- On DSH, `/master`, `/developer`, and `/supporter` preload unsplit `ideo-kernel`, `scrum-kernel`, and `wiki` via turn-1 `user/message` (bypassing `tool/result` pruning), load `sprint-kernel` `1 -> 2...` on demand, run independent `runtime-context` post-compaction reloads for `wiki` and `sprint-kernel` (`rules: 'off'` keeps `sprint-kernel` reload while `offContextText` bars `plugins/ideo-scrum-wiki/` reads and passes `ideo-scrum rules-layer: off` to role subagents), and mount read-only `stakeholder` (`write: false, edit: false, maxDepth: 1`) from `agents/stakeholder.md` ([[stakeholder-review]]). [source: RAW-02 §1.1, RAW-07 §1.2, S29, S32, S36 | as-of: 2026-12-12]

## Related nodes

- [[five-roles]] (`roles/five-roles.md`) — kernel loading order
- [[terms-and-templates]] (`artifacts/terms-and-templates.md`) — pure templates
- [[ideo-discovery-and-prototypes]] (`workflows/ideo-discovery-and-prototypes.md`) — 42-method toolbox
- [[commitments-and-dod]] (`artifacts/commitments-and-dod.md`) — commitment hooks
- [[stakeholder-review]] (`roles/stakeholder-review.md`) — `stakeholder.md`
- [[departures]] (`architecture/departures.md`) — single departure
