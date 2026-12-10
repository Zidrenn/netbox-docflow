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
