---
name: scrum-kernel
description: "Use only when summoned for this plugin's product log and Scrum framework: an ideo-scrum role command tells you to load it; the user names ideo-scrum or scrum-kernel for the work; or they ask to create or change the plugin's logs (ProductBacklog.md / product log / 产品日志, SprintBacklog.md / sprint log / 冲刺日志, IdeoBacklog.md / IDEO log / IDEO 日志). When summoned, invoke this skill before answering, even for a brief log edit. For general Scrum, Product Backlog, Product Goal, DoD or role questions without such a summons, answer normally without loading this skill. Once summoned, pair it with ideo-kernel and read the matching artifact source in `references/` before drafting commitments or using the product log template. It covers Product, Product Goal, DoD, roles and artifacts, not running a Sprint (sprint-kernel); when a new project's product or Product Goal cannot yet be stated, run Empathize and Define to fill the product log."
---

# Scrum Kernel

> Source: quoted and summarized from The Scrum Guide 2020 (Ken Schwaber & Jeff Sutherland) and the Scrum Guide Expansion Pack v2026.1 (Ralph Jocham, John Coleman, Jeff Sutherland); the artifact chapter comes from the Expansion Pack.
> License: the quotations are CC BY-SA 4.0 (© 2020 Ken Schwaber and Jeff Sutherland; © 2025 Ralph Jocham, John Coleman, and Jeff Sutherland); the plugin's own text is MIT.

## The Scrum Guide

Scrum is described in `assets/scrum-guide-2020.md`, the definitive 2020 Scrum Guide by Ken Schwaber & Jeff Sutherland. Scrum is a lightweight framework for addressing complex work, particularly in Product discovery, development, delivery, and value realization. Scrum is based on empirical process control (decisions informed by evidence) and lean thinking (reducing waste and focusing on the flow of value). Scrum is purposefully incomplete, guiding relationships and interactions rather than prescribing detailed recipes.

## Why Use Scrum?

Scrum enables Scrum Teams to identify, represent, or measure emergence, embrace uncertainty, respond to change, deliver and validate value frequently, and continuously improve. Scrum fosters collaboration, accountability, and evidence-informed decision-making, supporting strong outcomes in a rapidly changing environment. Self-managing Scrum Teams, organized around value, are crucial for creative problem-solving and opportunity capture; non-self-managing Scrum Teams hinder the ability to deal with complexity. Self-managing Scrum Teams are not to be confused with individual self-management.

## Elements of Scrum

### 1. Scrum Theory

Built on empirical process control — knowledge comes from experience and decisions are based on what is observed — upheld by three pillars:

- **Transparency** – Making emergent process, work, and value visible to those performing and receiving the work; inspection without transparency is misleading and wasteful.
- **Inspection** – Frequently and diligently assessing artifacts and progress toward agreed Goals to detect potentially undesirable variances or problems.
- **Adaptation** – Adjusting the process or the material being processed as soon as inspection reveals deviation outside acceptable limits.

### 2. Scrum Values

**Focus, Openness, Courage, Commitment, and Respect** give direction to the Scrum Team with regard to their work, actions, and behavior — bringing the empirical pillars of Transparency, Inspection, and Adaptation to life and building trust.

### 3. Roles / Accountabilities

**Scrum Team** – One small, cohesive, self-managing, cross-functional, cognitively diverse unit with no sub-teams or hierarchies, collectively accountable for creating a valuable, useful Increment every Sprint across three accountabilities (`assets/scrum-guide-2020.md`):

- **Product Owner** – One person (not a committee) accountable for maximizing Product value and for effective Product Backlog management (developing and communicating the Product Goal, creating and ordering clear Product Backlog Items, and keeping the Product Backlog transparent and understood). They may do this work or delegate it, **but the Product Owner always remains accountable**.
- **Scrum Master** – Accountable for establishing Scrum as defined in the Scrum Guide and for the Scrum Team's effectiveness — serving the Scrum Team, the Product Owner, and the organization by coaching self-management, removing impediments, and fostering empirical practice.
- **Product Developers** – Committed to creating any aspect of a usable Increment each Sprint: creating and adapting the Sprint Backlog toward the Sprint Goal, instilling quality by adhering to the Definition of Output Done, and holding each other accountable as professionals.

**Outside the Scrum Team & in the Work Environment** (`assets/scrum-guide-expansion-pack-2026.1.md`):

- **Stakeholder** – An entity, individual, or group outside the Scrum Team interested in, affected by, or impacting inputs, activities, and outcomes (customers, users, decision-makers, legislators, sponsors, subject matter experts, governance, and non-human Stakeholders). Regular intentional interaction surfaces and narrows satisfaction gaps.
- **Supporter** (a supporting Stakeholder type) – Fosters a supportive climate and work environment, removes barriers, empowers self-management, and participates when and where requested.
- **Artificial Intelligence (AI)** – Part of the work environment that augments discovery, refinement, analysis, and Product development as a supervised partner or developer capability extension — while **never replacing human accountability** (`human in the loop`) for outcomes, value decisions, evidence assessment, and ethics.

### 4. Scrum Events & Ongoing Activities

Scrum operates in **Sprints** (container iterations of determinate length up to four weeks) containing **four formal timeboxed events** for Inspection and Adaptation:

- **Sprint Planning** – Define why the Sprint is valuable (Sprint Goal), what can be done (selected PBIs), and how the work will get done (actionable plan).
- **Daily Scrum** – Product Developers inspect progress toward the Sprint Goal and adapt the Sprint Backlog.
- **Sprint Review** – The Scrum Team and Stakeholders inspect the Sprint outcome, value, and marketplace, and adapt the Product Backlog.
- **Sprint Retrospective** – The Scrum Team inspects the last Sprint and plans improvements to quality and effectiveness.

Alongside those four events, **Product Backlog Refinement** is an ongoing emergent activity (or an optional formal event in SGEP) that breaks down and clarifies upcoming items with description, Acceptance Criteria, order, and size (sizing belongs exclusively to the Product Developers). Running a Sprint and the five event sources live in `../sprint-kernel/SKILL.md`.

### 5. Scrum Artifacts & Commitments

- **Product & Definition of Outcome Done** – Product and valuable outcomes that provide evidence of realized benefits.
- **Increment & Definition of Output Done** – A potentially valuable, releasable candidate update for the Product.
- **Product Backlog & Product Goal** – The emergent, ordered (sequenced) list of work to achieve a single medium-term strategic objective.
- **Sprint Backlog & Sprint Goal** – Selected Product Backlog Items and an actionable plan for achieving the Sprint's unifying short-term objective.

---

## The Scrum Artifacts in the Expansion Pack

**Mandatory source reading — read the artifact reference in full before drafting or judging commitments:** before defining the Product, drafting or revising a Product Goal (even in chat), setting or checking Definitions of Outcome/Output Done, or ordering and refining the Product Backlog, **you must read the matching file under `references/` in full** (and check `../../template/product-backlog-template.md`). Never draft from the summary below alone; read any unread required file first.

Scrum’s artifacts provide Transparency about what the Scrum Team and Stakeholders believe will deliver value. Thus, everyone can have the same basis for Inspection and Adaptation.

Each artifact contains a commitment:

For the Product serving the Stakeholders, it is the Definition of Outcome Done. (SGEP added)
For the Increment that is a candidate update for the Product, it is the Definition of Output Done (SGEP renamed).
For the Product Backlog, it is the Product Goal.
For the Sprint Backlog, it is the Sprint Goal.

Upon release of the Increment (output), the Product is what creates value (outcomes). Value is the measurable or observable fulfillment or creation of expectations, needs, or wants from the Stakeholders’ perspective.

These commitments reinforce the pillars of Transparency, Inspection, and Adaptation, enabling empirical process control [27-29]. The Product Goal is fixed for as long as no contrary evidence or observations emerge in the observed Product’s Definition of Outcome Done. The Definition of Output Done is not weakened during the Sprint. So what could be changed instead? It could be the Acceptance Criteria for a specific Product Backlog Item, the implementation or fidelity of a specific feature, or even alternative Product Backlog Items for achieving the Sprint Goal, etc.

If the Product Goal shifts often, it could indicate that something is off, perhaps due to a lack of Focus on what matters. Focus is about being professional and deciding what to work on but also what not to work on.

**Anchor the Product Goal in a future state of the product:** per The Scrum Guide 2020 (`assets/scrum-guide-2020.md`), *"The Product Goal describes a future state of the product which can serve as a target for the Scrum Team to plan against"* — one current, medium-term, observable value state (fulfill or abandon one before taking on the next), not a distant vision or a feature/task checklist (see `../sprint-kernel/methods/end-state-goal.md` and `../sprint-kernel/methods/risk-questions.md`). Only the Product Owner sets or changes the Product Goal.

| Artifact | Reference | Commitment | Read when (mandatory before drafting or inspecting) |
| --- | --- | --- | --- |
| Product | `references/scrum-artifact-product.md` | Definition of Outcome Done | Defining what the Product is (experience vs. platform), identifying Stakeholders, setting outcome measures for value validation, or distinguishing output (Increment) from outcome (realized value). |
| Increment | `references/scrum-artifact-increment.md` | Definition of Output Done | Negotiating quality standards, inspecting whether work meets the Definition of Output Done, deciding if an Increment is releasable, or aligning quality across teams. |
| Product Backlog | `references/scrum-artifact-product-backlog.md` | Product Goal | Drafting or checking a Product Goal as a future state of the product (`../sprint-kernel/methods/end-state-goal.md`), decomposing a Product Vision, ordering or splitting PBIs, or writing Acceptance and Outcome Criteria. |
| Sprint Backlog | `references/scrum-artifact-sprint-backlog.md` | Sprint Goal | Starting Sprint Planning (`../sprint-kernel/SKILL.md`), crafting or renegotiating scope around a Sprint Goal without endangering it, or guarding Focus against competing objectives. |

---

## Reference Catalog

| Category | Reference | Contains | Read when |
| --- | --- | --- | --- |
| **Foundation** | `assets/scrum-guide-2020.md` | The definitive 2020 Scrum Guide by Ken Schwaber & Jeff Sutherland | Settling canonical definitions of accountabilities, events, artifacts, and commitments (including Product Goal as a future state of the product). |
| **SGEP Source** | `assets/scrum-guide-expansion-pack-2026.1.md` | SGEP v2026.1 minus Artifacts (`references/`) and Events (`../sprint-kernel/events/`): complexity, emergence, empiricism, OODA Scrum Values, Stakeholder/Supporter/AI roles, Discovery/Systems theory, and full citations (`[12-17]`). | Looking up Stakeholder, Supporter, or AI theory, deeper complexity/discovery guidance outside the split files, or resolving inline citation markers. |
| **Product Log Template** | `../../template/product-backlog-template.md` | Canonical pure-skeleton structure for `ProductBacklog.md` (Product, Product Goal, Outcome/Output Done guardrails, Stakeholders, Architecture map, PBIs) | Creating or checking `ProductBacklog.md` and its exact commitment and guardrail table headers. |
| **Scrum Board Template** | `../../board/scrum-board-template.html` | Single-page HTML overview template supporting offline `scrum/ScrumBoard.html` snapshots and live single- or multi-track browser views | Generating or refreshing an offline `scrum/ScrumBoard.html` snapshot or rendering live product, Sprint, and IDEO progress in the browser. |
| **Scrum Board Server** | `../../board/scrum-board-server.py` | Zero-dependency Python 3 loopback read-only HTTP service (`127.0.0.1`) scanning single or multiple `<track>/scrum/` tracks and refreshing the board live on log changes | Launching an always-on local read-only board preview across single-track or multi-track repositories without manual HTML regeneration. |

---

## Working with the IDEO Kernel

Scrum Sprint (`../sprint-kernel/SKILL.md`) is the single delivery track; the IDEO five modes (`../ideo-kernel/SKILL.md`) are the shared discovery toolbox across it. Before or during a Sprint, any question about what people (or AI users/actors) want or what counts as good, with no ready answer, never gets a solution first: pull in the needed modes (`../ideo-kernel/modes/empathize.md`, `../ideo-kernel/modes/define.md`, `../ideo-kernel/modes/ideate.md`, `../ideo-kernel/modes/prototype.md`, `../ideo-kernel/modes/test.md`) — recording one or two methods in the log they serve, or opening an IDEO log (`IdeoBacklog.md` from `../../template/ideo-backlog-template.md`) for multi-method or multi-session discovery — and bring conclusions back to the Product Owner to decide. Likewise on a blank page: when a Product statement or first Product Goal cannot yet be stated, run Empathize (`../ideo-kernel/modes/empathize.md`) and Define (`../ideo-kernel/modes/define.md`) first to uncover who the product serves and frame its target value state in `ProductBacklog.md`.
