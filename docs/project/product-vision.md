# NetBox DocFlow — Product Vision & Conceptual Direction

Status: Conceptual discovery completed and integrated through PR #19; not a technical specification. Sources: [questionnaire PD-Q001–025](product-discovery-questionnaire.md), approved PAC-001–011, PC-CHECKPOINT-014, and maintainer-approved activity split (2026-12-14).

## Product identity and scope

DocFlow simplifies network documentation within NetBox by coordinating native object operations and reducing manual repetition. NetBox remains the source of truth. A modular documentation and workflow platform (PD-Q001, tentative preference C) is a useful direction, not a commitment to speculative modules. Simplification of native operations is the explicit philosophy (PD-Q002). The intended audience combines network, systems and infrastructure teams with the wider NetBox user community (PD-Q003); primary/secondary audience wording is an interpretation, not a separate approved requirement.

Primary objectives (PD-Q004): reduce documentation time, repetitive manual operations, inconsistent documentation practices, and complexity of multi-object workflows. Data integrity and existing safety obligations remain mandatory irrespective of priority ranking.

## Initial functionality and publication

IPAM is the sole current functional focus (PD-Q008). Founding use case (PD-Q010): documenting interconnections across sites without manually creating each prefix, VLAN and missing VLAN Group. Both ordinary single-destination networks and multi-destination interconnections are in scope for discovery (PD-Q011). Exact object rules, supported scopes, duplicates, attributes and UI remain open. No speculative functionality is committed.

First public release direction: a useful, mature, tested and documented collection of IPAM workflows (PD-Q009), not a foundation-only release. Exact release scope, version, dates and disposition of existing milestone dependencies are not established. All existing release gates remain. Other NetBox domains and external integrations are potential future directions only; documentation is the current exclusive focus (PD-Q006). No external infrastructure changes or collection are authorized.

## Product design and portability

- Native First, Custom When Necessary (PD-Q007): retain native visual and functional conventions; use custom elements only where justified.
- Flexible workflow interaction (PD-Q005): a tentative hybrid preference, with individual UI decisions deferred to actual features.
- Installation Independence (PD-Q011): general-purpose behavior across supported installations; no hardcoded organizational names, IDs, custom fields or deployment assumptions. Portability is not untested compatibility.
- Generic defaults with optional administrator-configurable conventions (PD-Q012); advanced policy profiles are not initial requirements.

## Operational safety

- Risk-based simulation (PD-Q013 revised D): mandatory or optional according to complexity and risk; existing multi-object preview, explicit confirmation, server-side validation and revalidation obligations retained. Earlier B answer superseded.
- Non-destructive reuse (PD-Q014): reuse existing objects without modifying them in creation workflows; warning and incompatibility criteria to be refined.
- Atomic multi-object writes (PD-Q015): all-or-nothing on failure, preserve pre-existing objects. Actual rollback, concurrency, error reporting and native constraints require design and testing.

## Authorization

PAC-001–011 are approved conceptually in the questionnaire. Combined functionality-level DocFlow and native authorization, native permissions as foundation, dynamic visibility, execution-authorized simulation, essential versus conditional permissions, native object constraints, no initial approval workflows, native auditing, delegated configuration administration and deny-by-default are the current direction. No separate simulation permission or parallel scope engine is intended. Server-side checks remain mandatory for direct URLs, auxiliary endpoints and operations. Technical feasibility, exact permission schema, change logging and practical validation remain pending.

## Remaining discovery and governance

The maintainer approved independently closable scopes: (1) Product Vision & Conceptual Discovery, (2) Historical Prototype & Functional Discovery, (3) Technical Feasibility & Development Planning, (4) DEC-011 & Global Execution Plan Revision. Later scopes require Project Control authorization. Historical report completion and analysis, detailed IPAM requirements, technical feasibility, compatibility/distribution, backlog and priorities remain outstanding. DEC-011 normative approval and revised plan approval are pending. STEP-010 is suspended as a standalone activity, not completed; Issues #5–9 and associated obligations remain unchanged. No implementation or release authorization is implied.


## Historical functional discovery refinement (2026-12-14)

PD-Q026–041 define the initial two IPAM documentation workflows; see [consolidation](../execution/historical-prototype-functional-discovery.md). The maintainer prioritizes working increments and practical feedback. Validation & Restrictions is an expressly requested complementary future direction following a working documentation increment, progressively alternating improvements; potential wider NetBox coverage is aspirational, not an expansion of current authorization. Native-first, generic defaults and PAC-001–011 remain mandatory. Detailed field behavior and architecture are deferred; no implementation or release approved.

## Technical feasibility and initial authorization staging (2026-12-14)

Under PC-CHECKPOINT-018, the maintainer approved the first Network Documentation increment, a native-first architecture without plugin-owned IPAM or permission models, and ND-AC-001–007. Initial authorization uses native NetBox permissions only; the additional DocFlow grant and delegated configuration administration are deferred, not abandoned. This limited staging amendment supersedes earlier initial-scope references to the full combined PAC model; native authentication, object restrictions, conditional permissions, server-side enforcement, auditing and deny-by-default for missing applicable native grants remain mandatory. See [approved implementation plan](../execution/technical-feasibility-development-planning.md). Runtime feasibility and implementation remain pending separate authorization. Interconnection Documentation and IDEA-003 remain future increments; DEC-011 and roadmap revision remain pending.
