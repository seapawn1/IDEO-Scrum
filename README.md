<p align="center"><img src="plugins/ideo-scrum/icon.png" width="96" alt="IDEO-Scrum icon: a loop around a diamond"></p>

# IDEO-Scrum

A plugin for Claude Code and DeepSeek Harness (DSH) that brings Design Thinking and Scrum Sprints to a project you build alone with AI. **v0.10.2**

[中文](README.zh-CN.md) · [Install](#install) · [Quick start](docs/quick-start.md) · [Glossary](docs/glossary.md) · [Changelog](CHANGELOG.md)

> **License note.** The d.school material in this plugin is licensed for non-commercial use only, so this repository is not open-source software in the OSI sense. See [License and attribution](#license-and-attribution).

## What it is

When you build a project alone with an AI, the rules and the state of the work live in your head and in the chat. A session ends or is compacted, and they go with it. The AI can drift, and no one but the builder looks at what it built.

IDEO-Scrum puts a Scrum team around the work. You are the Product Owner: you decide the direction, the goals, which items enter a Sprint, and when a stage Gate opens (or delegate authority explicitly to the Master). The AI plays the Scrum Master (`master`), the Developer (`developer`), and the Supporter (`supporter`, the Product Owner's secretary) — three role commands — plus a read-only `stakeholder` agent for outside views (paired on interactive UX changes with isolated temp-sandbox hands-on experiencer sub-sessions or optional project Stakeholder cards). Core methodology lives in `ideo-scrum`, while optional personal working conventions live in the companion plugin `ideo-scrum-wiki` so you can switch them on or off cleanly. When the question is what people want, or what counts as good, it brings the IDEO five modes from Stanford's d.school as a shared toolbox across every Sprint. Everything is written into plain Markdown logs in your repository, so a new session reads the log and carries on.

It is not a project-management tool: no JIRA or Linear integration, and not a platform for a team.

## A session, shortened

A shortened Claude Code example, not a transcript; the wording will differ. The explicit Gates are the point: by default the work waits for stage permission at each Gate before starting the next stage, not just for approval of the previous result.

```text
You:            /ideo-scrum:master
                I'm building a small CLI that prints one quote a day. Help me get started.
Scrum Master:   First the product log: what is the product, and what should it achieve next?
You:            It prints a quote every morning. Done means I still enjoy it after a month.
Scrum Master:   Written to scrum/ProductBacklog.md: the product, the Product Goal, three items.
                Shall we open a Sprint?
You:            Open it and start Why.
Scrum Master:   Why, the Sprint Goal: "Daily quote: it prints one quote from a list; adding a quote
                takes one command." Do you sign Gate (Why -> What) and move on to What?
You:            Sign it and start What.
                ... What: items are refined in 2.2; Gate (What -> How) opens How, where the Developer writes a lightweight plan ...
Developer:      The plan is in chapter 3 of the sprint log. Ready for Gate (How -> Increment)?
You:            Sign Gate (How -> Increment) for local commits.
                ... the Developer builds, checks in chapter 4, and stops before Gate (Increment -> Test); once signed, chapter 5 Test runs independent review, and Gate (Test -> Close) closes the Sprint ...
```

What this leaves in your repository is plain Markdown you can read and edit: standing `scrum/ProductBacklog.md`, plus `scrum/sprint-01-<name>/SprintBacklog.md` in the working tree while the Sprint is active (deleted at closeout, with its history kept in Git commits). The [quick start](docs/quick-start.md) walks through the whole thing, step by step.

## Who it is for

A good fit:

- You build your own project with Claude Code or DSH, and you know Scrum, or will read the Scrum Guide beside this plugin (it ships with it).
- You want the rules to follow the plugin instead of being dictated again in every session, and a session that breaks off or is compacted to pick up where it stopped.

Not a fit:

- You need JIRA or Linear integration, or a platform for a whole team.
- You want the AI to run a project without human value accountability: unless you explicitly delegate to the Master, stage Gates wait for your permission.
- You want Scrum to the letter of the Scrum Guide: see [How it differs from textbook Scrum](#how-it-differs-from-textbook-scrum).

## Install

A git repository for your project is recommended; the Scrum Master can set one up for you.

**Claude Code.** In a Claude Code session (install the core framework `ideo-scrum`, plus the optional working-conventions companion `ideo-scrum-wiki` if you want the multi-session orchestration and log conventions):

```text
/plugin marketplace add seapawn1/IDEO-Scrum
/plugin install ideo-scrum@ideo-scrum
/plugin install ideo-scrum-wiki@ideo-scrum
/reload-plugins
```

To check, run `claude plugin list` in a terminal: it shows `ideo-scrum@ideo-scrum` (and `ideo-scrum-wiki@ideo-scrum` if installed) as enabled.

**DeepSeek Harness (DSH `0.2.2-rc.5`+).** The number in these instructions is the DSH host version, not the IDEO-Scrum plugin version (`0.10.2`). Clone this repository to a location you plan to keep. In the DSH sidebar, open **Plugins → Add plugin**. Enter the absolute path to the repository root (the folder with `package.json`) in **Package name or address** and select **Install**. DSH links `@seapawn/ideo-scrum` to that directory rather than copying it. Open a new **Standard** session in the project you want to work on.

## Upgrade

**Claude Code.** Run this in a terminal (and run `claude plugin update ideo-scrum-wiki@ideo-scrum` as well if you installed the companion Wiki plugin):

```sh
claude plugin update ideo-scrum@ideo-scrum
```

Then run `/reload-plugins` in a session that is already open. Third-party marketplaces do not update themselves by default: to have Claude Code do it, open `/plugin`, go to Marketplaces, select `ideo-scrum` and choose Enable auto-update. What changed in each release is in the [changelog](CHANGELOG.md).

The update from `0.6.3` to `0.7.0` is verified on Claude Code `2.1.326` (`claude plugin update`, plugin enabled, no uninstall). The update from `6.0.3` to `0.7.0` is expected to follow the same path but is not verified yet. The DSH path to `0.7.0` was checked on 2026-11-23 with a temporary copy of the desktop profile (the desktop app itself was not opened). To check what actually loaded, and for the DSH migration, see [Migrating an existing installation](docs/maintaining.md#migrating-an-existing-installation).

**DSH.** On DSH `0.2.2-rc.5`, a link to a local directory has no in-place update button in the plugin details, only **Uninstall**. The path verified for `6.0.3 → 0.6.3` is: in **Plugins**, **Uninstall** the old link, then **Add plugin** with the new path, restart DSH, and open a new **Standard** session. Updating a linked checkout in place is not separately tested.

**Migrating existing project logs.** When upgrading a repository whose `scrum/ProductBacklog.md` still uses a legacy 7-column table, an orphan `Current items` subsection under `## 3`, `#### <ID>: <Title>` cards, or an inline archive section, or whose `SprintBacklog.md ## 3. How` uses a legacy 4-column work-item table or 2-column `| Slice | Actionable Plan |` table, remove the orphan subsection and place chunked `### <ID>: <Title>` cards directly under `## 3. Product Backlog Items` (see [`product-backlog-template.md`](plugins/ideo-scrum/template/product-backlog-template.md)), delete any inline archive section and legacy Sprint archive folder (closed Sprint history stays in git commit history and any retained `sprint-*` tags, lasting specs in `docs/`, and reusable lessons or rejected-PBI negative results in project memory), and switch `## 3. How` to the 3-column `| Done | Slice | Actionable Plan |` table (`| :---: | --- | --- |`, putting `✓` in column 1 for completed slices and leaving pending slices blank, keeping inline `(PBI-xxx)` tags in column 2 `Slice` on multi-PBI Sprints, and sinking micro-decisions and file/pipe details to bullets below the table; see [`sprint-backlog-template.md`](plugins/ideo-scrum/template/sprint-backlog-template.md) and [`artifacts/board-extraction.md`](plugins/ideo-scrum-wiki/skills/wiki/artifacts/board-extraction.md)).

## Your first sentence

In a Claude Code session, call one of the three role commands:

```text
/ideo-scrum:master          # Scrum Master: orchestrates Planning, Gates, Review and Retro; protects context; routes reviews
/ideo-scrum:developer       # Product Developer: sizes items, shapes lightweight How, runs disposable prototypes, builds the Increment
/ideo-scrum:supporter       # Supporter (Product Owner's secretary): decision-free chores (the board, summaries) and verbatim relay for the Product Owner
```

Each Claude Code role command calls its required core kernels in order, and when `ideo-scrum-wiki` is enabled its `PostToolUse` hook prompts loading `ideo-scrum-wiki:wiki` next (see the [role rules](plugins/ideo-scrum-wiki/skills/wiki/roles/five-roles.md)). For an outside critique of the product, summon the read-only [`stakeholder`](plugins/ideo-scrum/agents/stakeholder.md) agent in a fresh subagent with one role card from `scrum/ProductBacklog.md` section 2.1 — or, when interactive UX surfaces change (CLI commands, UI/views, hooks/commands, session/state persistence, or install/migration), run an isolated `%TEMP%`/`/tmp` sandbox experiencer sub-session embodying that section 2.1 role card (or an optional project `.claude/agents/` experience card). When `ideo-scrum-wiki` is enabled and you explicitly ask for an independent second opinion on an open decision (in natural language or via `/second-opinion` / `/ideo-scrum-wiki:second-opinion`), [`second-opinion`](plugins/ideo-scrum-wiki/skills/second-opinion/SKILL.md) packages a bias-free brief and dispatches a fresh read-only [`advisor`](plugins/ideo-scrum-wiki/agents/advisor.md) subagent at the host's highest available reasoning tier and `max` thinking effort (`effort: max`).

In a DSH **Standard** session, use its native skill entries:

```text
/master
/developer
/supporter
```

Type the entry or choose it from the `/` suggestions (and call the read-only `stakeholder` tool or `Stakeholder` preset when an outside persona view is needed, or `/second-opinion` and the read-only `advisor` tool/preset for an explicit independent second opinion while `config.rules` is `"wiki"`). You can add the request in the same message: `/master Help me plan the next Sprint.` In DSH, the role brings in IDEO, Scrum and (unless `config.rules="off"`) the Wiki in order; Sprint loads as needed (or explicitly with `/master /sprint-kernel`). DSH also recognizes a standalone `/name` in the middle of a sentence; wrap it in backticks when you are only mentioning it.

In Claude Code, you can also say it in your own words:

```text
Use ideo-scrum to plan the next Sprint; I have five items to refine.
I'm not sure this feature is worth building. Run a round of user research first.
```

What loads, and when: the Scrum and Sprint material, and the companion Wiki, come only when summoned — by a role, by naming `ideo-scrum`, one of its kernels or `ideo-scrum-wiki`, or by asking to create or change its logs; a general question about Scrum is answered as usual. In Claude Code, the IDEO methods often step in by themselves for prototyping and testing. For brainstorming and defining a problem the model usually answers directly: name `ideo-kernel` if you want its methods (a known limitation).

## How it differs from textbook Scrum

IDEO-Scrum departs from the official Scrum and SGEP guides on purpose in one foundational place, stated with its reason in [`departures.md`](plugins/ideo-scrum-wiki/skills/wiki/architecture/departures.md#departures-from-the-official-guides):

| Here | Why |
| --- | --- |
| Only the Product Owner must be human | One person works with AI, and keeps the value decisions |

## Where your work lives

Your project grows one `scrum/` folder (or `<track>/scrum/` per independent product in a Monorepo) with zero nested `documents/` clutter. This is the companion convention's layout; if your project already has places of its own, use those.

| Path | What is in it |
| --- | --- |
| `scrum/ProductBacklog.md` | The product log: the product, the Product Goal, section 1.3 DoD, stakeholder role cards, and items |
| `scrum/sprint-NN-<name>/SprintBacklog.md` | One active Sprint bound 1-to-1 to its Git branch, from Why to Test, with its running notes (deleted directly upon closeout and merged into `main`, with no automatic tag by default) |
| `scrum/ideo-<name>/IdeoBacklog.md` | A parallel multi-method IDEO five-mode discovery folder — concise outer brainstorm takeaways and competing-option comparisons under `## 3. Ideate`, the settled proposal in unnumbered `### Proposal`, test evidence, and 5 mode Gates recorded inline in `IdeoBacklog.md` alongside co-equal `prototype/` assets (closed via unified Review + Retro deleting `IdeoBacklog.md` and merged branches, while unadopted or deferred unapplied `prototype/*` assets may remain in `ideo-<name>/` until a later Sprint lands or retires them) |
| `scrum/ScrumBoard.html` | The board (offline static snapshot): an optional stateless one-page `file://` view of the product, open Sprints, and active `scrum/ideo-*/` logs, paired with the live local `scrum-board-server.py` monitor |

The plugin calls these files logs: the product log is the Product Backlog, the sprint log is the Sprint Backlog. Lasting large reference documents live in repository-root `docs/` rather than inside `scrum/`, reusable lessons and rejected-PBI negative results live in project memory, and closed Sprint history is traced via git commit history (plus any retained historical or PO-requested `sprint-*` annotated tags). A real example is this repository's own `scrum/` folder, written in Chinese: start with [`ProductBacklog.md`](scrum/ProductBacklog.md).

## Board and hook

Two small things help you find your place when a project has several logs.

**The board.** Ask the Scrum Master or Supporter to start the zero-dependency local read-only board service (or wire a `.claude/launch.json` preview entry), or run Python 3 (`python` or `python3`) from your project root against the installed plugin's script (`python -I -X utf8 <plugin-root>/board/scrum-board-server.py --project .`, using your Claude plugin cache or DSH clone path — or `plugins/ideo-scrum/board/scrum-board-server.py` inside this repository) and open `http://127.0.0.1:8765` (`--port <port>` or `PORT` overrides the port): it auto-discovers single-root or multi-`scrum/` Monorepo tracks (honoring `.ideo-scrum-tracks` or safe directory discovery), keeps the spacious two-column view on single-track projects or adds a top coupled multi-track pulse bar across tracks, and updates automatically in place as logs or branches change (with automatic stale-snapshot protection holding the last clean view during `0 B` truncations or mid-save edits) and zero AI intervention. For an offline `file://` snapshot without keeping a server running, pass `--write-static scrum/ScrumBoard.html` (omitting the path also defaults to `scrum/ScrumBoard.html` and exits immediately after writing; or let a separate `supporter` secretary session or an on-demand lightweight helper subagent in a single Scrum Master session write single-root `scrum/ScrumBoard.html` without switching roles or interrupting mid-Sprint work — gitignored or tracked on `main` per repository policy, kept untouched inside Developer worktrees, and making zero network requests on `file://`). A flow diagram shows the product (short name and chunked `## 3` items), the Sprint each item flows into, and every active-path IDEO discovery log (`scrum/ideo-*/`) — attached to the product or an open Sprint via `For:`, or shown at the product level as unattached when `For:` is missing or points to a closed Sprint. Open a Sprint card for its goal, route, five Gates, `Waiting for PO`, and 3-column `How` slice progress (`Done` column `✓`), or an IDEO capsule for its question, progress, five mode Gates, `Waiting for PO`, and host log. It is made to be read at a glance, on a wide screen, a portrait screen, or a phone, and it follows your system's light or dark setting; its rules live in [`artifacts/stateless-board.md`](plugins/ideo-scrum-wiki/skills/wiki/artifacts/stateless-board.md) and [`artifacts/board-extraction.md`](plugins/ideo-scrum-wiki/skills/wiki/artifacts/board-extraction.md).

![The board of this repository, drawn from its own logs, in the light setting](docs/images/board-overview-light.png)

![The same board in the dark setting](docs/images/board-overview.png)

**Commitments.** The product, Product Goal and Sprint Goal come from the logs’ one-row commitment tables, word for word; Outcome Done and Output Done short guardrails come from the `Guardrail` (`护栏`) column of section 1.3 in `scrum/ProductBacklog.md` (with a short pointer back to section 1.3 for full signals and standards); and when a single Sprint is open, section 1.2's `Risk` (`风险`) column is added alongside its Sprint Goal as a non-commitment risk reminder. The reminders look for Sprint logs at active paths (`scrum/sprint-*/`), where a concluded log awaiting closeout may still sit; neither presence nor count proves a stage Gate is signed: check `Now` and the recorded `Gate` line.

- **Claude Code:** A small hook in `ideo-scrum` puts commitments in context when a session starts, resumes, or is compacted, and when a commitment changes. In a Git Monorepo with multiple product `scrum/` folders, a single non-root sub-product, or an optional repo-root `.ideo-scrum-tracks` manifest, it shows only neutral `path｜Product` cards until you lock one product track for the session (via `/ideo-scrum:master <path>` or natural-language role activation), keeps that lock across worktrees, compaction, and subagents in out-of-repo `$CLAUDE_PLUGIN_DATA` (live `scrum-board-server.py` monitors all discovered tracks at once, while static `scrum/ScrumBoard.html` serves single-root repositories or the `.` root track), and leaves ordinary single-root repositories completely unchanged. The hook needs a POSIX `sh`: on Windows, install Git for Windows. It has not been tried on macOS.
- **DSH:** Before a model step, the plugin reads the current checkout's logs. It adds the commitment snapshot on first use, when the text changes, or when compaction removes the previous snapshot. Compaction re-injection was verified live on DSH `0.2.2-rc.5` with plugin `0.6.3`. If it finds several Sprint logs at active paths, it gives that count rather than picking one goal. If the automatic read cannot supply a commitment, have the role reread its source log. No shell hook is needed.
- To switch commitments off, set `IDEO_SCRUM_COMMITMENTS=off` in the `env` of a Claude Code settings file or in its shell, or in the environment before starting DSH. To switch the working-conventions layer (`ideo-scrum-wiki`) off cleanly: in Claude Code, disable or uninstall `ideo-scrum-wiki@ideo-scrum` via `/plugin` — its skills (`wiki`, `second-opinion`), read-only `advisor` subagent, and hooks unload completely from the `/` menu, model skill list, and subagent roster with zero residue (`IDEO_SCRUM_RULES=off` is also honored for headless control runs); in DSH, set `config: { "rules": "off" }` on the `ideo-scrum` plugin entry (or set `IDEO_SCRUM_RULES=off` before starting DSH, which overrides `config.rules`), which restarts the plugin and unmounts `wiki`, `/second-opinion`, and the dynamic `advisor` preset/tool with zero residue (`config.rules` defaults to `"wiki"` and accepts `"memory"` as a backward-compatible alias).

## Learn more

- [Quick start](docs/quick-start.md): one page, from installing to your first closed Sprint
- [Glossary](docs/glossary.md): the plugin's own terms
- [Maintaining IDEO-Scrum](docs/maintaining.md): two hosts on one source, where repository rules load from, and how to migrate and check a candidate
- [Wiki](plugins/ideo-scrum-wiki/skills/wiki/SKILL.md): the optional working conventions shared across roles, with our single departure from the official guides in `architecture/departures.md`
- [Changelog](CHANGELOG.md): what changed in each release

## License and attribution

The original parts of this repository (the dual-plugin structure, how skills are organized, seven original methods across `ideo-kernel/methods/` and `sprint-kernel/methods/`, `raws/`, and the work records in `scrum/`) are released under the [MIT license](LICENSE). The third-party methods and excerpts the plugin carries come from three sources, each under its own terms, which MIT does not cover:

| Source | License |
| --- | --- |
| *The Scrum Guide* 2020, Ken Schwaber and Jeff Sutherland | CC BY-SA 4.0 |
| *Scrum Guide Expansion Pack* 2026.1, Ralph Jocham, John Coleman and Jeff Sutherland | CC BY-SA 4.0 |
| *Design Process Mini-Guide* (2010) and *Design Thinking Bootleg* (2018), Stanford d.school | CC BY-NC-SA 3.0 Unported and 4.0 (non-commercial) |

The d.school license forbids commercial use, so this repository is not open-source software in the OSI sense. If you plan a commercial use, read [ATTRIBUTION.md](ATTRIBUTION.md) first (it is in Chinese).

Every excerpt names its source and license, and [ATTRIBUTION.md](ATTRIBUTION.md) lists where each one lives. IDEO-Scrum is an independent work, not affiliated with Scrum.org, scrumexpansion.org, Stanford d.school or IDEO.

## Feedback

Found a problem, or have an idea? Open an [issue](https://github.com/seapawn1/IDEO-Scrum/issues). It helps to say where you run it (Claude Code or DSH, its version, your operating system), what you said, and what you saw.

## Files

| Path | What it is |
| --- | --- |
| `plugins/ideo-scrum/` | The core Claude Code plugin and shared framework source: three role commands (`master`, `developer`, `supporter`), read-only `stakeholder` agent, three kernels (`ideo`, `scrum`, `sprint`), pure-skeleton log templates in `template/`, and the dual-mode board template plus local read-only board server in `board/` |
| `plugins/ideo-scrum-wiki/` | Optional companion Claude Code plugin (`ideo-scrum-wiki:wiki`, on-demand bias-free `second-opinion` skill, and default `effort: max` read-only `advisor` agent) holding working conventions, role delegation, stage Gates, `scrum/` layout, and board extraction rules |
| `dsh/`, `package.json`, `cordis.patch.yml` | The DSH integration (`Config` rules toggle dynamically mounting `wiki`, `second-opinion`, and read-only `advisor`, plus static single-source read-only `stakeholder` preset & tool and bundle entry points) |
| `docs/` | Quick start, glossary, maintenance guide, and lasting project reference documents |
| `raws/` | Structured personal methodology raw corpus (excluded from distributed packages) |
| `scrum/` | This project's own Scrum work, in Chinese: `ProductBacklog.md` and active `sprint-NN-*/` / `ideo-*/` logs (closed Sprint history stays in git commit history and retained `sprint-*` tags) |
| `scripts/` | Documentation and board checks, and tests for a first Sprint |
| `.claude-plugin/` | The Claude Code marketplace list (`ideo-scrum` and `ideo-scrum-wiki`) |
| `LICENSE`, `ATTRIBUTION.md`, `CHANGELOG.md`, `AGENTS.md`, `CLAUDE.md` | The license, the sources and their terms, the release notes, and the instructions for working on this repository (`AGENTS.md` holds them; `CLAUDE.md` imports it) |
