# Branching Strategy

Decision: DEC-002 — Option B (GitHub Flow).
Status: Approved by maintainer on 2026-12-07; integrated into main through PR #14 (32843c319e79fce6c0553af58fde068822e0a22b).
Governing protocol: [DEC-001](working-protocol.md).

GitHub Flow uses one permanent integration branch and temporary task branches. Integrated main does not imply a published release. Git Flow may be reconsidered through a future explicit governance decision if project needs justify it; no migration is approved.


## Branch architecture

- BR-001 — `main` shall be the permanent integration branch.
- BR-002 — Direct commits to `main` are prohibited.
- BR-003 — Every authorized activity shall use a dedicated working branch created from an up-to-date `main`.
- BR-004 — Permanent `develop`, `staging` and environment-specific branches shall not be introduced by default.
- BR-005 — All integration into `main` shall occur through reviewed Pull Requests using squash merging.
- BR-006 — The maintainer retains final merge authority.

## Branch naming convention

- BR-007 — `feature/`: New functionality.
- BR-008 — `fix/`: Defect correction.
- BR-009 — `docs/`: Documentation and governance.
- BR-010 — `chore/`: Maintenance and infrastructure.
- BR-011 — `hotfix/`: Urgent defect correction.
- BR-012 — `release/`: Release candidate preparation.
- BR-013 — Branch names shall use descriptive English names in lowercase kebab-case.
- BR-014 — Include the related issue number in the branch name when applicable. Governance activities without an issue may use their descriptive activity name.
- BR-015 — Branch names shall not contain confidential information, credentials or organization-specific sensitive identifiers.

## Branch lifecycle

- BR-016 — Inspect existing branches and Pull Requests before starting work.
- BR-017 — Initialize the execution record before technical implementation.
- BR-018 — Publish meaningful incremental checkpoints throughout the activity.
- BR-019 — Resume interrupted work using the existing branch and latest verified checkpoint.
- BR-020 — Keep each branch focused on its authorized activity.
- BR-021 — Branches may remain open for the duration of a governed activity; no arbitrary time limit is imposed.
- BR-022 — Do not delete a working branch before its work is merged or explicitly dispositioned by the maintainer.
- BR-023 — Verify integration and branch cleanup after maintainer merge.

## Synchronization and conflict management

- BR-024 — Check the working branch against `main` when resuming work and before submitting a Pull Request.
- BR-025 — Integrate relevant upstream changes into the working branch before final validation. Prefer a non-history-rewriting merge when synchronization is required.
- BR-026 — Resolve conflicts only after inspecting both versions and preserving approved or unrelated work.
- BR-027 — Escalate conflicts affecting approved requirements, security, architecture or governance to the maintainer.
- BR-028 — Force pushes, published history rewriting and destructive resets are prohibited without explicit maintainer authorization.
- BR-029 — Do not rewrite or revert another contributor's work without authorization.
- BR-030 — Repeat affected validation after conflict resolution or upstream synchronization.

## Hotfix and release branches

- BR-031 — Hotfix branches shall address urgent, explicitly scoped corrections without bypassing review or validation.
- BR-032 — Release branches are temporary and intended exclusively for release preparation and authorized stabilization.
- BR-033 — Do not introduce permanent maintenance branches unless a supported-version policy requires them and the maintainer approves them.
- BR-034 — Creating or merging a release branch does not authorize tagging or release publication.

## Development workstations and NetBox test instances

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

## Interpretation and examples

Version dots are permitted in release branch names (e.g. `release/v0.1.0`). Example task branch: `feature/issue-3-plugin-config`. The number of test instances does not determine the branching model. Development workstations author and publish changes; authorized NetBox test instances consume published revisions, install or update and validate the plugin. No specific VM configuration, access, installation method or supported runtime combination is assumed. Older-version maintenance details remain subject to STEP-005.4. No automatic release or merge authority is granted.

Approval provenance and historical proposals: [execution record](../execution/repository-release-strategy.md).

## Incremental feature delivery (2026-12-16)

Use short-lived, issue-specific branches and focused pull requests.
Separate independently reviewable functional increments.
Prefer frequent integration over long-lived feature branches.
Do not retrospectively split existing historical branches.
All existing merge gates remain applicable.
