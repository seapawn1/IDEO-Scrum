# IDEO-Scrum Knowledge Wiki Maintenance Log (`_log.md`)

Append-only chronological record of raw-corpus ingests, four-phase Knowledge Wiki compilations, incremental updates, and lint audits (`## [YYYY-MM-DDTHH:MM:SS+08:00[Asia/Shanghai]] <ingest|compile|lint> | <title>`).

## [2026-12-12T15:52:00+08:00[Asia/Shanghai]] ingest | Seeded `_schema.md` and registered immutable baseline `RAW-01..07` + Sprint 28–37 sanitized dialogue corpus
- Established two-plane separation (`raws/_schema.md` + `raws/_log.md` in repository maintenance plane; pure-English Agent Knowledge nodes + `_index.md` + `SKILL.md` under `plugins/ideo-scrum-wiki/skills/wiki/`).
- Registered sealed baseline raw sources `RAW-01` through `RAW-07` alongside 17 post-v0.8 (Sprint 28–37) Master and Developer transcripts (27 documents / 37 pieces / 18 batches) for external sanitized batching.

## [2026-12-12T21:40:00+08:00[Asia/Shanghai]] compile | Four-phase baseline Knowledge Wiki compilation (`Extract -> Resolve -> Analyze -> Organize`)
- Replaced legacy 13-file `skills/wiki/details/` layout with 21 atomic Agent Knowledge nodes across 4 semantic domains (`architecture/`, `artifacts/`, `roles/`, `workflows/`) plus `_index.md` (`Where to start` routing map + complete catalog) and DSH-chunkable `SKILL.md` (`> 8,192` cp, 2 chunks).
- Completed `Check what ran` reconciliation across all `18/18` corpus batches (`wf_00d5e4ca-def` + post-restart `batch-01` Analyzer `wf_67190c8d-1b6`) and folded 7 precision alignments (`diverge-first` non-induced voting vs L0 no-dot-voting, IDEO folder branch flexibility, check-script per-case calibration, fast-forward merge + annotated tag closeout, anti-file-read skill-load rule, and 100% frontmatter `sources` coverage).
- Migrated all 11 active repository references (`README*.md`, `docs/*.md`, `ATTRIBUTION.md`, `.gitignore`, `scripts/check_docs.py`, `scripts/board_check/check.py`) from `skills/wiki/details/*` to the new semantic domain nodes while holding `RAW-01..07` and L0 third-party excerpts at `0 B` diff.

## [2026-12-12T21:41:00+08:00[Asia/Shanghai]] lint | Baseline Knowledge Wiki mechanical graph, provenance, and cross-host check
- Verified `scripts/wiki_lint.py check` (`ok: true`, `topic_nodes: 21`, all 10 Knowledge Wiki graph metrics `0`, all nodes `<= 6,144 B` LF, frontmatter/inline provenance superset `0` errors) and `--selftest` (`PASSED`, 21 mutation cases).
- Verified `node --test scripts/check_dsh.mjs` (`13/13` pass), `scripts/check_docs.py` (`204` links, `0` errors, 19-case `--selftest` ok), `scripts/board_check/check.py selftest` (`117` cases ok), and `claude plugin validate --strict` on `plugins/ideo-scrum`, `plugins/ideo-scrum-wiki`, and `.`.

## [2026-12-12T21:46:00+08:00[Asia/Shanghai]] ingest | Sealed immutable `RAW-08` (`08-five-gates-workflow-and-field-lessons.md`) and added 5th pre-Test `Gate` to both L0 templates
- Added `Gate (Increment → Test)` to `plugins/ideo-scrum/template/sprint-backlog-template.md` and `Gate (Prototype → <Next mode or Close>)` to `plugins/ideo-scrum/template/ideo-backlog-template.md` while keeping `RAW-01..07` untouched (`0 B`).
- Registered `RAW-08` in `raws/README.md` with explicit `supersedes_or_tensions` overriding `RAW-04 §1.2` / `RAW-05 §1.2` 4-Gate clauses, repealing `RAW-02 §1.2`'s blanket `Workflow` ban on briefs, retiring Sprint 31 session-band PBI sizing, and codifying 7 dual-kernel MIT methods plus 11 anonymized cross-project field principles.
- Confirmed `scripts/wiki_lint.py check` (`has_raw08: true`) immediately raised 7 red-light errors against the pre-`RAW-08` Commit A Wiki nodes before incremental compilation.

## [2026-12-12T22:35:00+08:00[Asia/Shanghai]] compile | Incremental Knowledge Wiki compilation (`RAW-08`) and two-lens adversarial completeness audit
- Ran 5-agent incremental Knowledge Wiki `Workflow` (`wf_92c100c2-1d5`: 2 parallel domain Extract/Merge agents -> 1 Incremental Organize & Lint agent -> 2 parallel read-only Adversarial Completeness & Graph Critics) updating `_index.md`, `SKILL.md`, and 12 domain nodes (`stage-gates`, `ideo-discovery-and-prototypes`, `lightweight-how-and-build`, `independent-test`, `team-and-refinement`, `session-handoff`, `sprint-close-and-retro`, `context-protection`, `five-roles`, `product-log`, `terms-and-templates`, `scrum-workspace`) with `(was ... until 2026-12-12, [source: RAW-08 ...])` supersession markers.
- Synchronized user-facing 5-Gate references across `README.md`, `README.zh-CN.md`, `docs/quick-start.md`, `docs/quick-start.zh-CN.md`, `docs/glossary.md`, and `scripts/board_check/check.py` fixtures, and escaped Mermaid placeholder delimiters against HTML tag stripping.

## [2026-12-12T22:38:00+08:00[Asia/Shanghai]] lint | Post-`RAW-08` incremental Knowledge Wiki mechanical & cross-host verification
- Verified `scripts/wiki_lint.py check` (`ok: true`, `has_raw08: true`, `topic_nodes: 21`, all 10 graph metrics `0`, all nodes `<= 6,144 B` LF, 0 superseded 4-Gate or blanket-no-Workflow claims, 0 privacy/path leaks) and `--selftest` (`PASSED`, 21 cases).
- Verified `claude plugin validate --strict` (3/3 pass), `node --test scripts/check_dsh.mjs` (13/13 pass), `npm pack --dry-run --json --ignore-scripts` (0 `raws/` packed), `scripts/check_docs.py` & `--selftest` (0 errors), `scripts/board_check/check.py selftest` (117 cases ok), `scripts/stranger_test/driver.py selftest`, and `sh -n` on both shell hooks.

## [2026-12-13T00:18:00+08:00[Asia/Shanghai]] lint | Independent SM, `veteran-user`, and Codex heterogeneous audit hardening
- Updated `RAW-08` `supersedes_or_tensions` to record `RAW-01 §2` (overview flowchart pre-Test transition) alongside `RAW-04 §1.2` while keeping sealed `RAW-01..07` at `0 B` diff, and documented open-ended `S28+` Sprint archive provenance in `raws/_schema.md`.
- Aligned Wiki contracts and user docs: post-Gate `leaving ## 5. Test untouched`, fixed-`Sprint Goal` plan tweaks, builder-scoped `Workflow` / on-demand CLI reviewer clarifications, `ideo-backlog-template.md §2.1` *We met...* POV license exception, 3-Markdown-template zero-comment scope, bidirectional frontmatter/body `sources` parity, and direct `<domain>/<slug>.md` doc links.
- Hardened `scripts/wiki_lint.py` (49-case `--selftest`: fail-closed linked-worktree & non-destructive `--out-dir` guard, verified-worktree transcript isolation, per-turn timezone-aware Sprint 28 cutoff, shared UNC/MSYS/Unicode-path/CJK-boundary/`github_pat_` redaction, two-phase qualification & lossless turn splitting, per-archive dynamic `as-of` headers & strict `<= 120,000` char slicing, domain-section `_index.md` & Mermaid/template 5-Gate checks) and `scripts/check_dsh.mjs` (recursive 23-file Wiki scan & byte-exact archive baseline check).
