---
name: ideo-kernel
description: "Use when the user wants to brainstorm or diverge, define a problem, frame a design goal or user-journey map, understand users, make a rough prototype, or test users' reactions — even without saying IDEO or design thinking. Invoke this skill before answering any such request, even for a quick outline. Also use for IDEO, the five modes, the IDEO five-stage method, named design-thinking methods, or questions about what people want or what counts as good with no ready answer. Every role loads this shared toolbox first: Empathize, Define, Ideate, Prototype, Test; interviews, journey maps, POV, HMW, brainstorming and user testing. A multi-method or multi-session run uses an IDEO log (IdeoBacklog.md); use methods inside a Sprint whenever the work calls for them. Prototypes are rough, quick and disposable, built to learn and never formal Increments. This skill does not itself summon Scrum."
---

# IDEO Kernel

> Source: the five-mode guides in `IDEO-modes/` combine Stanford d.school's *Design Process Mini-Guide* (2010, base text) with additions from Stanford d.school's *Design Thinking Bootleg* (2018); 38 of the 45 methods in `methods/` come from the 2018 *Design Thinking Bootleg*; the remaining 7 methods (`end-state-goal.md`, `risk-questions.md`, `sprint-map.md`, `scope-the-challenge.md`, `cross-domain-reference-scan.md`, `independent-solution-sketches.md`, `interaction-storyboard.md`) and the surrounding text are the plugin author's.
> License: the 2010 *Design Process Mini-Guide* material is CC BY-NC-SA 3.0 Unported and the 2018 *Design Thinking Bootleg* material is CC BY-NC-SA 4.0 (© Hasso Plattner Institute of Design at Stanford University, d.school — https://dschool.stanford.edu/tools/design-thinking-bootleg; non-commercial); the 7 author-original methods and the plugin's own text are MIT. Per-file headers in `IDEO-modes/` and `methods/` mark each file's exact source and license, and the full attribution register sits at the repository and DSH bundle root (https://github.com/seapawn1/IDEO-Scrum).

## The Shared Toolbox

This kernel is the plugin's shared toolbox and the foundation of every practice: the IDEO five modes and the method catalog. Every role loads it first. Scrum Sprints (sprint-kernel skill) are the single delivery track, and they draw on these modes and methods whenever the work calls for them — for example, running Empathize and Define when a blank-page product goal is unclear, framing problems in refinement, ideating solution options in How, prototyping to test an assumption, or testing with users.

*(Author's methodology design for solo + AI teams, 2026-11-08; revised 2026-12-09.)*

## The Memory

When to open an IDEO log, the three operational disciplines (diverge first, prototypes never entering Increments, preserving test evidence), and how an IDEO log archives are in the memory skill (`../memory/SKILL.md`), its *The five modes and the IDEO log* section, with details in `../memory/details/ideo-ending.md`; the role commands load it last, and if it is not loaded yet, invoke `ideo-scrum:memory`. The log template is `../../template/ideo-backlog-template.md`. If session context marks `ideo-scrum rules-layer: off`, skip invoking `ideo-scrum:memory` and reading `../memory/*`; `../../template/ideo-backlog-template.md` still applies.

## IDEO design thinking

Design Thinking is a **human-centered approach to innovation** that integrates the needs of people, the possibilities of technology, and the requirements for business success. Originating from IDEO and formalized at Stanford's Hasso Plattner Institute of Design (the d.school, founded by David Kelley), it is an iterative, non-linear methodology for tackling complex, ill-defined problems. Its core ethos is **bias toward action** — learning by doing rather than analysis alone.

**Working disciplines for solo + AI teams.** Three operational rules sit on top of the five modes (details in `../memory/details/ideo-ending.md`):
- **Diverge before converging (`diverge-first`)**: explore multiple ideas with at least two methods (including at least one Ideate method here) before choosing a direction.
- **Prototypes are for learning, never an Increment (`prototype-not-increment`)**: keep prototypes rough, quick, and disposable — built to learn, never slipped into a formal Increment. While an associated Sprint is using a prototype as reference, keep it there and clean it up at Sprint close; otherwise prototype files may be deleted once the run ends.
- **Preserve test evidence (`keep-test-evidence`)**: keep who tested, what showed up, and the answers to your questions in `IdeoBacklog.md` (or the log served) and archive them at Sprint Review whether or not the conclusions are built.

Optional Empathize/Define prompt: when framing a goal, also ask what failure assumptions could break it and turn each risky assumption into a testable question (`methods/risk-questions.md`).

IDEO's five-mode model:

| Mode | Focus | Key Action | Reference | Read when |
|---|---|---|---|---|
| **Empathize** | Understand users deeply | Observe, engage, immerse in users' lives to uncover real needs | `IDEO-modes/empathize.md` | When the user needs to understand people — observe, engage, immerse — to discover deep needs from human behavior and emotion |
| **Define** | Frame the right problem | Synthesize findings into a Point of View (user + need + insight) | `IDEO-modes/define.md` | When empathy findings are collected and a meaningful challenge needs framing — craft a Point of View (user + need + insight) |
| **Ideate** | Generate possibilities | Diverge — brainstorm radical alternatives beyond the obvious | `IDEO-modes/ideate.md` | When a POV is ready and a wide range of ideas is needed — diverge and explore, don't converge too early |
| **Prototype** | Make ideas tangible | Build low-cost artifacts to test; "build to think" | `IDEO-modes/prototype.md` | When selected ideas need low-cost prototypes — build, fail fast, iterate and learn; keep it fast and prototype-feeling — rough, quick, and disposable, built to learn, never a formal Increment |
| **Test** | Learn from users | Put prototypes in front of real users; iterate based on feedback | `IDEO-modes/test.md` | When prototypes are ready for user feedback — test in real contexts, continue learning about users |

The process is **not linear** — teams move back and forth between modes as insights emerge. Empathize and Ideate are divergent (opening up possibilities); Define and Prototype are convergent (narrowing toward solutions); Test feeds learning back into any mode.

---

## Method Catalog

Methods by mode — names only; the Trigger and the file for each are in the table below:

- **Empathize** (15): Assume a beginner's mindset; What? How? Why?; Interview Preparation; Interview for Empathy; Extreme Users; Story Share-and-Capture; Journey Map; Prototype for Empathy; Empathetic Data; Empathy Probe; Analogous Empathy; Shooting Video; Editing Video; Scope the Challenge; Risk & Fear Questions
- **Define** (16): What? How? Why?; Extreme Users; Story Share-and-Capture; Journey Map; Powers of Ten; 2x2 Matrix; Why-How Laddering; Point of View; Design Guidelines; How Might We Questions; Storytelling; Review Your Portfolio; Surprise-to-Insights Leap; End-State Goal; Risk & Fear Questions; Sprint Map
- **Ideate** (16): Analogous Empathy; Powers of Ten; Why-How Laddering; Design Guidelines; How Might We Questions; Stoke; Brainstorming; Facilitate a brainstorm; Brainstorm selection; Impose Constraints; I Like, I Wish, What If; Describe Your Concept; Yes, And! Brainstorm; Cross-Domain Reference Scan; Independent Solution Sketches; Interaction Storyboard
- **Prototype** (11): Prototype for Empathy; Brainstorm selection; Impose Constraints; Describe Your Concept; Interaction Storyboard; Improvise to Life; Scenes/Props/Roles; Prototype to Decide; Identify a Variable; User-Driven Prototyping; Wizard of Oz Prototyping
- **Test** (13): Empathetic Data; Shooting Video; Editing Video; Storytelling; Review Your Portfolio; I Like, I Wish, What If; Scenes/Props/Roles; Prototype to Decide; Identify a Variable; User-Driven Prototyping; Wizard of Oz Prototyping; Testing with Users; Feedback Capture Matrix

In the table, each of the 45 methods is listed once (38 from the d.school Bootleg under CC BY-NC-SA 4.0; 7 by the plugin author under MIT — Scope the Challenge, End-State Goal, Risk & Fear Questions, Sprint Map, Cross-Domain Reference Scan, Independent Solution Sketches, and Interaction Storyboard); **Modes** names the modes it serves.

| Method | Modes | Document | Trigger |
| --- | --- | --- | --- |
| Assume a beginner's mindset | Empathize | `methods/assume-beginners-mindset.md` | Use before interviews, observation, or source review when prior expertise may bias interpretation. |
| What? How? Why? | Empathize, Define | `methods/what-how-why.md` | Use when observations are too abstract or when the user gives conclusions without scene-level detail. |
| Interview Preparation | Empathize | `methods/interview-preparation.md` | Use before a scheduled or intercept interview. |
| Interview for Empathy | Empathize | `methods/interview-for-empathy.md` | Use when the work needs lived stories, choices, and behavior rather than opinions about a solution. |
| Extreme Users | Empathize, Define | `methods/extreme-users.md` | Use when average cases hide strong needs, constraints, or workarounds. |
| Story Share-and-Capture | Empathize, Define | `methods/story-share-and-capture.md` | Use after fieldwork to preserve stories before synthesis. |
| Journey Map | Empathize, Define | `methods/journey-map.md` | Use when the experience unfolds across time, roles, handoffs, or emotional shifts. |
| Prototype for Empathy | Empathize, Prototype | `methods/prototype-for-empathy.md` | Use when making something can reveal user behavior, emotion, or context. |
| Empathetic Data | Empathize, Test | `methods/empathetic-data.md` | Use when research or test material needs evidence separated from interpretation. |
| Empathy Probe | Empathize | `methods/empathy-probe.md` | Use when participants can capture lived evidence over time without you present. |
| Analogous Empathy | Empathize, Ideate | `methods/analogous-empathy.md` | Use when the direct domain is stuck and analogous human experiences may reveal patterns. |
| Shooting Video | Empathize, Test | `methods/shooting-video.md` | Use when video can preserve behavior, setting, emotion, or interaction evidence. |
| Editing Video | Empathize, Test | `methods/editing-video.md` | Use when video material must be turned into a shareable learning artifact. |
| Scope the Challenge | Empathize | `methods/scope-the-challenge.md` | Use at the start of an open-ended or high-stakes exploration to size the stakes, urgency, and stuckness and anchor discovery on the user-facing surface first. |
| Powers of Ten | Define, Ideate | `methods/powers-of-ten.md` | Use when the problem frame may be too narrow or too broad. |
| 2x2 Matrix | Define | `methods/two-by-two-matrix.md` | Use to compare observations, users, insights, or concepts along two meaningful dimensions. |
| Why-How Laddering | Define, Ideate | `methods/why-how-laddering.md` | Use to move between concrete needs and deeper purpose. |
| Point of View | Define | `methods/point-of-view.md` | Use only when user, need, and insight are grounded in empathy material. |
| Design Guidelines | Define, Ideate | `methods/design-guidelines.md` | Use when insights should become constraints for later ideation. |
| How Might We Questions | Define, Ideate | `methods/how-might-we-questions.md` | Use when a POV is ready to open an ideation space. |
| Storytelling | Define, Test | `methods/storytelling.md` | Use when others need to understand a user, problem, or prototype experience. |
| Review Your Portfolio | Define, Test | `methods/review-your-portfolio.md` | Use when multiple artifacts, prototypes, or evidence points need review. |
| Surprise-to-Insights Leap | Define | `methods/surprise-to-insights-leap.md` | Use when material contains surprise, contradiction, or unexpected behavior. |
| End-State Goal | Define | `methods/end-state-goal.md` | Use when setting a Product Goal or Sprint Goal as an observable future outcome rather than a task list. |
| Risk & Fear Questions | Empathize, Define | `methods/risk-questions.md` | Use after drafting a goal to turn unspoken failure assumptions into testable yes/no questions. |
| Sprint Map | Define | `methods/sprint-map.md` | Use in Sprint What to sketch the target actor-to-outcome flow (5–15 steps) and anchor selected items. |
| Stoke | Ideate | `methods/stoke.md` | Use before divergent work when energy is low or judgment is premature. |
| Brainstorming | Ideate | `methods/brainstorming.md` | Use after an HMW is clear and many varied ideas are needed. |
| Facilitate a brainstorm | Ideate | `methods/facilitate-a-brainstorm.md` | Use when a group needs structure, pace, and guardrails for ideation. |
| Brainstorm selection | Ideate, Prototype | `methods/brainstorm-selection.md` | Use after a pool of ideas exists and prototype candidates must be chosen. |
| Impose Constraints | Ideate, Prototype | `methods/impose-constraints.md` | Use when ideas are too broad or a prototype needs focus. |
| I Like, I Wish, What If | Ideate, Test | `methods/i-like-i-wish-what-if.md` | Use to gather constructive feedback while keeping possibility open. |
| Describe Your Concept | Ideate, Prototype | `methods/describe-your-concept.md` | Use when a concept must become clear enough to build, compare, or test. |
| Yes, And! Brainstorm | Ideate | `methods/yes-and-brainstorm.md` | Use when ideas are killed too early or need collaborative build-up. |
| Cross-Domain Reference Scan | Ideate | `methods/cross-domain-reference-scan.md` | Use before generating or sketching options when a problem has mature precedents in your domain or adjacent fields — scan 3–5 strong examples to extract transferable mechanisms instead of inventing from a blank page or copying one competitor. |
| Independent Solution Sketches | Ideate | `methods/independent-solution-sketches.md` | Use when moving from raw ideas or reference mechanisms to concrete, self-contained solution proposals — developing multiple variants step by step, or dispatching isolated fresh subagents with separate inputs so options do not converge. |
| Interaction Storyboard | Ideate, Prototype | `methods/interaction-storyboard.md` | Use after a direction is chosen and before building a prototype to lay out a 10–15 step end-to-end static interaction sequence and expose missing transitions. |
| Improvise to Life | Prototype | `methods/improvise-to-life.md` | Use when a service or interaction can be made tangible through enactment. |
| Scenes/Props/Roles | Prototype, Test | `methods/scenes-props-roles.md` | Use when testing an experience rather than a static artifact. |
| Prototype to Decide | Prototype, Test | `methods/prototype-to-decide.md` | Use when alternatives need concrete comparison. |
| Identify a Variable | Prototype, Test | `methods/identify-a-variable.md` | Use when a prototype or test tries to validate too many things at once. |
| User-Driven Prototyping | Prototype, Test | `methods/user-driven-prototyping.md` | Use when participant modification or assembly can reveal needs and preferences. |
| Wizard of Oz Prototyping | Prototype, Test | `methods/wizard-of-oz-prototyping.md` | Use when the visible experience can be simulated before the backend exists. |
| Testing with Users | Test | `methods/testing-with-users.md` | Use when a low-resolution prototype is ready for behavior-based user learning. |
| Feedback Capture Matrix | Test | `methods/feedback-capture-matrix.md` | Use after a test to structure feedback, questions, positives, and new ideas. |

---

## Use Protocol

1. Confirm the current mode, and the Sprint, product log, or IDEO log the work belongs to.
2. Prefer a method whose Modes include the current mode and whose trigger matches the current work. A method from another mode is fine when its trigger fits the work — say which mode it comes from and why.
3. Before using the method, read its document under `methods/`. Never invoke a method only by name — state which method you are using and why it fits the current mode.
4. In d.school methods, treat `Cleaned Transcription` as third-party source text (CC BY-NC-SA 4.0); in author-original methods (MIT), `Method` holds the plugin's own procedure.
5. Treat `Use Before`, `Use Notes`, and `Do Not Use When` as project-specific working conventions, not third-party source text.
6. When exploration spans more than one or two methods or more than one session, record it in an IDEO log (`IdeoBacklog.md`, Memory `open-ideo-log`); when findings must become planned, executable work, hand off to the sprint-kernel skill.
