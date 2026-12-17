# Changelog

All notable changes to NetBox DocFlow will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and the project follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

Release preparation and publication follow [RELEASING.md](RELEASING.md).

## [Unreleased]

### Added

- Initial Python package structure and native NetBox plugin registration.
- Native DocFlow navigation and authenticated Overview page.
- Network Documentation workflow.
- IPv4 and IPv6 prefix creation with native attributes and custom fields.
- Optional VLAN association and non-destructive reuse of existing VLANs.
- Integrated VLAN and VLAN Group creation with inherited scope.
- Dynamic, scope-aware object selectors.
- Native validation, preview, and explicit confirmation.
- Transactional multi-object creation.
- Standalone, runtime, and database integration tests.
- Development installation and contribution documentation.

### Changed

- Adopted native NetBox components throughout documentation workflows where suitable.
- Simplified project documentation and development governance.
- Adopted incremental, feature-driven development.

### Security

- Integrated native NetBox authentication and authorization.
- Added signed confirmation tokens and server-side revalidation.
- Integrated native change logging.

### Known limitations

- Full functional acceptance remains pending.
- Replay protection, concurrency, and remaining authorization safeguards require further validation.
- UI/UX and selector performance improvements remain pending.
- Compatibility validation is limited to NetBox 4.4.9 and Python 3.12.16.
- No public release is available.