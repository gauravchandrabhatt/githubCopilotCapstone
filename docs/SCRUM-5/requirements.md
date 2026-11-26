# Requirements — SCRUM-5: Build a Jira-driven Copilot SDLC pipeline

## Source and retrieval status

- **Issue:** [SCRUM-5](https://gbhatt05.atlassian.net/browse/SCRUM-5)
- **Title:** Build a Jira-driven Copilot SDLC pipeline
- **Issue type:** Story
- **Project:** SCRUM — My Software Team
- **Jira status:** To Do
- **Priority:** Medium
- **Source/retrieval:** Retrieved directly from Jira through Atlassian MCP on 2026-11-18. Retrieval succeeded; the issue key, title, story description, issue type, project, status, priority, and all 12 acceptance criteria were read.

## Summary

Build an agentic SDLC workflow for a QA Engineer that retrieves Jira stories through Atlassian MCP and generates a set of synchronized, traceable artifacts across eight SDLC agents. The workflow includes approval gates between phases and can create a pull request through GitHub MCP.

## Problem

The story calls for a Jira-driven Copilot workflow that carries a QA Engineer's selected story through multiple SDLC phases while maintaining a traceable set of generated artifacts. The supplied requirements do not further describe current workflow pain points or implementation details.

## Users

- **Primary persona:** QA Engineer who wants an agentic SDLC workflow retrieving Jira stories through Atlassian MCP and generating synchronized, traceable artifacts.

## Scope

### In scope

- Retrieve the selected story through Atlassian MCP.
- Use eight agents to generate the eight named SDLC artifacts.
- Store artifacts under the issue/story identifier folder `docs/<story-id>/`.
- Provide approval gates between SDLC phases.
- Support creating a PR through GitHub MCP.

### Out of scope

- Any product behavior, integrations, artifact types, or automation not stated in the supplied story details.
- Implementing or configuring the pipeline in this requirements-only stage.
- Creating or updating the Jira issue.

## User story

As a QA Engineer, I want an agentic SDLC workflow that retrieves Jira stories through Atlassian MCP and generates synchronized, traceable artifacts, so that the story can be progressed through SDLC phases with approval gates and a PR can be created through GitHub MCP.

## Functional requirements

- **FR-1:** The workflow retrieves the selected Jira story through Atlassian MCP.
- **FR-2:** Eight agents generate the artifacts listed in acceptance criteria AC-2 through AC-9.
- **FR-3:** The workflow stores the artifacts under `docs/<story-id>/`.
- **FR-4:** The workflow includes approval gates between SDLC phases.
- **FR-5:** A PR can be created through GitHub MCP.
- **FR-6:** The workflow generates artifacts that are synchronized and traceable. The exact synchronization and traceability behavior is not specified in the supplied details and remains an open question.

## Non-functional requirements

- **NFR-1:** Generated artifacts are synchronized and traceable, as stated by the story; measurable consistency and traceability rules are not specified.
- No other non-functional targets (such as performance, availability, accessibility, or security levels) were provided.

## Acceptance criteria

**AC-1:** The story is retrieved through Atlassian MCP.
**AC-2:** An agent generates `requirements.md`.
**AC-3:** An agent generates `architecture.md`.
**AC-4:** An agent generates `design-review.md`.
**AC-5:** An agent generates `impl-plan.md`.
**AC-6:** An agent generates `implementation-summary.md`.
**AC-7:** An agent generates `code-review.md`.
**AC-8:** An agent generates `verification-report.md`.
**AC-9:** An agent generates `pr-summary.md`.
**AC-10:** The artifacts are stored under `docs/<story-id>/`.
**AC-11:** Approval gates are present between SDLC phases.
**AC-12:** A PR can be created through GitHub MCP.

## Constraints and dependencies

- The issue URL supplied for this story is https://gbhatt05.atlassian.net/browse/SCRUM-5.
- Atlassian MCP is the stated story retrieval mechanism; GitHub MCP is the stated PR creation mechanism.
- Jira story retrieval through Atlassian MCP succeeded in this run.
- Artifact names and folder convention above follow the explicit user-provided acceptance criteria and are canonical for SCRUM-5. The repository's generic numbered/title-slug convention does not override this story-specific contract.

## Assumptions

- “Eight agents” refers to the agents responsible for producing the eight artifact types in AC-2 through AC-9.
- `<story-id>` refers to the Jira issue key for this story (for example, `SCRUM-5`).
- “Can be created through GitHub MCP” means the workflow supports the action; whether PR creation is automatic or requires explicit user authorization is not specified.
- The story details supplied by the user accurately represent the Jira issue and its acceptance criteria.

## Risks

- Jira retrieval succeeded; issue fields outside the title, story description, issue type, project, and status were not part of this requirements pass.
- Unspecified meanings of “synchronized,” “traceable,” and “approval gates” could lead to divergent implementations.
- The artifact naming/folder convention may conflict with the repository's existing SDLC documentation convention.
- PR creation permissions and authorization behavior are unspecified and may block or require confirmation at execution time.

## Open questions

1. What must “synchronized” artifacts mean operationally (for example, shared identifiers, cross-references, or consistency checks)?
2. What traceability links are required between the Jira story, acceptance criteria, artifacts, code, tests, and PR?
3. Which phases require approval, who approves, and how is approval recorded or enforced?
4. Should PR creation be automatic after the relevant gates, or only occur after an explicit user request/approval?
5. **Resolved:** Use the exact filenames in the acceptance criteria under `docs/SCRUM-5/`; do not use numbered aliases or a title-derived folder slug.
6. Are additional Jira fields, linked issues, or issue comments part of the source requirements?
