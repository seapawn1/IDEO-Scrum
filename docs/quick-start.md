# Quick start

This guide takes you from an installed IDEO-Scrum plugin to your first closed Sprint. You act as Product Owner in Claude Code or DeepSeek Harness (DSH), with the Scrum Master alongside you. See the [glossary](glossary.md) for the plugin's terms.

## Before you start

- Install the single `ideo-scrum` plugin ([README](../README.md#install)).
- Use a Git repository so Sprint history and non-reused numbering can be checked in commit history. Ask the Scrum Master to run `git init` if needed.

## 1. Call the Scrum Master

In Claude Code:

```text
/ideo-scrum:master
```

In a DSH Standard session:

```text
/master
```

Say what you are building. The role loads the shared IDEO and Scrum kernels; Sprint guidance loads when needed. You decide product value and direction. A Stakeholder can provide an outside evaluation with the host's available tools, while leaving implementation and Product Owner decisions to the team.

## 2. Write the product log

The Scrum Master works with you on `scrum/ProductBacklog.md`: the product, Product Goal, Definition of Done, and initial items. The commitment rows hold your product statement and goal word for word. If those are not clear yet, use IDEO Empathize and Define before committing to them.

## 3. Open a Sprint

Ask the Scrum Master to open a Sprint and start Why. The Sprint has a branch and folder such as `scrum/sprint-01-<name>/`, and moves through six sections with five Gates:

| Stage | Work | Gate |
| --- | --- | --- |
| Why | Set the Sprint Goal and risk questions | — |
| Refinement | Select and clarify items, acceptance criteria, size, and test criteria | `Refinement → What` |
| What | Map the target experience and write neutral HMWs when uncertain (skip on clear small fixes) | `What → How` |
| How | Shape a lightweight plan (diverge first on uncertain items) | `How → Increment` |
| Increment | Build and record developer checks | `Increment → Test` |
| Test | Independently check the Increment | `Test → Close` |

Each Gate is a Markdown checkbox (`- [ ] Gate (...)` → `- [x] Gate (...)`) that needs explicit permission from you or a Master you have authorized. Approving the How plan alone does not authorize implementation: check `Gate (How → Increment)` to authorize local-commit work (note any wider Git scope such as push or PR only when explicitly authorized).

## 4. Build and test

A Developer builds the Increment and records self-checks in `## Increment`. The Developer stops before `Gate (Increment → Test)`; `## Test` stays blank until the Gate opens independent testing. Freeze the test method and pass criteria during `Refinement`. The builder does not review their own formal Test.

## 5. Close

After Test passes and `Gate (Test → Close)` is signed, Review removes the active Sprint folder, updates the product log, and routes lasting specifications to `docs/`. Retro records reusable lessons in project memory. Keep Sprint history in Git. Pushes and public releases need explicit authorization.

## When you are lost

- Ask where the work stands; the Scrum Master reads `Now` and `Waiting for PO` from the Sprint log.
- Open the board with the local `scrum-board-server.py`, or ask the Scrum Master to write an offline snapshot.
- For user needs or unresolved solution choices, ask for the relevant IDEO mode or open an IDEO log using the plugin template.
- For an outside view at any stage (Refinement, risk checks, contested design choices, or Review), call the `stakeholder` agent with a role card from the product log or one specific identity fitted to the question. The Stakeholder evaluates from that perspective and does not take over implementation or Product Owner decisions.
