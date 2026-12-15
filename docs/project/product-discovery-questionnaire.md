# Product Discovery Questionnaire

Status: Consolidated conceptual discovery record — integrated through PR #19; tentative preferences remain tentative. See execution record for final closure evidence.
Activity: [Product Discovery & Development Direction](../execution/product-discovery.md).
Authorization: PC-CHECKPOINT-014. Date opened: 2026-12-14.

## Method

Record each question, alternatives, maintainer response, interpretation and status incrementally. Distinguish tentative preferences, explicit choices, assistant proposals and approved requirements. Material conclusions require explicit approval; earlier answers may be reconsidered. English translations summarize the Portuguese discussion; original short responses are retained for provenance. No feature or architecture authorization is implied.

## PD-01 — Product Vision, Target Users & Use Cases

### PD-Q001 — Product identity

Question: What should NetBox DocFlow become over the next one or two years?

- A — Network Documentation Toolkit: independent tools simplifying specific operations.
- B — Network Documentation Workspace: centralized end-to-end documentation processes involving multiple NetBox objects.
- C — Modular Documentation & Workflow Platform: combine individual tools and potentially integrated workflows, allowing independent modules to evolve.

Assistant recommendation: C, for incremental delivery and extensibility.

Maintainer response: “talvez a C” (perhaps C).

Status: Preliminary preference for C; not a final product decision. Module names, boundaries and shared services shown in the discussion were illustrative, not approved.

### PD-Q002 — Product philosophy

Question: How far should DocFlow extend beyond native NetBox functionality?

- A — Simplification: facilitate existing NetBox operations, centralize forms and reduce steps.
- B — Simplification and new capabilities: additionally introduce non-native capabilities, potentially with plugin-owned data models when justified.
- C — No predetermined functional limitation: any capability adding value to network management and documentation while preserving NetBox integrity and integration.

Assistant recommendation: B, potentially evolving toward C.

Maintainer response: “a minha ideia será na resposta A” (my idea is option A).

Status: Explicit choice of A for current product philosophy. The assistant recommendation is not adopted. Interpretation: the modular platform preference is compatible with a focus on simplifying native operations; no independent new capability or plugin-owned data model is approved by this answer. Do not infer a permanent prohibition on all plugin-owned configuration or technical metadata; clarify when relevant.

## Current questionnaire checkpoint — PD-CP-002

PD-Q001 and PD-Q002 answered; no material consolidated product decision finalized. Maintainer explicitly requested persistent Git documentation of questionnaire answers. Continue with PD-01, clarifying intended users and practical use cases. Historical analysis and execution reconciliation remain pending as recorded in the execution record.

### PD-Q003 — Target users

Question: Who is NetBox DocFlow intended for?

- A — Network technicians and engineers.
- B — Network, systems and infrastructure teams.
- C — Any NetBox user, regardless of technical domain.
- D — Users with different experience levels, including limited NetBox experience.

Assistant recommendation: C, with initial functionality particularly relevant to network teams.

Maintainer response: “B/C”.

Status: Explicit combined preference for B and C. Assistant interpretation: network, systems and infrastructure teams are the primary audience, with other NetBox users as a potential secondary audience. This distinction is proposed, not separately approved. Effective access should depend on permissions rather than professional domain; detailed authorization remains subject to IDEA-002 discovery. No assumption about novice-user support is made.

## Questionnaire checkpoint — PD-CP-003

PD-Q001–003 answered. Continue PD-01 with primary use cases and practical pain points. Earlier responses and outstanding discovery obligations remain unchanged.

### PD-Q004 — Primary purpose

Question: Which problems should DocFlow primarily address?

- A — Reduce the time required to document infrastructure.
- B — Reduce repetitive tasks and manual operations.
- C — Ensure documentation consistency and standardization.
- D — Reduce human error and data inconsistencies.
- E — Simplify operations involving multiple NetBox objects.
- F — Facilitate organization-specific conventions and policies.

Assistant recommendation: B, C and E as differentiators, with time and error reduction as potential benefits.

Maintainer response: “A, B, C e E”.

Status: Explicit selection of A, B, C and E as primary objectives, without a specified ranking. D and F were not selected as primary objectives; this does not exclude them or waive existing data integrity and configuration obligations. No new functionality or architecture is approved by this response.

## Questionnaire checkpoint — PD-CP-004

PD-Q001–004 answered. Continue PD-01 with practical use cases. Earlier responses and outstanding discovery obligations remain unchanged.

### PD-Q005 — Workflow philosophy

Question: How should users interact with DocFlow tools?

- A — Single-page form.
- B — Step-by-step wizard.
- C — Hybrid approach, selected according to workflow complexity.

Assistant recommendation: C, favoring A where practical.

Maintainer response: “a C pode ser interessante, porém, acho que isto vamos descobrindo à medida que formos fazendo e falando”.

Status: Tentative preference for C, explicitly subject to ongoing discovery and discussion during development. No mandatory interaction pattern or final UI design is approved. Assistant interpretation: prefer simplicity and native NetBox conventions, assess each workflow individually and avoid premature UI decisions.

## Questionnaire checkpoint — PD-CP-005

PD-Q001–005 answered. Continue PD-01, focusing on product boundaries and practical use cases rather than premature implementation details. Preserve all earlier responses and pending discovery obligations.

### PD-Q006 — Product boundaries

Question: Should DocFlow focus exclusively on documentation within NetBox, or potentially interact with external network infrastructure?

- A — Documentation and NetBox object management only.
- B — Documentation and read-only external information collection.
- C — Documentation, information collection and infrastructure changes.
- D — Documentation as the initial focus, leaving future external integrations open.

Assistant recommendation: A or D, recognizing the security, responsibility and complexity differences between documentation automation and infrastructure automation.

Maintainer response: “ok pode ser a D, por agora não tenho qualquer outra visão a não ser exclusivamente a documentação mas quem sabe...”

Status: Explicit selection of D, clarified by the maintainer. The current product vision is exclusively documentation-oriented. Future external integrations are neither planned requirements nor permanently excluded; any such proposal requires separate assessment and authorization. No external collection, infrastructure changes or speculative integration architecture is approved. The latter is an assistant interpretation consistent with proportional engineering.

## Questionnaire checkpoint — PD-CP-006

PD-Q001–006 answered. Continue PD-01 with practical use cases and initial functional priorities, without prematurely fixing implementation details. Preserve previous answers and all pending discovery obligations.

### PD-Q007 — Native NetBox experience

Question: To what extent should DocFlow preserve the native NetBox visual and functional experience?

- A — Fully follow native NetBox appearance and components.
- B — Prefer native components and introduce custom elements when they add value.
- C — Develop an independent visual identity integrated into NetBox.

Assistant recommendation: B.

Maintainer response: “estou com sentimentos mistos entre a A e B, porque de facto eu quero que o user sinta que esta no mesmo sitio, contudo, sim pode haver certos pormenores que o netbox ainda nao faca ou nao tenha... fiquemos pela B mas nunca esquecendo que o foco é seguir sempre a A”.

Status: Explicit selection of B with A as the primary guiding principle. Users should feel they remain within NetBox. Custom elements are permissible where native capabilities are insufficient, not as the default. Assistant-proposed formulation: Native First, Custom When Necessary. Prefer native components, maintain visual and functional consistency, justify custom elements by concrete needs, avoid purely cosmetic divergence, and preserve the existing prohibition on modifying NetBox core. No specific component, layout or technical implementation is approved.

## Questionnaire checkpoint — PD-CP-007

PD-Q001–007 answered. Continue with practical use cases and functional priorities. Preserve earlier answers and outstanding discovery obligations.

### PD-Q008 — Functional scope

Question: Which NetBox areas should be considered for future DocFlow functionality?

- A — IPAM.
- B — DCIM.
- C — Connectivity.
- D — Virtualization.
- E — Wireless.
- F — VPN.
- G — Tenancy.
- H — Cross-domain operations.
- I — All areas, without predetermined functional restrictions.

Assistant recommendation: I, starting with IPAM.

Maintainer response: “é possivel que a resposta de facto seja a I, porém, aos dias de hoje apenas tenho objetivo e ideias para o ipam... depois de ter o ipam num estado que acho pronto a ser publicado quem sabe faça mais coisas em outras areas”.

Status: I is a tentative long-term possibility; IPAM is the sole current functional focus and development priority. Other domains are possible future areas, not approved requirements or committed backlog items. The maintainer intends to mature IPAM to a state considered suitable for publication before potentially expanding into other areas. Assistant interpretation: avoid speculative modules, scaffolding or unnecessary complexity while preserving reasonable extensibility. The exact publication scope and release readiness remain subject to maintainer approval and existing release gates; no assumption that all possible IPAM features must be implemented before publication.

## Questionnaire checkpoint — PD-CP-008

PD-Q001–008 answered. Continue discovery with concrete IPAM use cases, informed by the historical prototype analysis. Preserve earlier answers and outstanding discovery obligations.

### PD-Q009 — Publication strategy

Question: When should the first public DocFlow release take place?

- A — Foundation Release: publish the basic plugin structure without functional IPAM workflows, as originally planned.
- B — First Functional Release: publish once at least one complete IPAM functionality is tested and documented.
- C — IPAM Product Release: publish when a collection of IPAM functionalities offers sufficient maturity and practical utility.

Assistant recommendation: C, with incremental internal development and validation.

Maintainer response: “C”.

Status: Explicit selection of C as the preferred publication strategy. First public release should provide a sufficiently useful and mature collection of IPAM functionality, tested and documented. Exact release scope, version and readiness remain to be determined and approved. No arbitrary publication date, tag, release or distribution is authorized. Existing quality, security, compatibility, installation and release obligations remain intact. The roadmap and Global Execution Plan amendments remain subject to explicit approval through the DEC-011 process; existing issues and dependencies are not modified by this response.

## Questionnaire checkpoint — PD-CP-009

PD-Q001–009 answered. Continue discovery with concrete IPAM use cases and the maintainer's own functional ideas. Preserve all prior answers and outstanding discovery obligations, including full complementary historical report reading and STEP-009 administrative reconciliation.

### PD-Q010 — IPAM functional vision

Question: What IPAM functionality would the maintainer like DocFlow to provide? Open-ended discovery, without predefined options.

Maintainer response: The original motivation is documenting interconnections between multiple sites. Today the same prefix is created separately for each site, together with the associated VLAN and, when absent, its VLAN Group. Repeating this process for ten sites illustrates the manual workload. Other documentation ideas may emerge later, but this is the current functional objective.

Status: Explicit initial use case and motivation. Prioritize exploration of coordinated native Prefix, VLAN and VLAN Group creation and association for multi-site interconnection documentation. The assistant identifies this as the founding use case and proposes reducing repetitive manual work through an integrated workflow. Illustrative scenario: ten sites requiring all three objects each could involve thirty individual object creations, while DocFlow aims to coordinate these through one workflow; actual object counts depend on existing objects and final requirements. No technical implementation, duplicate-prefix policy, scope expansion, UI design, or additional feature is approved by this response. Preserve native data integrity and permission requirements. Further IPAM ideas are open for future discovery, not mandatory speculative backlog items.

## Questionnaire checkpoint — PD-CP-010

PD-Q001–010 answered. Founding IPAM use case identified. Next: distinguish ordinary single-destination network documentation from multi-destination interconnection documentation and explore their relationship, subject to complete historical report analysis. Full complementary report reading and STEP-009 administrative reconciliation remain pending. Preserve all prior responses, governance and release obligations.

### PD-Q011 — Network documentation workflow

Question: Should DocFlow provide an interconnection-only tool or a network documentation tool covering both ordinary networks and interconnections?

- A — Interconnection documentation only.
- B — Network documentation covering both ordinary single-destination networks and multi-destination interconnections.

Assistant recommendation: B, because much of the underlying workflow is useful in both scenarios.

Maintainer response: “B, o plugin deverá seguir um caminho de versatibilidade tanto no que ele faz tanto em qual netbox está instalado... não deverá suprir apenas as necessidades do meu netbox mas sim ser geral para um desconhecido instalar no seu netbox”.

Status: Explicit selection of B. The maintainer additionally establishes a general-purpose product direction: versatility in functionality and across NetBox installations, rather than meeting only the needs of the maintainer's own instance. Assistant-proposed principle: Installation Independence. Avoid hardcoded organization-specific naming conventions, object identifiers, custom fields and deployment assumptions; adapt to supported native models, configuration and permissions. Portability is an objective, not a claim of compatibility with untested NetBox versions or deployment methods. Detailed configuration, scope handling, custom-field support and compatibility requirements remain to be explored. Preserve DEC-007, existing compatibility obligations and release gates. No implementation authorized.

## Questionnaire checkpoint — PD-CP-011

PD-Q001–011 answered. Both ordinary network and interconnection documentation are within the intended initial workflow scope. General-purpose, installation-independent product direction explicitly identified. Next: explore configurable organization-specific conventions and generic defaults. Full complementary historical report reading and STEP-009 administrative reconciliation remain pending. Preserve all prior responses and obligations.

### PD-Q012 — Customization & configuration

Question: How should DocFlow accommodate organization-specific conventions?

- A — Generic behavior without automatic conventions.
- B — Generic behavior with optional administrator-configurable conventions.
- C — Advanced policy and configuration profiles with different behavior by scope or user group.

Assistant recommendation: B, leaving C as a future possibility. Illustrative VLAN naming and description templates were presented, not approved as specific settings or UI designs.

Maintainer response: “concordo B, quem sabe mais tarde a C”.

Status: Explicit selection of B; C remains a possible future enhancement, not a current requirement or committed backlog item. Generic behavior should not depend on organization-specific conventions; optional administrator configuration may accommodate differing organizational requirements. Exact configuration mechanisms, defaults, permissions and templates remain subject to feature-level discovery and approval. No implementation authorized.

## Questionnaire checkpoint — PD-CP-012

PD-Q001–012 answered. Continue with high-level operational safety and permission discovery. Preserve earlier responses and all outstanding obligations, including full complementary historical report reading and STEP-009 administrative reconciliation.

### PD-Q013 — Simulation & execution

Question: Should simulation be optional or mandatory before write operations?

- A — Direct execution after validation.
- B — Simulation available but optional.
- C — Mandatory simulation before every write operation.
- D — Mandatory or optional simulation depending on complexity and risk.

Assistant recommendation: D, particularly favoring mandatory simulation for multi-object workflows.

Maintainer response: “eu acho que será a B, deverá ser sempre opcional”.

Status: Explicit selection of B; simulation should always be optional, including multi-object workflows. Server-side validation, effective permission checks and existing explicit write confirmation requirements are not waived. Material reconciliation required: AGENTS.md currently requires dry-run planning and explicit confirmation for multi-object writes. Distinguish mandatory internal planning/revalidation from an optional user-facing dry-run; submit any necessary amendment to the existing documented safety policy for explicit maintainer approval before implementation. The assistant proposes retaining explicit execution confirmation; exact UI and confirmation mechanism remain open. No existing governance rule is silently superseded and no implementation is authorized.

## Questionnaire checkpoint — PD-CP-013

PD-Q001–013 answered. Continue with existing-object handling and operational integrity before detailed IDEA-002 discovery. Preserve previous answers and outstanding obligations, including full complementary report reading and STEP-009 administrative reconciliation. Track the simulation policy reconciliation for final product and governance review.

### PD-Q013 — Maintainer revision (superseding response)

Maintainer correction: “alias desculpa, concordo contigo D Simulação obrigatória ou opcional, dependendo da complexidade e do risco da operação.”

Current disposition: Option D supersedes the earlier selection of B. Simulation is mandatory or optional according to operation complexity and risk. The earlier answer remains historical evidence and is no longer the current preference. Assistant-proposed interpretation: optional for simple low-risk operations; mandatory for multi-object writes and operations presenting greater risk to existing data. Exact classification remains subject to feature-level discovery and approval. Mandatory server-side validation, permission checks, internal planning, revalidation and explicit write confirmation remain preserved. The previously identified conflict with the existing multi-object dry-run policy is removed at the product-direction level; no amendment to relax that policy is required on the basis of PD-Q013. No implementation authorized.

## Questionnaire checkpoint — PD-CP-014

PD-Q013 revised from B to D by the maintainer. PD-Q014 (Existing Object Handling) remains unanswered; resume there. Preserve all prior responses, historical evidence and outstanding obligations.

### PD-Q014 — Existing object handling

Question: How should DocFlow handle existing NetBox objects during documentation creation workflows?

- A — Reuse existing objects without modifying them.
- B — Automatically update existing objects with supplied attributes.
- C — Allow users to choose between reuse and update.
- D — Block the operation when differences are detected.

Assistant recommendation: A, with warnings for differences and blocking only for actual incompatibilities.

Maintainer response: “A”.

Status: Explicit selection of A. Existing objects shall be reused without modification in creation workflows. Assistant-proposed complementary behavior: warn about differing attributes and block incompatible reuse; exact incompatibility criteria and warning behavior remain subject to feature-level discovery. Dedicated modification workflows may be considered later but are not approved requirements. Preserve native permissions, validation, data integrity and the risk-based simulation preference recorded in the revised PD-Q013. No implementation authorized.

## Questionnaire checkpoint — PD-CP-015

PD-Q001–014 answered, with PD-Q013 revised to D. Continue with operational integrity and IDEA-002 permissions discovery. Preserve previous responses and outstanding obligations, including full complementary historical report reading and STEP-009 administrative reconciliation.

### PD-Q015 — Transaction & failure handling

Question: How should DocFlow react if an error occurs during a multi-destination documentation operation?

- A — All or Nothing: roll back all changes made by the operation.
- B — Partial Completion: preserve successful changes and report failed destinations.
- C — Configurable Behavior: allow the user to choose atomic or partial execution.

Assistant recommendation: A, particularly for interconnections, to prevent incomplete documentation.

Maintainer response: “A”.

Status: Explicit selection of A. Multi-object documentation write operations shall be atomic: failure must roll back changes made by the operation, preserving pre-existing objects. Assistant-proposed complementary behavior: clearly report the failure cause subject to authorization and information disclosure constraints. Transaction boundaries, rollback mechanisms, concurrency controls and failure testing remain subject to feature-level design and validation. No implementation authorized.

## Questionnaire checkpoint — PD-CP-016

PD-Q001–015 answered, with PD-Q013 revised to D. Continue with IDEA-002 Permissions & Access Control discovery. Preserve previous responses and outstanding obligations, including full complementary historical report reading and STEP-009 administrative reconciliation.

### PD-Q016 — Permission model (IDEA-002)

Question: How should access to DocFlow functionality be controlled?

- A — Native NetBox permissions only.
- B — DocFlow-specific functionality permissions while retaining mandatory native object checks.
- C — Combined model integrating functionality-specific authorization with native NetBox permissions, requiring both for the relevant operation.

Assistant recommendation: C. A user may legitimately be permitted to create prefixes manually in NetBox while being denied access to automated multi-site interconnection creation through DocFlow.

Maintainer response: “a minha visao seria a A mas até gostei da tua argumentacao \"crie prefixos manualmente através do NetBox, mas não tenha acesso à criação de interligações em massa\" por isso C”.

Status: Explicit selection of C. DocFlow functionality authorization must complement, never bypass, native NetBox authorization. Both applicable authorization layers must permit an operation; denial at either layer blocks the operation through DocFlow. Assistant-proposed direction: prefer official native permission mechanisms for implementing plugin-specific controls. Exact permission granularity, visibility, object restrictions, simulation authorization and technical feasibility remain open for IDEA-002 discovery. No permission schema or implementation approved.

## Questionnaire checkpoint — PD-CP-017

PD-Q001–016 answered, with PD-Q013 revised to D. Combined permission model selected. Continue IDEA-002 with access granularity and visibility. Preserve prior responses and outstanding obligations, including full complementary historical report reading and STEP-009 administrative reconciliation.

### PD-Q017 — Permission granularity (IDEA-002)

Question: At what level should DocFlow-specific access permissions be controlled?

- A — Plugin level.
- B — Module level.
- C — Functionality level.
- D — Action level.

Assistant recommendation: C, with D only when justified.

Maintainer response: “C, e sim não quero que isto se torne algo demasiado complexo porque a base de permissoes devera ser as nativas do netbox”.

Status: Explicit selection of C. Native NetBox permissions shall remain the foundation of authorization; DocFlow-specific permissions control access to individual functionality without unnecessarily duplicating native object/action permissions. Avoid excessive administrative complexity. Action-level plugin permissions are not an initial requirement and may be reconsidered if a concrete need arises. Assistant-proposed formulation: Native Permissions First. Exact permission definitions, menu visibility, object restrictions and official technical feasibility remain subject to discovery. No implementation authorized.

## Questionnaire checkpoint — PD-CP-018

PD-Q001–017 answered, with PD-Q013 revised to D. Functionality-level plugin authorization selected, grounded in native permissions. Continue IDEA-002 with plugin and menu visibility. Preserve prior responses and all outstanding obligations, including full complementary historical report reading and STEP-009 administrative reconciliation.

### PD-Q018 — Plugin & menu visibility (IDEA-002)

Question: How should DocFlow navigation be presented to users with different permissions?

- A — Show all functionality, with unauthorized entries inaccessible.
- B — Show authorized functionality only.
- C — Fully dynamic visibility: show authorized functionality only and hide the entire DocFlow menu when no functionality is accessible.

Assistant recommendation: C, avoiding a separate general plugin access permission and deriving visibility from effective permissions.

Maintainer response: “C”.

Status: Explicit selection of C. Hide unauthorized functionality and hide the entire DocFlow navigation menu when no functionality is accessible. Assistant-proposed complementary behavior: hide empty navigation groups and avoid a redundant global plugin access permission. Menu visibility never replaces server-side authorization, including direct URL and auxiliary endpoint access. Overview visibility, exact effective-access criteria and implementation feasibility remain subject to official NetBox capability assessment. Preserve the combined native-first, functionality-level authorization model selected in PD-Q016–017. No implementation authorized.

## Questionnaire checkpoint — PD-CP-019

PD-Q001–018 answered, with PD-Q013 revised to D. Dynamic menu visibility selected. Continue IDEA-002 with simulation and execution authorization, native object-level restrictions and operational safety. Preserve prior responses and all outstanding obligations, including full complementary historical report reading and STEP-009 administrative reconciliation.

### PD-Q019 — Simulation permissions (IDEA-002)

Question: Should users without creation permissions be allowed to simulate a documentation write operation?

- A — Simulation requires the permissions necessary for actual execution.
- B — Simulation permitted with functionality access and relevant native read permissions, without creation permissions.
- C — Separate DocFlow permissions for simulation and execution.

Assistant recommendation: B.

Maintainer response: “se tem permissao de consulta nao tem de para criar... se nao tem para criar acho que nem faz sentido ver que exista a ferramenta”.

Status: Maintainer rejects read-only access to creation tools. Current disposition corresponds to A, with an additional visibility requirement: users without the relevant native creation authorization should not see the creation tool. Simulation is a pre-execution validation mechanism, not a standalone read-only capability. Do not introduce separate simulation permissions. Both functionality-level DocFlow authorization and relevant native permissions remain required. Exact visibility predicates for conditional creation permissions and object-constrained permissions require further discovery; validate permissions for actual selected objects and destinations on the server. No technical implementation approved. This does not imply hiding future dedicated read-only tools from authorized users.

## Questionnaire checkpoint — PD-CP-020

PD-Q001–019 answered, with PD-Q013 revised to D. Continue IDEA-002 with conditional native permissions and object-level restrictions. Preserve previous responses and outstanding obligations, including full complementary historical report reading and STEP-009 administrative reconciliation.

### PD-Q020 — Conditional permissions (IDEA-002)

Question: Should a creation tool be hidden if the user lacks a permission that is only necessary in some workflow scenarios, such as creating a missing VLAN Group?

- A — Hide the tool unless all potentially required permissions are granted.
- B — Make the tool available while restricting operations to the user's effective permissions.

Assistant recommendation: B, distinguishing essential access permissions from conditional operation permissions.

Maintainer response: “B”.

Status: Explicit selection of B. Missing conditional permissions must not independently prevent access to a tool when an authorized execution path exists. For example, a user authorized to create prefixes and VLANs but not VLAN Groups may reuse an accessible compatible existing group, but must not create one. Essential permissions govern tool access; conditional permissions govern the actual operation. Simulation and execution must validate all applicable permissions for the selected operation, preserving PD-Q019. Unauthorized actions must be prevented server-side, irrespective of UI visibility. Exact permission predicates and UI treatment remain subject to feature-level design and official NetBox capability assessment. No implementation authorized.

## Questionnaire checkpoint — PD-CP-021

PD-Q001–020 answered, with PD-Q013 revised to D. Continue IDEA-002 with native object-level and scope-based restrictions. Preserve prior responses and all outstanding obligations, including full complementary historical report reading and STEP-009 administrative reconciliation.

### PD-Q021 — Object-level & scope-based permissions (IDEA-002)

Question: How should destination selection respect native object-level and scope-based restrictions?

- A — Display all readable destinations and validate creation permissions later.
- B — Display only destinations where the intended operation is authorized.
- C — Display readable destinations but disable those where the operation is unauthorized.

Assistant recommendation: B wherever authorization can be determined in advance through native NetBox mechanisms.

Maintainer response: “b”.

Status: Explicit selection of B. Filter destinations according to effective native read and operation permissions whenever determinable in advance. Where authorization depends on additional form attributes, evaluate those conditions before simulation or execution and enforce server-side authorization before persistence. Do not disclose unreadable objects or introduce a parallel scope restriction system. Exact filtering mechanisms and technical feasibility remain subject to official version-specific NetBox assessment. No implementation authorized.

## Questionnaire checkpoint — PD-CP-022

PD-Q001–021 answered, with PD-Q013 revised to D. Continue IDEA-002 with approval workflows and auditing. Preserve prior responses and outstanding obligations, including full complementary historical report reading and STEP-009 administrative reconciliation.

### PD-Q022 — Approval workflows (IDEA-002)

Question: Should DocFlow include operation approval mechanisms?

- A — No approval workflows; native NetBox and DocFlow permissions are sufficient.
- B — Optional administrator-configurable approval for selected functionality.
- C — Advanced request, approval, rejection and pending-operation management.

Assistant recommendation: A, leaving B and C as potential future options to avoid unnecessary state management and authorization complexity.

Maintainer response: “a”.

Status: Explicit selection of A. No additional approval workflow is required for the initial product scope. Users with all applicable permissions may execute authorized operations, subject to validation, simulation and confirmation requirements. Future approval workflows may be reconsidered if justified by a concrete need; no implementation or backlog commitment is implied. Preserve existing project governance approval requirements, which are distinct from end-user operation approvals.

## Questionnaire checkpoint — PD-CP-023

PD-Q001–022 answered, with PD-Q013 revised to D. Continue IDEA-002 with auditing and traceability. Preserve prior responses and outstanding obligations, including full complementary historical report reading and STEP-009 administrative reconciliation.

### PD-Q023 — Auditing & traceability (IDEA-002)

Question: How should operations performed through DocFlow be audited?

- A — Use native NetBox auditing and Change Log mechanisms exclusively.
- B — Complement native mechanisms with DocFlow operation history.
- C — Develop a dedicated comprehensive auditing system.

Assistant recommendation: A initially, with B as a possible future enhancement.

Maintainer response: “concordo. A e quem sabe mais tarde a B”.

Status: Explicit selection of A for initial scope; B remains a future possibility, not a committed requirement. Prefer native auditing and traceability. Verify official version-specific mechanisms and actual change logging for plugin-generated writes, including actor attribution, during design and validation. Native auditing coverage is not yet verified. No dedicated operation-history implementation is authorized. Preserve existing security and audit obligations.

## Questionnaire checkpoint — PD-CP-024

PD-Q001–023 answered, with PD-Q013 revised to D. Continue IDEA-002 with administrative configuration access and consolidation of authorization principles. Preserve prior responses and outstanding obligations, including full complementary historical report reading, official NetBox capability assessment and STEP-009 administrative reconciliation.

### PD-Q024 — Administration & configuration access (IDEA-002)

Question: Who should be authorized to manage DocFlow configuration?

- A — NetBox superusers exclusively.
- B — Users with a dedicated DocFlow administration permission managed through native NetBox authorization.
- C — Independent administrative permissions for each module or configuration area.

Assistant recommendation: B, allowing delegated administration without unnecessary superuser privileges or excessive permission granularity.

Maintainer response: “B”.

Status: Explicit selection of B. Support delegated DocFlow configuration administration through a dedicated permission integrated with native NetBox authorization. Module-specific administrative permissions are not an initial requirement. Administrative access does not imply authorization to perform unrelated native object operations or bypass existing restrictions. Exact configuration storage, permission definitions, enforcement and configuration change auditing remain subject to official version-specific NetBox capability assessment and feature-level design. No implementation authorized.

## Questionnaire checkpoint — PD-CP-025

PD-Q001–024 answered, with PD-Q013 revised to D. Continue IDEA-002 with safe permission defaults and consolidation. Preserve all prior responses and outstanding obligations, including full complementary historical report reading, official NetBox capability assessment and STEP-009 administrative reconciliation.

### PD-Q025 — Default permissions (IDEA-002)

Question: What access should existing NetBox users receive when DocFlow is first installed?

- A — Automatic access based on existing native permissions.
- B — Deny by default, except superusers; administrators explicitly grant DocFlow permissions.
- C — Automatic access to low-risk functionality, explicit authorization for the remainder.

Assistant recommendation: B, preventing unexpected automation access after installation or upgrades.

Maintainer response: “b”.

Status: Explicit selection of B. Default to no access for ordinary users until applicable DocFlow permissions are explicitly granted, preserving native NetBox authorization and superuser semantics. Assistant-proposed extension: apply the same safe default to newly introduced functionality during upgrades. Existing native permissions must remain unchanged. Exact implementation and superuser behavior remain subject to official version-specific NetBox capability assessment. No implementation authorized.

## Questionnaire checkpoint — PD-CP-026

PD-Q001–025 answered, with PD-Q013 revised to D. Safe permission defaults selected. Proceed to conceptual consolidation of IDEA-002, distinguishing maintainer choices, assistant proposals and outstanding technical validation. Preserve all prior responses and outstanding obligations, including full complementary historical report reading, official NetBox capability assessment and STEP-009 administrative reconciliation.

## IDEA-002 — Approved conceptual consolidation

Maintainer approval: “sim”, in response to the proposed consolidation of PAC-001–011 and closure of the conceptual permissions discussion.

| ID | Principle | Approved direction | Source |
|---|---|---|---|
| PAC-001 | Permission model | Require both applicable DocFlow functionality authorization and native NetBox authorization. | PD-Q016 |
| PAC-002 | Permission foundation | Native permissions remain authoritative; avoid duplication. | PD-Q016–017 |
| PAC-003 | Granularity | Functionality-level DocFlow permissions; no initial action-level proliferation. | PD-Q017 |
| PAC-004 | Navigation visibility | Show authorized functionality only; hide empty groups and the entire menu when no functionality is accessible. | PD-Q018 |
| PAC-005 | Simulation authorization | Require applicable execution permissions; no independent read-only creation-tool simulation. | PD-Q019 |
| PAC-006 | Conditional permissions | Distinguish essential access permissions from operation-dependent native permissions. | PD-Q020 |
| PAC-007 | Object restrictions | Filter by effective native permissions when determinable; revalidate actual attributes and objects on the server. | PD-Q021 |
| PAC-008 | Approval workflows | No end-user approval workflow in initial scope. | PD-Q022 |
| PAC-009 | Auditing | Use native NetBox auditing initially; verify actual coverage and actor attribution. | PD-Q023 |
| PAC-010 | Administration | Delegate configuration administration through native permission management. | PD-Q024 |
| PAC-011 | Default access | Deny by default for ordinary users; explicit grants and native superuser semantics. | PD-Q025 |

Server-side enforcement applies to every route, auxiliary endpoint, simulation and execution; UI visibility never substitutes for authorization. Do not reveal inaccessible objects. Apply native permissions for read, create, modify and delete as relevant to separately authorized functionality; no modification or deletion tool is approved by this consolidation. The risk-based simulation and atomicity decisions remain intact. Potential future action-level permissions, operation history, advanced configuration and approval workflows are not current commitments.

Conceptual discovery approved; technical feasibility and exact permission schema are pending version-specific official NetBox assessment and later practical validation. No implementation authorized.

## Questionnaire checkpoint — PD-CP-027

PAC-001–011 conceptual consolidation approved. PD-Q001–025 preserved, with PD-Q013 revised to D. Next: complete complementary historical report reading and conceptual analysis, then refine IPAM functionality. Preserve technical feasibility assessment, STEP-009 administrative reconciliation, DEC-011 and Global Execution Plan approval gates and all remaining obligations.

## Approved activity split — closure disposition

Maintainer approval: “aprovo” in response to DEC-012 and the proposed independently closable discovery activities. PD-Q001–025 and approved PAC-001–011 form the current Product Vision & Conceptual Discovery record. All original answers, tentative preferences and superseded PD-Q013 response are preserved. See [product vision](product-vision.md) for concise synthesis and [execution record](../execution/product-discovery.md) for closure status. Historical report completion, detailed functional discovery, official technical feasibility, development priorities, DEC-011 and Global Execution Plan revision remain future separately authorized scopes. No implementation authorized.


## PD-02 — IPAM Functional Discovery

Activity: Historical Prototype & Functional Discovery, authorized at PC-CHECKPOINT-016. Historical analysis recorded at HPF-CP-002. Preserve PD-Q001–025, superseded PD-Q013 response and approved PAC-001–011.

### PD-Q026 — Organization of IPAM functionality

- A — Centralized documentation tool covering different operations.
- B — Independent tools dedicated to individual operation types.
- C — Combined approach: integrated documentation workflows and independent tools where they provide concrete value beyond native NetBox operations.

Assistant recommendation: C. Illustrative examples included ordinary network documentation, interconnection documentation, and bulk VLAN creation without prefixes.

Maintainer response: “c”.

Status: Explicit selection of C. Combine integrated workflows with independent tools where justified by practical value; avoid unnecessary duplication of native NetBox functionality. Example tool names, navigation groups and bulk VLAN functionality are illustrative candidates, not individually approved requirements. No definitive architecture or UI structure approved. Preserve functionality-level authorization, native permissions and existing safety principles.


### PD-Q027 — Network and interconnection workflow separation

- A — Single tool with a mode selector within the form.
- B — Separate directly accessible tools for ordinary network and interconnection documentation.
- C — Shared entry point with an intermediate operation selection page and separate forms.

Assistant recommendation: B. Following a maintainer clarification request, the distinction between B and C was explained as direct versus intermediate navigation, not a mandatory difference in architecture or permission capabilities.

Maintainer response: “ah entao B”.

Status: Explicit selection of B. Provide independently accessible ordinary network and interconnection documentation functionality, without requiring an intermediate operation selection page. Preserve functionality-level authorization under PAC-001–011. Final names, visual organization, form design, and shared implementation remain open. No technical architecture or implementation approved.


### PD-Q028 — Network documentation functional scope

- A — Initial basic network documentation: Prefix, optional VLAN and VLAN Group when needed, existing VRF selection, native attributes and dynamic custom fields.
- B — A plus optional IP Address creation.
- C — B plus optional IP Range and VRF creation.

Assistant initially recommended B, then revised the recommendation to C with incremental development after discussing practical value, complexity and potential native quick-add integration for VRFs.

Maintainer response: “pois eu acho que o ideal no futuro é a C, porém, numa primeira fase eu não vejo mal nenhum em termos a A... o plugin vai se construindo”.

Status: Explicit initial selection of A, with C as a future functional direction. IP Address and IP Range creation are future candidates; VRF creation and potential native quick-add integration require further assessment. No commitment to first-public-release inclusion, delivery dates or implementation sequence beyond the initial scope direction. Preserve existing VRF selection, native attributes, optional VLAN association, permissions, non-destructive reuse and operational safety. Avoid speculative scaffolding and unnecessary complexity. Detailed field behavior remains open. No architecture or technical implementation approved.


### PD-Q029 — Supported scopes

- A — Sites only.
- B — Sites and unscoped networks.
- C — All applicable native scopes, subject to supported NetBox version capabilities: Region, Site Group, Site, Location and no scope.

Assistant recommendation: C, for installation independence and versatility without introducing additional object types into the workflow.

Maintainer response: “C”.

Status: Explicit selection of C for the initial ordinary network documentation functionality. Support applicable native Prefix scopes, including absence of scope. Selecting a parent scope does not automatically expand creation to descendants. Preserve native authorization, object restrictions and version-specific compatibility validation. Interconnection-specific destination rules remain subject to separate functional discovery. No architecture or technical implementation approved.


### PD-Q030 — Prefix input validation

- A — Strict validation: reject input containing host bits and require manual correction.
- B — Automatic normalization to the corresponding network address without separate correction confirmation.
- C — Suggest the corresponding network address and allow explicit acceptance.

Assistant recommendation: C. Example: 10.20.30.15/24 corresponds to 10.20.30.0/24.

Maintainer response: “A”.

Status: Explicit selection of A. Reject prefix input containing host bits rather than silently normalizing or offering automatic correction. Assistant-proposed complementary behavior: clearly explain the error and indicate the correct network address where possible. Retain proposed IPv4/IPv6 support, explicit masks, valid explicit /32 and /128, native model constraints and mandatory server-side validation, subject to feature-level confirmation and version-specific technical assessment. Duplicate and overlap policy remains open. This resolves the historical host-bit handling discrepancy at the functional direction level without claiming that the prototype's final runtime behavior was verified. No architecture or implementation approved.


### PD-Q031 — Exact prefix duplicates

- A — Block any existing identical CIDR in the same VRF, irrespective of scope.
- B — Permit with warning and explicit confirmation where native constraints allow.
- C — Follow native uniqueness constraints only, without additional warnings.
- D — Contextual validation: block duplicate creation for the same CIDR, VRF and scope; allow identical CIDR/VRF in a different scope with warning and confirmation, subject to native constraints; different VRFs are not duplicates for this rule.

Assistant initially recommended B, then D after considering legitimate expansion and accidental same-scope duplication.

Maintainer response: “também acho que será a D. mas agora a questão imagina que se está a fazer a expansao da interligação... vamos ter o aviso e quando confirmo ele vai criar no novo site e de novo nos sites que já têm aquele prefixo?”

Status: D selected in principle. Clarification requested for expansion involving existing and new destinations. Assistant proposes distinguishing prohibited duplicate creation from non-destructive reuse of compatible existing prefixes in a coordinated interconnection operation, creating only missing objects and leaving existing objects unchanged. This clarification, compatibility rules, handling of inconsistent existing objects and expansion workflow remain pending maintainer confirmation. Preserve PD-Q014, PD-Q015, PAC-001–011, native uniqueness constraints and mandatory multi-object simulation. No architecture or implementation approved.


#### PD-Q031 — Expansion clarification and approval

Maintainer confirmation: “okok... D então”, following the proposed consolidated contextual duplicate policy and expansion behavior.

Current disposition: D approved, including non-destructive reuse of compatible existing prefixes in interconnection expansion and creation only of missing objects. Same CIDR/VRF/scope must not generate a second prefix in ordinary creation. Identical CIDR/VRF in another scope requires warning and explicit confirmation where native constraints permit. Different VRFs are not duplicates under this rule. In expansion, incompatible existing objects block the operation; no existing attributes or associations are silently modified. Native uniqueness constraints remain authoritative. Mandatory multi-object preview, permission checks, revalidation and atomicity remain applicable. Detailed compatibility criteria, ambiguous matches and hierarchical scopes remain to be refined. No dedicated expansion tool, architecture or implementation is approved.


### PD-Q032 — Prefix hierarchy and overlap

- A — Follow native NetBox validation without additional contextual information.
- B — Permit valid parent/child prefix relationships and present contextual information about existing containing or contained prefixes.
- C — Require additional warning and explicit confirmation whenever such an overlap exists.

Assistant recommendation: B. Prefix containment is a normal IPAM relationship, not inherently an error.

Maintainer response: “B”.

Status: Explicit selection of B. Present permission-filtered contextual information about parent and child prefixes in the same routing table without requiring additional confirmation solely because a containment relationship exists. Preserve native validation, PD-Q031 exact-duplicate rules, PAC-001–011, risk-based simulation and existing write confirmation obligations. Do not disclose inaccessible objects. Exact presentation and technical implementation remain open.


### PD-Q033 — Native prefix attributes

- A — Reduced set of essential native attributes.
- B — All applicable native prefix creation attributes.
- C — All applicable native attributes with administrator-configurable field visibility, preserving required fields, dependencies and native validation.

Assistant recommendation: B initially, with C as a possible future enhancement. Illustrative attributes include prefix, scope, VRF, status, role, tenant, description, tags, pool and utilization settings. The exact inventory depends on supported NetBox versions.

Maintainer response: “podemos ficar pela B agora, mas sem dúvida o caminho é a C”.

Status: Explicit initial selection of B, with C as the intended future direction. Provide all applicable native prefix creation attributes rather than requiring users to complete documentation through a separate native form. Future administrator-configurable visibility must preserve required fields, dependencies, native permissions and validation; exact behavior and configuration mechanisms remain to be assessed. No commitment to first-public-release inclusion of configurable visibility. Dynamic custom fields are addressed separately. Preserve incremental delivery, installation independence and PAC-001–011. No architecture or implementation approved.


### PD-Q034 — Dynamic custom fields

- A — No custom field integration; complete custom fields through native NetBox separately.
- B — Dynamically discover applicable custom fields and respect native types, allowed values, required status, defaults, validation, uniqueness, visibility and editability; installations without custom fields remain functional.
- C — B plus optional administrator-configurable visibility, subject to native rules.

Assistant recommendation: B initially, with C as a possible future enhancement. Proposed cross-object principle for Prefix, VLAN and VLAN Group whenever applicable and editable custom fields exist.

Maintainer response: “**B inicialmente, C futuramente** (talvez)”.

Status: Explicit initial selection of B. C is a tentative future possibility, not a firm evolution commitment or release requirement. Dynamic custom field integration is the initial functional direction for supported objects wherever applicable. Preserve native restrictions, permissions and validation; no hardcoded organizational field names or automatic creation of custom field definitions. Exact model applicability, type coverage, schema changes, multi-destination uniqueness and technical feasibility require further discovery and testing. No architecture or implementation approved.


### PD-Q035 — VLAN association

- A — Automatic detection by VLAN ID within the applicable VLAN Group: reuse an existing compatible VLAN or prepare creation when absent.
- B — Explicit selection of no VLAN, existing VLAN or new VLAN.
- C — Combined approach allowing direct existing VLAN selection and automatic find-or-create.

Assistant initially recommended C, then recommended A for initial simplicity after the maintainer expressed reservations about C.

Maintainer responses: “não sei... eu acho que quero a A porque estou com receios da C”; final confirmation: “por agora A”.

Status: Explicit initial selection of A. VLAN association is optional. Resolve VLAN identity unambiguously within the applicable group and scope; do not reuse merely by VID across unrelated groups. Reuse compatible existing VLANs without changes; prepare creation when absent, subject to authorization, native constraints and applicable simulation/confirmation. Direct selection and combined approach remain possible future enhancements, not committed requirements. Group selection, compatibility criteria, attributes and exact interface remain open. Preserve PD-Q014–015 and PAC-001–011. No architecture or implementation approved.


### PD-Q036 — VLAN Group scope selection

- A — Exact scope only: discover VLAN Groups directly associated with the selected scope.
- B — Exact scope and compatible ancestor scopes.
- C — All natively compatible VLAN Groups, subject to effective authorization.

Assistant recommendation: B, to accommodate organizations using shared groups at ancestor scopes.

Maintainer response: “A”.

Status: Explicit selection of A. Restrict VLAN Group discovery to the exact selected scope; do not automatically search ancestor or descendant scopes. For unscoped network documentation, use unscoped VLAN Groups. This preserves the historical exact-scope approach and prioritizes predictable behavior, with the acknowledged limitation that shared groups from other scopes are excluded. Native constraints, effective permissions, PD-Q029 and PD-Q035 remain applicable. Group selection among multiple matches, missing-group creation, naming and compatibility validation remain open. No architecture or implementation approved.


### PD-Q037 — VLAN Group selection behavior

- A — Always require explicit manual selection of an existing VLAN Group, including when only one eligible group exists.
- B — Automatically select the sole eligible group; require manual selection when multiple groups exist.
- C — B plus administrator-configurable preferred groups per scope.

Assistant recommendation: B, preserving the historical selection behavior. All alternatives allow proposing explicit creation when no suitable group exists, subject to effective authorization.

Maintainer response: “A, mais tarde pode ser algo que sofra melhoria”.

Status: Explicit initial selection of A. Require manual selection even when only one eligible existing VLAN Group is available. If no suitable group exists, offer explicitly authorized creation, subject to native permissions and constraints; no silent creation. Automatic selection and configurable preferences remain possible future improvements, not committed requirements. Preserve exact-scope discovery under PD-Q036, optional VLAN association under PD-Q035, native authorization and PAC-001–011. Group creation attributes, naming and detailed behavior remain open. No architecture or implementation approved.


### PD-Q038 — Creation of missing VLAN Groups

- A — Explicitly authorized creation using predetermined generated naming conventions.
- B — Integrated manual creation with user-defined applicable attributes and scope inherited from the documentation operation.
- C — B plus administrator-configurable naming conventions and defaults.

Assistant recommendation: B initially, with C as a possible future enhancement. Group creation should remain within the atomic documentation operation.

Maintainer response: “B. Percebo o que queres dizer com futuro C mas o netbox tem nele formas de condicionar textos e afins... no nosso caso deverá ser esse o caminho que vamos tomar. Pode ser um possivel upgrade no plugin porque nem toda a gente saberá usar a forma nativa do netbox”.

Status: Explicit initial selection of B. Provide integrated manual group creation, with applicable user-defined native attributes and inherited exact scope. Require explicit authorization and preserve atomicity, native validation, permissions, dynamic custom field direction and non-destructive reuse. Maintainer explicitly directs a native-first approach to text constraints and related validation/convention mechanisms. Assess actual version-specific native capabilities before proposing plugin-specific convention or validation systems. A future DocFlow enhancement simplifying the use or configuration of native mechanisms remains a possibility, not a committed feature; add custom mechanisms only where justified by a demonstrated native gap. Preserve PD-Q007, PD-Q012, PD-Q014–015, PD-Q034–037 and PAC-001–011. No specific native mechanism, configuration design, architecture or implementation approved.


### PD-Q039 — VLAN attributes (attribute-level discovery)

The initial alternatives of mandatory inheritance, independent attributes and optional copying were refined into individual attribute decisions after the maintainer raised the distinction between shared native Role entities and independently defined Prefix/VLAN status choices. Version-specific technical verification remains pending.

#### PD-Q039.1 — Role

- A — Mandatory shared Role.
- B — Independent Role selection.
- C — Initially inherit the Prefix Role, allowing the user to change or remove the value.
- D — Explicit optional inheritance control.

Assistant recommendation: C.

Maintainer response: “c”.

Status: Explicit selection of C. For new VLAN creation, initially populate the VLAN Role with the same native Role reference as the Prefix, subject to applicable permissions and native validation; permit independent editing or removal. No new Role is implicitly created, no permanent synchronization established, and existing VLANs remain unchanged. Exact behavior after manual override and subsequent Prefix edits remains to be refined during feature design. Preserve PD-Q014 and PAC-001–011. Version-specific feasibility pending. No architecture or implementation approved.


#### PD-Q039.2 — Status

- A — Mandatory inheritance; block VLAN creation if the Prefix status is incompatible.
- B — Independent status selection.
- C — Initially suggest the Prefix status when valid for the VLAN, permitting independent editing; otherwise require manual selection.

Assistant recommendation: C. Prefix and VLAN have independently defined status choices, potentially customized by the installation. Do not hardcode the illustrative default status lists or invent mappings between incompatible values.

Maintainer response: “estou indeciso entre a b e a c mas pronto fica a c”.

Status: Explicit selection of C, with recorded hesitation between B and C. For new VLANs, suggest the Prefix status only when the corresponding native value is valid for VLAN creation; permit independent editing. Otherwise require manual selection of a valid VLAN status. No arbitrary conversion, permanent synchronization or modification of existing VLANs. Respect native permissions, configured choices and validation. If implementation complexity is disproportionate, reconsider B only with maintainer approval. Version-specific technical feasibility and behavior after manual override remain pending. No architecture or implementation approved.


#### PD-Q039.3 — Tenant

- A — Mandatory shared Tenant.
- B — Independent Tenant selection.
- C — Initially suggest the Prefix Tenant, allowing independent alteration or removal.

Assistant recommendation: C, following the shared native entity approach used for Role. Discussed dedicated customer networks, shared VLAN infrastructure and installations that do not use tenancy.

Maintainer stated that they have no practical experience documenting tenants and, following the conceptual explanation, confirmed: “ok c”.

Status: Explicit selection of C. For new VLANs, initially suggest the Prefix Tenant, allowing independent alteration or removal, subject to native permissions, applicability and validation. Installations without tenancy usage must remain functional with empty optional Tenant fields. Do not modify existing VLANs or establish permanent synchronization. Include tenancy scenarios in later functional validation given the maintainer's stated lack of practical experience. Version-specific technical feasibility and manual override behavior remain pending. No architecture or implementation approved.


#### PD-Q039.4 — Tags

- A — Mandatory identical applicable tags.
- B — Independent tag selection for Prefix and VLAN.
- C — Initially suggest applicable Prefix tags, allowing additions and removals.

Assistant recommendation: B, preserving the historical separation and avoiding assumptions that tags have equivalent meaning across object types.

Maintainer response: “B”.

Status: Explicit selection of B. Prefix and new VLAN tags are selected independently, subject to native applicability, permissions and validation. No automatic inheritance or synchronization. Existing VLAN tag associations remain unchanged. Optional copying is not an approved initial requirement. Preserve PD-Q014–015 and PAC-001–011. Exact technical integration remains pending. No architecture or implementation approved.


#### PD-Q039.5 — VLAN name and description

- A — Independent manual entry, respecting native validation.
- B — Manual name and editable description initially suggested from the Prefix.
- C — Configured automatic naming and description conventions.
- D — Generic manual defaults with optional configurable automation, proposed during clarification.

Maintainer response: “então vamos fazer assim, vamos com a opcao A.”

Status: Explicit initial selection of A. New VLAN names and descriptions are entered manually and independently, without imposed uppercase conversion, separators or organization-specific conventions. Existing native validation remains mandatory. Existing VLANs remain unchanged. No automatic naming or description implementation approved.

#### Complementary product direction — Validation & Restrictions

Maintainer clarification: “Contrario ao que eu disse no passado mais tarde (e secalhar não assim tao tarde), vamos incorporar um menu onde facilmente as pessoas vao construir as restriçoes secalhar para tudo do netbox (começando devagar)

A minha susgestão é termos uma versão incortada (tal como decidimos) do plugin a funcionar e depois vermos isto das restrições... Imagina ir se fazendo um bocado de plugin para documentar, um bocado de plugin para restringir, outra vez documentar, etc sucessivamente (pelo meio talvez permissoes)”.

Status: Explicit product direction to consider an accessible restriction-management interface after a reduced-scope working documentation increment, then progressively alternate documentation and restriction capabilities, with permission enhancements where justified. Potential eventual coverage beyond IPAM is aspirational and requires separately approved scope; it does not expand the current discovery or implementation authorization. Native-first assessment of validation and restriction mechanisms remains mandatory, preserving PD-Q007, PD-Q012 and PD-Q038. Distinguish input validation, generation/transformation, authorization and policy administration. Determine whether native mechanisms can be safely managed through supported interfaces, their enforcement scope (DocFlow versus native NetBox/API), privileges, version compatibility and risks before proposing implementation. No arbitrary code execution, core modification, global enforcement mechanism, definitive menu, new data model, release schedule or architecture approved. Mandatory native authorization and PAC-001–011 are not deferred by the incremental sequencing. Preserve the direction for later technical feasibility, development planning and DEC-011 formalization; current activity remains conceptual IPAM discovery. Proposed descriptive label: Validation & Restrictions (not a final product name).


#### PD-Q039.6–7 — Proportional discovery and disposition

Maintainer observation: “até porque nada me garante que o custom field foi criado e colocado nos dois objetos... mas eu acho que ja estamos a ir muito longe para algo que será pequeno inicialmente”.

Maintainer approval of the assistant's proposed simplification: “isso, avança”.

Status: Close the detailed VLAN attribute discussion for this discovery phase. Preserve PD-Q039.1–5 without modification. For custom fields, retain PD-Q034: dynamic discovery of applicable native fields per object, with independent values and native validation; no cross-object inheritance mechanism is required initially. Remaining native VLAN attributes and detailed field behavior will be refined during feature-level design, subject to native-first principles and maintainer approval where material. PD-Q039.7 is deferred, not independently answered or approved. No technical implementation authorized.

#### HPF questionnaire continuation — proportional scope

Maintainer approved reducing discovery granularity under DEC-009. Focus remaining questions on essential ordinary network documentation scope, interconnection-specific requirements, concrete additional IPAM tools and initial Validation & Restrictions direction. Preserve previously approved functional rules, native authorization, data integrity, simulation, atomicity and all outstanding obligations. Defer detailed layouts, per-field behavior, edge cases and implementation-specific choices to authorized feature-level design and testing. Do not treat deferred decisions as approved. Validation & Restrictions discussion is conceptual direction only; no scope expansion beyond the currently authorized IPAM activity, and no global enforcement design, definitive architecture or implementation. Subsequent technical feasibility and development planning require separate authorization.


### PD-Q040 — Initial interconnection documentation scope

Assistant proposal: retain the original coordinated native IPAM workflow with approved improvements: document the same prefix across multiple distinct destinations; create or reuse VLANs and VLAN Groups as applicable; support mixed native scope types; expand existing interconnections through non-destructive reuse and creation of missing objects only; require simulation, explicit confirmation, revalidation and atomic execution. Do not introduce dedicated persistent interconnection models, topology maps or additional persistent relationships in the initial scope.

Maintainer response: “concordo”.

Status: Approved initial functional scope. Preserve PD-Q011, PD-Q013–015, PD-Q026–039 and PAC-001–011. Respect native uniqueness, exact-scope group discovery, manual group selection, compatible reuse, permissions and native validation. Interconnections require multiple distinct scoped destinations, with no automatic expansion to descendants; historical no-scope exclusion and detailed destination validation remain subject to feature-level confirmation. No architecture, implementation, release schedule or broader product scope approved.


### PD-Q041 — Initial IPAM tool portfolio and development direction

- A — Start with Network Documentation and Interconnection Documentation only; obtain working, tested functionality before expanding the portfolio, then explore Validation & Restrictions.
- B — Add bulk VLAN creation to the initial portfolio.
- C — Discover additional independent bulk IPAM tools immediately.

Assistant recommendation: A.

Maintainer response: “pode ser a A

olha eu concordo é ver alguma coisa, está tudo muito conceptual e para mim fica muito dificil elaborar e aumentar o plugin com algo que eu nao estou a ver... eu quero começar a construir e irmos aumentado o plugin”.

Status: Explicit selection of A. Limit the initial functional increment to the two approved documentation workflows. Prioritize visible, working increments, practical feedback and progressive expansion over further speculative conceptual elaboration. Additional IPAM tools remain candidates, not initial commitments. Preserve the previously approved Validation & Restrictions direction for subsequent incremental development and permission enhancements as justified. First functional increment is not a public release commitment. Assistant proposes closing remaining conceptual discovery proportionately, consolidating approved requirements and deferring nonessential detail until feature-level design. Preserve DEC-001–010, DEC-012, PAC-001–011, existing quality and release obligations and pending DEC-011 formalization. Implementation and Technical Feasibility & Development Planning still require separate Project Control authorization.

## Subsequent technical staging disposition (2026-12-14)

Maintainer: “fazemos assim, por agora não damos grande importancia nisto, portanto permissoes so as nativas do netbox... deixamos isto para ver mais tarde”. Under PC-CHECKPOINT-018, TFD-CP-003/004, initial Network Documentation uses native NetBox authorization only. PAC-001/003/004/010/011 are staged insofar as they require a separate DocFlow grant or administration; the long-term combined direction and IDEA-002 are retained. Native authorization, object restrictions, conditional creation checks, server-side enforcement, permission-filtered selection, execution-authorized simulation and auditing remain mandatory. No plugin-specific permission model or migration initially. Historical answers PD-Q001–041 remain unchanged; this is a later scope disposition, not a new questionnaire item. The approved implementation plan and ND-AC-001–007 are in [technical feasibility](../execution/technical-feasibility-development-planning.md); implementation not authorized here.

## PD-Q031 revised disposition and feedback classification (2026-12-15)

Maintainer approval: “aprovo”, following explicit review of six scenarios during Network Documentation (#23). This supersedes the same-context ordinary-creation block in PD-Q031, not the historical answer itself. Native NetBox uniqueness rules remain authoritative. Same CIDR/VRF/scope and same CIDR/VRF with different scope: warning and explicit acknowledgement before creation when native rules permit. Same CIDR in another VRF: information only. Parent and child prefixes in the same routing table: information only (PD-Q032 clarified). Native prohibition: error and block. Preserve non-destructive compatible reuse for interconnection expansion, including ambiguity/incompatibility handling. No automatic reuse in ordinary prefix creation. Do not disclose inaccessible objects; permission-filter contextual information. Feedback classification applies across DocFlow: Success (validation passed), Information (context, no extra acknowledgement), Warning (explicit acknowledgement before execution), Error (invalid/prohibited, no execution). Normal explicit creation confirmation remains required. Prefer native inline feedback and preserve safe input. Configurable additional restrictions remain future IDEA-003, not hardcoded here.

## PD-Q032 revised disposition following practical validation (2026-12-15)

Maintainer approved removal of both parent and child prefix information from ordinary Network Documentation creation preview (“sim”). This supersedes PD-Q032 and the hierarchy portion of the preceding amendment for this workflow. No hierarchy queries or messages solely for contextual feedback; native validation remains unchanged. Preserve revised PD-Q031 duplicate warnings and cross-VRF information, permission filtering and four-level feedback classification. Future hierarchy tools are not authorized by this amendment.
