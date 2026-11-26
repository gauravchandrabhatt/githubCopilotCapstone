# Design Review — SCRUM-5

> Review history: the first-pass findings and blocked decision below are retained for audit context. The second-pass assessment at the end of this document is the current review and supersedes that decision.

## Review scope

Reviewed the SCRUM-5 requirements and architecture, plus the SDLC orchestrator and specialist agent instructions, artifact-validation guidance, approval/pre/post-step hooks, MCP registration, documentation convention, and pipeline-state template. No implementation or configuration files were changed. The requirements record successful Jira retrieval; this review accepts that recorded result and does not report Jira as unavailable. GitHub MCP connectivity and write permissions remain unverified.

## Findings

### High — Existing workflow instructions conflict with the required artifact names and story-key folder

**Affected requirements:** AC-2–AC-10; FR-2 and FR-3.

**Evidence:** The requirements specify these exact outputs: `requirements.md`, `architecture.md`, `design-review.md`, `impl-plan.md`, `implementation-summary.md`, `code-review.md`, `verification-report.md`, and `pr-summary.md`, stored under `docs/SCRUM-5/` ([requirements](requirements.md#L58-L70)). The architecture selects that contract for this story ([architecture](architecture.md#L42-L53), [architecture](architecture.md#L70-L72)). However, the repository documentation requires numbered filenames in a title-derived slug folder ([docs/README.md](../README.md#L3-L18)); the orchestrator derives that slug and verifies numbered outputs ([00-sdlc-pipeline.agent.md](../../.github/agents/00-sdlc-pipeline.agent.md#L15-L27)); and the state template that existed at the time encoded numbered artifact names and `storySlug`. Several specialist agents also hard-code the slug and numbered filenames, including requirements, architecture, design review, and PR summary agents ([01-requirements.agent.md](../../.github/agents/01-requirements.agent.md#L12), [02-architecture.agent.md](../../.github/agents/02-architecture.agent.md#L9), [03-design-review.agent.md](../../.github/agents/03-design-review.agent.md#L9), [08-pr-creator.agent.md](../../.github/agents/08-pr-creator.agent.md#L11)). The architecture acknowledges the convention conflict but does not define how the active orchestrator, agents, validation, and state mapping will honor the story-specific contract.

**Recommendation:** Preserve the explicit AC filenames and `docs/SCRUM-5/` as the acceptance target. Before implementation, specify a story-key artifact mapping and how every affected agent, post-step validation, and state entry uses it; include a check that rejects missing or misnamed outputs. Do not silently substitute numbered aliases or a title slug. If the repository-wide convention is intended to override the Jira ACs, obtain an explicit scope decision and update the requirements before implementation.

### High — Approval gates are not consistently enforceable by the current workflow

**Affected requirements:** AC-11; FR-4.

**Evidence:** The architecture requires a user decision before each subsequent phase and says to record the decision ([architecture](architecture.md#L28-L31)). The existing approval hook instead pauses for selected high-impact actions and explicitly says routine work within approved criteria needs no extra approval ([02-approval-hook.md](../../hooks/02-approval-hook.md#L3)). The orchestrator directs a complete workflow in one orchestration and gives no per-phase approval checkpoint ([00-sdlc-pipeline.agent.md](../../.github/agents/00-sdlc-pipeline.agent.md#L10-L10)); the hook files are guidance, not executable controls ([hooks/README.md](../../hooks/README.md#L3-L7)). The architecture also leaves approval actor, gate grouping, rejection/revision behavior, and durable recording unresolved ([architecture](architecture.md#L57-L60), [architecture](architecture.md#L78-L81)); the state model reviewed in this first pass had no approval fields.

**Recommendation:** Define and carry through a single policy that satisfies the stated gate-between-phases criterion: which transitions pause, who can approve, how rejection or revision resumes/stops the run, and where each decision is recorded. Align the orchestrator, hook, artifact/state mapping, and post-step checks. Treat a pending or rejected gate as a hard stop, not merely a reminder. Resolve this design gap before implementation because the present instructions conflict on whether routine phase transitions require approval.

### Medium — “Synchronized and traceable” lacks a verifiable contract

**Affected requirements:** FR-6 and NFR-1; cross-cutting AC-2–AC-10 and AC-12.

**Evidence:** Requirements explicitly leave synchronization and traceability behavior unspecified ([requirements](requirements.md#L48-L52), [requirements](requirements.md#L91-L97)). The architecture proposes a shared story key and consistent AC identifiers, but also leaves required links, validation rules, and conflict resolution open ([architecture](architecture.md#L55-L55), [architecture](architecture.md#L79-L79), [architecture](architecture.md#L92-L92)). The stage table identifies traceability payloads, but not a completeness rule or pass/fail validation.

**Recommendation:** Define a minimal measurable contract before claiming the criteria are verifiable—for example, every artifact carries the Jira key and relevant AC identifiers, and the implementation summary, review, verification matrix, and PR summary link their evidence to those ACs. Specify how missing or contradictory references are reported and make the post-step validator check the contract. Keep any broader semantic synchronization out of scope unless the story owner approves it.

## Security, accessibility, and reliability considerations

- **Security:** The architecture's read-only Jira boundary, explicit authorization for GitHub PR creation, no-push/no-merge boundary, treatment of issue content as untrusted data, and failure handling are appropriate. The PR agent likewise requires explicit authorization and confirmed repository/branches ([08-pr-creator.agent.md](../../.github/agents/08-pr-creator.agent.md#L9-L13)). MCP endpoint registration alone does not establish GitHub connectivity, authorization, or write permission; retain the architecture's stated verification limitation.
- **Accessibility:** No user interface or accessibility requirements are stated or described in the reviewed design, so accessibility conformance cannot be assessed. If approval prompts are implemented through an interface beyond the chat interaction, define accessible interaction and status feedback as applicable.
- **Reliability:** The design appropriately stops on failed retrieval, rejected gates, blocking reviews, failed verification, and ambiguous MCP writes. Reliable enforcement and recovery remain under-specified until gate outcomes and the story-specific artifact/state contract are implemented consistently.

## Traceability gaps

The architecture maps FR-1 through FR-6 and AC-1, AC-2–AC-9, AC-10, AC-11, and AC-12 to proposed behavior ([architecture](architecture.md#L85-L92)). Coverage is directionally present, but implementation artifacts are not yet aligned with that mapping: the repository's existing agent/state conventions disagree with AC-2–AC-10, and FR-6 has no defined validation criteria. Jira retrieval is documented as successful in the requirements and architecture; no Jira availability blocker is identified by this review. GitHub MCP availability and PR-write permissions are explicitly unverified and must be confirmed before a PR action.

## Review limitations

This review covers the requested requirements, architecture, and customization/configuration files. It does not independently re-fetch Jira, test MCP connectivity or permissions, execute the agent workflow, or validate runtime approval enforcement. No application implementation was reviewed.

## First-pass decision (superseded)

**Blocked.** Resolve the approval-policy conflict and define how the existing orchestrator, agents, validation, and state contract will satisfy the exact acceptance-criteria filenames and `docs/SCRUM-5/` folder before dependent implementation proceeds. The Jira retrieval claim is accepted as recorded; it is not a blocker. GitHub MCP verification is a prerequisite to any PR creation, not a blocker to unrelated implementation.

## Second review pass — revised architecture

### Review scope and evidence

Re-reviewed [requirements.md](requirements.md) and the revised [architecture.md](architecture.md), comparing the proposal with the repository's [orchestrator](../../.github/agents/00-sdlc-pipeline.agent.md), [specialist agent instructions](../../.github/agents/01-requirements.agent.md), [repository instructions](../../.github/copilot-instructions.md), [documentation convention](../README.md), [pre-step hook](../../hooks/01-pre-step-hook.md), [approval hook](../../hooks/02-approval-hook.md), [post-step hook](../../hooks/03-post-step-hook.md), [hook overview](../../hooks/README.md), the state template then present, and [MCP registration](../../.vscode/mcp.json). This is a design review only; no implementation/configuration files or runtime checks were performed.

The requirements artifact records a successful Jira retrieval and states that the key, issue fields, and all 12 ACs were read from Jira ([requirements.md](requirements.md#L3-L7)). The revised architecture reports the same main-session outcome ([architecture.md](architecture.md#L9)). The MCP configuration registers `jira` and `github` ([mcp.json](../../.vscode/mcp.json#L2-L11)); this confirms registration only. The architecture correctly says GitHub connectivity and PR-write permissions have not been runtime-verified ([architecture.md](architecture.md#L9), [architecture.md](architecture.md#L42)). No GitHub availability claim is inferred here.

### Findings (current pass)

#### Medium — Repository contract updates remain required before the designed workflow is usable

**Affected requirements:** AC-2–AC-11; FR-2–FR-4; FR-6/NFR-1.

**Evidence:** The revised architecture now fixes the story-specific canonical mapping: `docs/SCRUM-5/` and the eight exact AC filenames, explicitly forbidding numbered aliases ([architecture.md](architecture.md#L7), [architecture.md](architecture.md#L46-L59)). It also specifies that the state model/orchestrator must be updated, with per-stage file mapping and gate status, validation outcome, blockers, and approval decisions ([architecture.md](architecture.md#L61)). This resolves the prior design omission. At the time of this review, the repository documentation and orchestrator still required a title-derived slug and numbered artifacts ([docs/README.md](../README.md#L3-L18), [00-sdlc-pipeline.agent.md](../../.github/agents/00-sdlc-pipeline.agent.md#L15-L28)); specialist agents likewise hard-coded numbered output names (for example, [Requirements Analyst](../../.github/agents/01-requirements.agent.md#L12-L13)); and the state template then present mapped numbered filenames and `storySlug` without gate/validation/approval fields. The current hooks were general guidance and did not yet encode this story-specific mapping ([hooks README](../../hooks/README.md#L3-L7)).

**Recommendation:** In implementation, update all affected specialist/orchestrator instructions, documentation guidance, validation guidance, hooks, and state mapping together; verify each stage resolves to the exact canonical filename and that no aliases are produced. The architecture explicitly assigns this alignment work and the required state fields. This is an implementation follow-up, not a remaining design blocker.

### Resolution of prior findings

- **Prior High: filenames and state mapping — resolved in the design.** The exact eight-file map is explicit, and the required state-template/orchestrator updates and gate-state distinctions are specified ([architecture.md](architecture.md#L7), [architecture.md](architecture.md#L46-L61)). The actual repo remains on its old convention until implementation; see the Medium follow-up above.
- **Prior High: phase gates and approvals — resolved in the design.** Every transition has a hard checkpoint; auto-advance is allowed only when the required artifact exists, AC/traceability validation passes, and there are no unresolved blockers. Failure stops the run and its status/reason is recorded ([architecture.md](architecture.md#L33), [architecture.md](architecture.md#L65-L67)). User approval is required for material scope/requirement decisions, relevant finding dismissals, and external writes; pending/rejected decisions stop progress, while a clean checkpoint does not prompt unnecessarily ([architecture.md](architecture.md#L34), [architecture.md](architecture.md#L67)). The current approval hook covers scope changes and publishing but does not yet spell out all of these cases ([02-approval-hook.md](../../hooks/02-approval-hook.md#L3)); updating it and the orchestrator/state instructions is part of the stated implementation follow-up. The architecture does not misrepresent these Markdown hooks as executable enforcement ([architecture.md](architecture.md#L18)).
- **Minimum traceability — now specified and testable.** The architecture defines per-artifact minimum payloads, then requires every artifact to identify SCRUM-5, downstream artifacts to cite relevant AC IDs, applicable implementation/review/verification/PR artifacts to include concrete file/test/diff/PR evidence, and missing, malformed, or inconsistent references to fail validation and block gate passage ([architecture.md](architecture.md#L46-L59)). This is a measurable minimum contract for FR-6/NFR-1; broader semantic agreement is appropriately handled by carrying forward decisions and surfacing contradictions rather than claiming automatic semantic validation ([architecture.md](architecture.md#L59)). The existing [SDLC artifact-validation skill](../../.github/skills/sdlc-artifact-validation/SKILL.md#L5) provides general checks against the active story's approved contract.

### Security, accessibility, and reliability

- **Security:** The Jira read-only boundary, treatment of issue content as untrusted, and approval boundary for external writes are explicit ([architecture.md](architecture.md#L38-L42), [architecture.md](architecture.md#L67-L76)). A PR is not authorized by the routine run; GitHub access and permissions remain unverified. These statements agree with the recorded requirements and MCP registration evidence.
- **Accessibility:** No UI/accessibility requirement is stated; the architecture appropriately records this as not assessed ([architecture.md](architecture.md#L91)).
- **Reliability:** Fail-closed validation and blocker behavior, durable gate reasons, and no automatic retry for ambiguous external writes are specified ([architecture.md](architecture.md#L33), [architecture.md](architecture.md#L61), [architecture.md](architecture.md#L74-L76)). Runtime reliability is not yet demonstrated because the hooks are guidance and the repository contract has not been implemented.

### Traceability gaps and review limits

The revised requirement-to-design table maps the artifact, gate, PR, and synchronization requirements to the proposed behavior ([architecture.md](architecture.md#L93-L109)). No material design-level traceability gap remains for the stated requirements. The outstanding evidence gap is implementation-time: the repository's current numbered-path/state instructions and generic hooks still need the coordinated updates above, after which validation should demonstrate the checks against actual artifacts. This review did not execute a pipeline, independently re-fetch Jira, or test MCP connectivity/permissions; the Jira retrieval statement is accepted from the main-session evidence preserved in requirements, while GitHub remains expressly unverified.

### Revised decision

**Approved with follow-ups.** The two prior High findings are resolved in the revised design, and the minimum traceability checks are now explicit. There is no remaining concrete design blocker. Before relying on the workflow, implement and verify the specified story-specific agent/hook/validator/state alignment. GitHub runtime access and authorization are prerequisites only if PR creation is requested, not blockers to the non-destructive workflow.

## Current run review — 2026-11-18

### Scope and evidence

Re-reviewed [requirements.md](requirements.md), [architecture.md](architecture.md), the current [pipeline orchestrator](../../.github/agents/00-sdlc-pipeline.agent.md), [design-review instructions](../../.github/agents/03-design-review.agent.md), [repository guidance](../../.github/copilot-instructions.md), [docs index](../README.md), and [approval hook](../../hooks/02-approval-hook.md). No code changes, pipeline execution, Jira refetch, GitHub call, or runtime gate test was performed. Jira retrieval is supported by the evidence recorded in requirements; GitHub runtime availability and permissions remain unverified.

The user replied “start” after being asked whether to approve or revise the proposed minimum synchronization contract. In context, this review treats that response as approval to use the stated minimum: identify SCRUM-5 in every artifact, cite relevant ACs downstream, and link applicable implementation/review/verification/PR evidence. That approval is recorded in [pipeline-state.json](../pipeline-state.json). It does not authorize an external write.

### Current findings

- **High/Critical:** None found in the reviewed design.
- **Medium — Runtime enforcement remains unverified.** **Affected:** AC-11; FR-4, FR-6/NFR-1. The architecture and current orchestrator describe identity/AC/evidence validation, blockers, and recorded gates, but the repository expressly says Markdown hooks are procedural guidance rather than executable enforcement ([architecture.md](architecture.md#L18), [00-sdlc-pipeline.agent.md](../../.github/agents/00-sdlc-pipeline.agent.md#L33-L35)). **Recommendation:** Keep stage transitions fail-closed and report only checks actually performed; do not claim runtime enforcement from these documents. This is a known verification limitation, not a blocker to the next documentation stage.
- **Low — Approval wording in architecture reflects the pre-approval state.** **Affected:** FR-6/NFR-1. The architecture labels the proposed contract as pending approval ([architecture.md](architecture.md#L59), [architecture.md](architecture.md#L88)), while the user has since approved that proposal as recorded in the run state. **Recommendation:** Treat the state-file decision as the current approval evidence; reconcile the architecture's time-relative wording during a later authorized artifact refresh. It does not alter the accepted contract or block planning.

### Security, accessibility, and reliability

- **Security:** Jira is read-only and issue content is treated as untrusted; GitHub PR creation, push, and merge are not authorized by “start” and remain subject to separate explicit approval and verified prerequisites ([architecture.md](architecture.md#L38-L42), [architecture.md](architecture.md#L67-L76)).
- **Accessibility:** No UI or accessibility requirement is specified; conformance cannot be assessed from these inputs ([architecture.md](architecture.md#L91)).
- **Reliability:** The architecture requires stopping on failed validation, inconsistent references, blockers, or ambiguous external writes. Those controls are specified but not runtime-tested; no MCP permission or pipeline-execution success is claimed.

### Traceability and decision

The requirements define AC-1 through AC-12. The architecture maps FR-1 through FR-6 and all ACs to components and artifacts, preserves the exact eight filenames under `docs/SCRUM-5/`, and defines measurable identity/AC/evidence checks ([requirements.md](requirements.md#L58-L82), [architecture.md](architecture.md#L46-L59), [architecture.md](architecture.md#L93-L109)). A focused search of current agent, skill, and hook guidance found no legacy numbered-artifact paths, title-slug convention, template reference, or old nested state path.

**Decision: Approved with follow-ups; no blocking design finding.** The user's contextual “start” is recorded as approval of the proposed minimum traceability contract. The medium runtime-enforcement limitation must be carried into verification; the low wording mismatch is non-blocking and must not be used to change the approved scope.
