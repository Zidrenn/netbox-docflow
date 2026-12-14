# AGENTS.md

## Project purpose

NetBox DocFlow is an independent MIT-licensed NetBox plugin for simplifying, centralizing, and automating network documentation workflows. Start small and evolve incrementally. Native NetBox installation is the initial target; Docker and package distribution follow after validation.

## Collaboration and Git

- Use English for source code, repository documentation, commits, issues, and pull requests.
- Never commit directly to main. Use a task-specific branch under the approved [branching strategy (DEC-002)](docs/project/branching-strategy.md).
- Follow the approved [commit and Pull Request standards (DEC-003)](docs/project/commit-pull-request-standards.md), including Conventional Commits, focused changes, evidence and traceability.
- Open pull requests using the [Pull Request template](.github/pull_request_template.md), describing scope, validation, risks, and remaining work. Use non-closing issue references by default.
- Do not merge pull requests, publish releases, change repository settings, or make the repository public without explicit maintainer authorization.
- Branch protection is currently not enforced; respect these rules regardless.
- Inspect existing files before changing them. Preserve unrelated work and do not overwrite or revert changes without authorization.

- Distinguish development workstations from NetBox test instances. Follow DEC-002 for publishing, selecting and recording tested revisions; never assume environment readiness.

## Architecture and compatibility

- Keep the plugin separate from NetBox core. Do not patch core files.
- Prefer native NetBox models, forms, permissions, validation, and UI components.
- Organize functionality into cohesive modules as complexity grows; avoid premature abstractions.
- Separate presentation, validation, planning, and persistence where appropriate.
- Avoid hardcoded organization-specific names, object IDs, custom fields, or policies. Make such conventions configurable.
- Verify APIs against the targeted NetBox version. Declare only tested compatibility; do not assume support for other NetBox or Python versions.
- Keep the package installable independently of a particular deployment method.

## Security and data integrity

- Enforce authentication and relevant object-level permissions on the server, including auxiliary endpoints.
- Validate user input on the server regardless of client-side validation.
- For multi-object write workflows, provide dry-run planning and explicit confirmation; revalidate before writing and use atomic transactions where appropriate.
- Reuse existing objects without silently modifying them. Respect native uniqueness rules and assess concurrent write risks.
- Never commit secrets, private keys, production data, internal documentation, or proprietary code without authorization.
- Treat historical implementation documents as functional references, not verified current source code. Do not import employer-owned code without permission.

## Quality and testing

- Apply the approved [release gates and Definition of Done (DEC-005)](docs/project/release-gates-definition-of-done.md), including scope-proportionate validation, evidence and explicit disposition of deferred obligations. Failed mandatory checks and unresolved material blockers prevent readiness.

- Add regression tests for bug fixes and tests for new behavior as infrastructure becomes available.
- Cover successful operations, invalid inputs, permission restrictions, dry-run side effects, rollback, and relevant concurrency risks.
- Run applicable checks before proposing a merge, including NetBox system checks and targeted tests when the environment supports them.
- Clearly distinguish implemented behavior, tests actually executed, and unverified assumptions. Never claim tests passed if they were not run.
- Update user and developer documentation when behavior or configuration changes.

- Follow the [CI/CD Planning Strategy](docs/project/ci-cd-strategy.md) for approved test, quality, security and workflow design. Do not treat planning approval as authorization to implement or enable workflows; Issue #7 depends on Issues #2–5 and separate authorization.

## Releases

- Follow the approved [versioning and release strategy (DEC-004)](docs/project/versioning-release-strategy.md), including Semantic Versioning, PEP 440-compatible package metadata and changelog maintenance.
- Keep package and plugin version metadata consistent.
- Document breaking changes, compatibility, and installation or upgrade requirements.
- Do not publish a release until its scope and validation have been reviewed and approved by the maintainer. Merge, tag creation, release publication, distribution and repository visibility require their respective explicit authorizations.

## Project continuity (DEC-001)

- Follow [the approved working protocol](docs/project/working-protocol.md). Read the project control and execution tracker before starting an authorized activity.
- Initialize a task branch and execution record before technical work; publish incremental checkpoints and reconcile evidence before requesting merge.
- Deliver a handover to Project Control after verified maintainer merge.

## Proactive session continuity (DEC-006)

- Apply CONT-001–010 in the [working protocol](docs/project/working-protocol.md). Prepare intermediate handovers before continuity degrades beyond practical recovery; publish and verify a checkpoint, preserve authorization and outstanding work, and resume the same branch and record. A session transition is not activity closure.

## Working with assistants

- Follow the maintainer's requested scope and proceed incrementally.
- Explain consequential design decisions and disclose blockers, limitations, and deviations.
- Ask before destructive changes, new external dependencies with significant impact, or major changes to agreed architecture.
- Prefer small, reviewable changes and leave the repository in a coherent state.

## Self-contained activity closure (DEC-012)

Apply CLS-001–010 in the [working protocol](docs/project/working-protocol.md#dec-012--self-contained-activity-closure). Reconcile all affected canonical documents before requesting merge, then verify and record merge-dependent facts in the originating activity. Submit a supplemental documentary PR only if materially necessary; never commit directly to main. Deliver final handover only after reconciliation or explicit maintainer acceptance of limitations. Do not assign predecessor administrative cleanup to successor activities. Preserve DEC-006 for intermediate handovers.

## Continuous development and handover

Apply DEC-011 and the current Global Execution Plan. Use the [handover protocol](docs/project/handover-protocol.md) and [template](docs/templates/session-handover.md) for subsequent authorized session transitions. Permanent governance remains canonical in the repository; do not duplicate it in every handover.
