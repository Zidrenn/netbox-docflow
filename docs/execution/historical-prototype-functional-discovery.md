# Historical Prototype & Functional Discovery

Status: In progress — conceptual and functional discovery only.
Authorization: PC-CHECKPOINT-016, 2026-12-14; coordination: 00 — Project Control.
Branch: `docs/historical-prototype-functional-discovery`; base: `7c699d54fcd4ccd9b39ebf053db0ad688c181818`.

## Scope and execution approach

Apply DEC-001–010, DEC-012, CLS-001–010, CONT-001–010 and PAC-001–011. Preserve PKG-001–017, ARC-001–010, all 68 approved CI/CD planning elements and existing governance, risks and obligations. DEC-011 formalization and substantive Global Execution Plan revision remain pending. Predecessor Product Vision & Conceptual Discovery accepted at PC-CHECKPOINT-015; PRs #19 and #20 integrated; do not repeat predecessor reconciliation.

- HPF-001: repository readiness, canonical documentation and initial checkpoint.
- HPF-002: complete historical report reading, consolidated conceptual analysis and evidence classification.
- HPF-003: progressive collaborative IPAM questionnaire, continuing PD-Q026 after canonical confirmation.
- HPF-004: consolidate approved functional requirements, candidates, permissions and outstanding questions.
- HPF-005: documentary validation, maintainer-reviewed PR, maintainer merge, post-integration verification and self-contained closure under DEC-012.

## Acceptance criteria

| ID | Criterion | Initial status |
|---|---|---|
| HPF-AC-001 | Complete historical source reading and documented coverage | Pending |
| HPF-AC-002 | Consolidated conceptual analysis preserving evidence and contradictions | Pending |
| HPF-AC-003 | Historical functionality and evidence classification | Pending |
| HPF-AC-004 | Interactive IPAM functional discovery | Pending |
| HPF-AC-005 | Candidate functionality, approved conclusions and outstanding requirements | Pending |
| HPF-AC-006 | Preservation of approved principles, responses, risks and obligations | Pending |
| HPF-AC-007 | Self-contained closure, PR, maintainer merge and verified handover | Pending |

## HPF-CP-001 — Initial checkpoint

Verified main at exact base revision above; no open PRs returned; targeted branch search found no overlapping branch; authorized branch created from exact base. AGENTS, README, ROADMAP, CHANGELOG, documentation index, working protocol, decision register, Project Control, execution tracker, product vision, questionnaire, risks, ideas, historical plan and predecessor execution record retrieved or consulted. Some long documents were only partially visible in retrieval output; complete relevant sections before relying on them. Canonical questionnaire ending confirms PD-Q025 and approved PAC-001–011; preserve PD-Q013 superseded B and current D. Review earlier questions in full before continuing.

Both exact original Word reports located in maintainer Library:
- Source A: Relatorio_Plugin_NetBox_Estado_Atual_Reconciliado.docx, documentary revision 2026-10-20, Library version 1, 55373 bytes, predecessor reports 9 pages and full reading.
- Source B: Relatorio_Plugin_NetBox_Interligacoes_Validacao_Atualizado.docx, documentary revision 2026-10-20, Library version 1, 82484 bytes, predecessor reports 36 pages and partial reading.

Current activity full reading/visual coverage and consolidated analysis pending. Source A takes precedence for latest documented state, not runtime proof; preserve contradictions and historical validation evidence from B. Do not copy proprietary code or organizational data into repository. Original prototype targeted NetBox 4.6; current DocFlow evidence limited to NetBox 4.4.9 / Python 3.12.16 and foundation/navigation scope.

## Boundaries and preserved obligations

IPAM only: ordinary networks and multi-destination interconnections; prefixes, VLANs, VLAN Groups, VRFs, scopes, custom fields, naming, permissions, validation, simulation, atomic writes and UX. Native First, Custom When Necessary; installation independence; generic defaults and optional conventions; non-destructive reuse; risk-based simulation; combined native and functionality-level permissions. Modular and hybrid UI preferences remain tentative. No architecture selection, implementation, environment modifications, CI/CD execution, release, tag, direct main commit, issue disposition change or merge. No advancement to Technical Feasibility & Development Planning.

Preserve RISK-001–007 open, RISK-008 limited resolution, IDEA-001 deferred, IDEA-002 technical assessment, PC-013/014, Issues #5–9, suspended independent STEP-010, STEP-011–013 and STEP-006 technical obligations, environment synchronization, personal environment validation, Windows/OneDrive limitations, package metadata and clean artifact rebuild, native wheel/static resource validation, Ruff/pip-audit/Gitleaks, development dependency review, full-history secret scan, PyPI name availability, CI safeguards, PR template loading, applicable Project reconciliation, actual rollback, negative compatibility tests and release readiness. Preserve any additional canonical obligations. No technical obligation waived.

Working discussion Portuguese; official records English. Apply DEC-006 for intermediate continuity and DEC-012 for originating activity closure. No final Project Control acceptance invented.

## HPF-CP-002 — Historical source analysis

Text coverage: Source A pp. 1–9 and Source B pp. 1–36, all 45 pages retrieved and reviewed in this activity, including extracted tables and code listings. Source B read in four contiguous nine-page ranges. Raw-byte materialization and page-image retrieval were both denied by the Project file access mechanism; exclusively graphical content cannot be independently checked. No source files or proprietary code copied to GitHub. Source A is the latest reconciled documentary description, not verified deployed source. Source B preserves successive historical revisions; its earlier listings must not be used to restore the final implementation.

| Area | Consolidated findings and evidence |
|---|---|
| Objective and workflow | A §§1,4–5; B §§1–2,5,16–19: simplify coordinated native IPAM documentation. Normal one destination; interconnection at least two distinct typed destinations; same CIDR/VRF per destination, no persistent link object. |
| Scope | A §4; B §18: Region, Site Group, Site, Location, unscoped only in normal mode. Mixed types allowed, duplicate type+ID rejected, related scopes warned, no descendant expansion. Backend scenario coverage unverified. |
| Prefix/VRF | A §§5,8; B §§5.7,16.7–8,18.5,18.8: explicit mask, IPv4/IPv6, seven native attributes (status, VRF, role, pool, mark utilized, description, tags). Earlier rejection of host bits versus later CIDR normalization requires explicit future disposition. Exact CIDR/VRF preexistence blocks historical operation; other VRFs not blocked by that record; no dedicated overlap check documented. VRF enforce_unique blocks repetition; global uniqueness constraints must be respected. Historical VRF behavior confirmed by user, not exhaustive tests. |
| VLAN/groups | A §7; B §§5.7,16.6,17,18.4–6: VLAN originally required, later optional. Exact scope group search: zero propose authorized creation, one auto-select, several explicit choice (earlier blocked). VLAN lookup group+VID, non-destructive reuse, interconnection name mismatch blocks; separate tags for new VLANs, role/status derived from prefix, automatic scope-based uppercase description; historical naming conventions not future defaults. Shared cross-scope group selection not supported historically. Group creation confirmed in earlier revision; description confirmed by user, exhaustive cases unverified. |
| Custom fields | A §6; B §16: dynamic native prefix fields, signed schema fingerprint, revalidation, repeated populated unique value blocked. No automatic field creation. Type correction after recorded AttributeError; user reported apparent success. Complex types, required/default/hidden values, zero/false, schema changes, no-field scenario and persisted values not comprehensively verified. |
| UX | A §10; B §§5.8–10,17,18.7–9,19: native layout, dynamic destinations, separate mode reset preserving other inputs, row deletion, visible validation, asynchronous request invalidation; native role quick add modal documented, actual creation/selection unconfirmed. Earlier RadioNodeList, stale selector state and syntax faults corrected; final interface reported working, not exhaustive backend validation. |
| Authorization | A §11; B §§5.5,5.7,18: native add-prefix gate, destination view restrictions, conditional group/VLAN creation and visible reuse. Historical simulation did not consistently check every creation permission or validate all new models. PAC-001–011 supersede historical access concept for DocFlow; exact mechanisms pending. |
| Safety | A §§8–9; B §§5.7,16,18: plan/preview, explicit real-write confirmation, revalidation, atomic writes including tags, preserve reused objects, validation errors and generic unexpected-error feedback. No controlled rollback evidence; locks on destination/group objects do not globally serialize same CIDR/VRF across disjoint scopes. |
| Packaging/deployment | A §§2,12,15; B §§3–4,6–14,18.8–10: historical Docker build, import, system check and menu reported successful; static packaging omission and collection permission issue diagnosed. No current deployment reconfirmation, no installed/source byte comparison; final PluginConfig not confirmed because consolidated __init__ repeated package metadata. Prototype NetBox 4.6 reference is not DocFlow compatibility evidence. No automated test matrix or formal distribution demonstrated. |

Evidence classification: documented implementation is distinct from historical recorded validation (build/import/check, menu, earlier group creation, VRF behavior, VLAN description and corrected interface), preliminary report (custom-field creation after type correction), unverified scenarios (mixed destinations, all scopes, role quick add, complex fields, permissions, rollback, concurrency), historical limitations and contradictory/evolving evidence as above. No current runtime tests performed.

Conceptual candidates: preserve native coordinated workflows, optional VLAN association, dynamic custom fields, non-destructive reuse and atomicity; improve duplicate rules, group discovery, descriptions and validation; replace hardcoded conventions and original permission approach with approved generic configuration and PAC; reassess workflow boundaries and UX; do not adopt historical deployment coupling or source code. These are assistant recommendations, not new maintainer-approved requirements.

HPF-AC-001 partial: text coverage complete, visual/raw access blocked. HPF-AC-002/003 analysis documented within accessible evidence; final acceptance subject to limitation disposition and review. HPF-AC-004/005/007 pending; HPF-AC-006 ongoing. Continue questionnaire only within approved scope, preserve all previous responses and outstanding obligations. No technical implementation or definitive architecture.


## HPF-CP-003 — Functional discovery consolidation

Maintainer approved ending the questionnaire at PD-Q041 and proceeding to closure (2026-12-14, “avança”). PD-Q001–025 and PAC-001–011 preserved; PD-Q026–041 are recorded in [the canonical questionnaire](../project/product-discovery-questionnaire.md). No further conceptual questions required for the initial increment.

| Functional area | Approved initial direction | Traceability |
|---|---|---|
| Portfolio | Two tools only: Network Documentation and Interconnection Documentation; independent direct menu access; no redundant native tools | PD-Q026–028, 040–041 |
| Objects and scopes | Native Prefix, optional VLAN and VLAN Group, existing VRF; Region, Site Group, Site, Location; unscoped ordinary network; no descendant expansion | PD-Q028–029 |
| CIDR and duplicates | Reject host bits; same CIDR/VRF/scope ordinary creation blocked; different scope warn and confirm, different VRF normal, native constraints prevail; compatible interconnection reuse only | PD-Q030–032 |
| Fields | Applicable native attributes and dynamic native custom fields per object, independent values; no imposed conventions | PD-Q033–034, 039 |
| VLAN and groups | Detect by VID within explicitly selected exact-scope group; manual group selection even if one; authorized integrated group creation; reuse without changes | PD-Q035–038 |
| New VLAN attributes | Initially suggest Role/Tenant and compatible Status, editable; independent tags/custom fields; manual name/description; other field details deferred | PD-Q039.1–7 |
| Interconnections | Multiple distinct typed destinations; compatible reuse and missing object creation; mandatory simulation, confirmation, atomic execution; no persistent dedicated link model | PD-Q031, 040 |
| Safety and authorization | Native-first, PAC-001–011, risk-based simulation, revalidation, non-destructive reuse and atomic multi-object operations | PD-Q007, 012–015, PAC-001–011 |

Future candidates, not initial commitments: independent bulk IPAM operations, IP addresses/ranges, VRF creation, configurable field visibility and conventions, optional group automation, and progressive Validation & Restrictions management, potentially extending beyond IPAM only after separate authorization. Evaluate supported native enforcement and administration first; distinguish validation from generation and permissions. Alternate functional documentation and restriction increments after obtaining working documentation tools, with permission enhancements where justified; mandatory security cannot be deferred. First usable increment is not a public release. Maintainer explicitly prioritizes seeing and using working functionality over speculative conceptual detail.

Outstanding technical questions: version-specific official NetBox interfaces and native constraints (including duplicate/VRF policy and scope representation); permissions and native audit integration; custom field applicability, validation and uniqueness; simulation/revalidation and concurrency/rollback; deployment/test strategy; exact UI and field-level behavior; restriction management supported interfaces and enforcement scope. These are future authorized work, not new architecture decisions. Preserve all earlier obligations and candidate distinctions.

## Pre-closure assessment

HPF-001–003 executed within recorded limitations; HPF-004 consolidated above. HPF-AC-002/003 satisfied for accessible documentary evidence, subject to source coverage limitation; HPF-AC-004 satisfied by approved questionnaire closure; HPF-AC-005 satisfied by consolidation; HPF-AC-006 documentary reconciliation in progress. HPF-AC-001 remains partial: all 45 pages of extracted text reviewed, raw Word/page images unavailable; no claim of complete visual inspection. CLS-010 requires explicit maintainer acceptance of this limitation or successful additional inspection before final closure. HPF-AC-007 pending full pre-merge reconciliation, maintainer merge, post-integration verification and handover. No implementation, definitive architecture, release or successor authorization. Proposed next activity is tightly scoped Technical Feasibility & Development Planning followed by DEC-011 and plan revision; Project Control must authorize separately.


## HPF-CP-004 — Pre-merge validation and accepted limitation

Maintainer explicitly accepted the disclosed visual inspection limitation on 2026-12-14 (“aceito”), in response to the proposal to accept the limitation and proceed with validation and PR creation under CLS-010. HPF-AC-001 satisfied with expressly accepted limitation, not full visual inspection. All 45 extracted text pages reviewed; exclusively graphical evidence remains unverified.

Pre-merge checks: canonical questionnaire main content preserved as prefix of working version; all 41 PD-Q identifiers and all 11 PAC identifiers present. Branch comparison confirms 11 documentation-only files, no code changes, no deletions and no divergence from main at review base 7c699d54fcd4ccd9b39ebf053db0ad688c181818. Issues #5–9 individually verified open; no disposition changes. GitHub Project fields not directly inspectable (RISK-002); no Project status transition required for this documentation activity. Decision Register and working protocol remain unchanged; DEC-011 formalization and plan revision pending. All existing risks and technical obligations preserved. IDEA-003 records the requested future restrictions direction; identifier assigned for traceability, not a new implementation authorization.

HPF-AC-002–006 satisfied within documentary scope. HPF-AC-007 pending maintainer PR review, squash merge, integrated file verification, branch cleanup and final handover. No runtime tests required for this documentation-only change; no technical readiness claim. HPF-005 remains open until post-merge reconciliation under DEC-012. No successor activity authorized.
