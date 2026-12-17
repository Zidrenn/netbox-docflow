# Project Execution, Documentation & Continuity Protocol

Status: Approved (DEC-001). Adopted for subsequent activities; repository integration through PR #12 was verified during STEP-004A.

## Rules

1. Maintain a central conversation named 00 — Project Control.
2. Use independent dedicated conversations for each phase or implementation.
3. Create a task-specific branch at the start of each authorized activity, after inspecting the repository and checking for overlapping work.
4. Initialize documentation before technical execution, including scope, plan, prerequisites and checkpoint.
5. Update documentation and publish checkpoints incrementally on the working branch, not just at the end.
6. Record approved decisions during execution, distinguishing proposals, approvals and verified facts.
7. Preserve risks, limitations, dependencies and deferred ideas.
8. Reconcile documentation, implementation, acceptance criteria and validation evidence before closure.
9. Submit a pull request and obtain human approval before merge. The maintainer performs or explicitly authorizes merges and releases.
10. Deliver a Session Handover to Project Control, which verifies merge and reconciles global status. An open PR is not completion.
11. GitHub is the authoritative project record; conversations are working spaces.
12. Use English for official documentation and code; working discussions may be in Portuguese.

## Execution

Project Control defines the authorized scope and prerequisites. A dedicated session reads the latest main documentation, creates its branch, initializes an execution record under docs/execution/, then executes incrementally. Resume interrupted work from the existing branch and checkpoint rather than restarting. Do not silently overwrite other work. Record exact test results, failures, unverified claims and remaining obligations. Commit meaningful checkpoints and use focused Conventional Commits.

Before the PR, reconcile all records and explain any deviation. After maintainer merge, verify the integrated state and provide the final handover to Project Control. If a merge is pending, report it as pending, not completed.

## Handover template

- Project, activity identifier and title
- Repository and branch
- Execution status: Completed / Partial / Blocked
- Scope and completed activities
- Approved decisions
- Documentation and implementation changes
- Validation results and evidence
- Risks and limitations
- Outstanding activities
- Pull request and merge status
- Recommended next steps

## DEC-006 — Proactive Session Continuity

Status: Approved in Project Control on 2026-12-09; integrated into main through PR #15 (5b67ed6878d172a0c4d4023c170532921e554f7c), 2026-12-09. Supplements DEC-001 without replacing its twelve rules. DEC-002–005 remain unchanged in normative content.

### Approved titles and operational elaboration

The original proposal contained the following ten identifiers and titles, approved by the maintainer. The explanatory English text below is documentary elaboration of the explicit STEP-006 authorization, not verbatim recovered historical rule bodies. No independent new authority or numeric context threshold is introduced.

- CONT-001 — Proactive Session Monitoring: assess continuity throughout execution, including increasing complexity and difficulty preserving context.
- CONT-002 — Early Continuity Warning: identify deterioration early and prepare a transition before the conversation reaches its limit; do not claim a precise remaining-context measurement.
- CONT-003 — Intermediate Session Handover: consolidate completed work and prepare a handover when continuity becomes difficult, without treating session transition as activity closure.
- CONT-004 — Persistent Repository Checkpoint: update official documentation, publish a meaningful checkpoint on the working branch and verify the remote revision before transition.
- CONT-005 — Authorization Preservation: carry forward the exact authorized scope, approval gates, constraints and prohibitions; a successor session grants no new authority.
- CONT-006 — Decision and Evidence Preservation: preserve approved decisions, requirements, evidence, provenance, validation results and limitations in the record and handover.
- CONT-007 — Outstanding Work Preservation: identify remaining tasks, open findings, risks, dependencies, deferred obligations and the exact resumption point.
- CONT-008 — Working Branch Continuity: retain the same activity, branch and execution record; do not create an additional branch or PR merely to change conversations.
- CONT-009 — Successor Session Initialization: supply complete successor instructions, verify the existing branch, record and checkpoint, then resume the authorized activity from that revision without unnecessarily repeating completed work.
- CONT-010 — Final Activity Closure: distinguish an intermediate handover from final closure; reconcile applicable acceptance criteria, maintainer merge, post-merge verification and final Project Control handover under DEC-001–005. Planning-only completion does not imply technical implementation completion.

### Application to session transitions

Use the activity title followed by incrementing session suffixes, e.g. STEP-006 - CI/CD Planning & Implementation, STEP-006/2 - CI/CD Planning & Implementation, STEP-006/3 - CI/CD Planning & Implementation. Continue incrementally as required. An intermediate handover records project/activity, branch, exact verified commit, authorization, completed and remaining work, decisions, evidence, requirements, risks, limitations, obligations and successor initialization instructions. If checkpoint publication or verification fails, disclose the blocker and do not claim a verified checkpoint. Keep the final activity handover distinct.

## Official NetBox development alignment (DEC-007)

Apply PKG-017 from [Decision Register](decisions.md) across all subsequent plugin activities: consult official version-specific NetBox guidance, use documented supported extension interfaces, preserve core integrity, and escalate material conflicts before implementation. This supplements DEC-001–006 without changing their rules. Approval and integration status are recorded in DEC-007.

## Proportional engineering (DEC-009)

Apply the [approved decision](decisions.md#dec-009--proportional-engineering--pragmatic-execution) to subsequent work: prioritize functional progress and essential evidence, explain the concrete benefit of additional commands/tools, and defer complementary checks when justified by maturity and risk. Record deferred obligations and revisit triggers rather than silently waive them. Retain existing governance, official NetBox alignment, security requirements and authorization gates.

## DEC-012 — Self-Contained Activity Closure

Status: Approved by maintainer on 2026-12-14 in Product Discovery & Development Direction; integrated through PR #19 at `cd578308ef084e2f8a55b01b4610a8bf163d4a17`. Supplements DEC-001–010; DEC-011 remains pending formal approval.

- CLS-001 — Each activity owns its documentary reconciliation and closure.
- CLS-002 — Identify all affected documents before closure.
- CLS-003 — Reconcile the Execution Tracker with actual activity status.
- CLS-004 — Reconcile Project Control documentation without inventing its subsequent acceptance.
- CLS-005 — Reconcile decisions, risks, ideas and outstanding obligations.
- CLS-006 — Update documentation index, README, roadmap and changelog where applicable.
- CLS-007 — Reconcile issues, acceptance criteria and GitHub Project statuses where applicable.
- CLS-008 — Verify and record evidence dependent on merge after integration.
- CLS-009 — Do not assign predecessor administrative reconciliation to the next activity.
- CLS-010 — Deliver final handover only after complete reconciliation, except limitations expressly accepted by the maintainer.

Before the primary PR, reconcile everything knowable before merge. Label integration-dependent states explicitly; never claim an unperformed merge. After maintainer squash merge, verify exact integrated revision, file contents, branch cleanup and issue/Project disposition in the same activity. Use the immutable PR/commit and a persistent PR comment or other appropriate GitHub evidence for merge-dependent facts when sufficient; use a focused supplemental documentary PR only when canonical documents materially require correction or additional evidence. No direct main commits; maintainer retains merge authority. A supplemental closure PR's own integration facts are evidenced by GitHub and final handover, avoiding recursive closure PRs. Project Control verifies and accepts closure, then authorizes subsequent work; its new authorization is not predecessor cleanup. Preserve explicitly approved deferred technical work and genuine constraints; do not confuse them with administrative omissions. DEC-006 remains applicable to intermediate session transitions within a single activity. An independently closed sub-activity requires explicit scope approval.

## DEC-011 and reusable handovers

Apply DEC-011 as recorded in the Decision Register and revised Global Execution Plan. The [handover protocol](handover-protocol.md) and [template](../templates/session-handover.md) operationalize the handover requirements above under DEC-006 and DEC-012; they replace the earlier generic handover template for future transitions without waiving any required evidence or authorization.

## Maintainer-mediated execution (2026-12-16)

Prefer maintainer-executed Git, filesystem and operational commands.
Provide copy-ready commands and explain their purpose and impact.
Use direct external integrations only when expressly authorized.
Reuse valid evidence instead of repeating equivalent checks.
Maintain proportional checkpoints and handovers independently
of individual branch lifecycles.
