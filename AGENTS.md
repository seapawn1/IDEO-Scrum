# IDEO-Scrum

A plugin for Claude Code and DeepSeek Harness (DSH) that combines Design Thinking with Scrum Sprints for solo work with AI.

## Repository map

| Area | Location | Purpose |
| --- | --- | --- |
| Plugin source | `plugins/ideo-scrum/` | Three kernels, three role commands, Stakeholder, templates, board, and modular commitments hook (`hooks/lib/`) |
| DSH bundle | `dsh/` (`src/`, `test/`, `locale/`), `package.json`, `cordis.patch.yml` | Registers the same methodology and roles in DSH |
| Public and project docs | `docs/` | User guides, lasting specifications, and historical material under `docs/archive/` |
| Work records | `scrum/` | Product log, derived board, and active Sprint / IDEO logs |
| Checks | `scripts/` | Deterministic DSH/hook tests (`check_dsh.mjs`, `hooks_test/`), docs, packaging, and modular `board_check/` |

Use `scrum/ProductBacklog.md` and Git history for current product state. Active Sprint and IDEO work lives under `scrum/`.

## Repository rules

- The README describes the plugin, its file map, installation, and source authorization; do not put current repository status there.
- The plugin version lives in `plugins/ideo-scrum/.claude-plugin/plugin.json`. For a release, keep `package.json` and both README version markers aligned, and verify the marketplace manifest still contains exactly the single core plugin.
- `package.json` has no `scripts` or dependencies. Its `files` allowlist excludes `dsh/test/`, `docs/`, `scrum/`, and repository tooling from the DSH bundle.
- Keep plugin content self-contained. Relative references between skills must name the path, such as `../scrum-kernel/SKILL.md`.
- Third-party excerpt files start with `> Source:` and `> License:` matching `ATTRIBUTION.md`. Register a new source in `ATTRIBUTION.md` before adding its material. The d.school sources are non-commercial.
- When moving or renaming files, update all references in the same change and search for remaining old paths.
- Preserve existing historical tags. Routine Sprint closeout does not create a tag; release or milestone tags require an explicit request.
- A Release PR aligns the plugin, package, README versions, and newest changelog entry. Run `node scripts/check_release.mjs`; after authorized merge, an explicitly authorized matching `vX.Y.Z` tag runs the GitHub Release workflow. Do not enable `main` branch protection before `1.0.0`.
- During Increment, commit locally in the Sprint branch (do not push half-finished drafts). When handing off into `## 5. Test` (or pushing Test-remediation fixes to an open Sprint PR), pushing the Sprint feature branch and opening/updating its PR for CI is pre-authorized by the Product Owner. Do not push directly to `main`, merge PRs, create/push tags, publish, or write to other external services without explicit authorization.
- `AGENTS.md` and `CLAUDE.md` changes require Product Owner authorization. `CLAUDE.md` remains a one-line import of `AGENTS.md`.
- Keep raw test output outside the repository. Never commit provider addresses, credentials, or tokens.

## Validation

Run checks that cover the changed files. The standard local set is:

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

`npm pack --dry-run --json --ignore-scripts` inspects the actual DSH package manifest. `scripts/stranger_test/driver.py selftest` is a local precheck because it requires Windows `USERPROFILE` and the local `claude-magpie` executable; it does not run in Ubuntu CI. Static validation does not prove live host behavior.

## Sprint closeout

Follow the Sprint Goal. Return unfinished work to the Product Backlog. Review removes the active Sprint folder, updates the Product Backlog, and moves lasting specifications to `docs/`. Retro routes reusable lessons where they fit (DoD, `AGENTS.md`, `docs/`, or project memory). Keep Product Backlog and board changes within their authorized scope; a Developer worktree leaves the board untouched. A closing change is one local commit unless the Product Owner authorizes a different boundary.
