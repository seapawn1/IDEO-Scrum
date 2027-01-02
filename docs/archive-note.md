# Pause and Archive Note (`v0.10.6`)

- **Date:** `2027-01-02T11:26:55+08:00`
- **Frozen release:** `v0.10.6` (tag `v0.10.6`, commit `4245ce1`)
- **Repository tip before this note:** `8bd5cec` (6 backlog-only commits in `4245ce1..8bd5cec` touching only `scrum/ProductBacklog.md`: Sprint 58/59 planning and cancellation updates plus the net addition of `PBI-165` returned to `待选` / backlog, with `PBI-166` added and removed; zero plugin source changes relative to `v0.10.6`)
- **Tracking issue:** [seapawn1/IDEO-Scrum#10](https://github.com/seapawn1/IDEO-Scrum/issues/10)

## Status

Active development of `IDEO-Scrum` is paused at `v0.10.6`, and the repository is prepared for GitHub's reversible read-only **Archive** status. Release and version metadata (`plugins/ideo-scrum/.claude-plugin/plugin.json`, `package.json`, `CHANGELOG.md`), the marketplace manifest (`.claude-plugin/marketplace.json`), plugin source code, hooks, board tooling, DSH compatibility ranges (`engines.dsh`: `>=0.2.2-rc.5 <0.3.0`), and license notices remain unchanged.

## Rationale for Pausing at `v0.10.6`

1. **`v1.0.0` is not ready.** Releasing `1.0.0` requires a complete manual review of every component and the documentation/wiki architecture, which has not been completed.
2. **`v0.11.0` would be an empty bump.** No plugin, hook, board, or DSH source changes have landed since `v0.10.6` — the 6 commits in `4245ce1..8bd5cec` touch only `scrum/ProductBacklog.md`, covering Sprint 58/59 planning and cancellation updates plus the net addition of `PBI-165` (returned to `待选` / backlog, while `PBI-166` was added and removed).
3. **Maintenance and verification footprint vs. core methodology.** GitHub Linguist excludes prose and methodology Markdown (~916 KB on `main`, ~922 KB including this note) and counts `1,169,189 B` across four code/markup languages (`Python` `644,021 B` / 55.1%, `JavaScript` `277,781 B` / 23.8%, `Shell` `128,739 B` / 11.0%, `HTML` `118,648 B` / 10.1%). Across tracked files, that counted total breaks down into `scripts/` test and verification tooling (`602,001 B`, 51.5%), runtime/UI scaffolding and DSH integration across `plugins/ideo-scrum/board/` (`293,710 B`), `plugins/ideo-scrum/hooks/` (`128,739 B`; 10 files covering 5 lifecycle events), and `dsh/` (`84,558 B` counted JS: `32,833 B` in `dsh/src/` plus `51,725 B` in `dsh/test/`) totaling `507,007 B` (43.4%), and the generated board snapshot `scrum/ScrumBoard.html` (`60,181 B`, 5.1%), alongside the Markdown methodology layer (3 role commands, 1 Stakeholder agent, 3 kernels, and pure log templates).
4. **Reversible read-only signaling.** Enabling GitHub **Archive** communicates that the repository is paused without ongoing maintenance burden while preserving all commits, tags, releases, and issues. The repository can be reopened at any time via **Settings → General → Danger Zone → Unarchive this repository**.

## Preserved Reusable Asset and Attribution

The standalone design-thinking kernel remains intact under `plugins/ideo-scrum/skills/ideo-kernel/` (entrypoint: [`plugins/ideo-scrum/skills/ideo-kernel/SKILL.md`](../plugins/ideo-scrum/skills/ideo-kernel/SKILL.md)):

- **5 modes** (`modes/`)
- **42 method cards** (`methods/`): 38 derived from Stanford d.school *Design Thinking Bootleg* (2018) under **CC BY-NC-SA 4.0**, and 4 original plugin-author methods under **MIT**
- **No script or hook coupling**, so the methodology content can be referenced or reused cleanly in future work

All existing license and attribution terms remain intact in [ATTRIBUTION.md](../ATTRIBUTION.md) and [LICENSE](../LICENSE):

| Source | License |
| --- | --- |
| Original plugin material (including 4 original `ideo-kernel` methods and 3 original `sprint-kernel` methods) | MIT |
| *The Scrum Guide* 2020 | CC BY-SA 4.0 |
| *Scrum Guide Expansion Pack* 2026.1 | CC BY-SA 4.0 |
| Stanford d.school *Design Process Mini-Guide* (2010) | CC BY-NC-SA 3.0 Unported (non-commercial) |
| Stanford d.school *Design Thinking Bootleg* (2018) | CC BY-NC-SA 4.0 (non-commercial) |

Because the d.school materials carry non-commercial terms, this repository is not open-source software in the OSI sense.

## Remaining Backlog Items

Six uncompleted items remain recorded as `待选` (backlog) in [scrum/ProductBacklog.md](../scrum/ProductBacklog.md) for reference if development resumes: `PBI-12`, `PBI-111`, `PBI-124`, `PBI-100`, `PBI-158`, and `PBI-165`.

## Resuming Work

After unarchiving on GitHub, review the open backlog items in [scrum/ProductBacklog.md](../scrum/ProductBacklog.md), check DSH compatibility (`engines.dsh`: `>=0.2.2-rc.5 <0.3.0`) against current host releases, and decide whether to simplify the runtime scaffolding or resume toward a reviewed `1.0.0`.
