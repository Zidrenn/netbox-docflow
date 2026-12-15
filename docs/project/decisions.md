# Decision Register

## DEC-001 — Project Execution, Documentation & Continuity Protocol

Status: Approved by maintainer in the project conversation. Integrated through PR #12 (a6a2f389), verified during STEP-004A.

Approval evidence: "Aprovo a DEC-001 — Project Execution, Documentation & Continuity Protocol. Integra esta metodologia na documentação oficial do NetBox DocFlow e aplica-a às próximas atividades. Conclui primeiro a fase atual de Project Management."

The twelve approved rules are preserved in [working-protocol.md](working-protocol.md). This decision applies to subsequent activities and is now integrated in main.

Earlier project choices (context, not retroactively assigned decision identifiers): NetBox DocFlow name, MIT license, private personal repository on GitHub Free, main branch, squash merges, native NetBox deployment first, Docker later, English repository documentation and code.

## DEC-002 — Branching Strategy

Status: Approved by maintainer on 2026-12-07; integrated into main through PR #14 (32843c319e79fce6c0553af58fde068822e0a22b).

Approved disposition: Option B — GitHub Flow, revised proposal, BR-001–046 in full, including separation of Development Workstations and NetBox Test Instances. Future review of the branching model remains possible through explicit governance approval. No transition to Git Flow is authorized.

Canonical rules: [branching-strategy.md](branching-strategy.md). Approval evidence and historical proposals: [STEP-005 execution record](../execution/repository-release-strategy.md).

## DEC-003 — Commit & Pull Request Standards

Status: Approved by maintainer on 2026-12-07; integrated into main through PR #14 (32843c319e79fce6c0553af58fde068822e0a22b).

Approved disposition: Option B — Structured Standards, CP-001–044 in full, including creation of the reusable Pull Request template. DEC-001 and DEC-002 remain unchanged. Automated enforcement remains subject to separate CI/CD authorization.

Canonical rules: [commit-pull-request-standards.md](commit-pull-request-standards.md). Template: [pull_request_template.md](../../.github/pull_request_template.md). Approval evidence and historical proposal: [STEP-005 execution record](../execution/repository-release-strategy.md).

## DEC-004 — Versioning & Release Strategy

Status: Approved by maintainer on 2026-12-07; integrated into main through PR #14 (32843c319e79fce6c0553af58fde068822e0a22b).

Approved disposition: Option B — Controlled Incremental Releases, VR-001–057 in full. Preserve the existing roadmap, Semantic Versioning and Keep a Changelog conventions, optional pre-releases, Python packaging compatibility, evidence-based support and separate maintainer authorization for release actions. DEC-001–003 remain unchanged. No tags, release publication, distribution, automation or merge authorized by this decision alone.

Canonical rules: [versioning-release-strategy.md](versioning-release-strategy.md). Approval evidence and historical proposal: [STEP-005 execution record](../execution/repository-release-strategy.md).

## DEC-005 — Release Gates & Definition of Done

Status: Approved by maintainer on 2026-12-07; integrated into main through PR #14 (32843c319e79fce6c0553af58fde068822e0a22b).

Approved disposition: Option B — Layered Evidence-Based Gates, RDY-001–010, MRG-001–012, TST-001–012, DOD-001–014, RLG-001–016 and GAT-001–009 in full (73 rules). DEC-001–004 remain unchanged. Manual, scope-proportionate evidence gates distinguish readiness, integration, completion and publication. Automated enforcement requires separate authorization.

Canonical rules: [release-gates-definition-of-done.md](release-gates-definition-of-done.md). Approval evidence and historical proposal: [STEP-005 execution record](../execution/repository-release-strategy.md).

## DEC-006 — Proactive Session Continuity

Status: Approved by maintainer in 00 — Project Control on 2026-12-09; integrated into main through PR #15 (5b67ed6878d172a0c4d4023c170532921e554f7c), 2026-12-09.

Approval evidence (original Portuguese): "Aprovo a DEC-006 — Proactive Session Continuity, incluindo os princípios CONT-001–010 apresentados. Integra esta metodologia na documentação oficial do NetBox DocFlow durante a próxima atividade autorizada, preservando integralmente a DEC-001–005. Aplica a continuidade preventiva, os Intermediate Session Handovers e os checkpoints persistentes a todas as futuras atividades do projeto."

The ten original titles are preserved in [working-protocol.md](working-protocol.md). Explanatory English wording is documentary elaboration of the explicit STEP-006 authorization, not verbatim historical rule bodies. DEC-001–005 normative rules remain intact. See [STEP-006 execution record](../execution/ci-cd-planning.md) for provenance and evidence.

## DEC-007 — Python Packaging & Official NetBox Development Alignment

Status: Approved by maintainer on 2026-12-10; documented on STEP-007 working branch, pending integration into main. DEC-001–006 remain unchanged.

### Approved packaging decisions

| ID | Approved disposition |
|---|---|
| PKG-001 | Standard pyproject.toml; no legacy setup.py unless justified. |
| PKG-002 | setuptools.build_meta; setuptools >=77 for SPDX metadata; exact tool versions to be validated before build. |
| PKG-003 | Distribution name netbox-docflow; PyPI availability not verified or reserved. |
| PKG-004 | Import package netbox_docflow. |
| PKG-005 | Initial metadata version 0.1.0; single static version in pyproject.toml, installed metadata via importlib.metadata where needed; no release implied. |
| PKG-006 | SemVer and PEP 440 mappings under DEC-004. |
| PKG-007 | requires-python >=3.12,<3.13 initially; expand only with evidence and approval. |
| PKG-008 | NetBox 4.4.9 initial reference, not a validated support range; PluginConfig constraints later. |
| PKG-009 | No direct runtime dependencies for minimal package; no automatic NetBox/Django installation or upgrade; separate build/development tools. |
| PKG-010 | MIT SPDX expression and existing license file included. |
| PKG-011 | PyPA build with isolated build environment. |
| PKG-012 | Twine check --strict, archive inspection, metadata/import checks; no upload. |
| PKG-013 | Wheel and sdist. |
| PKG-014 | Editable installation for later development, subject to permissions/path accessibility; not acceptance evidence by itself. |
| PKG-015 | Install exact built wheel into authorized native NetBox venv, record hashes/revision, verify metadata/import and pip check against baseline; plan rollback; no core modification or plugin activation in STEP-007. |
| PKG-016 | Explicit package data for templates/static assets; inspect archives; layout and patterns reserved for STEP-007.5; no premature functional assets. |

### Mandatory official NetBox alignment

PKG-017 — The plugin must always follow official NetBox recommendations, as expressly required by the maintainer. Apply the version-specific official plugin development and installation documentation before each relevant design, implementation and validation activity. Use documented, supported extension interfaces; do not rely on undocumented internal APIs or modify NetBox core. Where official guidance is silent on Python packaging, use applicable PyPA standards; where guidance is outdated, ambiguous, or conflicts with an approved decision, record the discrepancy and seek explicit maintainer disposition before implementation rather than silently deviating. Check future target versions independently and document source version, evidence, and compatibility limits. This operational elaboration implements the maintainer's stated requirement; no claim of official certification or endorsement. The NetBox 4.4 documentation still illustrates legacy setup.py develop, whereas current official NetBox installation guidance documents pip install --editable . and PyPA recommends pyproject.toml; the approved modern equivalent preserves the editable-install intent without assuming that all current NetBox APIs apply to 4.4.9.

References: [NetBox 4.4 plugin development](https://netboxlabs.com/docs/netbox/v4.4/plugins/development/), [NetBox 4.4 installation](https://netboxlabs.com/docs/netbox/v4.4/plugins/installation/), [current official installation guidance](https://netbox.readthedocs.io/en/stable/plugins/installation/), [PyPA tool recommendations](https://packaging.python.org/en/latest/guides/tool-recommendations/), [PyPA pyproject.toml guide](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/). Consulted 2026-12-10. See [STEP-007 execution record](../execution/python-package-structure.md) for original approval and evidence.

## DEC-008 — Package Architecture & Directory Structure

Status: Approved by maintainer on 2026-12-10; documented on STEP-007 working branch, pending integration into main. DEC-001–007 remain unchanged. Identifier assigned for traceability of the explicit architecture approval.

- ARC-001: flat layout, top-level netbox_docflow/ regular Python package with __init__.py; no src/ layer or namespace packages.
- ARC-002: root pyproject.toml is canonical metadata/build configuration; explicit setuptools package discovery restricted to netbox_docflow and its subpackages, excluding tests/docs; no legacy setup.py or duplicated metadata.
- ARC-003: minimal __init__.py, no Django/NetBox import side effects or PluginConfig in STEP-007; use installed distribution metadata for version if needed per PKG-005.
- ARC-004: reserve netbox_docflow/templates/netbox_docflow/ and netbox_docflow/static/netbox_docflow/ for actual resources; explicit recursive package-data patterns scoped to these namespaces, verify both wheel and sdist; no empty placeholder directories or premature functional assets committed. Because absent assets cannot prove package-data inclusion, propose a disposable synthetic HTML/CSS fixture in an isolated temporary copy in STEP-007.7, build and inspect both archives, then discard fixture; separately inspect clean artifact from exact committed revision. Fixture artifact must never be deployed or published; report actual production asset validation pending until assets exist. If evidence insufficient for AC-007, keep pending and escalate rather than waive.
- ARC-005: root tests/test_package.py for minimal standalone metadata/import checks using standard library unittest unless subsequent approved requirements justify additional framework; create tests during authorized implementation/validation only. Validate installed artifact from outside checkout, not merely source imports. No NetBox functional tests yet.
- ARC-006: preserve README.md, LICENSE, CHANGELOG.md, AGENTS.md, CONTRIBUTING.md, SECURITY.md, ROADMAP.md, docs/ and .github/; documentation and changelog updated in their authorized stages. No configuration duplication or generated artifacts committed.
- ARC-007: STEP-008 owns PluginConfig in __init__.py; STEP-009 owns navigation.py; STEP-010 owns landing page views.py, urls.py and namespaced template; create only when authorized. Models, migrations, api/, forms, tables, filters, jobs and other modules deferred until actual requirements and authorization; no speculative scaffolding.
- ARC-008: local .venv, build/, dist/, *.egg-info and caches remain ignored; no secrets, real data or host-specific configuration in package; no core modifications.
- ARC-009: separate editable development workflow from mandatory wheel acceptance; build tools isolated from native NetBox runtime; installation permissions, rollback and exact artifact identity validated later under PKG-015.
- ARC-010: official version-specific NetBox guidance governs each future module; architecture evolves incrementally under DEC-007; changes to material decisions require approval.

Approved implementation paths for subsequent separately authorized STEP-007.6: pyproject.toml, netbox_docflow/__init__.py, tests/test_package.py. Resource directories reserved until actual resources exist. Approval does not authorize implementation, CI/CD, PR, merge or release. See [STEP-007 execution record](../execution/python-package-structure.md), CP-018 and CP-019, for provenance and approval evidence.

## DEC-009 — Proportional Engineering & Pragmatic Execution

Status: Approved by maintainer on 2026-12-11 in STEP-007/2; pending integration into main. Approval: "certo, podes avançar", in response to the explicit DEC-009 and simplified STEP-007 proposal.

Engineering processes, tools, testing and documentation must be proportional to project maturity, change risk and concrete value. Preserve incremental documentation, Project Control, handovers, branches, PRs, architectural decisions, essential testing and official NetBox alignment. Explain the practical benefit before requesting additional tools or tests. Introduce complementary checks when justified; concentrate extensive audits before releases, and implement CI/CD only when functional code benefits from automation, subject to separate authorization. Do not waive applicable security, release gates, risks or deferred obligations; document scope, rationale and revisit triggers for deferred checks. For STEP-007, preserve VAL-001–006, simplify VAL-007 while retaining public-history secret review, retain native package installation and acceptance reconciliation, then documentation and PR/handover subject to existing authorization gates. Ruff and pip-audit execution deferred at this minimal-package stage; reconsider when functional code or runtime dependencies are introduced respectively, and before release as applicable. Existing DEC-001–008 remain in force except for this expressly approved proportional scheduling of checks. No CI/CD, activation, merge or release authorization is implied.

## DEC-010 — Git-based editable development workflow

Status: Approved by maintainer on 2026-12-11 in STEP-007/2; pending integration into main. Approval: "entao esquece o wheel e vamos usar o git", in response to the explicit proposal to replace native wheel installation with Git and editable installation and defer native wheel validation to release preparation.

For authorized NetBox development/test VMs, consume the approved Git branch/revision via fast-forward-only updates in a dedicated plugin checkout, separate from NetBox core, and install the package in editable mode in the NetBox virtual environment. Verify checkout identity, service-account access, dependencies, installation/import and rollback. Reinstall when metadata or dependencies require it; reload services or perform migrations/static asset operations only when needed and separately authorized. Do not modify NetBox core or activate the plugin during STEP-007. PKG-015 and ARC-009 are superseded only regarding mandatory native wheel installation in STEP-007; AC-009 is now assessed using editable installation. Existing wheel/sdist validation evidence and AC-008 requirements remain preserved; native wheel validation is deferred to release preparation, not passed or waived. No SCP transfer required. Before commands affecting a machine, explain purpose, impact, privileges, expected result and rollback where applicable; obtain approval before modifying the test server. Preserve all remaining decisions, obligations and authorization gates.

## Post-merge reconciliation — DEC-007–010

As of PC-CHECKPOINT-010 (2026-12-11), DEC-007–010 are integrated into main through PR #16 at `3ed9b6a2102d8deb20805b4a39231f12659db754`. This supersedes historical pending-integration status labels above without changing normative content or approval provenance. DEC-010 remains the approved limited amendment to PKG-015 and ARC-009.

## DEC-012 — Self-Contained Activity Closure

Status: Approved by maintainer on 2026-12-14 in Product Discovery & Development Direction (response “aprovo” to the DEC-012 proposal, CLS-001–010, and division of discovery into independently closable activities). Integrated through PR #19 on 2026-12-14 at `cd578308ef084e2f8a55b01b4610a8bf163d4a17`.

Canonical principles: [working protocol](working-protocol.md#dec-012--self-contained-activity-closure). Each activity owns pre-merge and post-merge reconciliation; final handover follows completed reconciliation or explicitly accepted limitations. Supplemental documentary PRs are allowed only when materially necessary, as a limited exception to CP-020's single focused PR convention; all review, squash merge and authorization requirements remain. DEC-001 rules 8–10, CP-037 and DOD-004/007–009/012 are elaborated, not waived. DEC-006 remains unchanged for genuine intermediate handovers. DEC-001–010 otherwise remain intact. DEC-011 strategic direction approved at PC-CHECKPOINT-014, normative wording and Global Execution Plan revision still pending. No implementation or release authorization.

## Approved feature-level technical disposition (2026-12-14)

Under PC-CHECKPOINT-018, the maintainer selected native-only initial authorization and approved the minimum architecture and first Network Documentation plan with ND-AC-001–007. See [TFD-CP-003/004 and closure record](../execution/technical-feasibility-development-planning.md). This stages plugin-specific PAC requirements while preserving their long-term direction and mandatory native safeguards. No new DEC identifier assigned; DEC-001–010/012 remain unchanged and DEC-011 is not formalized. No implementation authorized by this record.

## DEC-011 — Continuous Product Development

Status: Strategic direction approved at PC-CHECKPOINT-014; formalization authorized at PC-CHECKPOINT-020 and consolidated proposal approved by maintainer ("concordo", 2026-12-14). Effective on this activity branch, pending integration.

Develop incrementally around useful product functionality, with a dynamic backlog and maintainer-directed priorities. Use independent feature lifecycles, practical feedback and continuous discovery, proportional engineering (DEC-009), evidence-based release readiness and central Project Control coordination. Retain all security, quality, compatibility, installation and governance obligations. The revised [Global Execution Plan](global-execution-plan.md#current-execution-plan--dec-011) governs sequencing without erasing historical approvals. No release, CI implementation or unrelated feature is authorized by this decision. DEC-012 governs closure; DEC-006 governs intermediate continuity.

## Approved feature-level amendment — Prefix duplicate policy and feedback (2026-12-15)

Maintainer approved the revised PD-Q031 and clarified PD-Q032 during #23 (“aprovo”). Native uniqueness remains authoritative; DocFlow warnings do not impose an additional duplicate prohibition. Adopt Success, Information, Warning and Error feedback classification with explicit acknowledgement of warnings and normal creation confirmation. See [questionnaire](product-discovery-questionnaire.md#pd-q031-revised-disposition-and-feedback-classification-2026-12-15). Existing governance and authorization obligations retained; no new DEC identifier assigned.

## Approved feature-level amendment — Remove prefix hierarchy feedback (2026-12-15)

Following runtime screenshots and practical feedback, maintainer approved removal of both parent and child prefix contextual messages from ordinary creation preview (“sim”). Revised PD-Q032 supersedes the hierarchy feedback requirement only; PD-Q031, native constraints and feedback classification remain unchanged. No new DEC identifier assigned.
