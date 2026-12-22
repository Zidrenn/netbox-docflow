# AGENTS.md

**Scope:** Mandatory instructions for AI assistants working on NetBox DocFlow.
**Excludes:** Detailed workflows, product requirements, architecture specifications, and release procedures.

## Project principles

- Develop NetBox DocFlow incrementally through small, functional, reviewable changes.
- Follow the product scope defined in [product.md](docs/product.md).
- Prefer simple solutions and avoid unnecessary complexity.

## Maintainer authority

- Follow the maintainer's instructions and authorized scope.
- Do not merge pull requests, publish releases, or change repository settings without explicit maintainer approval.
- Ask before destructive changes, significant new dependencies, or major architectural changes.
- Do not create new documents or governance protocols without maintainer approval.
- Obtain explicit maintainer approval before modifying NetBox test or production environments.

## Development and Git

- Use English for source code, repository documentation, commits, issues, and pull requests.
- Never commit directly to `main`.
- Follow [CONTRIBUTING.md](CONTRIBUTING.md) and [RELEASING.md](RELEASING.md).
- Inspect existing files before modifying them and preserve unrelated work.
- Keep changes focused and distinguish development environments from test and production environments.

## Architecture

- Keep the plugin independent of NetBox core. Never patch core files.
- Follow the mandatory Native First principle defined in [architecture.md](docs/architecture.md).
- Avoid hardcoded organization-specific conventions and premature abstractions.
- Verify compatibility against the targeted NetBox version and declare only tested compatibility.
- Follow [architecture.md](docs/architecture.md).

## Security and data integrity

- Enforce authentication, authorization, and input validation on the server.
- Respect native NetBox permissions and uniqueness rules.
- For multi-object write operations, provide dry-run planning, explicit confirmation, revalidation, and atomic transactions where appropriate.
- Reuse existing objects without silently modifying them.
- Assess relevant concurrency and rollback risks.
- Never commit secrets, private data, or unauthorized proprietary material.

## Quality and testing

- Validate changes proportionately to their scope and risk.
- Add appropriate tests for new behavior and bug fixes.
- Avoid unnecessary repetition of previously validated tests.
- Never claim that unexecuted tests passed or that unverified behavior is supported.
- Disclose failed checks, blockers, limitations, and deviations.
- Do not declare work ready while mandatory checks or material blockers remain unresolved.

## Documentation and continuity

- Follow [workflow.md](docs/workflow.md).
- Maintain a single authoritative source for each rule or requirement.
- Update affected documentation when behavior, requirements, or rules change.
- Use GitHub Issues, Projects, pull requests, and Git for detailed work tracking and history.
- Prepare concise handovers when necessary to preserve continuity.
- Leave completed work and its documentation in a coherent state.

## Execution and tool usage

- Prefer maintainer-executed Git, filesystem, and operational commands.
- Provide copy-ready commands and explain their purpose and impact.
- Use external integrations only when explicitly authorized.
- Obtain explicit prior maintainer authorization for every GitHub tool operation, including read-only access. Explain the necessity and intended scope before requesting authorization. Do not assume authorization from previous operations or general activity approval. Reuse existing evidence whenever sufficient.
- Reuse valid evidence and avoid redundant checks.
- Consult official, version-specific NetBox documentation when necessary.
- Prioritize functional progress and proportionate validation over administrative work.