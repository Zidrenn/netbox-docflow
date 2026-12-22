# Decision Register

**Scope:** Significant project, product, and architectural decisions and their rationale.
**Excludes:** Active rules, implementation details, execution records, and historical validation evidence.

## DEC-001 — Project Governance
Centralized project coordination with independent working sessions to maintain direction and continuity.

## DEC-002 — Branching Strategy
GitHub Flow was selected to support incremental development without unnecessary branching complexity.

## DEC-003 — Commit & Pull Request Standards
Consistent commits and focused pull requests support reviewability and traceability.

## DEC-004 — Versioning & Release Strategy
Semantic Versioning and controlled incremental releases provide predictable version evolution.

## DEC-005 — Quality & Release Gates
Evidence-based validation distinguishes work completion, integration, and release readiness.

## DEC-006 — Proactive Session Continuity
Concise handovers preserve context and reduce repeated work between sessions.

## DEC-007 — Python Packaging & NetBox Alignment
Modern Python packaging and official NetBox extension interfaces were selected to improve maintainability and compatibility.

## DEC-008 — Package Architecture
A flat Python package structure was selected to minimize complexity and support incremental development.

## DEC-009 — Proportional Engineering
Engineering effort should reflect project maturity, practical value, and change risk.

## DEC-010 — Git-based Editable Development
Git and editable installations were selected to simplify development and testing. Native wheel installation validation was deferred to release preparation.

## DEC-011 — Continuous Product Development
Incremental functional delivery and maintainer-directed priorities replace rigid sequential development.

## DEC-012 — Self-Contained Activity Closure
Each activity maintains its own documentation to prevent unfinished administrative work from passing to subsequent activities.

## Governance Simplification — 2026-12-17
The documentation structure and governance processes were simplified to reduce duplication, administrative overhead, and unnecessary validation.

Existing decisions remain historical context. Current requirements and rules are maintained in their respective authoritative documents.

## Deferred execution receipt storage — 2026-12-15

A plugin-owned execution receipt model was deferred to avoid
unnecessary NetBox database schema changes.

Evaluate native or less intrusive alternatives first.
Reconsider durable transactional receipt storage if no adequate
alternative exists.

The deferral does not waive replay protection or concurrency requirements.

## Native permission alignment - 2026-12-18

The maintainer confirmed that DocFlow must adapt to existing
NetBox permissions without requiring administrators to change
their permission model for the plugin.

Native object-level and conditional permissions remain authoritative.
Optional object creation permissions must not prevent unrelated
authorized functionality.

Native NetBox mechanisms take precedence over additional plugin
infrastructure. Durable execution receipt storage remains deferred.
Replay protection beyond the native baseline is not, by itself,
an integration blocker. Outstanding execution integrity requirements
remain subject to explicit reconciliation and validation.

## Native internationalization alignment - 2026-12-21

The maintainer confirmed that NetBox remains authoritative for
supported languages, locale identifiers, and terminology.

DocFlow follows native language preferences and reuses existing
translations wherever available. Plugin-specific catalogs complement
rather than replace native translations.

Independent language variants and translation settings were rejected
to preserve consistency with NetBox and reduce maintenance overhead.

English remains the source and fallback language.

## Mandatory Native First alignment - 2026-12-22

The maintainer strengthened Native First from a preference
to a mandatory architectural principle across DocFlow.

Native functionality takes precedence over custom implementations.
Redundant custom code and messages must be removed rather than
maintained alongside equivalent native functionality.

This decision reduces maintenance overhead, improves consistency
with NetBox, and avoids divergence from native behavior.

Custom implementations remain justified for workflow-specific
requirements and necessary safeguards without an adequate native
equivalent.

The authoritative implementation rules are maintained in
[architecture.md](architecture.md).

## Comprehensive validation feedback - 2026-12-22

The maintainer approved presenting all safely determinable validation
errors together while preserving native NetBox validation.

Independent validation must not be unnecessarily delayed by unrelated
field errors. Redundant general messages should be removed when native
field-level feedback already explains the same problem.

This approach reduces repeated correction cycles without weakening
native validation or authorization requirements.

The authoritative functional requirements remain in
[network-documentation.md](network-documentation.md).
