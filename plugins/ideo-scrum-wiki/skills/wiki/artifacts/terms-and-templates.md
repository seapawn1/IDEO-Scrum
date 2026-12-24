---
name: terms-and-templates
description: "Pure-skeleton L0 templates, plain log terminology, working-convention deviation logging, file-first review iteration, and frozen text preservation."
aliases: ["pure-skeleton templates", "working-convention deviations", "file-first review", "canonical log names", "three-line live-state header", "Occam's razor conventions", "clean-room method authoring"]
sources: [RAW-01#1.1, RAW-02#1.1, RAW-02#1.2, RAW-03#1.2, RAW-04#1.1, RAW-04#1.3, RAW-05#1.2, RAW-05#1.3, RAW-06#1.1, RAW-06#1.2, RAW-07#1.2, RAW-08#1.1, RAW-08#1.3, RAW-09#1.1, RAW-09#1.3, RAW-10#1.1, RAW-10#1.4, RAW-11#1.1, RAW-12#1.3, SG2020, MiniGuide-2010, Bootleg-2018, S29, S30, S31, S32, S33, S34, S35, S37]
updated: "2026-12-24"
---

# Canonical Log Terms, Pure Templates, and Review Iteration

Core `ideo-scrum` templates are zero-comment skeletons; this Wiki holds conventions and iterates on disk with frozen quotes.

## Pure-Skeleton Templates and Plain Names (`canonical log names`)

- Core templates (`product-backlog-template.md` with no top `>` line and chunked `## 3` cards, `sprint-backlog-template.md` with 2-line `| Done | Slice | Actionable Plan |` `## 3. How`, `ideo-backlog-template.md`) have zero `<!-- ... -->` comments (`pure-skeleton templates`; `scrum-board-template.html` stays `wiki`-free) so `ideo-scrum-wiki` off leaks zero rules; cite bare filenames ([[dual-host-architecture]]). [RAW-01#1.1, RAW-02#1.1, RAW-03#1.2, RAW-09#1.1, RAW-10#1.1]
- Bar plugin paths, heading hashes (`#13-definition-of-done`, breaking non-English logs), and slugs in templates/logs; write `<track>/scrum/ProductBacklog.md (§1.3)` (`scrum/ProductBacklog.md (§1.3)` on single-root/`.` track). [RAW-01#1.1, RAW-03#1.2, RAW-07#1.2, RAW-12#1.3, S35]
- Use plain names resolved under the active product's `<track>/scrum/`: `ProductBacklog.md` (*product log*, no header/gates), `sprint-NN-<suffix>/SprintBacklog.md` (*sprint log*, `Why`..`Test`), `ideo-<suffix>/IdeoBacklog.md` (*IDEO log*, `2.1 POV` + `2.2 HMW` in `2. Define`, plus unnumbered `### Proposal` under `## 3. Ideate` before `Gate (Ideate -> <Next mode or Close>)` — `### 方案` or `### 原型方案` in Chinese logs, kept optional in `board_check` for backward compatibility, [[ideo-discovery-and-prototypes]]). [RAW-03#1.2, RAW-04#1.1, RAW-05#1.2, RAW-05#1.3, RAW-12#1.3, SG2020]
- Both `sprint-backlog-template.md` and `ideo-backlog-template.md` carry five Gates ([[stage-gates]]): `Gate (Increment -> Test)` and `Gate (Prototype -> <Next mode or Close>)` included (was 4 gates until 2026-12-12). [RAW-08#1.1]
- Cap `SprintBacklog.md`/`IdeoBacklog.md` top `>` headers at three live lines (`Started:`/`Opened:`, `Now:`, `Waiting for PO:`), zero rules ([[session-handoff]]). [RAW-01#1.1, RAW-04#1.3, S34]
- Split `Test`: `IdeoBacklog.md ## 5. Test` probes prototypes formatively to revise POV (never acceptance proof, [[ideo-discovery-and-prototypes]]); `SprintBacklog.md ## 5. Test` checks `Output`/`Outcome Done` and `§1.2` risks ([[independent-test]]). [RAW-05#1.3, RAW-06#1.1, SG2020, Bootleg-2018]
- Keep skill frontmatter portable: no hardcoded `model`, `effort`, or `context: fork` on kernels ([[dual-host-architecture]]). [RAW-02#1.1, RAW-07#1.2, S35]

## Conventions, Deviations, and Sizing

- Route `ideo-scrum-wiki` from slim `SKILL.md` through `_index.md` as the sole complete topical-node catalog (no `[dev,sm]`/`*Supplement*` labels): follow what fits, or log deviations in `SprintBacklog.md ## 4. Increment` or active `IdeoBacklog.md`. [RAW-01#1.1, RAW-03#1.2, RAW-09#1.3]
- Apply Occam's Razor: omit self-evident columns/basics, and keep MIT methods `<= 50` LF lines by cutting repetition. [RAW-01#1.1, RAW-03#1.2, RAW-04#1.3, S31, S34]
- Size logs, `SKILL.md`, `_index.md`, and Wiki nodes (`<= 6,144 B`, no giant single-line rows) for one-pass `Read` against `~10 KB` truncation. [RAW-01#1.1, RAW-03#1.2, RAW-04#1.3, RAW-09#1.3, RAW-10#1.1, RAW-10#1.4, RAW-11#1.1]

## File-First Review and Frozen Text (`file-first review`)

- Write drafts to working-tree files (`file-first review`, replacing `full-text-review` pastes); SM/subagents audit minor alignments, saving PO review for whole drafts/taste ([[context-protection]], [[independent-test]]). [RAW-02#1.2, RAW-04#1.3, S29, S32]
- Keep PO words, signed commitments/Gates, and canonical quotes verbatim — holding d.school `## Cleaned Transcription` and SGEP excerpts at `0 B` diff when editing `Use Before`/`Use Notes`/`SKILL.md`. [RAW-01#1.1, RAW-04#1.3, RAW-06#1.2, S37]
- Author the 7 clean-room MIT methods (`ideo-kernel` 4, `sprint-kernel` 3) with `## Method` (`License: MIT`), neutral examples, and `> Source:`/`> License:` (`## Cleaned Transcription` is d.school `CC BY-NC-SA` only; zero copying, paraphrasing, or commercial book steps/cases). [RAW-01#1.1, RAW-08#1.3, Bootleg-2018, S30, S31, S35]
- Keep attribution self-contained: cite exact editions/licenses inline (2010 *Mini-Guide* `CC BY-NC-SA 3.0 Unported`, 2018 *Bootleg* `CC BY-NC-SA 4.0`, `MIT`), 1-hop headers, zero `> 2`-hop `ATTRIBUTION.md` links, `UTC` examples, local log time. [RAW-01#1.1, RAW-02#1.1, MiniGuide-2010, Bootleg-2018, S31, S33]

## Related nodes

- [[dual-host-architecture]] (`architecture/dual-host-architecture.md`) — split
- [[product-log]] (`artifacts/product-log.md`) — product log
- [[commitments-and-dod]] (`artifacts/commitments-and-dod.md`) — commitments
- [[increment-and-handback]] (`workflows/increment-and-handback.md`) — deviations
- [[ideo-discovery-and-prototypes]] (`workflows/ideo-discovery-and-prototypes.md`) — IDEO `Test`
- [[independent-test]] (`workflows/independent-test.md`) — Sprint `Test`
