# STEP-005 — Repository & Release Strategy

Date: 2026-12-07.
Project: NetBox DocFlow.
Repository: Zidrenn/netbox-docflow.
Phase: PHASE-01 — Project Foundation & Governance.
Coordination: 00 — Project Control.
Predecessor: STEP-004A — Administrative Reconciliation.
Governing decision: DEC-001.
Status: In progress — STEP-005.2 completed; STEP-005.3 not started.
Branch: `docs/repository-release-strategy`.

## Authorization and scope

The maintainer approved the Global Execution Plan in Project Control, recognized STEP-004A closure, and authorized STEP-005 and documentary reconciliation of the predecessor and approved plan. The dedicated session is authorized to publish incremental documentation and submit one PR. New decisions require individual approval. No direct main commits, merge, release publication, repository settings changes, VM configuration, technical plugin development or CI/CD implementation are authorized.

## Execution plan

| Activity | Description | Status |
|---|---|---|
| STEP-005.1 | Repository Assessment & Initialization | Completed |
| STEP-005.2 | Branching Strategy | Completed; DEC-002 approved and formalized |
| STEP-005.3 | Commit & Pull Request Standards | Pending |
| STEP-005.4 | Versioning & Release Strategy | Pending |
| STEP-005.5 | Release Gates & Definition of Done | Pending |
| STEP-005.6 | Governance Documentation | Pending |
| STEP-005.7 | Validation & Pull Request | Pending |
| STEP-005.8 | Merge Verification & Session Handover | Pending |

## Acceptance criteria

| ID | Criterion | Status |
|---|---|---|
| AC-001 | Dedicated branch created and initial documentation published before execution | Satisfied; initial publication verified |
| AC-002 | Branching strategy formalized and approved | Satisfied |
| AC-003 | Commit and Pull Request standards formalized and approved | Pending |
| AC-004 | Versioning and release strategy formalized and approved | Pending |
| AC-005 | Detailed Definition of Done approved | Pending |
| AC-006 | Release gates defined and approved | Pending |
| AC-007 | STEP-004A post-merge documentation reconciled | Pending |
| AC-008 | Existing risks, limitations, dependencies and future ideas preserved | Baseline inspected; final verification pending |
| AC-009 | Incremental documentation validated | Pending |
| AC-010 | Pull Request created and merged by the maintainer | Pending |
| AC-011 | Merge verified and Session Handover delivered to Project Control | Pending |

## Initial checkpoint — STEP-005.1

- Main HEAD independently verified: cf37ef3bc793791d0683c00aae0e946632a45e3b.
- PR #13 independently verified merged and closed on 2026-12-07 at 15:01:22 UTC with the same SHA. Commit lists eight changed documentation files. Maintainer authorization reports independent verification of all eight documents, zero integration discrepancies, accepted handover and PC-CHECKPOINT-004. Handover acceptance is maintainer evidence.
- Paginated branch search returned only main before initialization; predecessor branch absent. Open PR search returned zero results. No overlapping work identified in returned evidence.
- Repository private, not archived, main default, connector pull/push permitted, administrative permission unavailable; squash enabled, merge commits/rebase/auto-merge disabled. Existing branch protection limitation preserved; no settings changed.
- Reviewed AGENTS.md, README.md, ROADMAP.md, CONTRIBUTING.md, SECURITY.md, CHANGELOG.md; docs/project/{project-control,working-protocol,project-management,execution-tracker,decisions,risks,future-ideas}.md; docs/execution/{project-management,administrative-reconciliation}.md. These are the known governance documents; exhaustive directory enumeration has not been independently established. Initial lookup of risk-register.md returned 404; actual risks.md was retrieved successfully.
- Eight open development issues #2–#9 associated with milestone 1, with dependencies respectively none, #2, #3, #3/#4, #2–#5, #2–#5, #6/#7, #2–#8. No issue mutations. Board statuses remain historical UI evidence, not freshly inspected. No direct Projects or milestone inventory verification.
- Existing principles: task branches, no direct main commits, Conventional Commits, squash merges, Semantic Versioning, Keep a Changelog, maintainer release approval, tested compatibility only, English repository artifacts. No new governance decision adopted.
- Main documentation retains pre-merge status statements for STEP-004A. Reconcile current status while preserving historical checkpoints. Integrate the approved Global Execution Plan with original identifiers after recovering its authoritative wording; do not reconstruct missing phases as approved facts.
- RISK-001–007 remain Open; RISK-008 resolved only for the six tested workflow scenarios; IDEA-001 Deferred / Non-blocking. VM synchronization deferred and non-blocking for governance; two intended development environments remain unverified for configuration, permissions, availability, compatibility and synchronization.
- Dedicated branch created from exact main SHA above. No technical work, VM changes, settings changes, release or merge performed.

## Continuity gate

Verify this initial commit and read back the record from the working branch before beginning any subsequent activity. Preserve approval evidence, risks, limitations and dependencies at each checkpoint. Do not mark the activity complete before maintainer merge, integrated-state verification and handover. Next after initialization: present branching decisions individually for approval; administrative carryover remains within STEP-005 scope.


## Checkpoint 2 — STEP-005.1 closure and STEP-005.2 authorization

- Initial documentation commit 0dc21fe523866dd33dbaa8a5e036aa1770a38c9d published and read back; branch HEAD verified, main unchanged, one documentation file changed.
- Maintainer recognized STEP-005.1 completion and authorized STEP-005.2, presentation of DEC-002 for approval, incremental documentation and continued application of DEC-001; no merge.
- Fresh comparison: one commit ahead, zero behind main at cf37ef3bc793791d0683c00aae0e946632a45e3b; zero open PRs; no overlapping changes identified.
- AC-001 satisfied. Historical initial checkpoint remains historical. AC-002 pending explicit approval and formalization.

## DEC-002 — Branching Strategy (proposal)

Status: Proposed; not approved or effective as new policy. Existing approved rules remain binding.

Options: A — Git Flow (permanent main and develop, additional feature/release/hotfix branches; unnecessary overhead at current scale); B — GitHub Flow (one permanent integration branch, temporary task branches, reviewed PRs; recommended with DEC-001 continuity safeguards); C — Trunk-Based Development (frequent integration, short-lived branches, mature automated testing; less suitable before CI infrastructure exists).

### Branch architecture

- BR-001 — `main` shall be the permanent integration branch.
- BR-002 — Direct commits to `main` are prohibited.
- BR-003 — Every authorized activity shall use a dedicated working branch created from an up-to-date `main`.
- BR-004 — Permanent `develop`, `staging` and environment-specific branches shall not be introduced by default.
- BR-005 — All integration into `main` shall occur through reviewed Pull Requests using squash merging.
- BR-006 — The maintainer retains final merge authority.

Integrated main does not imply a published release.

### Branch naming convention

- BR-007 — `feature/`: New functionality.
- BR-008 — `fix/`: Defect correction.
- BR-009 — `docs/`: Documentation and governance.
- BR-010 — `chore/`: Maintenance and infrastructure.
- BR-011 — `hotfix/`: Urgent defect correction.
- BR-012 — `release/`: Release candidate preparation.
- BR-013 — Branch names shall use descriptive English names in lowercase kebab-case.
- BR-014 — Include the related issue number in the branch name when applicable. Governance activities without an issue may use their descriptive activity name.
- BR-015 — Branch names shall not contain confidential information, credentials or organization-specific sensitive identifiers.

Examples: feature/issue-2-python-package, feature/issue-3-plugin-config, fix/issue-25-prefix-validation, docs/repository-release-strategy, chore/issue-7-ci-workflow, hotfix/issue-42-permission-check, release/v0.1.0. Issues #25 and #42 are hypothetical examples only. Version dots are allowed in release branch names.

### Branch lifecycle

- BR-016 — Inspect existing branches and Pull Requests before starting work.
- BR-017 — Initialize the execution record before technical implementation.
- BR-018 — Publish meaningful incremental checkpoints throughout the activity.
- BR-019 — Resume interrupted work using the existing branch and latest verified checkpoint.
- BR-020 — Keep each branch focused on its authorized activity.
- BR-021 — Branches may remain open for the duration of a governed activity; no arbitrary time limit is imposed.
- BR-022 — Do not delete a working branch before its work is merged or explicitly dispositioned by the maintainer.
- BR-023 — Verify integration and branch cleanup after maintainer merge.

Lifecycle: authorization, assessment, branch creation, initialization, incremental execution, validation, PR, maintainer merge, merge verification, cleanup and handover.

### Synchronization and conflict management

- BR-024 — Check the working branch against `main` when resuming work and before submitting a Pull Request.
- BR-025 — Integrate relevant upstream changes into the working branch before final validation. Prefer a non-history-rewriting merge when synchronization is required.
- BR-026 — Resolve conflicts only after inspecting both versions and preserving approved or unrelated work.
- BR-027 — Escalate conflicts affecting approved requirements, security, architecture or governance to the maintainer.
- BR-028 — Force pushes, published history rewriting and destructive resets are prohibited without explicit maintainer authorization.
- BR-029 — Do not rewrite or revert another contributor's work without authorization.
- BR-030 — Repeat affected validation after conflict resolution or upstream synchronization.

### Hotfix and release branches

- BR-031 — Hotfix branches shall address urgent, explicitly scoped corrections without bypassing review or validation.
- BR-032 — Release branches are temporary and intended exclusively for release preparation and authorized stabilization.
- BR-033 — Do not introduce permanent maintenance branches unless a supported-version policy requires them and the maintainer approves them.
- BR-034 — Creating or merging a release branch does not authorize tagging or release publication.

Older-version maintenance and release details remain subject to STEP-005.4; no parallel version support assumed.

### Multiple development environments

- BR-035 — GitHub shall remain the authoritative source across development environments.
- BR-036 — Development environments shall not require permanent environment-specific branches.
- BR-037 — Before switching environments, publish meaningful authorized changes and verify the remote checkpoint.
- BR-038 — Before resuming on another environment, verify the local working tree, remote, active branch and latest checkpoint.
- BR-039 — Avoid concurrent modifications to the same working branch from different environments without coordination.
- BR-040 — Never synchronize secrets, private configuration, production data or employer-owned materials through Git without appropriate authorization.
- BR-041 — Verify access, permissions, configuration and compatibility before relying on either development environment.
- BR-042 — Deferred VM synchronization shall remain non-blocking for governance activities.

The intended personal and workplace VMs remain unverified. No VM configuration, settings change, technical implementation, tag, release or merge performed. RISK-001–007 remain Open; RISK-008 remains Resolved only for tested scenarios; IDEA-001 remains Deferred / Non-blocking. No changes to approved governance documents until decision approval. Global Execution Plan authoritative wording recovery and STEP-004A administrative reconciliation remain pending within STEP-005.

Approval gate: request explicit maintainer disposition of DEC-002 Option B and BR-001–042. Do not start STEP-005.3 or mark AC-002 satisfied before approval and verified documentary formalization.


## Checkpoint 3 — DEC-002 revision after maintainer feedback

Status: Revised proposal; awaiting explicit approval. The maintainer selected Option B as the most reasonable model but requested clarification and revision before formalization. Git Flow may be reconsidered in the future if justified; no adoption or roadmap commitment implied. Original proposal remains historical in Checkpoint 2.

BR-001–034 remain unchanged, with the existing explicit exception for version dots in release branch names. BR-035–042 retain their identifiers and are superseded in the proposal by the following wording. BR-043–046 are proposed additions, not approved rules.

### Development workstations and NetBox test instances

- BR-035 — GitHub shall remain the authoritative source of tracked code, documentation and history across development workstations and test instances.
- BR-036 — Branches shall represent authorized work, not individual workstations, NetBox instances, deployment locations or runtime versions.
- BR-037 — Before switching development workstations, publish meaningful authorized changes and verify the remote checkpoint; before testing unpublished changes on a separate instance, publish the intended revision to the authorized working branch.
- BR-038 — Before resuming development or updating a test checkout, verify the local working tree, remote, selected branch or exact revision and intended checkpoint. Preserve unexpected local changes and stop on divergence rather than overwriting them.
- BR-039 — Coordinate concurrent development on shared branches. Multiple test instances may independently consume the same or different authorized revisions without creating environment-specific branches.
- BR-040 — Never synchronize secrets, private configuration, production data or employer-owned materials through Git without appropriate authorization.
- BR-041 — Verify access, permissions, configuration and compatibility before relying on any development workstation or NetBox test instance. Workplace resources require appropriate authorization.
- BR-042 — Deferred VM synchronization shall remain non-blocking for governance activities; the number and location of test instances do not determine the branching model.
- BR-043 — Development workstations are used to author, review, commit and push changes. NetBox test instances normally consume published revisions to install, update, execute and validate the plugin; do not make routine source changes on test instances.
- BR-044 — A test instance may consume an authorized working branch before merge or an exact commit or release tag as appropriate. Record the exact tested commit SHA, NetBox and Python versions, relevant installation method and test outcome. Use the same revision when comparing compatibility across instances.
- BR-045 — Updating a Git checkout alone does not establish that the running plugin was updated. Follow the validated installation or update procedure and perform required service restarts, migrations and static collection as applicable; verify the running revision. Detailed commands and safe rollback procedures are deferred to technical activities.
- BR-046 — Test only in authorized non-production environments using suitable isolated or sanitized data. Use least-privilege repository credentials; read-only access is preferred for test-only instances. Do not treat successful testing on one instance as proof of compatibility elsewhere.

Conceptual flow: development workstation (e.g. VS Code and Git) -> commit and push to task branch on GitHub -> authorized NetBox test instance fetches and checks out intended revision -> installs or updates plugin as required -> validates and records results -> fixes are authored and published from development workstation -> reviewed PR and maintainer squash merge. Test instances need not have write access. No fixed number of instances, deployment topology, specific runtime versions or installation method is assumed. The personal and workplace-hosted NetBox VMs remain intended, not verified or configured.

No governance formalization, VM or GitHub settings changes, technical implementation, PR, tag or merge performed. RISK-001–007 remain Open; RISK-008 remains Resolved only for tested scenarios; IDEA-001 remains Deferred / Non-blocking. AC-002 remains pending explicit approval of revised Option B and BR-001–046 and subsequent formalization. Do not start STEP-005.3.


## Checkpoint 4 — DEC-002 approval and STEP-005.2 closure

Maintainer approval, 2026-12-07: Option B — GitHub Flow, revised proposal, BR-001–046 in full, including separation of Development Workstations and NetBox Test Instances; preserve possibility of future review. The maintainer authorized formalization, publication, verification and AC-002 closure, and requested results before STEP-005.3. No merge authorized. This is an English rendering of the approval supplied in the dedicated session.

- Canonical approved rules published in docs/project/branching-strategy.md (419f44f2bd7b0bebe73fbdb1587651a3b5f42dbc).
- Decision register updated (786ae75d29eb9cbe0660b85c7a04fca05774554d); DEC-001 preserved.
- AGENTS.md aligned (e088a1abde3166f3ba0ab93b7f9887c608605925); CONTRIBUTING.md aligned (45d29d85ef691d82cd8f732a0a652ae6f89b3da7).
- Read-back validation: all 46 canonical rule lines exactly match the approved combination of BR-001–034 from Checkpoint 2 and BR-035–046 from Checkpoint 3, in order. Decision register and root document links verified.
- Historical proposals and approval sequence preserved; canonical policy distinguishes approval from pending integration into main. Future Git Flow reconsideration requires a new decision.
- AC-002 satisfied; STEP-005.2 completed. AC-001 remains satisfied. Overall STEP-005 remains in progress.
- No technical validation performed: documentation only. No VM configuration, GitHub settings changes, issues, tags, releases or merge. RISK-001–007 remain Open; RISK-008 Resolved for tested scenarios only; IDEA-001 Deferred / Non-blocking. VM synchronization remains deferred; no environment readiness inferred.
- Global Execution Plan recovery and STEP-004A post-merge reconciliation remain pending. Final cross-document reconciliation remains assigned to STEP-005.6–005.7.
- Next: STEP-005.3 — Commit & Pull Request Standards, not started; present closure to maintainer first.
