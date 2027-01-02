<p align="center"><img src="plugins/ideo-scrum/icon.png" width="96" alt="IDEO-Scrum icon: a loop around a diamond"></p>

# IDEO-Scrum

A plugin for Claude Code and DeepSeek Harness (DSH) that brings Design Thinking and Scrum Sprints to a project you build with AI. **v0.10.6**

[中文](README.zh-CN.md) · [Install](#install) · [Quick start](docs/quick-start.md) · [Glossary](docs/glossary.md) · [Changelog](CHANGELOG.md)

> **License note.** The d.school material in this plugin is licensed for non-commercial use only, so this repository is not open-source software in the OSI sense. See [License and attribution](#license-and-attribution).

> **Status: paused at `v0.10.6`.** Active development is paused pending full review; no `0.11.0` or `1.0.0` release is planned here, and this repository is prepared for reversible read-only GitHub Archive status. `plugins/ideo-scrum/skills/ideo-kernel/` and all notices in [ATTRIBUTION.md](ATTRIBUTION.md) remain preserved; see [docs/archive-note.md](docs/archive-note.md) for the rationale.

## What it is

IDEO-Scrum keeps the product, Sprint, and discovery work in Markdown logs that a new session can read and continue. It provides three role commands — Scrum Master, Developer, and Supporter — three methodology kernels, pure log templates, a board, and a Stakeholder agent. The Stakeholder has the tools configured by the host and provides an outside evaluation; it does not take over implementation or Product Owner decisions.

It is for solo work with AI. It is not a project-management platform and does not integrate with JIRA or Linear.

## Install

**Claude Code.** Add the marketplace, install the single plugin, then reload plugins:

```text
/plugin marketplace add seapawn1/IDEO-Scrum
/plugin install ideo-scrum@ideo-scrum
/reload-plugins
```

Run `claude plugin list` in a terminal to confirm `ideo-scrum@ideo-scrum` is enabled.

**DSH (`>=0.2.2-rc.5 <0.3.0`).** Clone this repository to a stable location. In **Plugins → Add plugin**, enter the absolute path to the repository root — the folder containing `package.json` — and install it. Open a new **Standard** session in the project you want to work on.

## First command

Call a role in Claude Code:

```text
/ideo-scrum:master
/ideo-scrum:developer
/ideo-scrum:supporter
```

Or call the corresponding role in a DSH Standard session:

```text
/master
/developer
/supporter
```

The role loads the IDEO and Scrum kernels as needed; Sprint guidance is available on demand. Say what you are building and the Scrum Master will help you establish the product log and decide whether to open a Sprint.

## Where your work lives

The standard layout uses one `scrum/` directory per product. Monorepos can use a product track such as `<track>/scrum/`.

| Path | What it contains |
| --- | --- |
| `scrum/ProductBacklog.md` | Product, Product Goal, Definition of Done, Stakeholders, and ordered work |
| `scrum/sprint-<id>-<name>/SprintBacklog.md` | The active Sprint Goal, selected work, plan, Increment notes, and Test |
| `scrum/ideo-<id>/IdeoBacklog.md` | Discovery findings and decisions; may also be nested under an active Sprint |
| `scrum/ScrumBoard.html` | Optional offline board snapshot |

The logs remain plain Markdown. Keep closed Sprint history in Git. Use repository-root `docs/` for lasting project specifications.

## Board and commitments

- Run `plugins/ideo-scrum/board/scrum-board-server.py --project .` with Python 3 for a live local board at `http://127.0.0.1:8765`; pass `--write-static scrum/ScrumBoard.html` for a one-time offline snapshot.
- The board discovers product, Sprint, and IDEO logs and updates as local files or branches change.
- The commitments integration places the product, Product Goal, Definition of Done guardrails, and applicable Sprint Goal in context. Set `IDEO_SCRUM_COMMITMENTS=off` to disable it.

## How it differs from textbook Scrum

| Here | Why |
| --- | --- |
| The Product Owner must be a person | A person keeps accountability for product value and direction while AI contributes to the work |

## License and attribution

Original plugin material is released under the [MIT license](LICENSE). The third-party material carried by the plugin has separate terms, and MIT does not cover it:

| Source | License |
| --- | --- |
| *The Scrum Guide* 2020 | CC BY-SA 4.0 |
| *Scrum Guide Expansion Pack* 2026.1 | CC BY-SA 4.0 |
| Stanford d.school *Design Process Mini-Guide* (2010) and *Design Thinking Bootleg* (2018) | CC BY-NC-SA 3.0 Unported and CC BY-NC-SA 4.0; non-commercial |

See [ATTRIBUTION.md](ATTRIBUTION.md) for authors, source links, and locations in this repository. IDEO-Scrum is independent and is not affiliated with Scrum.org, scrumexpansion.org, Stanford d.school, or IDEO.

## Files

| Path | What it is |
| --- | --- |
| `plugins/ideo-scrum/` | The Claude Code plugin: three role commands, Stakeholder agent, three kernels, templates, board, and hook |
| `dsh/`, `package.json`, `cordis.patch.yml` | DSH integration (`src/`, `locale/`, `test/`) and bundle metadata |
| `docs/` | Quick start, glossary, maintainer guide, project references, and historical archive |
| `scrum/` | This repository's product and active Sprint / IDEO logs |
| `scripts/` | Documentation, packaging, DSH, board, and local experience checks |
| `.claude-plugin/` | Claude Code marketplace metadata for the single plugin |
| `LICENSE`, `ATTRIBUTION.md`, `CHANGELOG.md`, `AGENTS.md`, `CLAUDE.md` | License, source terms, release history, and repository instructions |

## Feedback

Found a problem or have an idea? Open an [issue](https://github.com/seapawn1/IDEO-Scrum/issues). Include the host and version, operating system, what you said, and what you saw.
