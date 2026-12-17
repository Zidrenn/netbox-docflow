# Changelog

All notable changes to NetBox DocFlow will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

Release preparation and publication follow the [versioning and release strategy (DEC-004)](docs/project/versioning-release-strategy.md).

## [Unreleased]

### Added

- Initial project README describing the vision, scope, and development status.
- Agent collaboration and development guidelines (`AGENTS.md`).
- Contribution guidelines (`CONTRIBUTING.md`).
- Incremental project roadmap (`ROADMAP.md`).
- Changelog to track notable project changes.
- Initial security policy and vulnerability reporting guidance (`SECURITY.md`).

- Project management documentation, approved DEC-001 continuity protocol, execution tracker, risk register and deferred automation initiative.

- Approved branching, commit and Pull Request, versioning and release, and evidence-based quality gate policies (DEC-002–005), including a reusable Pull Request template; integrated through PR #14.
- Administrative reconciliation of STEP-004A and integration of the recovered approved Global Execution Plan.

- DEC-006 proactive session continuity policy, including intermediate handovers and persistent checkpoints; integrated through PR #15 (5b67ed6878d172a0c4d4023c170532921e554f7c).
- Post-merge administrative reconciliation of STEP-005.

- Consolidated CI/CD planning strategy, testing and quality/security profiles, non-executable workflow design and future implementation readiness plan; technical implementation pending.

- Minimal Python package foundation with `pyproject.toml`, namespaced package-data configuration and standalone metadata/import tests.
- Development installation and Git-based editable update guidance.

- Native NetBox PluginConfig with package-derived version, empty configuration defaults and initial NetBox 4.4.9 version bounds.
- Native editable deployment and activation verified on NetBox 4.4.9 / Python 3.12.16; system check, services and installed-plugin recognition passed.

- Native DocFlow menu with General / Overview and a provisional authenticated page using the native layout; validated on NetBox 4.4.9 / Python 3.12.16.
- Deferred permissions and access-control discovery topic (IDEA-002).

- Initial Network Documentation workflow: native Prefix creation, signed preview and confirmation, optional existing VLAN reuse, new VLAN and VLAN Group creation with shared transaction and inherited scope. Successful test-environment happy paths demonstrated; security, rollback, concurrency, compatibility and UX validation remain incomplete.

### Changed

- Approved the documentary Network Documentation implementation plan and ND-AC-001–007; initial native-only authorization, with plugin-specific grants deferred. No functional code or runtime validation added.

- Consolidated historical functional discovery and PD-Q026–041: two initial IPAM workflows, practical incremental development and future native-first restriction management; no functional code added.

- Consolidated initial product discovery (PD-Q001–025) and approved conceptual permission principles PAC-001–011; technical assessment and implementation remain pending.
- Approved DEC-012 self-contained activity closure and reconciled STEP-009 integration evidence. Product discovery divided into independently closable scopes; DEC-011 and revised roadmap remain pending approval.

- Adapted standalone package tests to inspect installed source without importing NetBox-dependent code; added coverage for navigation modules and the installed HTML template.
- Approved proportional engineering and Git-based editable development policies (DEC-009/010); native wheel validation deferred to release preparation.

### Security

- Recorded native GitHub secret protection and maintainer-confirmed push protection; initial full-history scan completion and complementary audits remain pending.

No installable plugin release is available yet. Package metadata version 0.1.0 is unreleased; native registration, activation and provisional navigation are verified only for the tested combination above; definitive landing page and full functional acceptance remain pending; initial Network Documentation happy paths have been demonstrated in the test environment.

<!--
Release maintenance:
- Record notable changes under Unreleased as development progresses.
- Use Added, Changed, Deprecated, Removed, Fixed, and Security as applicable.
- On an approved release, move the relevant entries into a version heading
  using the format: ## [X.Y.Z] - YYYY-MM-DD
- Add release and comparison links when the corresponding Git tags exist.
- Keep unreleased changes separate from published releases.
-->
