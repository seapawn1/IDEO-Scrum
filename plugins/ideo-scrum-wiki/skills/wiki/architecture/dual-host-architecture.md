---
name: dual-host-architecture
description: "Unidirectional zero-coupling split between core ideo-scrum and optional ideo-scrum-wiki, plus Claude Code physical zero-residue toggle and hooks."
aliases: ["unidirectional plugin decoupling", "ideo-scrum-wiki toggle", "zero reverse-reference", "IDEO_SCRUM_RULES"]
sources: [RAW-01#1.1, RAW-02#1.1, RAW-07#1.2, RAW-08#1.3, RAW-12#1.1, RAW-12#1.2, S29, S33, S35]
updated: "2026-12-26"
---

# Dual-Plugin Unidirectional Boundary and Claude Code Toggle

IDEO-Scrum separates canonical methodology (`ideo-scrum`) from optional working conventions (`ideo-scrum-wiki`). Core `ideo-scrum` holds zero Wiki references, `raws/` stays excluded from shipped bundles, and both hosts provide physical zero-residue toggles (see [[dsh-runtime]] for DeepSeek Harness runtime, chunking, and preloading).

## Unidirectional Two-Plugin Split (`zero reverse-reference`)

- Core `ideo-scrum` ships canonical methodology and pure skeletons: `SG2020`, `SGEP 2026.1`, d.school modes plus 42 `ideo-kernel` methods (38 *Bootleg* `CC BY-NC-SA 4.0` + 4 `MIT`), and 3 `sprint-kernel` `MIT` methods (isolating `CC BY-NC-SA` inside `ideo-kernel`, except `ideo-backlog-template.md` `§2.1`'s *We met...* POV prompt, [[ideo-discovery-and-prototypes]]). [RAW-01#1.1, RAW-07#1.2, RAW-08#1.3]
- Core `ideo-scrum` also ships thin commands (`master`, `developer`, `supporter`), read-only `agents/stakeholder.md`, zero-comment templates, the board template, and commitment hooks; working conventions (`ideo-scrum-wiki:wiki`) plus companion on-demand `second-opinion` (`skills/second-opinion/SKILL.md`) and hardware read-only `agents/advisor.md` (`ideo-scrum-wiki:advisor`, `model: inherit`, `effort: max`, `tools: ["Read"]`, [[escalation-tiers]]) live solely in `ideo-scrum-wiki`. [RAW-01#1.1, RAW-02#1.1, RAW-07#1.2]
- Enforce unidirectional decoupling (`zero reverse-reference`): `plugins/ideo-scrum/` (including skill `description` frontmatter) and `dsh/chunks.js` hold zero mentions of `ideo-scrum-wiki`, `skills/wiki`, `skills/memory`, or `rules-layer`, so toggling conventions touches zero core bytes. [RAW-02#1.1, RAW-07#1.2]
- Anchor every `skills/*/**/*.md` subdoc's intra-skill links (`methods/<peer>.md`, `modes/<mode>.md`, never `./<peer>.md`) and `<= 2`-hop cross-kernel links to `skills/<skill>/` (`Base directory` / `resourceBase`); inside `ideo-scrum-wiki`, cite bare `ideo-scrum` filenames without cross-plugin paths because separate marketplace plugins live under distinct cache roots ([[five-roles]], [[terms-and-templates]]). [RAW-02#1.1, RAW-07#1.2, S35]
- Keep repo-root `raws/` (`_schema.md`, `_log.md`, `active-raw` `01..NN-*.md`) excluded from both host bundles: humans own `_schema.md`, `raws/` rationale (why, rejected options, counterexamples), and `git diff` review, while AI and lint maintain links, `_index.md`, `_log.md`, and provenance/size caps. [RAW-01#1.1, RAW-07#1.2]

## Claude Code Physical Toggle and Hook Summoning (`ideo-scrum-wiki toggle`)

- Separate `.claude-plugin/marketplace.json` packaging prevents static `skills/` scan residue; disabling `ideo-scrum-wiki` in `/plugin` unmounts its skills (`wiki`, `second-opinion`), `advisor` subagent, and hooks with zero `/` menu or subagent residue, mirrored by DSH `Config.rules` ([[dsh-runtime]]). [RAW-02#1.1, RAW-07#1.2]
- When enabled in Claude Code, `wiki`'s `description` plus `PostToolUse` (`matcher: "Skill"` on `scrum-kernel`/`sprint-kernel`, active even on blank-page repos before `scrum/` exists, [[product-log]]) summon `ideo-scrum-wiki:wiki` with zero general-task noise, while core `commitments.sh` spans `SessionStart`, `UserPromptSubmit`, `PreToolUse`, `PostToolUse`, and `SubagentStart` to manage single-root commitments and multi-track `.track`/`.fp` locking under `$CLAUDE_PLUGIN_DATA/ideo-scrum-commitments/` ([[commitments-and-dod]]). On `SessionStart` `compact`, both hooks' two-stage `LC_ALL=C awk` scanners validate only that `transcript_path` is a readable non-symlink regular file (`[ -f ] && [ ! -L ] && [ -r ]`, independent of `.git` or `scrum/` and working in empty repos too): core `commitments.sh` runs its role check independently of `.track`/`.fp` and prints only when the session activated `/ideo-scrum:master|developer|supporter` (or matching role `Skill`), never on `scrum-kernel`/`sprint-kernel`/`wiki` or `scrum/` writes; companion `wiki-trigger.sh` (which has no state file) prints only when the session activated an `ideo-scrum` role command/`Skill`, invoked `scrum-kernel`/`sprint-kernel`/`wiki` `Skill`, or wrote `<track>/scrum/` paths via `Edit`/`Write`/`NotebookEdit` — both staying silent in non-role general sessions and requiring intact full skill bodies rather than summaries or prior call records. [RAW-07#1.2, RAW-12#1.1, RAW-12#1.2, S33]
- In headless control runs, `IDEO_SCRUM_RULES=off` (on fresh or `--resume` sessions) suppresses `PostToolUse` hints and emits a `SessionStart` opt-out with zero L0 soft-skip prose. [RAW-02#1.1, RAW-07#1.2, S29, S33]

## Related nodes

- [[dsh-runtime]] (`architecture/dsh-runtime.md`) — DSH toggle, chunking & preloading
- [[five-roles]] (`roles/five-roles.md`) — kernel loading order
- [[terms-and-templates]] (`artifacts/terms-and-templates.md`) — pure templates
- [[ideo-discovery-and-prototypes]] (`workflows/ideo-discovery-and-prototypes.md`) — 42-method toolbox
- [[commitments-and-dod]] (`artifacts/commitments-and-dod.md`) — commitment hooks
- [[stakeholder-review]] (`roles/stakeholder-review.md`) — `stakeholder.md`
- [[escalation-tiers]] (`roles/escalation-tiers.md`) — companion `second-opinion` & L1/L2/L3 bounds
- [[departures]] (`architecture/departures.md`) — single departure
