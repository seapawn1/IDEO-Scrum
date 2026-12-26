---
name: dsh-runtime
description: "DeepSeek Harness Config.rules physical toggle, compact catalog mapping, >8,192 cp continuation chunking, turn-1 role preloading, and compaction reloads."
aliases: ["DSH Config.rules", "DSH continuation chunks"]
sources: [RAW-02#1.1, RAW-07#1.2, RAW-09#1.3, S29, S30, S32]
updated: "2026-12-26"
---

# DeepSeek Harness Runtime, Toggle, and Safe Chunking

DeepSeek Harness (DSH) mounts the shared canonical sources from `plugins/ideo-scrum/` and `plugins/ideo-scrum-wiki/` directly via `dsh/index.js` and `dsh/chunks.js`, preserving zero-residue toggling and immunity to `ToolResultPruner` without forking Markdown (see [[dual-host-architecture]] for the cross-plugin boundary and Claude Code toggle).

## DSH Physical Toggle (`DSH Config.rules`)

- `dsh/index.js` resolves non-volatile Schemastery `Config` at mount and reload (`rules: 'wiki' | 'memory' | 'off'`, default `'wiki'`, `'memory'` legacy alias), with trimmed `IDEO_SCRUM_RULES` env overriding `config.rules` ([[dual-host-architecture]]). [RAW-07#1.2, S29]
- Setting `rules: 'off'` restarts and physically unmounts `wiki`, on-demand `second-opinion`, and the dynamic read-only `advisor` preset/tool with zero registration, preloading, or role `toolMapping` residue (`offRouting`/`offContextText` explicitly bar calling `wiki`, `second-opinion`, or `advisor`); unrecognized or non-string values fail safe to `'wiki'` (or `'off'` if uninstalled) and emit one sanitized `[A-Za-z0-9._-]` (`<= 32` char) `ideo-scrum:rules` diagnostic. [RAW-02#1.1, RAW-07#1.2, S29]

## Catalog Descriptions and Safe Chunking (`DSH continuation chunks`)

- Keep shared Claude skills full-length (`description <= 1,024` chars; never trim shared Markdown or fork a drifting `dsh/` copy) without `cordis.patch.yml` preset overrides or `systemPrompt.section()`/`runtime-context` full-body dumps. [RAW-07#1.2, S30, S32]
- `dsh/chunks.js` maps over-500-char model-invocable skill descriptions (the three core kernels plus companion `second-opinion`, holding zero `ideo-scrum-wiki`/`skills/wiki`/`skills/memory`/`rules-layer` strings) to `<= 480` UTF-16 code-unit catalog entries, throwing on unmapped `> 500`-char `modelInvocable` skills while `/role` commands retain full text. [RAW-07#1.2, S30, S32]
- Split `> 8,192` cp skills into `*-2`/`*-3` continuation parts (`userInvocable: false, modelInvocable: true`, staying `< 8,192` cp *after* XML and 260-char `&`-escaped path overhead, co-locating attribution/table headers and `resourceBase`) so compaction `ToolResultPruner` never clips them (manual `/compact` skips the pruner; see [[independent-test]] for live pruner probes); slim `wiki` and `second-opinion` `SKILL.md` files (`< 7,200` cp body) each fit in one chunk with zero `*-2`. [RAW-07#1.2, RAW-09#1.3, S30, S32]

## Role Preloading, Compaction Recovery, and Read-Only Subagents

- DSH `/master`, `/developer`, and `/supporter` preload unsplit `ideo-kernel`, `scrum-kernel`, and active `wiki` via turn-1 `user/message` (bypassing `tool/result` pruning) while keeping `sprint-kernel` (`1 -> 2...`) and companion `second-opinion` strictly on demand ([[five-roles]]). [RAW-02#1.1, RAW-07#1.2, S32]
- Independent `runtime-context` post-compaction reloads cover `wiki` and `sprint-kernel`; under `rules: 'off'`, `sprint-kernel` reload stays active while `offContextText` bars `wiki`, `second-opinion`, `advisor`, and reading `plugins/ideo-scrum-wiki/`, passing `ideo-scrum rules-layer: off` to role subagents. [RAW-07#1.2, S29, S32]
- DSH mounts core read-only `stakeholder` statically via `cordis.patch.yml` (`agents/stakeholder.md`, `write: false, edit: false, maxDepth: 1`, [[stakeholder-review]]) and — strictly when `Config.rules` is active (`'wiki'`/`'memory'`, leaving `cordis.patch.yml` untouched) — dynamically mounts read-only `advisor` (`plugins/ideo-scrum-wiki/agents/advisor.md`, `dsh-tool-fs` `write: false, edit: false` with zero search/skill/shell tools, `maxDepth: 1, modelSelection: true`, zero hardcoded `reasoningEffort`, [[escalation-tiers]]) via `ctx.inject(['loader', 'agentPresets'])`. [RAW-02#1.1, RAW-07#1.2]

## Related nodes

- [[dual-host-architecture]] (`architecture/dual-host-architecture.md`) — two-plugin split & CC toggle
- [[five-roles]] (`roles/five-roles.md`) — kernel loading order
- [[stakeholder-review]] (`roles/stakeholder-review.md`) — read-only `stakeholder`
- [[escalation-tiers]] (`roles/escalation-tiers.md`) — companion `second-opinion` & L1/L2/L3 bounds
- [[commitments-and-dod]] (`artifacts/commitments-and-dod.md`) — commitment injection
- [[independent-test]] (`workflows/independent-test.md`) — live `ToolResultPruner` probes
- [[terms-and-templates]] (`artifacts/terms-and-templates.md`) — portable frontmatter
