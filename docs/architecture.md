# Technical Architecture

**Scope:** Technical architecture, packaging, development environments, and integration with NetBox.
**Excludes:** Product requirements, detailed functional specifications, and execution history.

## Architecture principles

- Follow official, version-specific NetBox development guidance.
- Use supported plugin interfaces.
- Never modify NetBox core.
- Native First, Custom When Necessary is mandatory.
- Reuse existing native NetBox and Django functionality whenever applicable, including models, forms, fields, widgets, selectors, permissions, validation, error messages, translations, templates, and UI components.
- Introduce custom implementations only when native functionality cannot satisfy an actual DocFlow requirement.
- Remove redundant custom code, templates, helpers, and translations when native functionality replaces them.
- Preserve authorization, confidentiality, data integrity, and transactional safeguards when simplifying implementations.
- Keep dependencies minimal.
- Introduce modules only when required.

## Python packaging

- Distribution name: `netbox-docflow`.
- Python package: `netbox_docflow`.
- Use a flat package layout.
- Use `pyproject.toml` as the authoritative packaging configuration.
- Use setuptools as the build backend.
- Read version metadata from the installed distribution.
- Use explicit package discovery and package-data configuration.
- Keep build and development dependencies separate from runtime dependencies.
- Do not install or upgrade NetBox or Django through plugin dependencies.
- Build wheel and source distributions.

## Resources

Use namespaced resource directories:

- `netbox_docflow/templates/netbox_docflow/`
- `netbox_docflow/static/netbox_docflow/`

Verify resource inclusion in distribution artifacts.

## Development and test environments

- Development workstations author and publish changes.
- Authorized test instances consume published revisions.
- Maintain a dedicated plugin checkout outside NetBox core.
- Use Git-based editable installations during development.
- Verify repository state, working tree cleanliness, and service-account access before updating.
- Preserve the previous working revision for rollback.
- Synchronize test checkouts using fast-forward-only updates.
- Reinstall when packaging metadata or dependencies change.
- Perform required migrations, static collection, and service restarts when authorized.
- Run native NetBox system checks before restarting services.
- Verify the running plugin after installation or updates.
- Record tested revisions, runtime versions, installation methods, and results.
- Use isolated or sanitized test data and least-privilege credentials.
- Validate compatibility independently across environments.

## Compatibility baseline

- Historical NetBox reference: 4.4.9.
- Historical Python requirement: `>=3.12,<3.13`.
- Current development reference: NetBox 4.7.7 / Python 3.12.16.
- Target NetBox series: 4.7.x.
- Development NetBox bounds: 4.7.0 through 4.7.99.
- Python package requirement: `>=3.12,<3.15`.
- NetBox versions earlier than 4.7 are outside the support target.
- Use the native combined scope field without legacy form adapters.

Development bounds permit compatibility testing and do not establish
verified public support. Release bounds require compatibility evidence.

## Plugin registration

- Use the native NetBox PluginConfig interface.
- Configuration class: `NetBoxDocFlowConfig`.
- Plugin identifier: `netbox_docflow`.
- Display name: NetBox DocFlow.
- Base URL: `docflow`.
- Derive the plugin version from installed distribution metadata.
- Declare NetBox version bounds according to validated compatibility.
- Introduce plugin settings only when functionally required.
- Activate the plugin through the native NetBox PLUGINS configuration.
- Preserve existing plugin configurations.
- Back up affected configuration before operational changes.

## Navigation and views

- Use native NetBox navigation components and grouped menus.
- Use named URL routes within the plugin namespace.
- Extend native NetBox templates and layouts.
- Require server-side authentication for plugin views.
- Enforce applicable native permissions on views and endpoints.
- Restrict menu visibility according to functionality permissions.
- Allow authenticated users to access informational pages without additional object permissions.
- Avoid custom UI components when suitable native components exist.

## Functional architecture

- Separate presentation, authorization, validation, planning, and persistence where appropriate.
- Extend native forms and models only with the additional coordination required by DocFlow workflows.
- Verify supported extension interfaces before reusing internal NetBox components.
- Introduce shared services only when justified by actual functionality.
- Avoid plugin-owned IPAM models, permission models, and speculative frameworks in the initial scope.
- Use native selection endpoints where authorization requirements are satisfied.

## Network Documentation presentation

- Use selective HTMX updates for dependent form regions.
- Preserve unaffected fields, collapsible sections, and viewport position.
- Use HTMX POST requests for intermediate preview operations without
  changing browser navigation history.
- Present the editable form and Confirmation Summary as separate
  visual states within the same page.
- Preserve submitted values when returning from the summary to editing.
- Discard the displayed review token when returning to editing.
- Keep presentation values separate from the signed review snapshot.
- Submit final creation through a conventional POST request.
- Preserve server-side authorization, validation, and confirmation
  requirements independently of client-side controls.
- Do not introduce persistent storage solely for presentation state.

## Authorization and persistence

- Enforce native object permissions and constraints on the server.
- DocFlow must adapt to existing NetBox permissions rather than require
  administrators to adapt their permissions to DocFlow.
- Do not require plugin-specific permission configuration.
- Evaluate permissions independently for each object type and action.
- Do not require unrelated permissions for authorized functionality.
- Adapt interface controls to native permissions without relying on
  client-side controls for authorization.
- Validate submitted object identifiers and proposed attributes.
- Apply conditional permissions according to the requested operation.
- Prevent disclosure of inaccessible objects.
- Deny execution when authorization cannot be safely established.
- Keep simulation free of persistent side effects.
- Revalidate data and permissions before persistence.
- Execute multi-object writes atomically.
- Handle database integrity errors safely.
- Assess concurrency risks beyond transaction atomicity.
- Preserve native change logging and actor attribution.

## Internationalization

- Use native Django and NetBox internationalization mechanisms.
- Resolve translations through the active NetBox language context.
- Use English source messages as stable translation identifiers.
- Reuse native NetBox and Django translations whenever available.
- Maintain plugin-specific translations only for messages that require a DocFlow-specific implementation.
- Remove obsolete catalog entries and regenerate compiled catalogs when their source messages are removed.
- Store plugin-specific catalogs under
  `netbox_docflow/locale/<language>/LC_MESSAGES/`.
- Follow native NetBox locale identifiers.
- Use `pt` and native Brazilian Portuguese terminology rather than
  maintaining an independent `pt_PT` catalog.
- Include source `.po` and compiled `.mo` catalogs in package data.
- Preserve interpolation placeholders and applicable plural rules.
- Keep translated presentation separate from functional identifiers,
  authorization, validation, and signed confirmation data.
- Do not introduce external runtime translation services or additional
  internationalization runtime dependencies.
- Validate catalog completeness, compilation, runtime resolution,
  and consistency with native NetBox translations.
- Use representative visual validation and automated language coverage
  checks to avoid unnecessary repetitive manual testing.
