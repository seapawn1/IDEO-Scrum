---
name: ideate-brainstorm-chain
description: "Brainstorm-first Ideate workflow: outer taste-collision brainstorming, pure-problem-frame 3-method subagent sequence, 3-lens staggering, and ### Proposal convergence."
aliases: ["brainstorm-first Ideate", "three-lens brainstorm staggering", "pure problem frame brief", "Ideate 3-method subagent chain"]
sources: [RAW-04#1.3, RAW-05#1.1, RAW-05#1.2, RAW-05#1.3, MiniGuide-2010, Bootleg-2018, S31, S35]
updated: "2026-12-24"
---

# Brainstorm-First `Ideate` Chain and Three-Lens Subagent Isolation

Whether `Ideate` runs inside `<track>/scrum/ideo-<suffix>/IdeoBacklog.md` (`## 3. Ideate`) or is pulled on demand into `SprintBacklog.md ## 3. How`, ideation never jumps straight into convergent solution sketches without diverging through d.school brainstorming first (see [[ideo-discovery-and-prototypes]] for 5-mode triage, `### Proposal`, prototypes, and closeout).

```mermaid
flowchart TD
    OUTER["Outer PO/SM Brainstorming + Cross-Domain Scan<br/>(collide PO taste baselines; 0 pool/digest forward)"] --> BRIEF["Pure problem-frame brief:<br/>POV + HMW + Guidelines + taste + host bounds"]
    BRIEF --> L1["Subagent A: Brainstorm (12-15) -> Rational choice -> Sketch"]
    BRIEF --> L2["Subagent B: Brainstorm (12-15) -> Most likely to delight -> Sketch"]
    BRIEF --> L3["Subagent C: Brainstorm (12-15) -> Long shot (+ optional free lane) -> Sketch"]
    L1 & L2 & L3 --> BODY["## 3. Ideate body: concise takeaways, distilled option comparison & taste collision"]
    BODY --> PROP["### Proposal: settled direction (or 2-3 Prototype-to-Decide candidates)"]
```

## Outer Taste-Collision Brainstorming and Precedent Scan

- Start `Ideate` on the outer PO/SM thread with on-demand `brainstorming.md` (paired with story-grounded `cross-domain-reference-scan.md` turning 3–5 concrete precedents into `Borrow`/`Leave behind` mechanism cards — never replacing user empathy, vs `analogous-empathy.md`) to expose hidden assumptions and lock PO taste baselines early. [RAW-04#1.3, RAW-05#1.1, RAW-05#1.3, Bootleg-2018, S31]
- Keep outer brainstorming and precedent scans strictly away from subagent prompts: never feed Master's pre-filtered brainstorm pool, precedent digest, or raw precedent cards into proposal subagents so every subagent receives 100% only the pure problem frame (run any targeted single-mechanism experiments separately *after* independent proposals return). [RAW-04#1.3, RAW-05#1.3, Bootleg-2018, S31, S35]

## Pure-Problem-Frame Subagents, Three-Lens Staggering, and `### Proposal` Split

- Dispatch fresh clean-context subagents (never conversation forks) carrying **only** the pure problem frame: `POV + HMW + Design Guidelines + confirmed PO taste baselines + objective host physical bounds`. Explicitly bar reading or copying current repository implementation source so legacy code never anchors divergence, and note that host-auto-mounted `AGENTS.md`/`CLAUDE.md` act strictly as outer shell background rather than design narrowing. [RAW-04#1.3, RAW-05#1.3, Bootleg-2018, S31, S35]
- Each isolated subagent executes the native 3-method `ideo-kernel` chain inside its own clean context: (1) `brainstorming.md` to generate `12–15` unjudged ideas across genuinely distinct mechanisms; (2) `brainstorm-selection.md` to pick its seed direction and push `2–3` quick structural variations without collapsing into safe averages; and (3) `independent-solution-sketches.md` to return one cold-readable proposal card (3-step walkthrough, real UI/CLI copy, key tradeoffs, open risk) with its internal brainstorm list and selection rationale attached. [RAW-05#1.3, Bootleg-2018, S35]
- When running multiple subagents on the **same model**, stagger `brainstorm-selection.md`'s three canonical Bootleg selection lenses across lanes — Lane A: `Rational choice`, Lane B: `Most likely to delight`, Lane C: `Long shot` (optionally adding one unrestricted high-reasoning control lane) — so homogeneous weights cannot converge on identical safe compromises. In `IdeoBacklog.md`, record concise outer brainstorm takeaways, distilled competing subagent option comparisons (never pasting all ~45 raw subagent ideas verbatim into the log), and non-induced PO taste-collision notes **directly under `## 3. Ideate` (above `### Proposal`)**, and write **the settled/chosen proposal** advancing to `Prototype` or `Close` (or the `2–3` shortlisted candidates when running `prototype-to-decide.md`) **inside unnumbered `### Proposal`** (`### 方案` / `### 原型方案`, or in `SprintBacklog.md ## 3. How`; no dot-voting, was `"never vote"` until 2026-12-12). [RAW-04#1.3, RAW-05#1.2, RAW-05#1.3, MiniGuide-2010, Bootleg-2018, S31, S35]

## Related nodes

- [[ideo-discovery-and-prototypes]] (`workflows/ideo-discovery-and-prototypes.md`) — `IdeoBacklog.md`, `### Proposal`, prototypes & closeout
- [[lightweight-how-and-build]] (`workflows/lightweight-how-and-build.md`) — pulling `Ideate` into `## 3. How`
- [[terms-and-templates]] (`artifacts/terms-and-templates.md`) — clean-room `<= 50`-line MIT methods & pure templates
- [[context-protection]] (`roles/context-protection.md`) — SM context guard & clean subagent briefs
