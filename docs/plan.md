# Project Plan

**Scope:** Development priorities, overall progress, outstanding obligations, active risks, and completion criteria.
**Excludes:** Detailed task tracking, historical execution records, release procedures, and functional specifications.

## Development approach

- Develop incrementally around useful product functionality.
- Define priorities through Project Control.
- Use practical feedback to guide subsequent increments.
- Maintain the detailed backlog in GitHub Issues and Projects.
- Avoid rigid development sequences and artificial deadlines.

## Overall progress

| Development area | Status |
|---|---|
| Project Foundation & Governance | Completed |
| Plugin Foundation | Partially completed |
| Product & Functional Discovery | Completed for initial scope |
| Network Documentation (#23) | In progress |
| Interconnection Documentation | Planned |
| Validation & Restrictions | Planned |
| Customization and permissions | Planned |
| Distribution and release preparation | Pending |

## Current technical baseline

- Python package structure, plugin registration, and navigation implemented.
- Native runtime validated on NetBox 4.4.9 / Python 3.12.16 within the tested scope.
- Network Documentation core creation and reuse scenarios validated.
- Redesigned Network Documentation workflow validated on the native
  NetBox 4.4.9 reference environment.
- Integrated VLAN Group, VLAN, and Prefix creation verified through
  the redesigned Confirmation Summary.
- Replay protection, concurrency, and remaining acceptance obligations require resolution.
- Native internationalization implemented for the reference NetBox language set.
- Network Documentation messaging improvements have been implemented and functionally validated within the tested scope.
- Broader compatibility and release readiness remain unverified.

The development baseline has moved to NetBox 4.7.7.
Legacy scope form compatibility has been removed.
Native scope selection, dependent VLAN filtering, and preview
behavior have been validated within the tested scope.
Creation and restricted-user regression validation remain outstanding.

## Outstanding foundation obligations

| Issue | Activity | Disposition |
|---|---|---|
| #5 | Plugin Landing Page | Deferred until meaningful functional content exists. |
| #6 | Native Installation | Retained in backlog. |
| #7 | Automated Testing and CI | Planning completed; implementation deferred. |
| #8 | Compatibility and Installation Validation | Incremental and formal pre-release validation. |
| #9 | Release Preparation | When a suitable release candidate exists. |

## Network Documentation — Remaining work

| Issue | Scope |
|---|---|
| #23 | Complete Network Documentation functional acceptance. |
| #25 | UI/UX implementation and scoped runtime validation completed; review and integration pending. |
| #26 | Selector performance investigation and optimization. |
| #27 | Security, authorization, execution integrity, and remaining acceptance obligations. |

Independent native custom-field handling for new VLAN and VLAN Group
objects has been implemented and functionally validated under ND-AC-004
on the NetBox 4.4.9 reference environment.

The implementation reuses native NetBox form rendering, validation,
permission filtering, and confirmation value rendering. Custom-field
values remain independent across Prefix, VLAN, and VLAN Group objects.

Duplicate feedback, warning acknowledgement, confirmation recovery,
and native validation feedback have been improved.

The redundant validation-message substitution layer and custom CIDR
validation have been removed in favor of native behavior.

Workflow-specific validation feedback and creation outcome
notifications have been implemented. All four core creation and
reuse scenarios have been validated.

Notification identifiers and links were also verified in an isolated
test without object view permissions. Full restricted-user workflow
validation remains outstanding.

Remaining functional acceptance obligations require explicit
reconciliation with Issue #27 and Project Control.

Representative native scope validation and VLAN Group permission
behavior have been confirmed. Confirmation expiration was validated
using simulated elapsed time.

Restricted-object selection was not retested after removal of the
custom validation layer. Potential disclosure through native validation
errors and errors associated with non-rendered fields require review.
Creation failure presentation and transactional rollback were not
revalidated during the messaging activity.

Functional baseline integration does not constitute complete
functional acceptance or release readiness.

## Outstanding technical validation

- Rebuild distribution artifacts from the final release revision.
- Validate native wheel installation.
- Before v1.0.0, validate fresh installations using the distributed
  Python package on supported native NetBox environments.
- Before v1.1.0, validate NetBox Docker installation using the same
  Python package and preserve native installation compatibility.
- Before v1.2.0, validate NetBox 4.8 compatibility.
- Verify installation, activation, dependencies, documented operational
  steps, and safe removal without instance-specific prerequisites or
  NetBox core modifications.
- Validate actual template and static resources in distribution artifacts.
- Validate rejection of unsupported NetBox versions.
- Execute outstanding quality and security checks.
- Verify full-history secret scanning coverage.
- Validate actual rollback procedures.
- Verify PyPI name availability before publication.

## Development environments

- Personal NetBox test VM.
- Workplace-hosted NetBox test VM.

Validate each environment independently before relying on it for development or compatibility claims.

## Active risks and limitations

| Risk | Treatment |
|---|---|
| Branch protection enforcement | Verify before public release. |
| Historical prototype ownership and accuracy | Verify suitability and obtain authorization before reusing proprietary code. |
| Limited NetBox and Python compatibility validation | Validate the targeted NetBox 4.7 series and supported Python versions before v1.0.0. |
| Deployment and release artifact validation | Validate remaining environments and distribution artifacts. |
| Vulnerability reporting channel | Establish before public distribution. |
| Authorization and data integrity | Complete validation of permissions, native constraints, custom fields, auditing, concurrency, replay protection, and rollback. Resolve mandatory merge blockers before integration. |

## Deferred project improvements

- Evaluate GitHub project management automation using least-privilege access.
- Preserve human approval of merges and releases.

## Definition of Ready

- Define scope, objectives, and acceptance criteria.
- Identify dependencies, risks, and required permissions.
- Ensure necessary validation environments are available.
- Obtain authorization before implementation.

## Definition of Done

- Fulfill applicable acceptance criteria.
- Complete required validation and resolve material blockers.
- Update affected documentation.
- Obtain maintainer review and merge where applicable.
- Verify integration and reconcile GitHub Issues and Projects.
- Explicitly document deferred work and limitations.

Implementation completion does not imply release readiness.