---
name: _schema
description: "Layout, Agent Knowledge node format, provenance, authority tiers, and incremental consolidation rules for the IDEO-Scrum Knowledge Wiki. Read before writing anything; never edit during a build run."
---

# IDEO-Scrum Knowledge Wiki Schema (`_schema.md`)

This schema governs `plugins/ideo-scrum-wiki/skills/wiki/` (the compiled working-conventions Knowledge Wiki shipped with the companion plugin `ideo-scrum-wiki`) and its repository-side raw corpus `raws/`. It combines Anthropic's **Knowledge Wiki** (*Agent Knowledge* graph format and four-phase `Extract → Resolve → Analyze → Organize` consolidation workflow) with Karpathy's **LLM-Wiki** (`Raw sources → The wiki → The schema`, `_index.md` + `_log.md` incremental maintenance).

## 1. Two-Plane Physical Boundary

1. **Shipped Wiki Store (`plugins/ideo-scrum-wiki/skills/wiki/`, pure English)**:
   - Distributed to Claude Code (`ideo-scrum-wiki` plugin, alongside companion on-demand `skills/second-opinion/SKILL.md` and read-only `agents/advisor.md`) and DeepSeek Harness (`package.json` `files`).
   - Holds ONLY `_index.md`, `SKILL.md`, and topical domain subdirectories (`roles/`, `artifacts/`, `workflows/`, `architecture/`).
   - Temporary build directories (`open_questions/`, `escalations.md`, and `MOVED TO [[slug]]` stubs) are consolidated and physically removed by the Organizer before publishing so end-user bundles hold zero build debris.
2. **Repository Maintenance Plane (`raws/`, excluded from distribution & `docs/`)**:
   - Holds `README.md`, `_schema.md` (this file), `_log.md` (append-only chronological `ingest|revise|compile|lint` ledger), and topical raw source files `01..NN-*.md` (`status: active-raw`). Edit existing `01..NN-*.md` files in place by topic when a rule evolves (preserving `id: RAW-NN`, original `captured_at`, and cited `## X` / `### X.Y` section numbers, and setting `updated_at: "YYYY-MM-DD"`); full diffs live in Git history (`git log -p -- raws/`). Create `NN+1-*.md` only for a genuinely new top-level methodology domain.

## 2. Authority Hierarchy (`L0 > L1 > L2 > L3`)

When sources disagree, higher tiers and newer recorded Product Owner decisions strictly override lower tiers and earlier exploratory remarks:

- **L0 — Read-Only Canonical Core (`plugins/ideo-scrum/`, `dsh/`)**: the three methodology kernels (`ideo-kernel`, `scrum-kernel`, `sprint-kernel`), three thin role commands (`master`, `developer`, `supporter`), single-source read-only `agents/stakeholder.md`, zero-comment pure-skeleton templates (`template/*.md`), commitment hooks, and stateless board template. The Wiki complements L0 with working conventions; it **never** contradicts L0, **never** copies `CC BY-NC-SA` d.school text into the Wiki, and L0 maintains **zero** reverse references to `wiki` / `memory` / `rules-layer`.
- **L1 — Primary Authoritative Raw Corpus**: `raws/01..NN-*.md` (`active-raw`, edited in place by topic with Git history; explicit `supersedes_or_tensions` always outranks `updated_at`, and files receiving only mechanical wording cleanups whose body still holds clauses superseded by later `RAW-08..11` MUST NOT bump `updated_at` — among active peer files, latest `updated_at` / declared `supersedes_or_tensions` wins) plus sanitized post-v0.8 (Sprint 28+) Master and Developer dialogue transcripts (used to verify decisions, causal rationale, and tacit Product Owner preferences; never let an agent's passing guess overrule a recorded Product Owner decision).
- **L2 — Operational History & Anonymized Field Principles**: post-v0.8 Sprint history traced via Git commit history (`scrum/sprint-<NN>-*/SprintBacklog.md` for `NN >= 28`) and retained historical annotated Git tags (`sprint-28-*` onward, open-ended `S28+` across tagged historical Sprints and untagged closed/committed Sprints), `scrum/ProductBacklog.md`, `docs/ExpertNotes.md`, dispositioned transitional conventions, and Product Owner-approved cross-project methodology principles (100% stripped of private repository names, usernames, and machine paths).
- **L3 — Structural Blueprints**: Anthropic Knowledge Wiki, Karpathy LLM-Wiki, DSH SuperAgent orchestration patterns, and `docs/glossary.md` canonical terminology.

## 3. Store Layout & Slug Rules (Relative to `skills/wiki/`)

```text
_index.md                  Single complete topical-node catalog opened on demand from SKILL.md: <= 40-line "## Where to start" routing map (bare [[slug]] links; file paths live once in domain sections), then one line per node grouped under ## <Domain> headings. (<= 6,144 B)
SKILL.md                   Slim native LLM-Wiki cross-host skill entry: 2-key frontmatter (name: wiki, description <= 500 chars), how to read this wiki (compact [ID] provenance, temporal history, CONFLICT marks, intentional departures), top-level 5-Gate flowchart TD, and explicit routing to _index.md as the single complete catalog. (<= 6,144 B; single-chunk < 7,200 cp / < 8,192 cp rendered in DSH)
roles/<slug>.md            Actor identities, authority ceiling, Master context protection, SuperAgent dispatch, L1/L2/L3 escalation bounds & companion second-opinion routing, Supporter pure relay, two-tier Stakeholder review.
artifacts/<slug>.md        Clean scrum/ workspace topology, fixed commitments & hook table contracts, ProductBacklog.md invariants, stateless ScrumBoard.html, core terms & template boundaries.
workflows/<slug>.md        Stage Gates, opt-in 5-minute timed-waiting mode, Sprint setup & splitting, pre-What team/worktree spin-up & free-form Refinement, lightweight emergent How & disposable prototypes, independent Test & red-light mutation gates, unified Sprint & IDEO Review/Retro closeout (delete active folder, merge main, default no automatic tag, retain historical sprint-* tags) & atomic Retro memory, parallel IDEO discovery (concise IdeoBacklog.md summary + sibling subfolders), cross-session log handoff.
architecture/<slug>.md     Dual-plugin unidirectional decoupling & dual-host physical true toggle, and departures.md (our single intentional departure from SGEP, kept word-for-word aligned with README.md "How it differs from textbook Scrum").
```

- **Slug Rule**: every node filename stem under `roles/`, `artifacts/`, `workflows/`, and `architecture/` uses lowercase ASCII letters, digits, and single hyphens only (`^[a-z0-9]+(?:-[a-z0-9]+)*$`), unique across the entire store (no two directories may share a filename stem).
- **Hard Page Size Ceiling**: `SKILL.md`, `_index.md`, and every `<domain>/<slug>.md` node **must be `<= 6,144 B` (`6 KB`)**, UTF-8 without BOM, pure LF (`\n`). Any topic node growing past `6,144 B` must be trimmed or split by the Organizer into two focused, cross-linked nodes; keeping `SKILL.md <= 6,144 B` guarantees single-read visibility and single-chunk `< 7,200 cp` (`< 8,192 cp` rendered) loading on DSH.
- **Zero Escape Rule**: never write `../` links escaping `skills/wiki/`; when naming components in the core plugin `ideo-scrum`, name them plainly in prose/code spans (e.g., `` `ideo-scrum`'s `sprint-backlog-template.md` ``).

## 4. Agent Knowledge Node Format, Links, Reading Cost, and Provenance

Every `<domain>/<slug>.md` node starts with this exact 5-key YAML frontmatter:

```yaml
---
name: <slug>
description: "<concise one-line summary of what this node covers and when an agent should read it>"
aliases: ["<surface form or rule handle 1>", "<surface form 2>"]
sources: [RAW-01#1.2, SG2020]
updated: "2026-12-12"
---
```

- **`name`** must equal the filename stem. Each string in **`aliases`** must be double-quoted and uniquely owned by one node across the store (`0 shared_aliases`, `0 split_aliases`).
- **Reading-Cost Layout (readers pay by the line)**:
  1. Open immediately after frontmatter with `# <Clear Title>` and a crisp 2–5 line executive summary (or compact `flowchart TD` where flow topology adds genuine structural clarity) stating the current governing rule first, including any `CONFLICT:` or superseded rule summary.
  2. Organize detailed rules under topical `## <Subtopic>` headings, **one atomic rule/fact per bullet line (1–2 crisp sentences, never rambling paragraphs or first-person session stories)**.
  3. End each node with `## Related nodes` listing connected `[[<other-slug>]]` edges paired with their skill-base-anchored path in backticks (e.g., ``- [[stage-gates]] (`workflows/stage-gates.md`) — explicit stage transitions``) so both bare-slug graph traversal and host `Base directory` `Read` calls resolve in one hop.
- **Link Rule**: every inline wikilink outside backticks MUST be a bare slug `[[<slug>]]` matching an existing node stem (`0 dangling_links`, `0 path_links`). Whenever naming a file path for `Read`, wrap the skill-root-relative path in backticks: `` `<domain>/<slug>.md` `` or `` `_index.md` ``.
- **Provenance & Temporal Discipline**:
  - Every bullet fact/rule under topical `##` sections MUST end with a compact provenance tag `[<ID>, ...]` (multiple IDs separated by `, `, e.g., `[RAW-04#1.2, RAW-08#1.1]` or `[RAW-07#1.1, SG2020]`). Legacy verbose `[source: <ID> | as-of: <YYYY-MM-DD>]` tags are retired and rejected by `wiki_lint.py` (while external temporary `prepare-corpus` batch headers keep `[SOURCE: ... | as-of: ...]`).
  - Valid `<ID>` forms: `RAW-NN` or `RAW-NN#X.Y` (resolving to `raws/NN-*.md` `id: RAW-NN` and exact section `X.Y`), `SG2020`, `SGEP-2026.1`, `MiniGuide-2010`, `Bootleg-2018` (registered in `ATTRIBUTION.md`; any node quoting third-party canonical text verbatim must also carry `> Source:` and `> License:` right below `# <Title>`), and open-ended `S28+` (`sprint-NN-*` annotated Git tags for post-v0.8 Sprints `NN >= 28`). Omit redundant `S28+` tags when `RAW-NN#X.Y` or canonical IDs already cover the rule — **before removing any `S28+` citation, verify clause by clause that the remaining `RAW-NN#X.Y` or canonical sources substantively cover every clause of that bullet**.
  - **Bidirectional alignment & node-level freshness**: `frontmatter.sources` and the set of all body provenance tokens MUST match 1:1 (zero missing from frontmatter, zero unreferenced orphan tokens). Freshness is tracked at node level via `frontmatter.updated` (`YYYY-MM-DD`), which MUST be `>= max(cited RAW captured_at, body until YYYY-MM-DD)`. Whenever an active `raws/NN-*.md` file bumps `updated_at` for a substantive revision (explicit `supersedes_or_tensions` always outranks `updated_at`), maintainers MUST review every Wiki rule citing that `RAW-NN`, sync affected nodes, and bump their `updated` date.
  - **Temporal supersession & retention policy**: state the current rule plainly. Keep a parenthesized `(was X until YYYY-MM-DD)` note ONLY for recent high-risk transitions where readers or downstream repo migrations still risk misapplying the retired rule; omit redundant nested provenance inside `(was ...)` because the bullet's trailing `[ID, ...]` carries provenance (the linter still parses and validates optional compact `[ID, ...]` if an exceptional inline note includes one). Prune thoroughly retired history notes once Git history and `raws/_log.md` suffice — **never leaving any retired concept (even inside inline backticks) bare in active prose or Mermaid**, and removing any `frontmatter.sources` token that was exclusively referenced by a pruned `(was ...)` clause.
  - **Conflicts**: if two authoritative sources genuinely conflict without a recorded Product Owner resolution, keep both and flag `CONFLICT: <source A, date> states …; <source B, date> states …`.
  - **Strict Privacy & Hygiene**: zero local filesystem paths (`S:\`, `C:\Users\`, `/c/Users/`), zero usernames/emails, zero private sibling repository names, zero credentials/tokens, and zero retired concepts (Design Sprint, `designer` command, 4-column `Work item` table, `mark-done`, Sprint standing `HMW` / `| HMW | PBI |`, active `scrum/documents/`, `relay-limits`, old 6-item permanent PO-only off-limits list, orphan `ProductBacklog.md` subsection under `## 3`, `#### <ID>: <Title>` card heading, 7-column PBI table, inline `3.2` section, historical Sprint archive directories or archive README indexes) presented as active rules.

## 5. Four-Phase Build & Five-Step Incremental Maintenance SOP

- **Full / Multi-Batch Build (`Workflow`)**:
  1. **Prepare**: run `python -X utf8 -I scripts/wiki_lint.py prepare-corpus --out-dir <external-temp-dir>` to sanitize and batch raw sources + transcripts (`<= 120,000` chars/batch) outside the repository.
  2. **Extract** (parallel waves `<= 4`): one `wiki-extractor` per batch files facts into shared `<domain>/<slug>.md` nodes (glob-before-create, read-back verify) and writes batch gaps strictly to `open_questions/<batch-slug>.md` (single-writer rule). Halt immediately if any batch fails extraction after 1 retry.
  3. **Resolve** (single instance): `wiki-resolver` resolves top open questions against the Wiki, L0 core files, and L1 `raws/`, updating target nodes with provenance.
  4. **Analyze** (parallel waves `<= 4`): one `wiki-analyzer` per batch re-reads its batch against the Wiki to verify claims, enforce L0–L3 precedence, enrich missed operational nuances/gotchas, ensure single-node self-sufficiency (*Placement* rule), repair `[[wikilinks]]`, and log hazards in `escalations.md`.
  5. **Organize & Verify** (single instance + `Check what ran`): `wiki-organizer` merges duplicates (`MOVED TO` → repoint links → delete stubs & temporary `open_questions/`/`escalations.md`), splits any `> 6,144 B` node, builds `_index.md` and `SKILL.md`, appends `raws/_log.md`, verifies `batches_expected == batches_extracted == batches_analyzed`, and runs `python -X utf8 -I scripts/wiki_lint.py check`.
- **Incremental Update SOP (when a rule evolves in `raws/NN-*.md` or a new top-level topic arrives)**:
  1. Edit the matching topical `raws/NN-<topic>.md` in place (`status: active-raw`, keeping `id: RAW-NN`, `captured_at`, and cited section numbers; set `updated_at: "YYYY-MM-DD"`), or add `NN+1-<topic>.md` only for a new top-level domain; append a `revise` (or `ingest`) entry to `raws/_log.md`.
  2. Run targeted `Extract / Analyze / Organize` over the changed raw document against `plugins/ideo-scrum-wiki/skills/wiki/`: review all nodes citing that `RAW-NN` whenever its `updated_at` bumped, update affected nodes and their `frontmatter.updated` (adding `(was X until <date>)` only when recent migration/anti-regression risk warrants it), refresh `_index.md` and `SKILL.md` if nodes or scopes changed, and append `compile` entry to `raws/_log.md`.
  3. Run `python -X utf8 -I scripts/wiki_lint.py check` (0 errors / 0 warnings) plus `node --test scripts/check_dsh.mjs` and `python -X utf8 -I scripts/check_docs.py`, append `lint` entry to `raws/_log.md`, and inspect `git diff` for clean review.
