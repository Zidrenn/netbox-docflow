# NetBox DocFlow Roadmap

**Scope:** Future product direction and planned enhancements.
**Excludes:** Current execution status, detailed task tracking, and release procedures.

Development priorities evolve according to practical feedback.
Features are not commitments to specific versions or release dates.

## Network Documentation

- Guided IPv4 and IPv6 prefix creation.
- Optional VLAN association and VLAN Group creation.
- Native scopes, attributes, and custom fields.
- Independent custom-field support for new VLAN and VLAN Group objects,
  including applicable field visibility, required values, native validation,
  confirmation presentation, and persistence.
- Improved native UI integration and object selection.

## Interconnection Documentation

- Document the same prefix across multiple distinct scoped destinations.
- Support mixed native scope types, excluding unscoped destinations.
- Create or reuse compatible VLANs and VLAN Groups.
- Expand existing interconnections by creating missing objects only.
- Block ambiguous or incompatible reuse.
- Require simulation, confirmation, revalidation, and atomic execution.
- Avoid dedicated persistent interconnection models initially.

## Validation & Restrictions

- Provide accessible management of native validation and restriction mechanisms.
- Assess enforcement scope, permissions, security, and compatibility.
- Alternate documentation and restriction improvements according to practical needs.

## Advanced IPAM

- IP Address creation.
- IP Range creation.
- VRF creation.
- Additional documentation workflows.

## Customization

- Configurable naming and description policies.
- Configurable field visibility.
- Improved configuration validation and usability.

## Permissions & Auditing

- Functionality-level permissions.
- Delegated configuration administration.
- Optional operation history.

## Distribution

| Planned release | Distribution and compatibility scope |
|---|---|
| v1.0.0 | Native installation on NetBox 4.7.x. |
| v1.1.0 | Add NetBox Docker support using the same Python package. |
| v1.2.0b1 | Experimental NetBox 4.8 compatibility. |
| v1.2.0 | Stable NetBox 4.8 compatibility while retaining 4.7 support. |

All release targets remain subject to validation and maintainer approval.

- Python package distribution.
- Evaluate PyPI publication.

## Future direction

Additional independent modules may be introduced based on
user needs, practical experience, and community feedback.