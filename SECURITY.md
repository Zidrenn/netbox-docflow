# Security Policy

## Supported versions

NetBox DocFlow is in early development. No installable release is currently available, and no version is formally supported yet. This section will be updated when releases and their support policies are established, in accordance with the [versioning and release strategy (DEC-004)](docs/project/versioning-release-strategy.md). No parallel maintenance, fixed support duration or remediation SLA is implied.

## Reporting a vulnerability

Please report suspected security vulnerabilities privately to the project maintainer. Do not open a public issue or disclose exploit details before a fix can be coordinated.

If GitHub private vulnerability reporting is enabled, use the repository's Security tab to submit a report. Otherwise, contact the maintainer privately using an established contact channel. A dedicated reporting channel will be documented before public distribution.

Include, where applicable:

- Affected plugin, NetBox, and Python versions.
- Deployment method and relevant configuration, with sensitive information removed.
- A description of the vulnerability, its impact, and prerequisites.
- Reproduction steps using a test environment and synthetic data.
- Relevant sanitized logs or screenshots.

Never include credentials, API tokens, private keys, production data, or confidential network information.

## Handling reports

The maintainer will assess reports, determine affected versions and impact, coordinate remediation, and document security fixes in the changelog or a security advisory when appropriate. No fixed response or remediation deadline is currently promised.

## Security principles

- Enforce authentication, authorization, and object-level permissions server-side.
- Validate input and respect native NetBox constraints.
- Use dry-run previews, explicit confirmation, and atomic writes for relevant multi-object workflows.
- Avoid leaking sensitive information through logs, errors, or documentation.
- Review dependencies and compatibility before releasing updates.
- Test security-related behavior in non-production environments.

## Scope

This policy covers NetBox DocFlow. Vulnerabilities in NetBox itself or third-party dependencies should also be reported to their respective maintainers through their official security channels.
