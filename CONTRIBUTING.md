# Contributing to NetBox DocFlow

Thank you for your interest in contributing to NetBox DocFlow. The project is in early development and contributions should follow its incremental roadmap.

## Getting started

- Read the README and review existing issues before proposing changes.
- Discuss substantial features, architectural changes, and new dependencies before implementation.
- Use a dedicated development or test NetBox instance, never production.
- Native NetBox installation is the initial development target. Detailed setup instructions and a tested compatibility matrix will be added as the plugin foundation evolves.

## Reporting bugs and suggesting features

For bugs, include the NetBox, Python, and plugin versions, deployment method, reproduction steps, expected and actual behavior, and sanitized logs where applicable.

For features, describe the problem, the proposed workflow, and why it would benefit different NetBox installations. Do not include credentials, confidential network information, or production data. Report suspected security vulnerabilities privately to the maintainer rather than opening a public issue.

## Development workflow

Follow the approved [branching strategy (DEC-002)](docs/project/branching-strategy.md), including branch naming, incremental checkpoints and synchronization.

1. Start from an up-to-date main branch.
2. Create a task-specific branch, such as feature/issue-3-plugin-config or docs/repository-release-strategy; include the related issue number when applicable.
3. Make focused changes and add or update relevant tests and documentation.
4. Run available checks and record their results.
5. Push the branch and open a pull request targeting main.
6. Address review feedback and wait for maintainer approval before merging.

Never commit directly to main. The project uses squash merging to keep the main branch history focused. External contributors may use a fork when the repository becomes public.

Development workstations author and publish code. Authorized non-production NetBox test instances consume the intended published revision, including working branches before merge. Record the exact tested commit, runtime versions and outcome. Updating a checkout alone does not establish that the running plugin has been updated.

## Commit messages

Follow the approved [commit and Pull Request standards (DEC-003)](docs/project/commit-pull-request-standards.md). Use meaningful incremental commits, optional scopes and non-closing issue references where applicable.

Use Conventional Commits in English, for example:

- feat: add prefix creation workflow
- fix: validate VLAN group selection
- docs: update installation instructions
- test: cover permission restrictions
- refactor: separate planning from persistence
- chore: update development tooling

## Coding guidelines

- Use readable Python and descriptive English names.
- Prefer native NetBox models, forms, validation, permissions, and UI components.
- Keep the plugin independent of NetBox core modifications.
- Avoid organization-specific assumptions and make naming policies configurable where needed.
- Separate presentation, validation, planning, and persistence where appropriate.
- Preserve existing data and enforce object-level permissions.
- For multi-object write operations, provide dry-run previews, explicit confirmation, revalidation, and atomic writes where appropriate.
- Keep dependencies minimal and verify compatibility with the targeted NetBox version.

## Testing

Follow the approved [release gates and Definition of Done (DEC-005)](docs/project/release-gates-definition-of-done.md). Select applicable technical or documentary checks, record actual evidence and distinguish Not run from Not applicable. Required checks are not waived by unavailable automation.

New features should include relevant tests; bug fixes should include regression tests where practical. Cover successful operations, invalid inputs, permissions, dry-run behavior, and rollback as applicable. Assess concurrency risks for write workflows.

Run the relevant NetBox system checks and automated tests once the development infrastructure is available. Report actual results and explicitly identify checks that could not be run. Do not claim unsupported compatibility or unverified functionality.

## Pull requests

Use the [Pull Request template](.github/pull_request_template.md) and follow DEC-003 for traceability, evidence, review and issue closure. Automated enforcement is not implied by this policy.

Include:

- Purpose and scope of the change.
- Related issue, if applicable.
- Summary of implementation and design decisions.
- Test results and remaining validation.
- Compatibility, configuration, migration, or security implications.
- Screenshots for relevant UI changes, using synthetic or sanitized data.

Keep pull requests focused. Only the maintainer may authorize merges and releases.

## Versioning and releases

Follow the approved [versioning and release strategy (DEC-004)](docs/project/versioning-release-strategy.md). Development revisions may be tested without publishing a release. Maintain consistent package and plugin version metadata, record notable changes under Unreleased, and declare only validated compatibility. Do not infer version changes or release authorization from commit types. The maintainer retains authority over tagging and publication.

## Licensing

Contributions are provided under the project's MIT License. Submit only material you have the right to contribute. Do not include employer-owned or third-party proprietary code without authorization.

## Additional guidance

AI-assisted contributions must also follow the repository's AGENTS.md instructions. Contributors remain responsible for reviewing and validating submitted changes.
