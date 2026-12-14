# Release Gates & Definition of Done

Decision: DEC-005 — Option B (Layered Evidence-Based Gates).
Status: Approved by maintainer on 2026-12-07; integrated into main through PR #14 (32843c319e79fce6c0553af58fde068822e0a22b).
Governing policies: [DEC-001](working-protocol.md), [DEC-002](branching-strategy.md), [DEC-003](commit-pull-request-standards.md), [DEC-004](versioning-release-strategy.md).


## Definition of Ready

- RDY-001 — Identify the authorized issue or activity, objective, scope and exclusions.
- RDY-002 — Define measurable acceptance criteria and applicable governing decisions before implementation.
- RDY-003 — Identify dependencies and verify that prerequisites required for the proposed work are satisfied.
- RDY-004 — Identify applicable risks, security and data-integrity implications, and required permissions.
- RDY-005 — Identify the intended validation method, required environments and evidence; verify availability before relying on them.
- RDY-006 — Check the repository baseline, overlapping work and branch strategy before starting.
- RDY-007 — Initialize the dedicated execution record and publish the initial checkpoint under DEC-001 before technical implementation.
- RDY-008 — Keep work with unmet prerequisites in Backlog or explicitly blocked; partial planning may proceed only within authorized non-blocking scope.
- RDY-009 — Do not treat deferred VM synchronization as a blocker for documentary governance; technical work must meet its own environment prerequisites.
- RDY-010 — Reassess readiness when scope, dependencies or material assumptions change; obtain approval for consequential scope changes.

## Merge Readiness

- MRG-001 — Verify that the PR targets the authorized integration branch and that the full diff stays within scope.
- MRG-002 — Satisfy all applicable pre-merge acceptance criteria and identify any criteria that can only be verified after integration.
- MRG-003 — Review implementation against approved requirements, architecture and DEC-001–004; resolve material findings.
- MRG-004 — Run applicable tests and checks against the intended revision, recording actual outcomes and evidence.
- MRG-005 — Apply the technical validation profile below according to the change; documentation-only work uses documentary validation.
- MRG-006 — Reconcile documentation, changelog where applicable, configuration, migration, compatibility and rollback implications.
- MRG-007 — Verify that no secrets, confidential data or unauthorized proprietary material are introduced.
- MRG-008 — Reconcile upstream changes, conflicts and review feedback; repeat affected checks after material changes.
- MRG-009 — Record residual risks, unavailable checks and deferred obligations with explicit disposition; failed mandatory checks and unresolved material blockers prevent merge readiness.
- MRG-010 — Submit a complete PR using DEC-003, with non-closing issue references by default.
- MRG-011 — Obtain explicit maintainer approval for the reviewed revision; material subsequent changes require renewed review and approval.
- MRG-012 — Use maintainer-authorized squash integration under DEC-002; approval of merge does not authorize tagging, release or distribution.

## Applicable technical validation profile

- TST-001 — Record exact tested commit, NetBox and Python versions, deployment method and relevant environment details for runtime checks.
- TST-002 — Verify package build or installation, plugin activation and NetBox system checks when applicable to the change.
- TST-003 — Validate affected routes, navigation, templates and UI behavior when applicable.
- TST-004 — Test expected behavior, invalid inputs, boundary cases and regression scenarios relevant to the change.
- TST-005 — Test authentication and server-side authorization, including object-level permissions and auxiliary endpoints where applicable.
- TST-006 — For multi-object write workflows, verify dry-run has no persistent side effects, explicit confirmation, revalidation, atomic persistence and rollback on failure.
- TST-007 — For write workflows, verify native constraints, existing-object preservation, duplicate handling and relevant concurrent-write scenarios; do not claim untested concurrency safety.
- TST-008 — Validate applicable configuration, dependencies, migrations, installation, upgrade and removal; document recovery requirements and irreversible operations.
- TST-009 — Verify relevant compatibility combinations and do not claim untested runtime or deployment support.
- TST-010 — Use authorized non-production environments and isolated or sanitized data; preserve evidence without exposing sensitive information.
- TST-011 — For documentation-only changes, check accuracy, completeness, references, identifiers, approved wording and consistency; runtime checks may be Not applicable with reason.
- TST-012 — Select manual or automated checks according to available authorized infrastructure; absence of CI does not waive mandatory validation or justify invented results.

## Definition of Done

- DOD-001 — All applicable acceptance criteria are fulfilled and evidenced, including post-integration criteria where required.
- DOD-002 — Authorized scope is complete; any excluded or deferred work is explicitly dispositioned without silently weakening acceptance criteria.
- DOD-003 — Applicable required validation has passed, with evidence traceable to the relevant revision; material blockers are resolved.
- DOD-004 — Documentation, changelog where applicable, decisions, risks and execution records are reconciled.
- DOD-005 — Required human review and approval are recorded.
- DOD-006 — Required PRs are merged by the maintainer or under explicit authorization; an open or approved PR is not Done.
- DOD-007 — Verify the integrated commit and expected changes; repeat affected validation if integration changes the tested behavior or evidence.
- DOD-008 — Verify working branch cleanup where applicable; retain a branch only with documented disposition consistent with DEC-002.
- DOD-009 — Reconcile issue closure and Project status after verified completion; use automatic closing keywords only under CP-036.
- DOD-010 — Exclude canceled, duplicate or superseded work from completed implementation reporting; correct misleading Done status manually under the existing workflow policy.
- DOD-011 — For work not requiring repository changes, record why PR and branch checks are not applicable; do not fabricate merge evidence.
- DOD-012 — Deliver Session Handover for governed activities under DEC-001 and reconcile completion with Project Control.
- DOD-013 — Distinguish completed substeps on a working branch from completion of the parent activity; STEP-005 remains incomplete until its final merge verification and handover.
- DOD-014 — Completion of an implementation issue does not establish release readiness or authorize publication; release-preparation issues may complete without publication if their approved scope explicitly ends at preparation.

## Release gates

- RLG-001 — Confirm maintainer-approved target version, scope and milestone or equivalent release plan; reconcile required work items and dependencies.
- RLG-002 — Verify completion of required implementation work and disposition of remaining defects and scope exclusions; do not require publication-dependent closure before publication.
- RLG-003 — Verify the reviewed release preparation PR, maintainer merge and exact integrated release revision.
- RLG-004 — Revalidate the final integrated revision under the applicable technical profile; candidate or pre-merge evidence alone is insufficient.
- RLG-005 — Verify version consistency across product, Python package, plugin metadata and proposed tag under DEC-004.
- RLG-006 — Verify changelog, release notes, installation and upgrade guidance, and applicable breaking-change and recovery information.
- RLG-007 — Verify the compatibility matrix and evidence for each declared supported runtime and deployment combination.
- RLG-008 — Verify applicable security and data-integrity checks, dependency review and resolution of release-blocking defects; do not defer relevant safeguards until 1.0.0.
- RLG-009 — Before public distribution, establish the dedicated vulnerability reporting channel and verify branch protection enforcement status as required by RISK-001; unresolved limitations require explicit disposition without claiming enforcement.
- RLG-010 — Verify artifact provenance, version, contents, integrity and applicable installation behavior for any artifacts to be distributed.
- RLG-011 — Record residual risks, exclusions and support policy; no unresolved material blockers or failed mandatory checks may pass release readiness.
- RLG-012 — Obtain explicit authorization to create the annotated tag for the exact approved integrated revision; verify the tag points to that revision before publication.
- RLG-013 — Obtain explicit publication authorization and verify matching tag, release notes, pre-release designation and approved visibility before publishing.
- RLG-014 — Obtain separate explicit authorization for external distribution, PyPI or repository visibility changes; verify channel-specific prerequisites and artifact integrity.
- RLG-015 — Verify published release and approved distribution outcomes, including tag, commit, URLs and artifacts where applicable; record actual results and reconcile release work and milestone disposition.
- RLG-016 — If publication or verification fails, record partial or blocked status, preserve evidence and obtain authorization for corrective actions; do not silently overwrite published versions or tags.

## Evidence and gate disposition

- GAT-001 — Record each applicable criterion using stable identifiers, status, evidence or reason, tested revision where relevant and responsible reviewer or approver where applicable.
- GAT-002 — Use Pass, Fail, Not run, Not applicable and Pending as check statuses; distinguish explicitly approved non-blocking deferral from a passed check.
- GAT-003 — Mark Not applicable only with a scope-based reason; inability to execute an applicable check is Not run, not Not applicable.
- GAT-004 — A gate passes only when mandatory applicable criteria are satisfied and remaining non-blocking obligations are explicitly dispositioned; otherwise report Pending or Blocked.
- GAT-005 — Any permitted non-blocking deferral requires documented rationale, risk, owner, follow-up trigger or activity and maintainer approval; it cannot waive mandatory security, data-integrity, compatibility-evidence or human-authorization requirements.
- GAT-006 — Do not change acceptance criteria, risk classification or gate applicability merely to obtain a passing result; material changes require explicit approval and traceability.
- GAT-007 — Preserve historical evidence and distinguish actual execution, maintainer-supplied evidence, documentary verification and unverified assumptions.
- GAT-008 — Reassess affected gates after material changes, failed checks or changed environments; do not reuse stale approval as proof of readiness.
- GAT-009 — Apply gates manually until separately authorized automation exists; GitHub workflow status or issue closure alone is not evidence that a gate passed.

## Application and gate mapping

Gate mapping: Backlog -> Ready (RDY prerequisites) -> In Progress (authorized execution and initialization) -> In Review / Testing (iterative MRG and TST checks) -> maintainer merge -> Done (DOD verification). Release readiness is separate: approved scope and completed prerequisite work -> RLG-001–011 pre-tag assessment -> RLG-012 tag authorization and verification -> RLG-013 publication authorization and action -> RLG-014 where external distribution applies -> RLG-015–016 post-action disposition. Gate criteria that occur after an action are not prerequisites for that same action. No new Project statuses or settings proposed. RDY-007 is an execution-start condition, not a requirement to create a branch before a backlog item can be classified Ready.

Illustrative profiles: governance-only work uses TST-011 and records runtime checks as Not applicable; v0.1.0 foundation requires applicable installation, activation, navigation, permission, compatibility and CI evidence in its approved scope, not unimplemented IPAM tests; future multi-object IPAM workflows require TST-005–007 from first relevant implementation. Issue #9 preparation scope does not authorize publication. Final detailed release gate evaluation is not performed in this governance step.

Use the existing [project management guide](project-management.md) and [PR template](../../.github/pull_request_template.md). Criteria are applied proportionately to authorized scope; documentary verification does not establish runtime compatibility. The interactive readiness checklist presented during discussion was illustrative, not evidence of actual technical readiness. No automated enforcement, release, tag or merge is authorized by this decision alone.

Approval provenance and historical proposal: [execution record](../execution/repository-release-strategy.md).

## DEC-012 closure application

DOD-004, DOD-007–009 and DOD-012 must be reconciled by the originating activity before final handover under [CLS-001–010](working-protocol.md#dec-012--self-contained-activity-closure). Pre-merge records must distinguish conditional integration status from completed work. Post-merge evidence belongs to the same activity; explicit maintainer acceptance is required for any unresolved closure limitation. Existing technical and release gates are unchanged.
