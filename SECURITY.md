# Security Policy

**Scope:** Supported versions, vulnerability reporting, and security incident handling.
**Excludes:** Technical architecture, testing procedures, and release criteria.

## Supported versions

NetBox DocFlow is under active development.
No public release or formally supported version is currently available.

Future support policies will follow [RELEASING.md](RELEASING.md).

## Reporting a vulnerability

Report suspected vulnerabilities privately to the project maintainer.

Use GitHub private vulnerability reporting when available.
Otherwise, contact the maintainer through an established private channel.

Do not disclose vulnerabilities through public issues.

Include, where applicable:

- Affected plugin, NetBox, and Python versions.
- Deployment method and relevant configuration.
- Vulnerability description, impact, and prerequisites.
- Reproduction steps using synthetic test data.
- Sanitized logs or screenshots.

Never include credentials, tokens, private keys, production data,
or confidential information.

## Handling reports

The maintainer will assess reported vulnerabilities, determine
their impact, and coordinate remediation and responsible disclosure.

Security fixes will be documented in the changelog or through
security advisories where appropriate.

No fixed response or remediation deadline is guaranteed.

## Security requirements

- [Technical Architecture](docs/architecture.md)
- [CI/CD Strategy](docs/ci-cd.md)
- [Release Strategy](RELEASING.md)

## Third-party vulnerabilities

Vulnerabilities affecting NetBox or third-party dependencies
should also be reported through their respective security channels.