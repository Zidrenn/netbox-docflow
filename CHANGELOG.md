# Changelog

All notable changes to NetBox DocFlow will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and the project follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

Release preparation and publication follow [RELEASING.md](RELEASING.md).

## [Unreleased]

### Added

- Internationalization aligned with all 16 native languages in the NetBox 4.4.9 reference environment.
- Plugin-specific translation catalogs for 15 non-English languages.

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

- Reused native NetBox translations and terminology wherever available.
- Adopted native Portuguese locale and Brazilian Portuguese terminology.

- Adopted native NetBox components throughout documentation workflows where suitable.
- Simplified project documentation and development governance.
- Adopted incremental, feature-driven development.
- Redesigned the DocFlow Overview and Network Documentation interfaces.
- Organized related fields into responsive cards and columns.
- Introduced collapsible optional Prefix sections.
- Replaced full-form dynamic refreshes with selective HTMX updates.
- Simplified native field-level validation feedback.
- Introduced a separate Confirmation Summary with preserved editing state.
- Added contextual warning acknowledgement and creation controls.
- Improved presentation of new objects and their associations.

### Fixed

- Unwanted unlabeled field entries in the VLAN Confirmation Summary.

- Unnecessary form flicker and viewport movement during dependent updates.
- Navigation to native validation errors.
- Loss of collapsible section state during preview.
- Browser reload behavior after intermediate preview operations.
- Redundant validation banners and confirmation presentation.

### Security

- Integrated native NetBox authentication and authorization.
- Added signed confirmation tokens and server-side revalidation.
- Integrated native change logging.

### Known limitations

- Translation catalogs have not received comprehensive native-speaker review.
- Native translation limitations may remain visible in reused NetBox components.
- Missing-message fallback behavior has not been independently validated.

- Full functional acceptance remains pending.
- Replay protection, concurrency, and remaining authorization safeguards require further validation.
- Selector performance investigation and optimization remain pending.
- Independent custom-field handling for new VLAN and VLAN Group
  objects remains outstanding.
- Fresh native and Docker installation validation remains pending.
- Compatibility validation is limited to NetBox 4.4.9 and Python 3.12.16.
- No public release is available.