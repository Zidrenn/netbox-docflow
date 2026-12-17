# Contributing to NetBox DocFlow

**Scope:** Contribution guidelines, branching, commits, pull requests, and merge readiness.
**Excludes:** Release procedures, project management, and detailed technical specifications.

## Getting started

- Read the README and review existing issues.
- Discuss substantial features, architectural changes, and new dependencies before implementation.
- Use authorized non-production environments.
- Follow the technical principles in [architecture.md](docs/architecture.md).

## Reporting bugs and suggesting features

For bugs, include:

- NetBox, Python, and plugin versions.
- Deployment method.
- Reproduction steps.
- Expected and actual behavior.
- Sanitized logs where applicable.

For features, describe the problem, proposed workflow, and benefit to different NetBox installations.

Report security vulnerabilities according to [SECURITY.md](SECURITY.md).

## Branching strategy

Use GitHub Flow with `main` as the permanent integration branch.

- Never commit directly to `main`.
- Create short-lived branches from an up-to-date `main`.
- Keep branches focused on independently reviewable changes.
- Integrate through reviewed pull requests using squash merges.
- The maintainer retains final merge authority.
- Delete branches after successful integration or authorized cancellation.
- Avoid permanent development or environment-specific branches.
- External contributors may use forks.

### Branch naming

| Prefix | Purpose |
|---|---|
| `feature/` | New functionality |
| `fix/` | Bug fixes |
| `docs/` | Documentation |
| `chore/` | Maintenance |
| `hotfix/` | Urgent fixes |
| `release/` | Release preparation |

Use descriptive English names in lowercase kebab-case.
Include the related issue number when applicable.
Version dots are permitted in release branch names.

### Synchronization

- Inspect existing branches and pull requests before starting work.
- Synchronize relevant changes from `main` before final validation.
- Preserve unrelated work when resolving conflicts.
- Escalate conflicts affecting approved requirements or security.
- Repeat affected validation after synchronization.
- Do not force-push, rewrite published history, or perform destructive resets without maintainer approval.

## Commit standards

Use Conventional Commits in English.

Format: `type[(scope)][!]: description`.

Supported types: feat, fix, docs, test, refactor, perf, build, ci, chore, style, revert.

Examples:

- `feat(ipam): add prefix creation workflow`
- `fix: validate VLAN group selection`
- `docs: update installation instructions`
- `test: cover permission restrictions`

Keep commits focused and descriptions concise and imperative.

- Inspect staged changes before committing.
- Explain relevant rationale and impact in the commit body.
- Identify breaking changes with `!` and a `BREAKING CHANGE:` footer.
- Reference related issues where applicable.
- Include relevant tests and documentation.
- Revert integrated changes through reviewed pull requests.

Git-generated synchronization commits may retain their original messages.

Commit types do not automatically authorize version changes or releases.

## Pull requests

Use the [Pull Request template](.github/pull_request_template.md).

- Keep pull requests focused and independently reviewable.
- Use Conventional Commit titles.
- Reference related issues.
- Document changes, validation results, relevant impacts, and outstanding work.
- Include sanitized screenshots for relevant UI changes.
- Disclose material AI assistance, assumptions, and limitations.
- Keep pull request descriptions updated.
- Use draft pull requests when early feedback is useful.
- Use automatic issue-closing keywords only with maintainer approval when acceptance criteria are satisfied.
- Verify integration and issue status after merging.

## Testing

Follow [ci-cd.md](docs/ci-cd.md).

Include relevant tests for new functionality and regression tests for bug fixes where practical.

Validation requirements apply regardless of automated enforcement.

## Merge readiness

- Review the complete diff against the authorized scope.
- Satisfy applicable pre-merge acceptance criteria.
- Complete mandatory validation.
- Update affected documentation and changelog where applicable.
- Document compatibility, security, migration, and rollback implications.
- Resolve material blockers and review findings.
- Obtain maintainer approval for the reviewed revision.

Material changes require renewed review and affected validation.
Unavailable checks must not be reported as passed.
Non-blocking deferrals require explicit maintainer approval.

Human review is mandatory for all contributions.

## Versioning and releases

Follow [RELEASING.md](RELEASING.md).

## Licensing

Contributions are provided under the project's MIT License.

Submit only material you have the right to contribute.
Do not include secrets, confidential data, or unauthorized proprietary material.

## AI-assisted contributions

AI assistants must follow [AGENTS.md](AGENTS.md).

Contributors remain responsible for reviewing and validating submitted changes.