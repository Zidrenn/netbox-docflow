# Product Vision

**Scope:** Product vision, objectives, functional direction, and general requirements.
**Excludes:** Technical architecture, detailed feature specifications, and execution planning.

## Vision

NetBox DocFlow simplifies network documentation by coordinating native NetBox operations and reducing manual repetition. NetBox remains the source of truth.

## Target audience

Network, systems, and infrastructure teams, and the wider NetBox community.

## Objectives

- Reduce documentation time and repetitive operations.
- Improve documentation consistency.
- Simplify multi-object workflows.
- Preserve data integrity.

## Functional direction

The initial focus is IPAM:

- Network Documentation.
- Interconnection Documentation.

Validation & Restrictions is a complementary future direction, developed progressively alongside documentation workflows.

## Product principles

- Native First, Custom When Necessary.
- Generic and installation-independent functionality.
- Optional administrator-configurable conventions.
- Incremental development driven by practical feedback.
- No unnecessary complexity or speculative functionality.

## Operational safety

- Risk-based simulation and explicit confirmation.
- Non-destructive reuse of existing objects.
- Atomic multi-object operations.
- Server-side validation and authorization.
- Native NetBox constraints and auditing.

## Permissions

Initially, use native NetBox permissions exclusively.

 Additional DocFlow permissions and delegated configuration administration are deferred until justified.

## Public release

The first public release should provide useful, mature, tested, and documented IPAM workflows rather than foundation-only functionality.

## Workflow design

- Provide independently accessible documentation tools.
- Choose forms or wizards according to workflow complexity.
- External infrastructure integrations are outside the current scope.

## Authorization principles

- Hide functionality when essential permissions are missing.
- Enforce conditional permissions according to the requested operation.
- Filter inaccessible objects and destinations.
- Require execution permissions for simulation.
- Use native auditing and verify actor attribution.
- No additional end-user approval workflows initially.

## Feedback classification

- Success: validation passed.
- Information: context without additional acknowledgement.
- Warning: explicit acknowledgement required.
- Error: execution blocked.

## Internationalization

- Follow the languages, language codes, and terminology natively
  supported by NetBox.
- Respect native NetBox user language preferences.
- Reuse native translations whenever available.
- Maintain translations for DocFlow-specific messages.
- Use English as the source and fallback language.
- Preserve native terminology, including regional language conventions.
- Follow native NetBox translation limitations without introducing
  plugin-specific overrides for core components.
- Do not introduce independent language settings or variants.
- Preserve administrator-defined custom field names and labels.
- Maintain language coverage according to supported NetBox versions.
