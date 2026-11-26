# Implementation Plan — SCRUM-5

**Status:** Ready for implementation, subject to the verification limitation below.  
**Inputs:** [requirements.md](requirements.md), [architecture.md](architecture.md), and [design-review.md](design-review.md).  
**Approved decision:** The user approved the proposed minimum traceability contract in response to the explicit approval question; see [pipeline-state.json](../pipeline-state.json).  
**Scope:** Align SCRUM-5 Copilot agent guidance, validation guidance, hooks, and documentation with the approved canonical artifact contract. Do not modify application code, add dependencies, or make external writes.

## Decisions and constraints

- SCRUM-5 uses exactly eight stage artifacts, in order, under `docs/SCRUM-5/`: `requirements.md`, `architecture.md`, `design-review.md`, `impl-plan.md`, `implementation-summary.md`, `code-review.md`, `verification-report.md`, and `pr-summary.md`. No numbered aliases or title-derived folder.
- The only runtime state file is `docs/pipeline-state.json`, outside the story folder. Initialize a fresh latest-run snapshot at pipeline start and update it in place; do not retain statuses or decisions from an earlier run.
- The approved minimum traceability contract requires story identity in each artifact, relevant AC references in downstream artifacts, evidence links where applicable, and reporting of missing or contradictory references.
- Keep material scope decisions, relevant finding dismissals, and external writes subject to explicit user approval. Approval for the traceability proposal is recorded; it does not authorize Jira/GitHub writes, push, or merge.
- Markdown agent and hook documents are procedural instructions, not executable VS Code hooks. Do not claim runtime enforcement based on documentation or static checks.
- Do not add services, packages, application behavior, migrations, or unrelated refactors.

## Ordered required tasks

| Order | Task and expected files | Acceptance criteria / completion evidence | Dependencies |
|---|---|---|---|
| 1 | **Reconcile the approved design decision.** Update `docs/SCRUM-5/architecture.md` so the approved minimum traceability contract is no longer described as awaiting approval. Preserve Jira's original underspecification in `requirements.md`; cite the user approval recorded in `docs/pipeline-state.json`. | FR-6/NFR-1; no conflict between architecture, approval record, and requirements source. | User approval already recorded; no further approval needed for the agreed interpretation. |
| 2 | **Align stage outputs and handoffs.** Confirm/update `.github/agents/00-sdlc-pipeline.agent.md` and `.github/agents/01-requirements.agent.md` through `.github/agents/08-pr-creator.agent.md` to use the exact eight paths and order. Specify required prior artifacts, output evidence, and stop conditions for each stage. | AC-2–AC-10; each specialist and orchestrator use matching canonical paths, and no SCRUM-5 workflow instruction prescribes numbered aliases or a title slug. | Task 1 decisions. |
| 3 | **Specify validation and checkpoint behavior.** Align `.github/skills/sdlc-artifact-validation/SKILL.md`, `hooks/01-pre-step-hook.md`, `hooks/02-approval-hook.md`, `hooks/03-post-step-hook.md`, and `hooks/README.md`. Check identity, relevant AC references, evidence, cross-artifact consistency, blockers, approvals, and external-write prerequisites. Fail closed and label hooks as procedural guidance. | AC-11; FR-6/NFR-1. Missing/misnamed artifacts, absent references/evidence, contradictions, blockers, or pending/denied required approval prevent advancement with actionable reasons. | Tasks 1–2. |
| 4 | **Maintain one latest-run state contract.** Update `.github/agents/00-sdlc-pipeline.agent.md`, `.github/copilot-instructions.md`, and `docs/pipeline-state.json` so the state file outside the story folder records run start, all eight canonical paths, per-stage status/validation, gate status/reason, blockers, approval decisions, and external-action status. Reset only at a new run; update at each transition. Do not reintroduce a template or create state inside `docs/SCRUM-5/`. | AC-10–AC-11; state represents the latest run only and cannot imply success from defaults or old data. | Tasks 1–3. |
| 5 | **Reconcile repository documentation and verify consistency.** Update `docs/README.md` and any directly affected workflow guidance to preserve the SCRUM-5 exception to generic conventions. Review all scoped agent, skill, hook, state, and story-artifact references. | AC-1–AC-12; no stale or contradictory path, gate, approval, traceability, or external-action instructions remain in the SCRUM-5 workflow. | Tasks 1–4. |

## Acceptance-criteria and validation matrix

| AC | Planned verification |
|---|---|
| AC-1 — retrieve selected Jira story through Atlassian MCP | Preserve the retrieval evidence in `requirements.md`; do not claim a new Jira request during implementation unless one is actually made. |
| AC-2 — `requirements.md` | Requirements specialist and orchestrator both name `docs/SCRUM-5/requirements.md`. |
| AC-3 — `architecture.md` | Architect and orchestrator use `docs/SCRUM-5/architecture.md`; approved traceability decision is represented consistently. |
| AC-4 — `design-review.md` | Reviewer and orchestrator use `docs/SCRUM-5/design-review.md`; findings and dispositions remain traceable. |
| AC-5 — `impl-plan.md` | Planner and orchestrator use `docs/SCRUM-5/impl-plan.md`, not a numbered alias. |
| AC-6 — `implementation-summary.md` | Implementation agent records changed paths and exact checks/results or states that none were run. |
| AC-7 — `code-review.md` | Reviewer records reviewed material, AC coverage, evidence, findings, and dispositions. |
| AC-8 — `verification-report.md` | Verification agent reports per-AC outcomes and exact checks/results or skip reasons. |
| AC-9 — `pr-summary.md` | PR summary cites implementation/review/verification evidence and distinguishes a draft from a confirmed PR. |
| AC-10 — artifacts stored under issue folder | Inventory exactly the eight canonical filenames under `docs/SCRUM-5/`; ensure runtime state remains only at `docs/pipeline-state.json`. |
| AC-11 — approval gates between phases | Review orchestrator and hook guidance; tabletop clean, failed-validation, blocker, pending-approval, denied-approval, and external-write cases. Static/tabletop results do not prove executable runtime enforcement. |
| AC-12 — PR can be created through GitHub MCP | Confirm the PR agent supports the conditional action and requires explicit approval, verified access/permission, repository/base/head/pushed-branch prerequisites, and passing gates. Do not create a PR under this plan. |
| FR-6/NFR-1 — synchronized and traceable artifacts | Check story identity, relevant AC references, concrete evidence where applicable, and cross-artifact consistency. Verify the approved minimum contract is not expanded into unstated semantic synchronization guarantees. |

## Checks and validation approach

No dedicated automated test suite for the agent, skill, hook, or state documentation was found in the inspected repository. The repository contains separate learning examples and tests; those do not validate this workflow. Use focused static checks and a documented tabletop review:

1. Parse the runtime state JSON from PowerShell:
   - `Get-Content docs/pipeline-state.json -Raw | ConvertFrom-Json -ErrorAction Stop`
2. Check changed text for whitespace errors:
   - `git diff --check`
3. Search the scoped workflow for old conventions:
   - `rg -n 'story-slug|01-requirements\.md|02-architecture\.md|03-design-review\.md|04-implementation-plan\.md|05-implementation-summary\.md|06-code-review\.md|07-verification-report\.md|08-pr-summary\.md|docs/SCRUM-5/pipeline-state\.json' .github/agents .github/skills hooks docs/README.md .github/copilot-instructions.md docs/pipeline-state.json`
   - Treat only instructions that still prescribe those conventions as failures; historical notes must be clearly time-scoped.
4. Compare all eight specialist outputs with the orchestrator map, docs README, validation guidance, hooks, and runtime-state paths.
5. Tabletop the positive transition and negative cases listed under AC-11. Each negative case must record a specific blocker and not advance. This is a review of instructions, not runtime test evidence.
6. Inventory `docs/SCRUM-5/` to confirm exactly the eight canonical artifacts; inspect changed/untracked paths and report tests/checks actually performed.

## Dependencies, operational notes, and rollback

- No application test suite, product-code changes, package installation, or schema migration is planned.
- Jira retrieval is documented as successful in `requirements.md`; do not repeat or imply a fetch without evidence. GitHub MCP registration does not prove runtime access or permission.
- Keep GitHub PR creation, Jira writes, push, and merge out of scope absent separate explicit approval and verified prerequisites.
- The runtime state file is the only state record and is latest-run-only. Before starting a genuinely new pipeline run, initialize all stages/validations/gates to non-success defaults and clear prior approval/blocker/external-action results; preserve current-run history only if the schema explicitly records it as part of this latest run.
- Roll back only scoped instruction/documentation edits if needed. Do not remove SCRUM-5 artifacts or overwrite the runtime state without reconciling its current-run evidence.

## Unresolved blockers and optional follow-ups

- **Blocking requirement/scope decision:** None remains for planning. The proposed minimum traceability contract was approved by the user and recorded in the state file.
- **Known limitation:** Agent and hook Markdown is procedural; actual runtime enforcement has not been demonstrated. Carry this limitation into verification and do not claim AC-11 enforcement from static review alone.
- **Optional follow-up, not in this implementation scope:** Add executable validation or CI tests if stakeholders require enforcement beyond orchestrator instructions; this would need separate scoping and authorization.
- **External-action dependency:** GitHub runtime access, permission, and PR target/branch details remain unverified and are only needed if an approved PR write is later requested.
