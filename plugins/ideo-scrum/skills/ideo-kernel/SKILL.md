---
name: ideo-kernel
description: "Use when the user wants to brainstorm or diverge, define a problem, frame a design goal or user-journey map, understand users, make a rough prototype, or test users' reactions — even without saying IDEO or design thinking. Invoke this skill before answering any such request, even for a quick outline. Also use for IDEO, the five modes, the IDEO five-stage method, named design-thinking methods, or questions about what people want or what counts as good with no ready answer. Every role loads this shared toolbox first: Empathize, Define, Ideate, Prototype, Test; interviews, journey maps, POV, HMW, brainstorming and user testing. A multi-method or multi-session run uses an IDEO log (IdeoBacklog.md); use methods inside a Sprint whenever the work calls for them. Prototypes are rough, quick and disposable, built to learn and never formal Increments. This skill does not itself summon Scrum."
---

# IDEO Kernel

> Source: Stanford d.school *Design Process Mini-Guide* (2010) and *Design Thinking Bootleg* (2018) for `modes/` and 38 of 45 `methods/`; the 7 original methods and this guide are the plugin author's.
> License: d.school 2010 material CC BY-NC-SA 3.0 Unported, 2018 *Bootleg* CC BY-NC-SA 4.0 (© Stanford d.school, non-commercial); author-original methods and plugin text MIT — see file headers and `ATTRIBUTION.md`.

## The Shared Toolbox

This kernel is the plugin's shared discovery toolbox, loaded first by every role: the five modes (`modes/`) and 45 methods (`methods/`). It works standalone without summoning Scrum, and serves Scrum Sprints (`../sprint-kernel/SKILL.md`) — the single delivery track — whenever a stage needs user research, problem framing, option generation, prototyping, or feedback.

## Working Disciplines & the IDEO Log

When one or two methods in a single session are enough, record their findings directly in the log they serve (`ProductBacklog.md` or a Sprint's `SprintBacklog.md`). When discovery spans more methods or multiple sessions, open a standalone IDEO log (`scrum/ideo-<suffix>/IdeoBacklog.md`) from `../../template/ideo-backlog-template.md` — five mode chapters with no stage gates between modes — and route conclusions back to the Product Owner to decide.

Solo + AI disciplines on top of the five modes:
- **Observe phenomena first; ask the PO on blind spots**: in Empathize, capture concrete scenes, past episodes, workarounds, say-vs-do gaps, and verbatim quotes before inventorying tools or architectures. When domain context, lived friction, or preference hits a blind spot, ask the Product Owner directly and naturally as a partner instead of guessing or staging an expert-interview ritual.
- **Expose goal risks early**: pair drafted goals with checkable failure questions (`methods/risk-questions.md`).
- **Diverge in isolation; collide on concrete taste**: diverge with at least two methods (including one Ideate method here) before converging. On multi-route choices, send wide generation to isolated clean-context subagents to prevent anchoring, then bring concrete proposals to the main session to collide with the Product Owner and surface tacit taste; the Product Owner decides directly or picks 2–3 candidates to prototype *(intentional solo + AI departure from d.school dot-voting)*.
- **Disposable prototypes; durable evidence**: keep prototypes rough, quick, and disposable to learn — never put one into a formal Increment (delete once settled, or clean up at Sprint close if kept as reference). Record who tested, what happened, and answers in `IdeoBacklog.md` (or the log served) and archive them at Sprint Review whether or not conclusions are built.

## Use Protocol

1. **Match `Modes`, `Sprint Stage`, and `Trigger`**: confirm the active mode and log (`IdeoBacklog.md`, `ProductBacklog.md`, or `SprintBacklog.md`). All methods work standalone; `Sprint Stage` marks primary Sprint fit (`Why`, `What`, `How`, `Increment`, `Test`), and `—` marks general-purpose methods usable whenever their mode and `Trigger` fit. Cross-mode borrowing is fine when a `Trigger` fits — state its home mode and why.
2. **Read in full first**: read `modes/<mode>.md` on mode entry and read the full `methods/<file>.md` before using a method — never invoke one by name alone; state which method you chose and why.
3. **Exit lightly when straightforward**: when user impact and technical path are already clear and low-risk, proceed directly without method ceremony.
4. **Separate source text from conventions and route outputs**: treat `modes/*.md` and Bootleg `Cleaned Transcription` as d.school source text (CC BY-NC-SA), and `Method` (MIT) plus `Use Before`, `Use Notes`, and `Do Not Use When` as plugin conventions. Record 1–2 single-session methods in the log served; open `IdeoBacklog.md` (`../../template/ideo-backlog-template.md`) for multi-method or multi-session runs, and hand off to `../sprint-kernel/SKILL.md` for planned delivery.

## IDEO Design Thinking & the Five Modes

Design Thinking is a **human-centered approach to innovation** integrating the needs of people, the possibilities of technology, and the requirements for business success. Originating from IDEO and formalized at Stanford's Hasso Plattner Institute of Design (the d.school, founded by David Kelley), it tackles complex, ill-defined challenges through an iterative, non-linear **bias toward action** — learning by making and testing rather than analysis alone. In human + AI and agentic products, the direct users or actors interacting with an artifact may be people, AI sessions, or both — so empathy observation and prototype testing examine human and AI actors alike, while ultimate value and taste judgment remain human.

| Mode | Focus | Key Action | Reference | Read when |
| --- | --- | --- | --- | --- |
| **Empathize** | Understand users deeply | Observe, engage, immerse in real contexts to uncover needs | `modes/empathize.md` | Understanding people or AI actors in context — observing behavior, workarounds, and emotion before solutions |
| **Define** | Frame the right challenge | Synthesize findings into insights and an actionable POV | `modes/define.md` | Sensemaking across observations to articulate a focused challenge or Point of View (`user + need + insight`) |
| **Ideate** | Generate possibilities | Flare wide beyond obvious answers, then select candidates | `modes/ideate.md` | Opening a wide solution space from a clear frame — deferring judgment during generation before selecting options |
| **Prototype** | Make ideas tangible | Build low-cost artifacts ("build to think") around a question | `modes/prototype.md` | Turning ideas into quick, low-resolution artifacts that people or AI actors can experience to answer specific questions |
| **Test** | Learn from real reactions | Test prototypes in context to refine solutions, empathy, and POV | `modes/test.md` | Observing how people or AI actors use (and misuse) a prototype to refine the solution, deepen empathy, or reframe the POV |

**Non-linear waves of flare and focus.** Teams move back and forth across modes as learning emerges, alternating *flare* (opening space in Empathize, idea generation, and early parallel exploration) with *focus* (sensemaking into a discrete POV in Define, candidate selection in Ideate, and isolating variables in later prototypes). Four transitions connect them:
- **Empathize → Define (*Unpack*)**: place raw stories, quotes, and observations on a shared surface so patterns emerge before framing the problem.
- **Define → Ideate (*POV → HMW*)**: turn a sharp POV into scoped *"How might we…"* questions broad enough for varied ideas yet narrow enough to bound ideation.
- **Ideate → Prototype (*Carry multiple forward*)**: bring 2–3 distinct candidates into prototyping to keep innovation range instead of one safe consensus pick.
- **Prototype ↔ Test (*Design in tandem & learn twice*)**: pair each prototype with its variable and scenario; *"prototype as if you know you're right, but test as if you know you're wrong"* — testing refines the solution **and** deepens empathy, sometimes exposing a flawed POV.

---

## Method Catalog

Each of the 45 methods is listed once; read its `methods/<file>.md` in full before use.

| Method | Modes | Sprint Stage | Document | Trigger |
| --- | --- | --- | --- | --- |
| Assume a beginner's mindset | Empathize | — | `methods/assume-beginners-mindset.md` | When domain familiarity tempts you to explain away user friction or jump to fixes — reset biases before observing or reviewing logs (mental posture, unlike Interview Preparation). |
| What? How? Why? | Empathize, Define | — | `methods/what-how-why.md` | When notes or screenshots jump straight to abstract conclusions — peel a concrete scene into visible facts (What), effort/manner (How), and hypothesized motive (Why). |
| Interview Preparation | Empathize | — | `methods/interview-preparation.md` | When a user or post-test follow-up conversation is coming up and questions feel scattershot — brainstorm, theme, and sequence open story prompts ahead of time. |
| Interview for Empathy | Empathize | Why | `methods/interview-for-empathy.md` | When you only hear feature requests or generic "usually" claims — elicit "last time" lived stories, workarounds, and say-vs-do gaps (unlike Testing with Users, which centers on a prototype). |
| Extreme Users | Empathize, Define | — | `methods/extreme-users.md` | When mainstream users tolerate friction silently — study heavy, novice, or edge-case actors whose amplified workarounds expose latent needs hidden in average cases. |
| Story Share-and-Capture | Empathize, Define | — | `methods/story-share-and-capture.md` | Right after interviews or log observation while raw details are fresh — unpack verbatim quotes, surprises, and episodes onto headlines before leaping to a POV. |
| Journey Map | Empathize, Define | Why, What | `methods/journey-map.md` | When friction hides in handoffs, timing, or emotional shifts across an existing multi-step routine — trace today's lived sequence end to end (unlike Sprint Map, which sketches target Sprint scope). |
| Prototype for Empathy | Empathize, Prototype | — | `methods/prototype-for-empathy.md` | When conversation alone stays polite or surface-level — make a rough sketch, card game, or simulation strictly to provoke revealing reactions rather than to pitch a solution. |
| Empathetic Data | Empathize, Test | Test | `methods/empathetic-data.md` | When decision-makers doubt a new direction for lack of hard evidence — place a usable prototype beside the current offering in situ to capture real usage counts, quotes, and reactions. |
| Empathy Probe | Empathize | — | `methods/empathy-probe.md` | When cold interviews stall or feel stiff — hand participants a tangible prompt (such as a 1-question, 7-answer card sort) during the session to spark emotion-rich stories. |
| Analogous Empathy | Empathize, Ideate | — | `methods/analogous-empathy.md` | When thinking inside the product's domain feels stale — observe live human workflows in a completely different field sharing the same tension (unlike Cross-Domain Reference Scan, which dissects existing artifacts). |
| Shooting Video | Empathize, Test | — | `methods/shooting-video.md` | When subtle body language, environment, or live interaction rhythm would be lost in written notes — capture tight-framed video footage as raw behavioral evidence. |
| Editing Video | Empathize, Test | — | `methods/editing-video.md` | When raw field or test footage is too long for stakeholders to digest — cut a clear beginning-middle-end evidence reel without trimming away uncomfortable truths. |
| Scope the Challenge | Empathize | Why | `methods/scope-the-challenge.md` | When an ambiguous or high-stakes initiative tempts weeks of backend plumbing — size stakes, urgency, and stuckness first and anchor discovery on the thin user-facing surface. |
| Powers of Ten | Define, Ideate | — | `methods/powers-of-ten.md` | When an insight or solution space feels stuck at one scale — zoom orders of magnitude up and down (cost, size, time, context) to find where assumptions break or new angles open. |
| 2x2 Matrix | Define | — | `methods/two-by-two-matrix.md` | When a pile of users, observations, or offerings blurs together — plot them across two opposing spectra to expose clusters, broken correlations, and empty quadrants (unlike Review Your Portfolio's fixed axes). |
| Why-How Laddering | Define, Ideate | Why, What | `methods/why-how-laddering.md` | When a stated user need is either too vague ("be productive") or too feature-bound — climb "Why?" toward deeper purpose and "How?" back to an actionable middle rung (before writing HMWs). |
| Point of View | Define | Why | `methods/point-of-view.md` | When empathy findings are unpacked and you need one sharp problem anchor — combine specific user + salient need + surprising insight without dictating a solution (unlike End-State Goal's delivery target). |
| Design Guidelines | Define, Ideate | What, How | `methods/design-guidelines.md` | When validated user insights must steer building without locking one implementation — translate findings into solution-independent design directives across modalities. |
| How Might We Questions | Define, Ideate | What, How | `methods/how-might-we-questions.md` | When a defined problem or POV still feels monolithic or solution-locked — slice it into 3–5 open "How might we…" launchpads (or pair lightweight HMWs with Sprint PBIs in §2.1). |
| Storytelling | Define, Test | — | `methods/storytelling.md` | When dry bullet points fail to convey why a user struggle or finding matters — structure a vivid user-as-hero narrative arc (unlike Interaction Storyboard's step-by-step UI/CLI frames). |
| Review Your Portfolio | Define, Test | — | `methods/review-your-portfolio.md` | When multiple active concepts compete for energy — plot them on Depth of Insight vs. Disruptiveness of Concept to see whether you are stuck in shallow incremental tweaks. |
| Surprise-to-Insights Leap | Define | — | `methods/surprise-to-insights-leap.md` | When fieldwork turned up puzzling contradictions or anomalies you cannot yet articulate — generate multiple "I wonder if this means…" hypotheses from each surprise before locking a POV. |
| End-State Goal | Define | Why | `methods/end-state-goal.md` | When a draft Product Goal or Sprint Goal reads like a task checklist — reframe it into one observable post-delivery value outcome inside the commitment table. |
| Risk & Fear Questions | Empathize, Define | Why | `methods/risk-questions.md` | Right after drafting a goal when happy-path optimism hides fragile premises — assume future failure and turn 2–5 risky assumptions into checkable risk-and-question pairs. |
| Sprint Map | Define | What | `methods/sprint-map.md` | When opening Sprint `§2.1` and selected PBIs look like disconnected rows — sketch the 5–15 step target actor-to-outcome `flowchart TD` tagging `(PBI-xxx)` with paired HMWs. |
| Stoke | Ideate | — | `methods/stoke.md` | When a human group enters a workshop stiff, fatigued, or self-censoring — run a 3–5 minute high-energy physical/verbal warm-up before launching divergent ideation. |
| Brainstorming | Ideate | How | `methods/brainstorming.md` | When an HMW is ready and you need raw volume and range before any architecture commitment — generate dozens of unjudged angles fast (unlike Independent Solution Sketches, which builds full proposals). |
| Facilitate a brainstorm | Ideate | — | `methods/facilitate-a-brainstorm.md` | When running a live group brainstorm that risks stalling or drifting — prepare prompt variations, time/quantity targets, and room mechanics to keep generative momentum high. |
| Brainstorm selection | Ideate, Prototype | How | `methods/brainstorm-selection.md` | When a raw idea pool is full and narrowing too safely would kill novelty — carry a diverse shortlist (rational, delightful, darling, long shot) toward prototyping instead of one consensus pick. |
| Impose Constraints | Ideate, Prototype | How | `methods/impose-constraints.md` | When ideation produces generic answers or prototyping drags into over-engineering — add an intentional time, material, or audience constraint to force sharper creative choices. |
| I Like, I Wish, What If | Ideate, Test | Test | `methods/i-like-i-wish-what-if.md` | When a critique on a framework or concept needs honest candor without shutting down possibilities — gather crisp "I like… / I wish… / What if…" headlines (lighter than Feedback Capture Matrix). |
| Describe Your Concept | Ideate, Prototype | How | `methods/describe-your-concept.md` | When a chosen brainstorm headline still means different things to everyone — pin down its name, target user, single core function, and impact before building (lighter than Independent Solution Sketches). |
| Yes, And! Brainstorm | Ideate | — | `methods/yes-and-brainstorm.md` | When quieter voices get drowned out or early skepticism shoots down bold seeds — have participants build sequentially on each novel seed with "Yes, and…" rounds. |
| Cross-Domain Reference Scan | Ideate | How | `methods/cross-domain-reference-scan.md` | When blank-page brainstorming circles clichés or fixates on one competitor — dissect 3–5 strong same- or adjacent-field precedents into `Borrow / Leave behind` mechanism cards before sketching. |
| Independent Solution Sketches | Ideate | How | `methods/independent-solution-sketches.md` | When real architecture or UX tradeoffs require concrete competing options — draft self-contained proposal cards (or dispatch isolated fresh subagents with separate inputs) to collide taste with the PO. |
| Interaction Storyboard | Ideate, Prototype | How, Increment | `methods/interaction-storyboard.md` | After picking a direction and before writing prototype code — lay out a 10–15 frame static sequence from realistic entry trigger to outcome to expose missing transitions and dead ends. |
| Improvise to Life | Prototype | — | `methods/improvise-to-life.md` | When analysis paralysis blocks building a service or multi-party interaction — assign user, "technology," and observer roles to act out and vary the flow live in minutes. |
| Scenes/Props/Roles | Prototype, Test | Test | `methods/scenes-props-roles.md` | When a prototype is built but dropping it into a contextless chat would yield artificial reactions — stage the encounter's setting, minimal props, and team roles before testing. |
| Prototype to Decide | Prototype, Test | How, Increment | `methods/prototype-to-decide.md` | When debate among 2–5 plausible options stalls on opinions — build quick parallel low-res prototypes isolating the contested element so users or the PO react to tangible alternatives. |
| Identify a Variable | Prototype, Test | Increment, Test | `methods/identify-a-variable.md` | When a planned prototype tries to mock up the whole system at once — strip it down to one uncertain property varied across cheap iterations so test reactions stay interpretable. |
| User-Driven Prototyping | Prototype, Test | — | `methods/user-driven-prototyping.md` | When showing your own mockup would bias users — give participants light scaffolding (blank boxes, cards, raw blocks) to draw or assemble their own version and expose unspoken mental models. |
| Wizard of Oz Prototyping | Prototype, Test | Increment, Test | `methods/wizard-of-oz-prototyping.md` | When building real backend, model, or automation logic is expensive and user value is still unproven — manually simulate responses behind the curtain to test the authentic front-stage experience first. |
| Testing with Users | Test | Test | `methods/testing-with-users.md` | When a low-res prototype is ready to meet real human or AI users — hand it over with minimal explanation ("show, don't tell"), observe use and misuse, and probe "why?" to learn, not to prove. |
| Feedback Capture Matrix | Test | Test | `methods/feedback-capture-matrix.md` | During or right after a live prototype walkthrough or presentation — sort real-time observations into four quadrants (`+` notable, `Δ` constructive critique, `?` questions, `💡` new ideas). |
