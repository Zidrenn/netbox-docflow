# STEP-005 — Repository & Release Strategy

Date: 2026-12-07.
Project: NetBox DocFlow.
Repository: Zidrenn/netbox-docflow.
Phase: PHASE-01 — Project Foundation & Governance.
Coordination: 00 — Project Control.
Predecessor: STEP-004A — Administrative Reconciliation.
Governing decision: DEC-001.
Status: In progress — STEP-005.7 completed; awaiting maintainer review and merge before STEP-005.8.
Branch: `docs/repository-release-strategy`.

## Authorization and scope

The maintainer approved the Global Execution Plan in Project Control, recognized STEP-004A closure, and authorized STEP-005 and documentary reconciliation of the predecessor and approved plan. The dedicated session is authorized to publish incremental documentation and submit one PR. New decisions require individual approval. No direct main commits, merge, release publication, repository settings changes, VM configuration, technical plugin development or CI/CD implementation are authorized.

## Execution plan

| Activity | Description | Status |
|---|---|---|
| STEP-005.1 | Repository Assessment & Initialization | Completed |
| STEP-005.2 | Branching Strategy | Completed; DEC-002 approved and formalized |
| STEP-005.3 | Commit & Pull Request Standards | Completed; DEC-003 approved and formalized |
| STEP-005.4 | Versioning & Release Strategy | Completed; DEC-004 approved and formalized |
| STEP-005.5 | Release Gates & Definition of Done | Completed; DEC-005 approved and formalized |
| STEP-005.6 | Governance Documentation | Completed |
| STEP-005.7 | Validation & Pull Request | Completed; PR #14 open for maintainer review |
| STEP-005.8 | Merge Verification & Session Handover | Pending |

## Acceptance criteria

| ID | Criterion | Status |
|---|---|---|
| AC-001 | Dedicated branch created and initial documentation published before execution | Satisfied; initial publication verified |
| AC-002 | Branching strategy formalized and approved | Satisfied |
| AC-003 | Commit and Pull Request standards formalized and approved | Satisfied |
| AC-004 | Versioning and release strategy formalized and approved | Satisfied |
| AC-005 | Detailed Definition of Done approved | Satisfied |
| AC-006 | Release gates defined and approved | Satisfied |
| AC-007 | STEP-004A post-merge documentation reconciled | Satisfied |
| AC-008 | Existing risks, limitations, dependencies and future ideas preserved | Satisfied |
| AC-009 | Incremental documentation validated | Satisfied |
| AC-010 | Pull Request created and merged by the maintainer | Pending; PR #14 created, maintainer merge outstanding |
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


## Checkpoint 5 — STEP-005.3 authorization and DEC-003 proposal

The maintainer recognized STEP-005.2 closure and AC-002 satisfaction, authorized STEP-005.3 and requested DEC-003 for approval with incremental documentation and preservation of DEC-001 and DEC-002. No merge authorized.

Continuity verification: eight commits ahead, zero behind main at cf37ef3bc793791d0683c00aae0e946632a45e3b; zero open PRs; five expected documentation files changed. Checkpoint 4 read back at blob 61e82d8f72b292af3479cbbf2cb6918a3e7ee6c3. Reviewed approved branching policy, working protocol, project management guide, AGENTS.md and CONTRIBUTING.md. Existing Conventional Commits, squash merging, maintainer authority and issue closure safeguards remain binding.

## DEC-003 — Commit & Pull Request Standards (proposal)

Status: Proposed; awaiting explicit maintainer approval. AC-003 remains pending.

Options: A — Minimal conventions (existing guidance only; less traceability); B — Structured Conventional Commits and lightweight PR checklist with evidence (recommended); C — Strict automated enforcement from the outset (premature before CI planning and implementation). Option B adds documentary rules without enabling hooks, CI or repository settings.

### Commit message standard

- CP-001 — Use Conventional Commits in English for authored commits and squash commit titles.
- CP-002 — Use the format `type[(scope)][!]: description`, with optional body and footers separated by blank lines.
- CP-003 — Use `feat` for new functionality and `fix` for defect corrections.
- CP-004 — Use `docs`, `test`, `refactor`, `perf`, `build`, `ci`, `chore`, `style` and `revert` for their corresponding documentation, testing, restructuring, performance, build/dependency, automation, maintenance, formatting-only and reversal changes.
- CP-005 — Scope is optional; when used, choose a concise lowercase component name, e.g. core, ipam, ui, deployment or governance.
- CP-006 — Use a concise imperative description, preferably no more than 72 characters for the entire header, without a trailing period.
- CP-007 — Use the body when rationale, behavior changes, non-obvious constraints or migration implications require explanation.
- CP-008 — Mark breaking changes with `!` and include an explicit `BREAKING CHANGE:` footer describing impact and migration where applicable.
- CP-009 — Reference related issues with non-closing references such as `Refs: #3` where applicable; governance work without an issue may reference its STEP or DEC identifier.
- CP-010 — A commit type or breaking-change marker does not itself authorize a version bump, tag or release.

### Commit content and checkpoints

- CP-011 — Keep commits logically focused and reviewable; avoid mixing unrelated changes.
- CP-012 — Inspect the staged diff and intended branch before committing; stage only intended files.
- CP-013 — Never commit secrets, private configuration, production data or unauthorized proprietary material.
- CP-014 — Include relevant tests and documentation with behavior changes, either in the same commit or related commits within the authorized activity.
- CP-015 — Publish meaningful incremental checkpoints under DEC-001 and DEC-002, including incomplete but coherent work needed for continuity or testing.
- CP-016 — Clearly record incomplete work, known failures and unexecuted tests; do not describe an unverified checkpoint as complete.
- CP-017 — Do not amend or rewrite published history without explicit maintainer authorization; preserve synchronization history and use corrective commits when needed.
- CP-018 — Revert integrated changes through a dedicated reviewed PR, documenting reason and impact; do not reset main.
- CP-019 — Git-generated synchronization commits may retain their generated message or use a descriptive message; record the synchronization and revalidate affected work under DEC-002.

### Pull Request structure and traceability

- CP-020 — Open one focused PR per authorized activity or independently authorized work item, targeting main under DEC-002.
- CP-021 — Use an English Conventional Commit title that accurately represents the net change and intended squash title.
- CP-022 — Identify the related issue(s), activity, milestone and relevant decisions where applicable; use non-closing references by default.
- CP-023 — Describe purpose, scope, out-of-scope items, changes and consequential design decisions.
- CP-024 — Provide acceptance criteria and validation evidence, distinguishing passed, failed, not run and not applicable checks.
- CP-025 — Record tested revisions and environments for technical validation in accordance with BR-044 and BR-045; documentation-only PRs identify their documentary checks instead.
- CP-026 — Describe compatibility, configuration, migration, security, data-integrity and rollback implications where applicable; identify non-applicable items explicitly.
- CP-027 — Record remaining risks, limitations, dependencies and deferred work; include sanitized screenshots for relevant UI changes.
- CP-028 — Draft PRs may be used when explicitly authorized for early feedback; they do not represent readiness, approval or completion. The current STEP-005 retains its single final PR requirement.
- CP-029 — Introduce a reusable Markdown PR template after approval, with sections for scope, traceability, changes, validation, implications, remaining obligations and review checklist.
- CP-030 — Update the PR description when material changes or validation results change.

### Review, merge and closure

- CP-031 — Review the full PR diff against authorized scope, applicable decisions and acceptance criteria before requesting merge.
- CP-032 — Resolve material review findings and conflicts, repeat affected checks, and document remaining limitations before requesting final approval.
- CP-033 — Failed mandatory checks or unresolved material blockers prevent merge readiness; unavailable checks require explicit documented disposition and must not be represented as passed.
- CP-034 — The maintainer retains final merge authority; assistants must not merge under the current activity authorization.
- CP-035 — Use squash merging into main and review the resulting proposed commit title and body for meaningful traceability.
- CP-036 — Use non-closing issue references by default. Automatic closing keywords may be used only with explicit maintainer authorization after all applicable acceptance criteria are met and closure at merge is appropriate.
- CP-037 — After maintainer merge, verify the integrated revision, expected files, branch cleanup and issue disposition; do not infer completion from an open or approved PR.
- CP-038 — Preserve DEC-001 handover and DEC-002 cleanup obligations; detailed Definition of Done and release gates remain subject to STEP-005.5.

### AI-assisted contributions and enforcement

- CP-039 — AI-assisted changes shall follow the same commit, review, validation and security standards as human-authored changes.
- CP-040 — Disclose material AI assistance, consequential assumptions, limitations and unverified outcomes in the execution record or PR as applicable; do not fabricate authorship, approval or test evidence.
- CP-041 — Assistants shall stay within authorized scope, preserve unrelated work, and request approval before material scope changes or destructive actions.
- CP-042 — Human review remains mandatory before integration; AI review or generated code does not replace maintainer approval.
- CP-043 — Apply standards manually until enforcement is separately authorized and implemented; do not claim branch protection, required checks, signed commits or hooks are enforced without verification.
- CP-044 — Future automated commit linting, PR checks and related tooling are subject to CI/CD planning and separate implementation authorization; no new dependencies or settings changes are approved by this proposal.

Example commit: `feat(core): add plugin configuration` with optional body and `Refs: #3` footer. Example documentation checkpoint: `docs(governance): record branching strategy approval`. Example breaking header: `feat(ipam)!: change prefix workflow input` with a BREAKING CHANGE footer explaining migration. Examples are illustrative, not implementation claims.

Proposed PR template sections: Summary and scope; Related issues/activity/decisions/milestone; Changes; Acceptance criteria and validation (including revision/environment where relevant); Compatibility/security/data integrity/migration/rollback; Risks and remaining work; Review checklist (scope, tests, docs, changelog where applicable, no sensitive data, maintainer approval pending). Use explicit Not applicable or Not run with reason rather than false checkmarks.

No new governance policy formalized, template created, technical implementation, GitHub configuration changes, PR, tag or merge performed. RISK-001–007 remain Open; RISK-008 Resolved for tested scenarios only; IDEA-001 Deferred / Non-blocking. VM synchronization remains deferred. Global Execution Plan recovery and STEP-004A administrative reconciliation remain pending. Approval gate: present Option B and CP-001–044 for explicit disposition; do not formalize or start STEP-005.4 before approval and verified closure.


## Checkpoint 6 — DEC-003 approval and STEP-005.3 closure

Maintainer approval, 2026-12-07: Option B — Structured Standards, CP-001–044 in full, formalization and creation of the Pull Request template authorized. Preserve DEC-001 and DEC-002, publish and verify the checkpoint, reconcile AC-003 and close STEP-005.3; present results before STEP-005.4. No merge authorized. This is an English rendering of the approval supplied in the dedicated session.

- Canonical standards: docs/project/commit-pull-request-standards.md (4839209f0880b1ddba3d19ccaa7888fd9be5827d).
- Reusable template: .github/pull_request_template.md (1ad531808ec283d0f4542fc5a645e64ec9d9a28f).
- Decision register updated (111a809b156ef7412103a7f992d657b45bb3f884); DEC-001 and DEC-002 retained.
- AGENTS.md aligned (4fc73a5aebd3ee46ca60cdc3aec18867f1265d4a); CONTRIBUTING.md aligned (3c78ff8944c3d62508431aa611b45f9e975fff22).
- Read-back verification: all 44 canonical rule lines exactly match the approved proposal in sequence; seven template sections and eight unchecked review checklist items present; decision register and root documentation references verified. DEC-001 and DEC-002 canonical policy blob SHAs unchanged from Checkpoint 5.
- Template design implements the approved sections and adds explicit unchecked review items for required checks and material findings, without adding new policy. GitHub UI automatic template population has not been tested; file publication is verified, integration into main pending. No test PR created in accordance with the single final PR requirement.
- AC-003 satisfied; STEP-005.3 completed. AC-001 and AC-002 remain satisfied. Overall STEP-005 remains in progress.
- Documentary validation only. No technical plugin development, VM configuration, CI/CD implementation, repository settings changes, issues, PR creation, tag, release or merge. RISK-001–007 remain Open; RISK-008 Resolved for tested scenarios only; IDEA-001 Deferred / Non-blocking. VM synchronization remains deferred; no environment readiness inferred.
- Global Execution Plan recovery and STEP-004A post-merge reconciliation remain pending. Final cross-document reconciliation remains assigned to STEP-005.6–005.7.
- Next: STEP-005.4 — Versioning & Release Strategy, not started; present closure to maintainer first.


## Checkpoint 7 — STEP-005.4 authorization and DEC-004 proposal

The maintainer recognized STEP-005.3 closure and AC-003 satisfaction, authorized STEP-005.4 and requested DEC-004 for approval, incremental documentation and preservation of DEC-001–003. No releases, tags or merges authorized.

Continuity verification: 15 commits ahead, zero behind main at cf37ef3bc793791d0683c00aae0e946632a45e3b; zero open PRs; seven expected documentation files changed. Checkpoint 6 read back at blob 9d983346c7867f31692a09e7c9cbd59eb44fd37b. Reviewed DEC-001–003, ROADMAP.md, CHANGELOG.md, SECURITY.md and AGENTS.md. Existing roadmap, Semantic Versioning, changelog, tested compatibility and maintainer authority preserved.

## DEC-004 — Versioning & Release Strategy (proposal)

Status: Proposed; awaiting explicit maintainer approval. AC-004 remains pending.

Options: A — Simple Manual Releases (basic versioning and manual tags/releases); B — Controlled Incremental Releases (recommended: structured manual preparation, optional pre-releases, evidence and human approval); C — Fully Automated Releases (deferred pending separately authorized CI/CD and controls). All options retain established Semantic Versioning; no automation is authorized.

References: Semantic Versioning 2.0.0 (https://semver.org/), Python Packaging version specifiers (https://packaging.python.org/en/latest/specifications/version-specifiers/), existing Keep a Changelog convention (https://keepachangelog.com/en/1.1.0/).

### Semantic Versioning

- VR-001 — Adopt Semantic Versioning 2.0.0 as the product release versioning standard.
- VR-002 — Use MAJOR.MINOR.PATCH for final release versions.
- VR-003 — After 1.0.0, increment PATCH for backward-compatible bug fixes, MINOR for backward-compatible functionality or public API deprecations, and MAJOR for incompatible public API changes.
- VR-004 — Reset lower version components when incrementing a higher component according to Semantic Versioning.
- VR-005 — Use 0.x.x for initial development without claiming a stable public API.
- VR-006 — During 0.x.x development, prefer PATCH for compatible fixes and MINOR for new functionality or incompatible changes; document breaking changes explicitly.
- VR-007 — Preserve 0.1.0 as the planned first foundation release; do not treat it as already released.
- VR-008 — Declare the public compatibility contract before 1.0.0, including documented interfaces and supported user-facing behavior.
- VR-009 — Determine version increments from the actual integrated change set, not solely from commit types.
- VR-010 — Version changes, tags and publication require appropriate maintainer authorization under DEC-002 and DEC-003.

Preserve ROADMAP.md milestones v0.1.0 Plugin Foundation, v0.2.0 IPAM Documentation, v0.3.0 Interconnections and Advanced IPAM, v0.4.0 Customization, v0.5.0 Distribution and v1.0.0 Stable Release. Additional intermediate versions require approval; no dates or guaranteed release scope inferred.

### Development versions and pre-releases

- VR-011 — Development revisions may be installed and tested directly from authorized branches or exact commits without creating a release.
- VR-012 — Use the exact commit SHA to identify the tested development revision.
- VR-013 — Development, alpha, beta and release candidate stages are optional and shall be selected according to validation needs.
- VR-014 — Use Semantic Versioning pre-release labels for product versions and Git tags: alpha.N, beta.N and rc.N.
- VR-015 — Use PEP 440-compatible Python package versions, mapping alpha.N to aN, beta.N to bN and rc.N to rcN.
- VR-016 — If separately versioned development packages are needed, use PEP 440 development identifiers such as 0.2.0.dev1 and preserve exact source revision traceability.
- VR-017 — Clearly identify pre-releases as non-final and unsuitable for production by default.
- VR-018 — Do not reuse published pre-release identifiers for changed content.
- VR-019 — Revalidate the final release revision; candidate validation alone does not establish final release readiness.
- VR-020 — Do not require public pre-release publication for routine development or internal testing.

Examples: product/tag v0.2.0-alpha.1 -> package 0.2.0a1; beta.1 -> b1; rc.1 -> rc1; final v0.2.0 -> 0.2.0. Development packages may use 0.2.0.dev1; ordinary branch tests need only a traceable commit and valid package metadata. No exact version storage or generation implementation selected.

### Version metadata and changelog

- VR-021 — Maintain one authoritative version value or a deterministic derivation mechanism for package and plugin metadata; select the implementation during package foundation work.
- VR-022 — Verify consistency between package metadata, runtime plugin version, product version and release tag using the approved representation mapping.
- VR-023 — Keep unreleased changes in the Unreleased section of CHANGELOG.md using Keep a Changelog categories where applicable.
- VR-024 — Record noteworthy user-facing changes, fixes, security changes, deprecations and breaking changes; do not mechanically copy every commit.
- VR-025 — Prepare the dated release changelog entry in the authorized release preparation PR, distinguishing intended release metadata from actual publication and reconciling dates if publication changes.
- VR-026 — Keep release notes consistent with the changelog, approved scope, compatibility statement, installation and upgrade instructions.
- VR-027 — Add tag and comparison links only when the corresponding references exist; never imply an unpublished release is available.
- VR-028 — Do not change published release content or reuse its version to correct defects; prepare a new appropriately versioned release.

### Compatibility and upgrade policy

- VR-029 — Treat plugin versioning independently from NetBox and Python version numbers.
- VR-030 — Declare only supported NetBox, Python and deployment combinations backed by recorded validation evidence.
- VR-031 — Maintain a compatibility matrix for released versions, identifying exact tested runtime versions, plugin revision, installation method and results.
- VR-032 — Do not infer support for an untested runtime or deployment method from successful testing elsewhere.
- VR-033 — Align dependency and runtime compatibility declarations with validated support and target NetBox plugin APIs.
- VR-034 — Document breaking changes, removed support, deprecations, configuration changes and migration requirements before release.
- VR-035 — Validate applicable installation, upgrade, removal and rollback procedures in authorized non-production environments; disclose irreversible migrations and recovery requirements.
- VR-036 — Do not promise support for particular versions or environments before validation and maintainer approval.

### Tags and release lifecycle

- VR-037 — Use annotated Git tags named vMAJOR.MINOR.PATCH, with approved Semantic Versioning pre-release suffixes when applicable.
- VR-038 — Prepare releases through a focused reviewed PR under DEC-001–003; use a temporary release branch when justified.
- VR-039 — After maintainer merge, verify the integrated release revision and applicable validation evidence before requesting tagging or publication approval.
- VR-040 — Tag only the exact approved integrated commit; do not tag an unmerged working branch under the normal release process.
- VR-041 — Treat merge approval, tag creation, release publication, distribution and repository visibility as distinct authorized actions.
- VR-042 — Do not move or overwrite published tags or replace published release artifacts silently.
- VR-043 — For GitHub Releases, use the matching tag, accurate release notes and pre-release designation where applicable; publish only after explicit maintainer approval.
- VR-044 — Record the published tag, commit SHA, release URL, artifacts where applicable, validation and approval evidence; verify publication before marking release work complete.
- VR-045 — Release gates and detailed Definition of Done remain subject to STEP-005.5; neither an approved PR nor a candidate implies release readiness.

### Maintenance and security

- VR-046 — Initially prioritize fixes on the current development line and latest supported release; no parallel maintenance or long-term support commitment is implied.
- VR-047 — Use scoped hotfix branches under DEC-002 and apply normal review, validation and release approval requirements.
- VR-048 — If an older release needs an independent fix, obtain maintainer approval for a maintenance strategy before branching from its release tag; reconcile applicable fixes into the current development line through reviewed PRs.
- VR-049 — Document supported-version policy in SECURITY.md when evidence and maintenance capacity justify it; no fixed support duration or remediation SLA is assumed.
- VR-050 — Handle vulnerabilities privately under SECURITY.md and establish the dedicated reporting channel before public distribution; preserve RISK-007 until resolved.
- VR-051 — Do not defer relevant security or data-integrity controls until 1.0.0; assess release-blocking defects under the applicable release gates.

### Distribution and automation

- VR-052 — Preserve native NetBox installation as the initial deployment target.
- VR-053 — Preserve NetBox Docker support and package distribution evaluation for the planned v0.5.0 milestone; use the same Python package where validated.
- VR-054 — Build distributable artifacts from the approved release revision, verify their version, contents, integrity and applicable installation behavior before distribution.
- VR-055 — PyPI publication, public repository visibility and external distribution require separate explicit maintainer approval; do not infer package name availability or publication readiness.
- VR-056 — Future automated versioning, build, tagging and publishing workflows require separately authorized CI/CD planning and implementation; preserve human release approval.
- VR-057 — Do not embed credentials or confidential data in artifacts, release notes, logs or metadata; use least-privilege publishing credentials when distribution is authorized.

Conceptual release flow: approved scope -> implementation and validation -> release preparation PR -> maintainer squash merge -> integrated revision verification -> explicit authorization to tag -> explicit authorization to publish -> publication verification and closure. An approved tag alone does not authorize distribution. Optional pre-releases follow the same applicable controls. Detailed gate criteria remain deferred to STEP-005.5. No release, tag, merge, metadata implementation, CI/CD implementation or GitHub settings change performed. No new governance policy formalized. RISK-001–007 remain Open; RISK-008 Resolved for tested scenarios only; IDEA-001 Deferred / Non-blocking. VM synchronization remains deferred. Global Execution Plan recovery and STEP-004A administrative reconciliation remain pending. Approval gate: present Option B and VR-001–057 for explicit disposition; do not formalize or start STEP-005.5 before approval and verified closure.


## Checkpoint 8 — DEC-004 approval and STEP-005.4 closure

Maintainer approval, 2026-12-07: Option B — Controlled Incremental Releases, VR-001–057 in full. Formalization authorized; preserve DEC-001–003, publish and verify checkpoint, reconcile AC-004 and close STEP-005.4. Present results before STEP-005.5. No release publication, tag creation or merge authorized. This is an English rendering of approval supplied in the dedicated session.

- Canonical strategy: docs/project/versioning-release-strategy.md (b988dd76a59c45ff79c93d2b1a0c763d0323ac91).
- Decision register (ca8fabfa9eb1b0e3dcb4cb4554d31f61d7eae3b7), AGENTS.md (66fc0e1b3ba671a2cb687a0a4064dfa61ceed8e4), CONTRIBUTING.md (be956d3c6d5c3ebae5edc8777ad33ebffc97bcca), ROADMAP.md (26e5d517cc4b4e0c40d7f23e8f4336ab6c34a294), CHANGELOG.md (678674c6f8d5ed46fc53b70fb77918514c18bf7c), SECURITY.md (93929d0f400ce64ec58cf80dc80f5faf04478a38) aligned.
- Read-back verification: all 57 canonical rule lines match approved proposal exactly and in sequence; decision register and five root document references verified; DEC-001–003 canonical policy blob SHAs unchanged from Checkpoint 7. Existing six roadmap milestones, Unreleased section, absence of installable release and absence of formally supported versions retained.
- Documentation architecture: dedicated canonical policy with links from related documents; no new policy beyond approved rules. Version metadata implementation, compatibility testing, package distribution and release automation remain deferred to authorized activities. No release changelog entry, new version or supported combination declared.
- AC-004 satisfied; STEP-005.4 completed. AC-001–003 remain satisfied. Overall STEP-005 remains in progress.
- Documentary validation only. No plugin development, VM configuration, CI/CD implementation, repository settings changes, issues, PR creation, tag, release or merge. RISK-001–007 remain Open; RISK-008 Resolved for tested scenarios only; IDEA-001 Deferred / Non-blocking. VM synchronization remains deferred.
- Global Execution Plan recovery and STEP-004A post-merge reconciliation remain pending. Final cross-document reconciliation remains assigned to STEP-005.6–005.7.
- Next: STEP-005.5 — Release Gates & Definition of Done, not started; present closure to maintainer first.


## Checkpoint 9 — STEP-005.5 authorization and DEC-005 proposal

The maintainer recognized STEP-005.4 closure and AC-004 satisfaction, authorized STEP-005.5, requested DEC-005 for approval and incremental documentation, and required preservation of DEC-001–004. No release publication, tag creation, CI/CD implementation or merge authorized.

Continuity verification: 24 commits ahead, zero behind main at cf37ef3bc793791d0683c00aae0e946632a45e3b; zero open PRs; eleven expected documentation files changed. Checkpoint 8 read back at blob 99e9ae239d376763dc644492f52a18f5cb72cf08. Reviewed DEC-001–004, project management guide, risks, AGENTS.md, ROADMAP.md and SECURITY.md.

## DEC-005 — Release Gates & Definition of Done (proposal)

Status: Proposed; awaiting explicit maintainer approval. AC-005 and AC-006 remain pending.

Options: A — Single generic completion checklist (simple but conflates merge, completion and release); B — Layered evidence-based gates (recommended: proportionate checks, explicit readiness and post-action verification); C — Fully automated enforcement (premature before separately authorized CI/CD). Option B is a manual governance standard, not an implementation of automated enforcement.

### Definition of Ready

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

### Merge Readiness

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

### Applicable technical validation profile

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

### Definition of Done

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

### Release gates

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

### Evidence and gate disposition

- GAT-001 — Record each applicable criterion using stable identifiers, status, evidence or reason, tested revision where relevant and responsible reviewer or approver where applicable.
- GAT-002 — Use Pass, Fail, Not run, Not applicable and Pending as check statuses; distinguish explicitly approved non-blocking deferral from a passed check.
- GAT-003 — Mark Not applicable only with a scope-based reason; inability to execute an applicable check is Not run, not Not applicable.
- GAT-004 — A gate passes only when mandatory applicable criteria are satisfied and remaining non-blocking obligations are explicitly dispositioned; otherwise report Pending or Blocked.
- GAT-005 — Any permitted non-blocking deferral requires documented rationale, risk, owner, follow-up trigger or activity and maintainer approval; it cannot waive mandatory security, data-integrity, compatibility-evidence or human-authorization requirements.
- GAT-006 — Do not change acceptance criteria, risk classification or gate applicability merely to obtain a passing result; material changes require explicit approval and traceability.
- GAT-007 — Preserve historical evidence and distinguish actual execution, maintainer-supplied evidence, documentary verification and unverified assumptions.
- GAT-008 — Reassess affected gates after material changes, failed checks or changed environments; do not reuse stale approval as proof of readiness.
- GAT-009 — Apply gates manually until separately authorized automation exists; GitHub workflow status or issue closure alone is not evidence that a gate passed.

Gate mapping: Backlog -> Ready (RDY prerequisites) -> In Progress (authorized execution and initialization) -> In Review / Testing (iterative MRG and TST checks) -> maintainer merge -> Done (DOD verification). Release readiness is separate: approved scope and completed prerequisite work -> RLG-001–011 pre-tag assessment -> RLG-012 tag authorization and verification -> RLG-013 publication authorization and action -> RLG-014 where external distribution applies -> RLG-015–016 post-action disposition. Gate criteria that occur after an action are not prerequisites for that same action. No new Project statuses or settings proposed. RDY-007 is an execution-start condition, not a requirement to create a branch before a backlog item can be classified Ready.

Illustrative profiles: governance-only work uses TST-011 and records runtime checks as Not applicable; v0.1.0 foundation requires applicable installation, activation, navigation, permission, compatibility and CI evidence in its approved scope, not unimplemented IPAM tests; future multi-object IPAM workflows require TST-005–007 from first relevant implementation. Issue #9 preparation scope does not authorize publication. Final detailed release gate evaluation is not performed in this governance step.

No policy formalized, template changed, technical implementation, VM configuration, CI/CD, GitHub settings change, PR, tag, release or merge performed. RISK-001–007 remain Open; RISK-008 Resolved for tested scenarios only; IDEA-001 Deferred / Non-blocking. VM synchronization remains deferred. Global Execution Plan recovery and STEP-004A administrative reconciliation remain pending. Approval gate: present Option B and all 73 proposed criteria (RDY-001–010, MRG-001–012, TST-001–012, DOD-001–014, RLG-001–016, GAT-001–009) for explicit disposition; do not formalize or start STEP-005.6 before approval and verified closure.


## Checkpoint 10 — DEC-005 approval and STEP-005.5 closure

Maintainer approval, 2026-12-07: Option B — Layered Evidence-Based Gates, RDY-001–010, MRG-001–012, TST-001–012, DOD-001–014, RLG-001–016 and GAT-001–009 in full. Formalization authorized; preserve DEC-001–004, publish and verify checkpoint, reconcile AC-005 and AC-006 and close STEP-005.5. Present results before STEP-005.6. No release publication, tag creation, CI/CD implementation or merge authorized. This is an English rendering of approval supplied in the dedicated session.

- Canonical policy: docs/project/release-gates-definition-of-done.md (f15c0a35e4c85fcf92fe0267349f42e64640bd30).
- Decision register (c3680c182916198020cd27a200b9d37325e92570), project management guide (d3ff3c3628bef91af3e2c131361921b2ee9fe3b0), AGENTS.md (8c50b16273768fc9f4bc5e232b091c31ec66509b), CONTRIBUTING.md (d721d875a84b5bbf29540b3a4ca6fae29697f3dd), ROADMAP.md (83a338bf7d226b0ac57aad847355c37ee75d13d5), PR template (60be9f906cb36bbccd8f51c9390d043a9bfb841d) aligned.
- Read-back verification: all 73 canonical rule lines exactly match the approved proposal in sequence; decision register, related references, replacement of provisional DoD and preservation of eight unchecked template review items verified. DEC-001–004 canonical policy blob SHAs unchanged from Checkpoint 9.
- Documentation architecture: dedicated canonical policy, related references and two explanatory PR template comments applying existing approved criteria; no new policy. No changes to Project statuses or workflows. The readiness example and test applicability matrix are illustrative, not technical evidence.
- AC-005 and AC-006 satisfied by approval and documentary formalization; STEP-005.5 completed. AC-001–004 remain satisfied. Overall STEP-005 remains in progress.
- Documentary validation only. No plugin development, VM configuration, CI/CD implementation, repository settings changes, issues, PR creation, tag, release or merge. RISK-001–007 remain Open; RISK-008 Resolved for tested scenarios only; IDEA-001 Deferred / Non-blocking. VM synchronization remains deferred. No actual release gate or technical readiness is asserted.
- Global Execution Plan recovery and STEP-004A post-merge reconciliation remain pending. Final cross-document reconciliation remains assigned to STEP-005.6–005.7.
- Next: STEP-005.6 — Governance Documentation, not started; present closure to maintainer first.


## Checkpoint 11 — STEP-005.6 initialization (2026-12-09)

Maintainer recognized STEP-005.5 and AC-005–006, authorized GOV-001–010, recovery of the approved Global Execution Plan without invention, STEP-004A reconciliation, incremental checkpoints and preservation of DEC-001–005 and all obligations. Material changes require approval. No final PR, release, tag, CI/CD or merge authorized.

Baseline verified: HEAD 959ce3ae813449cee5cecd9af7d98b68179d85e8, main cf37ef3bc793791d0683c00aae0e946632a45e3b, 33 ahead / 0 behind, 13 changed files. PR #13 independently confirmed merged at 2026-12-07 15:01:22 UTC. Initial inspection confirms stale current-state statements in project-control, execution-tracker and administrative-reconciliation. Preserve historical checkpoints.

Plan: GOV-001 inventory; GOV-002 DEC integrity; GOV-003 consistency; GOV-004 predecessor reconciliation; GOV-005 approved Global Execution Plan recovery; GOV-006 tracker/control; GOV-007 risks and deferred obligations; GOV-008 references/navigation; GOV-009 changelog/status; GOV-010 checkpoint validation. Partial conversational recovery establishes PHASE-01–07 names and planned versions, historical PHASE-01 5/7 completed and other phases pending, but not yet the complete original activity identifiers or wording. Do not invent missing information or represent a partial recovery as complete. No new governance decision proposed.


## Checkpoint 12 — GOV-001–002 inventory and integrity

Recursive Git tree at a807a5062177e9170f6189586622639dfd4fb94a returned truncated=false: 22 tracked files (20 Markdown, LICENSE and .gitignore); four directories (.github, docs, docs/execution, docs/project). Inventory: root AGENTS, CHANGELOG, CONTRIBUTING, README, ROADMAP, SECURITY; .github/pull_request_template.md; docs/execution administrative-reconciliation, project-management, repository-release-strategy; docs/project branching-strategy, commit-pull-request-standards, decisions, execution-tracker, future-ideas, project-control, project-management, release-gates-definition-of-done, risks, versioning-release-strategy, working-protocol. Correction: the enumerated inventory comprises 23 tracked files, 21 Markdown and two non-Markdown files (counted from explicit entries); the tree is authoritative. No code or CI workflow files in this tree.

DEC-001: 12 numbered rules, unchanged blob 23455a9b427f5fae2e0f27836bcf4534aa433231. DEC-002: 46 exact approved rule lines, blob 82fa1e4355e9c55dc9d12b99584001426e89b82c. DEC-003: 44 exact lines, blob fa27d60e70be852d69950b91bbe07a59933a5670. DEC-004: 57 exact lines, blob a21044abf7e66b251e6d5602d418006565ec8403. DEC-005: 73 exact lines, blob 08a138e4c573544c4c2668a0f9e01ec1e9fc4828. Total 232 rules; no differences in canonical policies compared with approved checkpoints. Exact rule comparisons use the historical proposals (revised BR-035–046) and DEC-001 existing integrated blob. GOV-001 inventory and GOV-002 integrity completed. Full cross-document link review follows. Initial all-file read in one call exceeded connector orchestration limit; batched reads used instead. No historical identifiers invented.


## Checkpoint 13 — GOV-004–009 administrative consolidation (2026-12-09)

- STEP-004A post-merge record reconciled (18654d69a5389ee3636dde84b3456eaf19ef318e). AR-010–011 current statuses updated; historical checkpoints preserved. PR #13 merged 2026-12-07 15:01:22 UTC, cf37ef3bc793791d0683c00aae0e946632a45e3b. Handover acceptance at PC-CHECKPOINT-004 is historical Project Control evidence, not independent retrieval of full handover text.
- Global Execution Plan partial recovery published (6d98bc0423a484df437cd7a20f7759fce85ad0a6): seven phase identifiers and titles, six planned versions, historical phase status; original activity table unavailable after two targeted recovery attempts. GOV-005 Partial; request authoritative original or explicit maintainer disposition. No invented activity IDs.
- Project Control (b79e6b19a6248644828fd1ee0e7064c73519de26) and Execution Tracker (d804822ebd89a0d80b3b97dd2c74c766e7d03cb6) reconciled; STEP-004A Completed, STEP-005 In progress. Historical issue dependencies retained; no new board inspection implied. NetBox test instances distinguished from development workstations.
- Root README navigation (f7bebf5bead7002cd79247d0ed8be71ca5495be5), Unreleased changelog (9c201304a49a2f7847e5e073e3c8f5cb2de669fc), documentation index (26ef48c6573677161ea9c7d0a54910db50a22da0). No version or release created.
- GOV-004 and GOV-006–009 changes published; read-back and link verification follow. GOV-003 cross-document review remains in progress. Existing risk and future idea registers unchanged. No material policy change authorized or made.


## Checkpoint 14 — GOV-010 validation and partial disposition (2026-12-09)

At Checkpoint 13 c9b4785ae7d914e9de358fc28e23d3400c53472d, recursive tree is complete: 25 tracked files, 23 Markdown, LICENSE and .gitignore. All 23 Markdown blobs read at that exact revision in two batches and matched tree SHA; 87 relative Markdown link occurrences checked against tree paths, zero missing targets (file paths only; external URLs and anchors not tested). Risk and idea register blobs unchanged (549f6eda7f992905cc4326a332646ed6f9099949 and 971e8cdcc621d714d97ad539064d0222cd8144cd). DEC-001–005 integrity verified at Checkpoint 12; final tree comparison required at publication.

GOV-001 Complete (inventory); GOV-002 Complete (232 approved rules preserved); GOV-003 Complete within recovered scope (canonical policy comparison and related references, current versus historical state reconciled; original plan gap remains GOV-005); GOV-004 Complete (PR #13 and predecessor closure); GOV-005 Partial (seven recovered phases, original activity table missing); GOV-006 Complete within recovered scope (tracker and control reconciled); GOV-007 Complete (risks, limitations, dependencies and deferred ideas preserved); GOV-008 Complete for relative file links (87 occurrences, zero missing); GOV-009 Complete (Unreleased and current project status); GOV-010 Partial checkpoint published, pending final read-back and disposition of GOV-005. AC-007 satisfied in documentary scope. AC-008 preservation verified at this checkpoint, final acceptance reconciliation remains STEP-005.7. AC-009–011 pending. No new material policy change made. Do not start STEP-005.7 or create PR without maintainer disposition of GOV-005 and authorization. No release, tag, CI/CD, merge, issue, VM or repository settings changes performed.

Outstanding: obtain authoritative original Global Execution Plan from 00 — Project Control or explicit maintainer disposition of partial recovery; reconcile and validate before closing STEP-005.6. Historical phase count is not current progress. No full plan recovery claimed.


## Checkpoint 15 — GOV-005 recovery and GOV-010 closure (2026-12-09)

The maintainer supplied Global-Execution-Plan-Historical-Recovery(1).md from 00 — Project Control. Its complete retrieved text (sections 1–10, 373 rendered lines) is preserved in docs/project/global-execution-plan.md, followed by a separate integration note. The earlier partial recovery remains in Git history. Source provenance distinguishes original labels, translations, summaries and reconstructions; no verbatim standalone historical plan or fresh repository verification is claimed by the source.

Recovery resolves all seven phase identifiers and fourteen originally defined top-level STEP identifiers (STEP-001–013 plus STEP-004A), eight STEP-005 substeps, eleven acceptance criteria, PC-001–014 historical dispositions and the first-release dependency sequence. PHASE-03–07 activity-level identifiers were intentionally not assigned in the original plan; exhaustive acceptance checklists for other activities were not defined there. These are original scope boundaries, not outstanding missing recovery. STEP-006 planning precedes STEP-007–010; its later CI implementation (issue #7, prerequisites #2–#5) is not a new numbered STEP. PC-013 and PC-014 remain deferred. Historical 5/7 phase progress is distinguished from current tracker state; STEP-005 remains in progress.

Publication: plan 0f2d5558700e4ec0f3f1e9abec72b8f4bf7e81a1; Project Control dc4db06e1c50691d88f5c3652e1f86fcf3c49a39; tracker 8c9d5c0711578d39cca277c6cd985faa5c4e2149; index 2e82ea5bf396e3723114e308020493ce46b34566; changelog 0713727aed0dab974d706f682b6d0c7c727d0f3b. Read-back verifies exact retrieved source text, all 11 AC wordings, all eight substep titles, fourteen tracker identifiers, deferred obligations and updated references. No material changes to approved decisions or new activity authorization.

GOV-005 Complete within originally approved plan scope; GOV-001–009 Complete; GOV-010 closure subject to final checkpoint read-back and link/integrity verification. STEP-005.6 completed in documentary scope upon verified checkpoint. AC-007 remains satisfied; AC-008 pre-validated, AC-009–011 pending final STEP-005.7–005.8 validation and integration. Preserve all prior risks and limitations. No PR, tag, release, CI/CD implementation or merge. STEP-005.7 not started.


## Checkpoint 16 — STEP-005.7 initialization (2026-12-09)

Maintainer recognized STEP-005.6 closure, approved recovery and AC-007, authorized VAL-001–010 and one final PR only after satisfactory validation. Preserve DEC-001–005, present material findings for approval, reconcile AC-001–009, apply DEC-005 pre-merge gates. No merge, tags, releases or CI/CD implementation authorized. Baseline: Checkpoint 15 0475d530a97c99178c0dba202330d133c1f91c0b; main cf37ef3bc793791d0683c00aae0e946632a45e3b; 50 ahead, zero behind, 19 changed documentation files; no open PRs. Plan: VAL-001 repository; VAL-002 full scope; VAL-003 policy integrity; VAL-004 plan; VAL-005 obligations; VAL-006 checkpoints; VAL-007 AC reconciliation; VAL-008 PR compliance; VAL-009 pre-merge gates; VAL-010 PR creation and verification. Human approval and post-merge criteria remain separate.


## Checkpoint 17 — Final documentary validation and PR submission assessment (2026-12-09)

VAL-001 Pass: main cf37ef3bc793791d0683c00aae0e946632a45e3b unchanged, authorized branch verified, zero open PRs, zero behind. VAL-002 Pass: complete tree and compare at 3d840c4aafc1aba8c6fc9009a1a1b98920820e7d; 25 tracked files, 19 changed Markdown files, eight added and eleven modified, no deletions or technical files. All 25 blobs read in two batches and matched tree SHAs; full changed-file patches retrieved and documentary changes reviewed. 86 relative Markdown file-link occurrences checked, zero missing targets; external URLs and anchors not tested. No obvious private-key or GitHub token patterns detected in the read text; this is a limited manual/programmatic documentary review, not a comprehensive secret scanner or proof of ownership. No unauthorized proprietary code or production data observed. Two non-material stale current-state references corrected: root README recovery wording (9091c0e7dec1194ab6925154e12f629673482ca3), tracker STEP-005.7 status (5b5895e9d6fe977512df276b71da7789a89c8259); both read back. Historical pending statements in execution checkpoints remain intact.

VAL-003 Pass: DEC-001 canonical blob unchanged from main, 12 rules; DEC-002–005 exact approved rule lines compared against historical proposals, 46/44/57/73 respectively, total 232; no material changes. VAL-004 Pass: recovered plan exact retrieved source retained with integration note; seven phases, fourteen top-level STEPs, eight substeps and eleven acceptance criteria; intentional future scope gaps retained. VAL-005 Pass: risks and future ideas unchanged from main; eight open foundation issues #2–9 freshly retrieved, dependency statements match tracker. Board status and full milestone configuration remain historical maintainer evidence, not fresh API verification. RISK-001–007 open; RISK-008 resolved for six tested scenarios only; IDEA-001 deferred, non-blocking. PC-013/014 remain deferred, environment readiness not inferred. Maintainer owns follow-up authorization; technical environment validation before reliance, IDEA-001 separately authorized future evaluation, branch protection and vulnerability reporting before public distribution, other existing risk treatments remain as recorded. No new deferral of a mandatory applicable check.

VAL-006 Pass: compare includes 51 commits through Checkpoint 16, exact linear parent chain from main, initial commit 0dc21fe523866dd33dbaa8a5e036aa1770a38c9d, all docs Conventional Commit headers, all 16 checkpoint headings present; two subsequent corrective commits read back. Historical evidence and partial recovery retained. VAL-007 Pass: AC-001–007 reconfirmed, AC-008–009 satisfied in documentary scope; AC-010/011 remain pending maintainer merge and post-merge verification/handover. VAL-008 PR preparation: seven template sections and eight review items preserved; English Conventional Commit title, STEP/DEC traceability, no automatic closing keywords; final submission verification pending. VAL-009 documentary assessment below; VAL-010 pending PR creation and verification. AI assistance materially contributed to proposal drafting, documentation, repository operations and documentary validation; no human final review claimed.

| Criterion | Status before PR creation | Evidence / reason |
|---|---|---|
| MRG-001 | Pending | Scope reviewed; verify actual PR base/head after creation. |
| MRG-002 | Pass | AC-001–009 evidenced; AC-010–011 action-dependent. |
| MRG-003 | Pass | DEC-001–005 integrity and scope reviewed; no unresolved material finding identified. |
| MRG-004 | Pass | Documentary checks recorded; recheck final publication. |
| MRG-005 | Pass | TST-011/012 applicable; no runtime changes. |
| MRG-006 | Pass | Documents and Unreleased reconciled; no runtime configuration, migration or compatibility changes; rollback through reviewed revert PR if required. |
| MRG-007 | Pass | Documentary content review and limited credential-pattern check; no sensitive or unauthorized material identified; no exhaustive secret scan claimed. |
| MRG-008 | Pass | No upstream divergence; two documentary corrections read back; recheck final HEAD. |
| MRG-009 | Pass | Existing risks, limitations and approved deferred obligations preserved; no failed applicable mandatory documentary check. |
| MRG-010 | Pending | Submit and verify the single final PR using DEC-003. |
| MRG-011 | Pending | Maintainer final review and approval required for exact PR revision. |
| MRG-012 | Pending | Maintainer squash merge only; not authorized for assistant. |

TST-001–010 Not applicable to runtime testing for this documentation-only activity (no code, package, configuration, migration, UI or test environment changes); TST-011 Pass (documentary review), TST-012 Pass (manual checks). No CI execution required for this scope; no CI infrastructure or automated enforcement claimed. RLG-001–016 Not applicable to this governance PR: no release preparation/publication or distribution. DOD final closure remains pending actual merge, verification and handover. GAT-001–009 applied through traceable statuses and evidence, no waiver of required controls; maintainer approval and merge remain Pending, so overall merge readiness is Pending, not Pass. Documentary validation supports submitting PR for review, not merging. No material decision requiring separate approval identified. Final PR approval must be obtained from maintainer; no merge or release authorization inferred.


## Checkpoint 18 — VAL-010 PR submission and STEP-005.7 closure (2026-12-09)

PR #14 (https://github.com/Zidrenn/netbox-docflow/pull/14), title docs: formalize repository and release governance, created at 2026-12-09T11:53:43Z. Open, non-draft, unmerged; head 9441cd066f1b2cd566744767b9f614be0267186d, base main cf37ef3bc793791d0683c00aae0e946632a45e3b, 19 changed files. Independent read confirmed mergeable=true, mergeable_state=clean at that revision (not approval). PR body follows seven sections and eight checklist items; maintainer approval unchecked. VAL-001–010 completed in authorized documentary and submission scope; MRG-001 and MRG-010 satisfied by verified PR creation, MRG-011 and MRG-012 remain Pending. This administrative checkpoint records submission; final head and PR metadata must be reverified after publication before requesting human review. AC-001–009 satisfied; AC-010 remains partially fulfilled and AC-011 pending. STEP-005 remains in progress. No merge, tag, release, CI/CD implementation or new decision authorized or performed. Next: maintainer review and squash merge, then separately authorized STEP-005.8 verification and handover.

## Post-merge reconciliation — STEP-006.2 (2026-12-09)

PR #14 merged by maintainer; direct GitHub evidence: merge 32843c319e79fce6c0553af58fde068822e0a22b, final head 78dfef517ab7cc4ce83910abd806545d8261833f, 56 commits, 19 changed files; initial STEP-006 main tree 25 tracked files, predecessor branch absent, no open PRs. Accepted Session Handover supplied by Project Control confirms 19/19 changed files integrated, 25/25 tracked files verified, zero discrepancies, AC-001–011 satisfied and handover accepted. AC-010–011 satisfied; STEP-005 completed. Prior checkpoints preserved as historical records. DEC-002–005 integrated; no normative changes. See STEP-006 execution record for ongoing governance work.
