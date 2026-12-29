# Maintaining IDEO-Scrum

This guide is for maintainers of the IDEO-Scrum repository across Claude Code and DeepSeek Harness (DSH). For a project Sprint, see the [quick start](quick-start.md), [README](../README.md), and [glossary](glossary.md). ([中文](maintaining.zh-CN.md))

## One source, two hosts

The main plugin under `plugins/ideo-scrum/` is the single methodology source. Claude Code loads its plugin manifest; DSH registers the same skills, roles, Stakeholder, and commitments integration from the repository.

| Area | Claude Code | DSH |
| --- | --- | --- |
| Roles, kernels, templates, and board | Marketplace manifest and plugin files | `dsh/src/index.js` and `cordis.patch.yml` |
| Stakeholder | `plugins/ideo-scrum/agents/stakeholder.md` | `preset-stakeholder` in `cordis.patch.yml` |
| Commitments | `commitments.sh` and `hooks/lib/` | `dsh/src/commitments.js` context |
| Package metadata | `plugin.json` and marketplace manifest | `package.json`, `cordis.patch.yml`, and `dsh/locale/` |

The Stakeholder has the host tools configured for the role. Its boundary is to evaluate from an outside perspective without taking over implementation or Product Owner decisions.

## Checks

Run the checks that match the changed files. The deterministic CI workflow runs the repository checks on Ubuntu; `scripts/stranger_test/driver.py selftest` remains a local precheck because it needs Windows `USERPROFILE` and the local `claude-magpie` executable.

```sh
claude plugin validate --strict plugins/ideo-scrum
claude plugin validate --strict .
node --test "dsh/test/*.test.mjs" "scripts/hooks_test/*.test.mjs"
node --test scripts/check_dsh.mjs
node scripts/check_release.mjs
node scripts/check_release.mjs --selftest
node scripts/check_pack.mjs
node scripts/check_pack.mjs --selftest
python -X utf8 -I scripts/check_docs.py
python -X utf8 -I scripts/check_docs.py --selftest
python -X utf8 -I scripts/board_check/check.py selftest
python -X utf8 -I plugins/ideo-scrum/board/scrum-board-server.py --selftest
```

`npm pack --dry-run --json --ignore-scripts` checks the actual package manifest. Static checks do not prove live Claude Code or DSH behavior; run isolated host probes only when the change requires runtime evidence.

## Repository rules and release

[`AGENTS.md`](../AGENTS.md) is the shared repository rule file; [`CLAUDE.md`](../CLAUDE.md) imports it. Keep `package.json` free of scripts and dependencies, and keep `dsh/test/`, `docs/`, `scrum/`, and repository tooling out of the DSH tarball. Do not change versions with content-only changes.

For a release, open a Release PR that aligns the plugin and package versions, both README version markers, and the newest changelog entry. The PR workflow runs the release checker. After authorized merge, an explicitly authorized matching `vX.Y.Z` tag starts `release.yml`, which verifies the tag and creates a GitHub Release. Routine Sprint closeout does not create a tag; existing tags are retained. Keep `main` branch protection disabled until `1.0.0`.

Keep raw test output outside the repository. Do not include provider addresses, credentials, or tokens in committed evidence.
