# CI/CD Strategy

**Scope:** Testing, quality checks, security validation, and CI/CD workflows.
**Excludes:** Release authorization, development procedures, and detailed workflow implementation.

## Testing

Apply validation proportionately to the scope and risk of each change.

- Unit, integration, smoke, and regression tests.
- Package build, installation, and plugin activation.
- Native NetBox system checks.
- Navigation, templates, and UI behavior.
- Valid inputs, invalid inputs, and boundary cases.
- Authentication and server-side authorization.
- Object-level permissions and auxiliary endpoints.
- Native constraints and duplicate handling.
- Dry-run, confirmation, revalidation, atomicity, and rollback.
- Replay protection and concurrent-write scenarios.
- Installation, upgrade, removal, and compatibility.

Record the tested revision, environment, and actual results.

Use isolated or sanitized test data.
Do not impose arbitrary test coverage targets.
Avoid repeating unaffected, previously validated tests.

## Quality and security

Preferred tool candidates:

- Ruff — formatting and linting.
- pip-audit — dependency vulnerability checks.
- Gitleaks — secret detection.
- Python packaging tools — build and artifact validation.

Evaluate Bandit and mypy when justified.

Use non-mutating checks and review actual findings.
Do not automatically fix findings, update dependencies, or waive failures.

## Workflow strategy

| Workflow | Trigger | Purpose |
|---|---|---|
| Pull Request Validation | Pull requests targeting main | Validate proposed changes. |
| Integrated Revision Validation | Push to main | Validate integrated changes. |
| Release Candidate Preparation | Authorized manual execution | Build and validate release artifacts. |

Select applicable checks according to the changes.

Release preparation does not authorize publication.
Merge, tagging, and publication retain human approval.

## Execution safeguards

- Use least-privilege permissions.
- Pin external actions to reviewed immutable revisions.
- Isolate untrusted pull request code.
- Protect credentials and sensitive information.
- Avoid duplicate runs and cancel superseded runs within the same PR.
- Limit execution time and artifact retention.
- Verify available allowances and billing controls.
- Do not incur additional costs without maintainer approval.

## Validation evidence

Distinguish passed, failed, pending, not run, and not applicable checks.

Document unavailable checks and obtain approval for permitted
non-blocking deferrals.

Missing CI automation does not waive mandatory validation.
Do not claim unverified compatibility or security guarantees.

## Implementation status

CI/CD planning is complete.

Technical implementation remains tracked in GitHub Issue #7.
Release automation requires separate authorization.

## Implementation requirements

- Verify compatible tooling, dependencies, and test environments.
- Validate actual transaction boundaries and concurrent operations.
- Audit resolved runtime dependencies, including transitive dependencies.
- Scan repository changes and relevant Git history for secrets.
- Record artifact provenance, contents, and SHA-256 digests.
- Keep native installation validation separate from automated smoke tests.
- Verify successful and failed CI execution scenarios.
- Do not use privileged workflows to execute untrusted PR code.
- Do not publish PR artifacts as release assets.

## Quality and Security Execution

- Keep automated package validation and standalone tests in the existing CI workflow.
- Run Ruff and Gitleaks locally when relevant to the changes.
- Audit resolved runtime dependencies before public release.
- Perform native functional validation in the NetBox test environment.
- Do not introduce additional automated jobs or paid services without maintainer approval.
- Keep additional GitHub Actions expenditure at zero.
