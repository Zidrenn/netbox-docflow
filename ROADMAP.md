# NetBox DocFlow Roadmap

This roadmap describes proposed milestones, not release dates or guarantees. Scope may change after maintainer review. Features from the previous prototype are functional references, not implemented or validated features of DocFlow.

## v0.1.0 — Plugin Foundation

- Establish the Python package and NetBox plugin configuration.
- Add a navigation menu and a landing page suitable for future modules.
- Validate installation and removal on a native NetBox test instance.
- Document tested NetBox and Python versions, installation and upgrade procedures.
- Establish basic automated checks and a repeatable development workflow.

## v0.2.0 — IPAM Documentation

- Introduce guided prefix creation with IPv4/IPv6 and native prefix attributes.
- Support Region, Site Group, Site, Location, and unscoped destinations in normal mode.
- Support optional VLAN association, exact-scope VLAN group selection, and explicitly authorized group creation.
- Reuse existing VLANs without silently changing their attributes; support separate prefix and VLAN tags.
- Provide a dry-run preview, explicit write confirmation, server-side validation, permission checks, and atomic persistence.

## v0.3.0 — Interconnections and Advanced IPAM

- Support multiple distinct typed destinations in interconnection mode, excluding unscoped destinations.
- Evaluate the prototype's approach of creating separate prefix records for the same CIDR and VRF against native uniqueness constraints; do not assume that it represents a persistent physical link.
- Handle existing CIDR/VRF conflicts, related scopes, VLAN name conflicts, and dynamic prefix custom fields, including unique fields and schema changes.
- Improve dynamic destination selection and native UI integration.
- Validate mixed destinations, restricted permissions, rollback, and concurrent writes; address the prototype's lack of global CIDR/VRF serialization before claiming concurrency safety.

## v0.4.0 — Customization

- Introduce documented, configurable naming and description policies for VLANs and VLAN groups.
- Avoid mandatory uppercase conversion or organization-specific naming conventions.
- Review duplicate-handling policies while preserving native NetBox constraints and data integrity.
- Improve configuration validation and usability.

## v0.5.0 — Distribution

- Document and validate installation with NetBox Docker.
- Use the same Python package for native and container deployments.
- Build and verify distributable packages and release artifacts.
- Evaluate PyPI publication, subject to maintainer approval.

## v1.0.0 — Stable Release

- Complete regression and compatibility testing for declared supported environments.
- Validate permissions, dry-run behavior, rollback, upgrade and removal procedures, and relevant concurrency scenarios.
- Complete user and contributor documentation and resolve release-blocking defects.
- Obtain maintainer approval before publishing.

## Beyond the initial roadmap

Additional documentation workflows may be introduced as independent modules based on user needs and community feedback. Their scope is intentionally not fixed yet.

## Release gates

Follow the approved [versioning and release strategy (DEC-004)](docs/project/versioning-release-strategy.md). Milestones are planned scope, not published releases; development and optional pre-release validation do not imply release authorization. Apply the approved [release gates and Definition of Done (DEC-005)](docs/project/release-gates-definition-of-done.md), including final integrated revision validation, separate authorization and post-publication verification.

Each milestone should have a reviewed pull request, documented validation results, an updated changelog, and an explicit compatibility statement where applicable. No release is published without maintainer approval. Security and data-integrity requirements apply from the first relevant feature, not only at v1.0.0.

Track implementation tasks in GitHub Issues and milestones as they are established. Do not treat unchecked or untested roadmap items as available functionality.

## Product discovery transition (2026-12-14)

The milestone sequence above is the existing planning baseline, not a publication commitment. The maintainer selected an IPAM-first product release direction (PD-Q008–009): first public release should provide a sufficiently useful and mature collection of IPAM workflows, rather than a foundation-only release. Exact scope, version, milestones and issue dependency disposition require explicit approval of DEC-011 and the revised Global Execution Plan. STEP-010 is suspended as a standalone activity, not completed; all installation, CI, compatibility, security and release obligations are retained. See [product vision](docs/project/product-vision.md). No dates or releases authorized.


## Functional discovery direction (2026-12-14)

PD-Q041 limits the first working increment to Network Documentation and Interconnection Documentation. Obtain practical feedback before additional tools; subsequently explore accessible native-first restriction management and alternate incremental documentation and validation improvements. Mandatory authorization and existing release gates remain. The historical milestone sequence above is not revised by this direction; DEC-011, exact sequencing, release scope and Global Execution Plan revision require separate approval.

## Technical planning update (2026-12-14)

The approved first implementation plan prioritizes Network Documentation before Interconnection Documentation, with native-only initial authorization and later IDEA-002/003 assessment. See [technical feasibility](docs/execution/technical-feasibility-development-planning.md). This records feature-level planning only: the historical milestone sequence, issue dependencies, release scope and Global Execution Plan remain unchanged pending DEC-011 and separate approval.

## Continuous development update — DEC-011

The [current execution plan](docs/project/global-execution-plan.md#current-execution-plan--dec-011) supersedes fixed historical sequencing. Network Documentation (#23) is the current implementation priority. Historical milestones remain planning references; exact first public release scope/version and milestone restructuring require approval. No publication or waiver of existing release obligations.
