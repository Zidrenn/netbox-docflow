# Versioning & Release Strategy

Decision: DEC-004 — Option B (Controlled Incremental Releases).
Status: Approved by maintainer on 2026-12-07; integrated into main through PR #14 (32843c319e79fce6c0553af58fde068822e0a22b).
Governing policies: [DEC-001](working-protocol.md), [DEC-002](branching-strategy.md), [DEC-003](commit-pull-request-standards.md).


## Semantic Versioning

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

## Development versions and pre-releases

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

## Version metadata and changelog

- VR-021 — Maintain one authoritative version value or a deterministic derivation mechanism for package and plugin metadata; select the implementation during package foundation work.
- VR-022 — Verify consistency between package metadata, runtime plugin version, product version and release tag using the approved representation mapping.
- VR-023 — Keep unreleased changes in the Unreleased section of CHANGELOG.md using Keep a Changelog categories where applicable.
- VR-024 — Record noteworthy user-facing changes, fixes, security changes, deprecations and breaking changes; do not mechanically copy every commit.
- VR-025 — Prepare the dated release changelog entry in the authorized release preparation PR, distinguishing intended release metadata from actual publication and reconciling dates if publication changes.
- VR-026 — Keep release notes consistent with the changelog, approved scope, compatibility statement, installation and upgrade instructions.
- VR-027 — Add tag and comparison links only when the corresponding references exist; never imply an unpublished release is available.
- VR-028 — Do not change published release content or reuse its version to correct defects; prepare a new appropriately versioned release.

## Compatibility and upgrade policy

- VR-029 — Treat plugin versioning independently from NetBox and Python version numbers.
- VR-030 — Declare only supported NetBox, Python and deployment combinations backed by recorded validation evidence.
- VR-031 — Maintain a compatibility matrix for released versions, identifying exact tested runtime versions, plugin revision, installation method and results.
- VR-032 — Do not infer support for an untested runtime or deployment method from successful testing elsewhere.
- VR-033 — Align dependency and runtime compatibility declarations with validated support and target NetBox plugin APIs.
- VR-034 — Document breaking changes, removed support, deprecations, configuration changes and migration requirements before release.
- VR-035 — Validate applicable installation, upgrade, removal and rollback procedures in authorized non-production environments; disclose irreversible migrations and recovery requirements.
- VR-036 — Do not promise support for particular versions or environments before validation and maintainer approval.

## Tags and release lifecycle

- VR-037 — Use annotated Git tags named vMAJOR.MINOR.PATCH, with approved Semantic Versioning pre-release suffixes when applicable.
- VR-038 — Prepare releases through a focused reviewed PR under DEC-001–003; use a temporary release branch when justified.
- VR-039 — After maintainer merge, verify the integrated release revision and applicable validation evidence before requesting tagging or publication approval.
- VR-040 — Tag only the exact approved integrated commit; do not tag an unmerged working branch under the normal release process.
- VR-041 — Treat merge approval, tag creation, release publication, distribution and repository visibility as distinct authorized actions.
- VR-042 — Do not move or overwrite published tags or replace published release artifacts silently.
- VR-043 — For GitHub Releases, use the matching tag, accurate release notes and pre-release designation where applicable; publish only after explicit maintainer approval.
- VR-044 — Record the published tag, commit SHA, release URL, artifacts where applicable, validation and approval evidence; verify publication before marking release work complete.
- VR-045 — Release gates and detailed Definition of Done remain subject to STEP-005.5; neither an approved PR nor a candidate implies release readiness.

## Maintenance and security

- VR-046 — Initially prioritize fixes on the current development line and latest supported release; no parallel maintenance or long-term support commitment is implied.
- VR-047 — Use scoped hotfix branches under DEC-002 and apply normal review, validation and release approval requirements.
- VR-048 — If an older release needs an independent fix, obtain maintainer approval for a maintenance strategy before branching from its release tag; reconcile applicable fixes into the current development line through reviewed PRs.
- VR-049 — Document supported-version policy in SECURITY.md when evidence and maintenance capacity justify it; no fixed support duration or remediation SLA is assumed.
- VR-050 — Handle vulnerabilities privately under SECURITY.md and establish the dedicated reporting channel before public distribution; preserve RISK-007 until resolved.
- VR-051 — Do not defer relevant security or data-integrity controls until 1.0.0; assess release-blocking defects under the applicable release gates.

## Distribution and automation

- VR-052 — Preserve native NetBox installation as the initial deployment target.
- VR-053 — Preserve NetBox Docker support and package distribution evaluation for the planned v0.5.0 milestone; use the same Python package where validated.
- VR-054 — Build distributable artifacts from the approved release revision, verify their version, contents, integrity and applicable installation behavior before distribution.
- VR-055 — PyPI publication, public repository visibility and external distribution require separate explicit maintainer approval; do not infer package name availability or publication readiness.
- VR-056 — Future automated versioning, build, tagging and publishing workflows require separately authorized CI/CD planning and implementation; preserve human release approval.
- VR-057 — Do not embed credentials or confidential data in artifacts, release notes, logs or metadata; use least-privilege publishing credentials when distribution is authorized.

## Application and references

Preserve the existing [roadmap](../../ROADMAP.md), including the planned first release v0.1.0; no release date, intermediate milestone or supported runtime combination is implied. Routine branch tests use exact commit SHAs and valid package metadata; formal pre-release stages are optional. Examples: product/tag v0.2.0-alpha.1 maps to package 0.2.0a1; beta.1 to b1; rc.1 to rc1; final v0.2.0 to 0.2.0. Separately versioned development packages may use 0.2.0.dev1. These examples are illustrative, not published versions. Version storage/generation implementation is deferred to package foundation.

Release flow: approved scope, implementation and validation, release preparation PR, maintainer squash merge, integrated revision verification, explicit tag authorization, explicit publication authorization, publication verification and closure. Distribution and repository visibility remain separately authorized actions. Independent maintenance of older releases requires an approved strategy; no parallel maintenance or fixed support duration is promised. Detailed release gates and Definition of Done remain assigned to STEP-005.5.

References: [Semantic Versioning 2.0.0](https://semver.org/), [Python Packaging version specifiers](https://packaging.python.org/en/latest/specifications/version-specifiers/), [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). See [CHANGELOG.md](../../CHANGELOG.md) and [SECURITY.md](../../SECURITY.md).

Approval provenance and historical proposal: [execution record](../execution/repository-release-strategy.md).

## Incremental versioning clarification (2026-12-16)

Retain the existing Semantic Versioning strategy.
Use minor increments for new functionality and patch increments
for backward-compatible fixes, subject to DEC-004.
No mandatory alpha stage is introduced.
Branch integration does not automatically authorize a release.
