# Release Strategy

**Scope:** Versioning, compatibility, release preparation, publication, and maintenance.
**Excludes:** Development workflows, branch management, and detailed CI/CD configuration.

## Versioning

Follow Semantic Versioning 2.0.0 (MAJOR.MINOR.PATCH).

- MAJOR: incompatible changes to the stable public API.
- MINOR: new functionality.
- PATCH: backward-compatible bug fixes.
- During 0.x.x development, use minor increments for new functionality or incompatible changes.
- Document breaking changes explicitly.
- Determine version increments from the actual changes.
- Avoid unnecessary pre-release versions.
- Identify development revisions by their exact commit SHA.
- Maintain consistent package, plugin, and release version metadata.
- Use PEP 440-compatible Python package versions.

Branch integration does not automatically authorize a version change or release.

## Changelog

- Follow Keep a Changelog.
- Record noteworthy changes under Unreleased.
- Prepare dated entries for approved releases.
- Keep release notes consistent with the changelog.
- Do not reuse published versions or silently replace published artifacts.

## Compatibility

- Declare only validated NetBox, Python, and deployment combinations.
- Maintain compatibility evidence for released versions.
- Document installation, upgrade, removal, and rollback procedures.
- Document breaking changes, configuration changes, and migration requirements.
- Define the public compatibility contract before v1.0.0.
- Distinguish development compatibility bounds from validated public support.
- Use pre-releases for experimental compatibility with upcoming NetBox series.
- Use PEP 440-compatible pre-release identifiers, such as `1.2.0b1`.
- Promote experimental compatibility to stable support only after validation.
- Validate native installation before v1.0.0.
- Validate Docker installation before v1.1.0.
- Follow the planned release sequence in ROADMAP.md.

## Release process

1. Confirm release scope and version with the maintainer.
2. Prepare and validate the release through a focused pull request.
3. Obtain maintainer review and merge.
4. Verify the final integrated revision and release readiness.
5. Obtain authorization to create an annotated version tag.
6. Obtain authorization to publish the release.
7. Verify published metadata, artifacts, and release links.

Use annotated Git tags such as `v0.2.0`.

Tag only the approved integrated revision.
Never move or overwrite published tags.

## Maintenance

- Prioritize the current development line and latest supported release.
- Apply normal review and validation requirements to hotfixes.
- Obtain approval before introducing older-version maintenance branches.
- Follow SECURITY.md for vulnerability handling.

## Distribution

- Build and validate artifacts from the approved release revision.
- Verify artifact contents, integrity, metadata, and installation.
- Use least-privilege publishing credentials.
- Obtain separate approval for PyPI publication, external distribution, and repository visibility changes.
- Preserve human approval in automated release workflows.

## Release readiness

Before tagging or publishing:

- Confirm approved release scope and version.
- Revalidate the final integrated revision.
- Verify package, plugin, and release version consistency.
- Verify compatibility evidence for all declared supported environments.
- Validate installation, upgrade, removal, and rollback.
- Complete applicable security, dependency, and data-integrity checks.
- Verify distribution artifacts and documentation.
- Establish a vulnerability reporting channel before public distribution.
- Verify branch protection enforcement and document any limitations.
- Resolve mandatory validation failures and material blockers.

Document residual risks, exclusions, and approved non-blocking deferrals.

If publication fails, record the actual outcome and obtain approval for corrective actions.