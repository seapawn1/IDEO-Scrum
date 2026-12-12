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
