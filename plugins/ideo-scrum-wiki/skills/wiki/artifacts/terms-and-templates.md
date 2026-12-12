---
name: terms-and-templates
description: "Pure-skeleton L0 templates, plain log terminology, working-convention deviation logging, file-first review iteration, and frozen text preservation."
aliases: ["pure-skeleton templates", "working-convention deviations", "file-first review", "canonical log names", "three-line live-state header", "Occam's razor conventions", "clean-room method authoring"]
sources: [RAW-01#1.1, RAW-02#1.1, RAW-02#1.2, RAW-03#1.2, RAW-04#1.1, RAW-04#1.3, RAW-05#1.2, RAW-05#1.3, RAW-06#1.1, RAW-06#1.2, RAW-07#1.2, RAW-08#1.1, RAW-08#1.3, RAW-09#1.1, RAW-09#1.3, SG2020, MiniGuide-2010, Bootleg-2018, S29, S30, S31, S32, S33, S34, S35, S36, S37]
updated: "2026-12-13"
---

# Canonical Log Terms, Pure Templates, and Review Iteration

Core `ideo-scrum` templates are zero-comment skeletons; this Wiki holds conventions, iterating on disk with verbatim quotes.

## Pure-Skeleton Templates and Plain Log Names (`canonical log names`)

- Core Markdown log templates (`product-backlog-template.md` with no top `>` line, `sprint-backlog-template.md` carrying the 2-line `| Slice | Actionable Plan |` `## 3. How` header, `ideo-backlog-template.md`) hold zero `<!-- ... -->` comments (`pure-skeleton templates`: headings, live `>` lines, table headers, Mermaid/POV slots only; `scrum-board-template.html` stays `wiki`-free) so `ideo-scrum-wiki` `off` leaks zero rules; cite bare filenames ([[dual-host-architecture]]). [source: RAW-01 §1.1, RAW-02 §1.1, RAW-03 §1.2, RAW-09 §1.1, S36 | as-of: 2026-12-13]
- Bar plugin paths, heading hashes (`#13-definition-of-done`, breaking non-English logs), and slugs in templates/logs; write `scrum/ProductBacklog.md (§1.3)`. [source: RAW-01 §1.1, RAW-03 §1.2, RAW-07 §1.2, S35 | as-of: 2026-12-12]
- Use plain names: `scrum/ProductBacklog.md` (*product log*, no header/gates), `scrum/sprint-NN-<suffix>/SprintBacklog.md` (*sprint log*, `Why`..`Test`), `scrum/ideo-<suffix>/IdeoBacklog.md` (*IDEO log*, `2.1 POV` + `2.2 HMW` in `2. Define`). [source: RAW-03 §1.2, RAW-04 §1.1, RAW-05 §1.2, SG2020 | as-of: 2026-12-12]
- Both `sprint-backlog-template.md` and `ideo-backlog-template.md` carry five explicit chapter/mode Gates ([[stage-gates]]) — adding `Gate (Increment -> Test)` and `Gate (Prototype -> <Next mode or Close>)` closing every chapter/mode (was 4 gates until 2026-12-12). [source: RAW-08 §1.1 | as-of: 2026-12-12]
- Cap `SprintBacklog.md`/`IdeoBacklog.md` top `>` headers at three live lines (`Started:`/`Opened:`, `Now:`, `Waiting for PO:`), zero standing rules ([[session-handoff]]). [source: RAW-01 §1.1, RAW-04 §1.3, S34 | as-of: 2026-12-12]
- Split `Test`: `IdeoBacklog.md ## 5. Test` probes prototypes formatively to learn and revise POV (never acceptance proof, [[ideo-discovery-and-prototypes]]); `SprintBacklog.md ## 5. Test` verifies `Output`/`Outcome Done` and `§1.2` risks ([[independent-test]]). [source: RAW-05 §1.3, RAW-06 §1.1, SG2020, Bootleg-2018, S35 | as-of: 2026-12-12]
- Keep skill frontmatter portable: no hardcoded `model`, `effort`, or `context: fork` on kernels ([[dual-host-architecture]]). [source: RAW-02 §1.1, RAW-07 §1.2, S35 | as-of: 2026-12-12]

## Working Conventions and Intentional Deviations

- Route `ideo-scrum-wiki` from slim `SKILL.md` through `_index.md` as the sole 21-node catalog (no `[dev,sm]` tags or `*Supplement*` labels): follow what fits, or log deviations and why in `SprintBacklog.md ## 4. Increment` or active `IdeoBacklog.md`. [source: RAW-01 §1.1, RAW-03 §1.2, RAW-09 §1.3, S36 | as-of: 2026-12-13]
- Apply Occam's Razor to templates, rules, and methods: omit Wiki lines that echo self-evident columns or basics, and keep MIT methods `<= 50` LF lines by cutting repetition rather than packing lines. [source: RAW-01 §1.1, RAW-03 §1.2, RAW-04 §1.3, S31, S34, S36 | as-of: 2026-12-12]
- Size logs, `ProductBacklog.md §3.2` rows, `SKILL.md`, `_index.md`, and Wiki nodes (`<= 6,144 B`, no giant single-line rows) for one-pass `Read` against `~10 KB` truncation. [source: RAW-01 §1.1, RAW-03 §1.2, RAW-04 §1.3, RAW-09 §1.3, S36 | as-of: 2026-12-13]

## Direct Disk-File Review and Frozen Verbatim Text (`file-first review`)

- Write drafts to working-tree files (`file-first review`, relaxing pre-2026-12-12 `full-text-review` pastes); SM/subagents audit minor alignments, saving PO review for whole drafts and value/taste ([[context-protection]], [[independent-test]]). [source: RAW-02 §1.2, RAW-04 §1.3, S29, S32, S36 | as-of: 2026-12-12]
- Keep PO words, signed commitments/Gates, and canonical quotes verbatim — holding d.school `## Cleaned Transcription` and SGEP excerpts at `0 B` diff when editing `Use Before`/`Use Notes` or `SKILL.md`. [source: RAW-01 §1.1, RAW-04 §1.3, RAW-06 §1.2, S37 | as-of: 2026-12-12]
- Author the 7 clean-room MIT methods across `ideo-kernel` (4) and `sprint-kernel` (3) with `## Method` (`License: MIT`) and neutral examples (`## Cleaned Transcription` is d.school `CC BY-NC-SA` only; zero copying, paraphrasing, or commercial book cases in `methods/*.md` or logs), with `> Source:`/`> License:` above quotes. [source: RAW-01 §1.1, RAW-08 §1.3, Bootleg-2018, S30, S31, S35 | as-of: 2026-12-12]
- Keep skill attribution self-contained: cite exact editions/licenses inline (2010 *Mini-Guide* `CC BY-NC-SA 3.0 Unported`, 2018 *Bootleg* `CC BY-NC-SA 4.0`, `MIT`) with 1-hop headers, zero `> 2`-hop `ATTRIBUTION.md` links, `UTC` examples, and local log time. [source: RAW-01 §1.1, RAW-02 §1.1, MiniGuide-2010, Bootleg-2018, S31, S33 | as-of: 2026-12-12]

## Related nodes

- [[dual-host-architecture]] (`architecture/dual-host-architecture.md`) — split
- [[product-log]] (`artifacts/product-log.md`) — `ProductBacklog.md`
- [[commitments-and-dod]] (`artifacts/commitments-and-dod.md`) — commitments
- [[context-protection]] (`roles/context-protection.md`) — PO attention
- [[lightweight-how-and-build]] (`workflows/lightweight-how-and-build.md`) — ch 4
- [[ideo-discovery-and-prototypes]] (`workflows/ideo-discovery-and-prototypes.md`) — IDEO `Test`
- [[independent-test]] (`workflows/independent-test.md`) — Sprint `Test`
