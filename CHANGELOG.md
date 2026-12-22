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
- Independent native custom-field handling for new VLAN and VLAN Group objects.
- Dynamic, scope-aware object selectors.
- Native validation, preview, and explicit confirmation.
- Transactional multi-object creation.
- Standalone, runtime, and database integration tests.
- Development installation and contribution documentation.

### Changed

- Reused native NetBox translations and terminology wherever available.
- Adopted native Portuguese locale and Brazilian Portuguese terminology.

- Established mandatory Native First alignment throughout documentation workflows.
- Simplified project documentation and development governance.
- Adopted incremental, feature-driven development.
- Redesigned the DocFlow Overview and Network Documentation interfaces.
- Organized related fields into responsive cards and columns.
- Introduced collapsible optional Prefix sections.
- Replaced full-form dynamic refreshes with selective HTMX updates.
- Reused native validation messages and removed redundant custom error substitution.
- Replaced custom CIDR validation with native NetBox prefix validation.
- Removed obsolete validation messages and associated translations.
- Introduced a separate Confirmation Summary with preserved editing state.
- Added contextual warning acknowledgement and creation controls.
- Improved duplicate prefix feedback with permission-filtered contextual details and object links.
- Improved feedback for expired, changed, and invalid confirmations.
- Extended confirmation validity to 60 minutes.
- Improved transactional creation failure feedback.
- Added permission-aware success feedback identifying created and reused objects.
- Improved independent VLAN ID range validation alongside unrelated form errors.
- Improved presentation of new objects and their associations.

### Fixed

- Unwanted unlabeled field entries in the VLAN Confirmation Summary.

- Unnecessary form flicker and viewport movement during dependent updates.
- Navigation to native validation errors.
- Loss of collapsible section state during preview.
- Browser reload behavior after intermediate preview operations.
- Redundant validation banners and confirmation presentation.
- Duplicate general errors for required custom fields.
- Corrupted characters in 63 translations across 14 language catalogs.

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
- Core creation and reuse notifications have been functionally validated.
- Notification permission filtering was validated in isolation, not through
  the complete restricted-user creation workflow.
- Comprehensive simultaneous validation error coverage remains unverified.
- Automated tests do not comprehensively cover native form validation,
  authorization, or transactional rollback.
- Restricted-object error disclosure and non-rendered field errors require review following native validation alignment.
- Creation failure presentation and rollback were not revalidated during the messaging activity.
- Fresh native and Docker installation validation remains pending.
- Compatibility validation is limited to NetBox 4.4.9 and Python 3.12.16.
- No public release is available.