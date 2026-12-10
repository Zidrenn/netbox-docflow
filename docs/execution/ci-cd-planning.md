# STEP-006 — CI/CD Planning & Implementation

## Authorization and scope

Date: 2026-12-09. Project Control: PC-CHECKPOINT-006. Phase: PHASE-01. Maintainer authorization: planning, assessment, non-executable workflow design and documentation only. Apply DEC-001–006; DEC-006 is approved in Project Control and pending repository integration. Technical implementation remains deferred until Issues #2–5 are satisfied and separately authorized. Issue #7 remains open.

Working branch: `docs/ci-cd-planning`. Base: `32843c319e79fce6c0553af58fde068822e0a22b`.

## Execution plan

| Substep | Scope | Status |
|---|---|---|
| STEP-006.1 | Repository Assessment & Initialization | Initial record published; verification and maintainer acceptance of criteria pending |
| STEP-006.2 | Administrative Carryover & DEC-006 Integration | Pending |
| STEP-006.3 | CI/CD Requirements & Constraints | Pending |
| STEP-006.4 | Testing Strategy | Pending |
| STEP-006.5 | Code Quality & Security Strategy | Pending |
| STEP-006.6 | CI/CD Workflow Design | Pending |
| STEP-006.7 | Technical Implementation Planning | Pending |
| STEP-006.8 | Governance Documentation & Validation | Pending |
| STEP-006.9 | Pull Request & Session Handover | Pending |

## Proposed planning acceptance criteria

Identifiers are local to STEP-006; all are proposed, not approved. Historical criteria of STEP-005 remain unchanged.

| ID | Criterion | Initial disposition |
|---|---|---|
| AC-001 | Verify repository baseline, predecessor evidence and overlapping work; create authorized branch and publish/read back initial execution record | Pending final readback |
| AC-002 | Reconcile STEP-005 post-merge status, AC-010–011, DEC-002–005 integration, and handover; preserve historical evidence | Pending |
| AC-003 | Integrate approved DEC-006 and CONT-001–010 with explicit provenance; preserve DEC-001–005 rules and checkpoints | Pending |
| AC-004 | Document traceable CI/CD requirements, mandatory versus optional checks, plan constraints, costs, risks and prerequisites using official sources | Pending |
| AC-005 | Approve testing strategy including unit, integration, regression, installation, permissions, integrity, dry-run, rollback, compatibility and evidence requirements | Pending |
| AC-006 | Approve code quality and security strategy, tooling assessment, dependency/secret/package checks and review/enforcement boundaries | Pending |
| AC-007 | Approve non-executable workflow design covering triggers, dependencies, failure handling, permissions, cache, artifacts, reproducibility and release authorization | Pending |
| AC-008 | Document future Issue #7 implementation sequence, Issues #2–5 dependency gate, environment prerequisites and outstanding decisions | Pending |
| AC-009 | Reconcile governance documentation, references, approved wording, risks, deferred obligations and documentary validation under DEC-005; no unauthorized technical changes | Pending |
| AC-010 | Submit a single documentation-only PR with non-closing Issue #7 reference, evidence and maintainer review; maintainer performs merge | Pending |
| AC-011 | Verify integrated revision, expected files, branch cleanup and issue disposition; deliver final handover to Project Control | Pending |

Final status after satisfaction: Planning Completed / Implementation Pending. No implication of runtime readiness or completion of Issue #7. Criteria involving merge or post-merge verification cannot be satisfied in advance.

## Initial checkpoint — STEP-006.1

Checkpoint label: STEP-006-CP-001 (proposed local convention). Direct GitHub reads confirmed main HEAD equals the authorized base; only main existed before branch creation; zero open PRs; 25 tracked files (recursive tree excluding directories). PR #14 merged, head `78dfef517ab7cc4ce83910abd806545d8261833f`, merge SHA equals base, 56 commits and 19 changed files. Maintainer/Project Control supplied 19/19 integrated files, 25/25 verified tracked files, zero discrepancies, 11/11 predecessor acceptance criteria and accepted handover; these are preserved as supplied evidence rather than claimed fresh per-file integration comparisons. DEC-001–005 total 232 approved rules per predecessor record.

Consulted root instructions, README, roadmap, contribution and security policies, changelog, documentation index, PR template, all twelve project documents and three existing execution records. Long records reviewed for relevant sections and identifiers; exhaustive revalidation is not claimed. Current main documents still contain pre-merge status wording for STEP-005 and DEC-002–005; AC-010–011 pending in historical execution record. This is expected administrative carryover assigned to STEP-006.2, not a conflict or reopening. Global Execution Plan remains historical and unmodified. No plugin package or executable workflow path in baseline tree. Branch creation returned success; initial record commit and readback to be independently verified.

Issues #2–9 open. Issue #7 expressly depends on #2 (package), #3 (PluginConfig), #4 (navigation), #5 (landing page); implementation blocked by these dependencies. Planning may precede foundation implementation. No separate STEP identifier introduced. Repository plan/Actions capabilities and current settings require later assessment; no settings changed.

## Preserved obligations

RISK-001–007 open; RISK-008 resolved only for six previously tested scenarios. IDEA-001 deferred/non-blocking. PC-013 VM synchronization and PC-014 multi-environment registration deferred. Automatic PR template loading untested; runtime compatibility and both intended development environments unverified. Preserve separate development workstations and NetBox test instances. Preserve all seven phases and fourteen historical top-level STEP identifiers. No risk closure or new deferral authorized.

## Continuity and constraints

Apply approved CONT-001–010 proactively, with persistent verified checkpoints and intermediate handover on the same branch and record when needed; no extra PR or branch for session changes. Original approval wording to be recovered and distinguished from documentary elaboration in STEP-006.2. Do not start plugin development, configure VMs, create/enable executable workflows, change settings, incur costs, create tags/releases, close Issue #7, commit to main, merge, or advance to STEP-007. Material decisions require individual maintainer approval. Official documentation and commits in English. Next gate: verify initial record and obtain maintainer approval of proposed planning criteria before STEP-006.2.

## STEP-006-CP-002 — Authorization and historical recovery (2026-12-09)

Maintainer approved AC-001–011, operational decomposition and STEP-006-CP-XXX naming; recognized STEP-006.1 completed and AC-001 satisfied; authorized ADM-001–008 only. Initial remote HEAD 16bf7b862a702ae440624852407c91d149fa2e6c and record blob 2d65ac9ee6223f82066e6687bef04d0ae492b056 independently read back, 11 criteria present. STEP-006.2 in progress. Maintainer requested concise practical approval summaries while retaining full repository evidence.

ADM-001: verify baseline and predecessor evidence; ADM-002: reconcile predecessor execution and AC-010–011; ADM-003: reconcile integration metadata; ADM-004: recover DEC-006 provenance; ADM-005: formalize continuity principles; ADM-006: reconcile indexes and coordination records; ADM-007: validate preservation and consistency; ADM-008: checkpoint and report disposition. These are operational subdivisions of authorized scope.

Historical recovery: Project Control proposal contained CONT-001–010 titles only; approval on 2026-12-09 explicitly required integration, preservation of DEC-001–005, preventive continuity, intermediate handovers and persistent checkpoints. Detailed operational directions supplied in STEP-006 authorization are authoritative for implementation; any English explanatory wording is documentary elaboration, not recovered verbatim historical rule text. No separate historical rule bodies recovered. Do not import Project Erica rule identifiers or represent them as DocFlow approvals.

## STEP-006-CP-003 — Administrative reconciliation (2026-12-09)

ADM-001–004: predecessor evidence checked at initialization, AC-010–011 reconciled from direct PR evidence and accepted handover, integration metadata corrected in four canonical policy documents, Decision Register, documentation index and changelog; predecessor execution record appended, tracker updated and Project Control current transition appended. Historical records retained. Working revision before this checkpoint: 0de7c9eca5ca56f0f53c55635a9baa5f8bf26a17. No normative rule edits intended. DEC-006 formalization and full documentary preservation validation follow; no new material decision proposed at this checkpoint.

## STEP-006-CP-004 — DEC-006 integration and ADM-001–008 disposition (2026-12-09)

ADM-005–006: ten approved titles and explicitly labelled operational elaboration appended to working protocol; approval quotation and provenance recorded in Decision Register; AGENTS.md, documentation index and changelog updated. DEC-006 documented on working branch only; main integration awaits final maintainer merge. No new normative scope introduced.

ADM-007: independently read canonical policies at baseline and working branch and compared rule lines exactly: DEC-001 12/12, DEC-002 46/46, DEC-003 44/44, DEC-004 57/57, DEC-005 73/73; 232/232 unchanged. Full file comparisons confirm DEC-001 original content is exact prefix and DEC-002–005 differ only in integration status line. Ten CONT titles present. Global Execution Plan, risks, future ideas and PR template blob SHAs unchanged. Comparison via dedicated compare action: 18 commits ahead, zero behind, 13 changed paths, all Markdown; generic fetch compare endpoint rejected and alternative succeeded. No runtime tests applicable to this documentary checkpoint. No claim of fresh predecessor per-file comparison, Project board inspection or environment validation.

ADM-008: AC-002 and AC-003 satisfied in documentary working-branch scope; ADM-001–008 completed. STEP-006.1 and STEP-006.2 completed; AC-004–011 pending. Main merge and implementation remain unauthorized; Issue #7 remains open, prerequisites #2–5 outstanding. Risks and obligations preserved. No new material decision required: detailed wording follows explicit maintainer directions, with historical provenance clearly differentiated. Next: STEP-006.3 only after maintainer authorization. Concise approval summaries requested; detailed evidence remains in GitHub.

## STEP-006-CP-005 — Requirements assessment authorization (2026-12-09)

Maintainer recognized STEP-006.2 complete and AC-002–003 satisfied; authorized STEP-006.3 and REQ-001–008 only. Previous checkpoint verified. REQ-001 baseline and issue dependencies; REQ-002 governance traceability; REQ-003 mandatory versus optional checks; REQ-004 GitHub plan and automation capability; REQ-005 cost scenarios; REQ-006 security and operational constraints; REQ-007 prerequisites and risks; REQ-008 validation and disposition. No implementation, merge or STEP-006.4 authorized. Material decisions require maintainer approval.


## STEP-006-CP-006 — Requirements and constraints assessment (2026-12-09)

### REQ-001 — Verified baseline

GitHub repository metadata: private personal repository, main default, squash merge allowed, merge commit/rebase/auto-merge disabled, connector push/pull permitted but admin/maintain unavailable. Main remains 32843c319e79fce6c0553af58fde068822e0a22b; branch metadata protected=false. Actions runs endpoint reports zero runs; workflow inventory endpoint rejected by connector, so enabled state and repository Actions policies are unverified. Baseline tree and documentary changes contain no executable workflows. GitHub Free is the existing approved plan assumption, not independently verified billing entitlement. Issue #7 remains open, requires compatible test/lint tooling, package/plugin smoke tests, applicable route/permission coverage and PR checks; depends on #2–5 (open at initialization). Foundation scope excludes IPAM workflows, Docker support and PyPI publication.

### REQ-002–003 — Traceability and check classification

The following requirement labels are local assessment references, not new approved governance decisions. Mandatory means mandatory when applicable under DEC-005, not necessarily an enforced GitHub status check. Implementation mechanisms remain proposals until authorized.

| Requirement | Classification and scope | Existing authority |
|---|---|---|
| CI-R01 Authorized scope, review and exact revision evidence | Mandatory for every relevant PR; documentary profile for docs-only | RDY-001–010, MRG-001–006, CP-020–027, TST-001/011 |
| CI-R02 Package build/install, activation, NetBox system check | Mandatory where applicable; foundation baseline | TST-002/008, Issue #7, VR-052 |
| CI-R03 Behavior, invalid input, boundaries, regression | Mandatory as applicable; targeted tests for changes | TST-004, AGENTS.md |
| CI-R04 Routes, navigation, templates, authentication and permissions | Mandatory as applicable; foundation smoke and negative authorization cases | TST-003/005, Issue #7 |
| CI-R05 Dry-run, confirmation, atomicity, rollback, native constraints and concurrency | Mandatory for relevant future writes; not applicable to foundation-only scope without writes; never waive future obligations | TST-006/007, AGENTS.md, ROADMAP.md |
| CI-R06 Compatibility, configuration, migration, installation, upgrade and removal evidence | Mandatory as applicable; exact tested combinations only | BR-041–046, TST-008–010, VR-030–036, RLG-007 |
| CI-R07 Compatible test and lint tooling, repeatable PR checks | Mandatory deliverable of Issue #7; specific tools, thresholds and enforcement mechanism pending | Issue #7, MRG-004/009, TST-012 |
| CI-R08 Dependency/security review, no secrets or unauthorized material, isolated data | Mandatory outcomes; scanner choice and severity policy pending | BR-040/046, MRG-007, TST-010, RLG-008/009, VR-050/051/057, SECURITY.md |
| CI-R09 Human review, failed applicable mandatory checks prevent readiness, repeat checks after changes | Mandatory regardless of platform enforcement | MRG-008–012, CP-031–037, GAT-001–009 |
| CI-R10 Integrated revision validation, version consistency, artifact provenance and integrity, independent release authorization | Mandatory for applicable release gates; not automatic publication | RLG-003–016, VR-037–039/054–057 |
| CI-R11 Extra coverage percentages, broad matrices, performance benchmarks, SBOM automation, dashboards, scheduled checks | Optional improvements unless later approved or required by applicable risk/feature; no fixed threshold chosen | RDY-004/005, GAT-006, DEC-005 |
| CI-R12 Persistent evidence and continuity, exact disposition of checks | Mandatory; preserve not-run versus not-applicable distinctions | DEC-001/006, CP-024/025, GAT-001–008 |

### REQ-004 — Platform assessment

Official GitHub documentation consulted 2026-12-09:
- https://docs.github.com/en/actions/concepts/billing-and-usage — Actions available for modern Free plans including private repositories, subject to settings and allowances.
- https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches — private protected branches require Pro/Team/Enterprise; current main is unprotected. Checks can report outcomes but cannot enforce required merge checks on this plan. Manual DEC-005 gates remain mandatory.
- https://docs.github.com/en/code-security/getting-started/github-security-features — dependency graph, basic Dependabot alerts/updates and advisory database are candidates; repository settings/manifest support not verified. Native private code scanning, secret scanning/push protection and dependency review are not included in this personal Free plan; private artifact attestations require Enterprise Cloud. Do not equate lack of premium features with lack of security requirements; assess compatible free/local alternatives in STEP-006.5. No paid upgrade or visibility change proposed.
- https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository — settings and permissions must be verified before implementation, not modified now.

### REQ-005 — Cost feasibility (illustrative, not measured)

Canonical billing pages retrieved 2026-12-09: https://docs.github.com/en/billing/concepts/product-billing/github-actions and https://docs.github.com/en/billing/reference/product-usage-included. Current canonical documentation expresses Free allowance as USD 12 included monthly compute, shared with eligible account usage; standard Linux example USD 0.006/min, equivalent to 2,000 minutes if exclusively used for those runners. Some indexed older copies still express 2,000 minutes directly; use current canonical monetary allowance, not a guaranteed dedicated minutes quota. Artifact allowance 500 MB shared with Packages, cache 10 GB per repository separate; storage accrues hourly. Public standard hosted and self-hosted runner usage free from Actions compute charges per documentation, but self-hosting has infrastructure, maintenance and security costs and is not authorized. No change of visibility or runner selection made.

Illustrative scenarios (sum of job minutes, including reruns; assume standard Linux rate, no other consumption, storage within allowance): light 30 runs x 5 min = 150 min / USD 0.90; moderate 60 x 10 = 600 min / USD 3.60; heavier 120 x 15 = 1,800 min / USD 10.80; stress 150 x 20 = 3,000 min / USD 18, USD 6 beyond full allowance. Actual duration, PR volume, shared consumption, cache/artifact usage and rates unverified. Zero incremental expenditure remains existing constraint; no guarantee of zero bill without confirming remaining allowances, spending controls and account configuration. Before implementation, maintainer must verify billing/usage and effective stop-spending controls or explicitly authorize an alternative no-cost validation method. No budget configuration or financial commitment made.

### REQ-006–007 — Operational constraints and prerequisites

GitHub secure use reference https://docs.github.com/en/actions/reference/security/secure-use recommends least privilege and immutable action revision references. Candidate design controls: read-only repository token where sufficient, reviewed SHA-pinned dependencies, isolated ephemeral hosted execution, synthetic data only, no production or workplace credentials, sanitized logs/artifacts, bounded retention and job timeouts, avoid privileged processing of untrusted PR code. Detailed tool and workflow decisions reserved for STEP-006.5–006.6. No self-hosted runner on either intended VM assumed or configured. Workstations author and publish; test instances consume authorized exact revisions and validate actual running plugin. A hosted smoke test does not replace native installation validation.

NetBox official references https://netbox.readthedocs.io/en/stable/plugins/development/ and https://netbox.readthedocs.io/en/stable/plugins/installation/ support package-based plugin registration and installation/activation; stable documentation is not proof of target runtime compatibility. Determine exact NetBox/Python and required service versions, dependency constraints, package metadata, test isolation and permission fixtures after foundation prerequisites. No target versions selected. Issue #2–5 completion, authorized test environment readiness, compatible tooling, Actions policies, budget controls and separate implementation authorization are prerequisites. Preserve PC-013/014 deferred, RISK-001–007 open, RISK-008 limited to tested scenarios, IDEA-001 deferred, automatic PR template loading untested. RISK-001 manual gate remains; RISK-006 runtime compatibility remains; additional assessment observations (shared quota exhaustion, unavailable premium checks, dependency supply chain and runner isolation) are candidate design constraints, not new approved risk IDs or closures. No need for new material decision yet: assess tools and mechanisms in their assigned substeps, not select them now.

### REQ-008 — Disposition

REQ-001–007 assessed in documentary scope; AC-004 evidence prepared. Source findings distinguish capabilities from enabled state, illustrative costs from actual consumption and mandatory outcomes from optional automation. No implementation or tests executed; runtime tests not applicable to this assessment, future required tests remain not run. No new tool/technology selection, paid service, setting change, release, merge, issue closure or STEP-006.4 execution. REQ-008 documentary closure subject to readback and maintainer transition; no new material decision required. Working record remains authoritative for detailed assessment.

## STEP-006-CP-007 — Testing strategy authorization (2026-12-09)

Maintainer recognized STEP-006.3 complete and AC-004 satisfied; authorized STEP-006.4 and TST-PLAN-001–008 only. Previous HEAD verified. Preserve DEC-001–006, risks and obligations; no implementation, merge or STEP-006.5. Operational subdivisions: 001 scope and baseline; 002 test levels and candidate harness; 003 foundation scenarios; 004 permission and data integrity scenarios; 005 compatibility and environments; 006 evidence and acceptance gates; 007 strategy proposal and material decisions; 008 validation and checkpoint. Prior cost clarification: USD 12 is monthly included compute allowance, not a subscription fee or cash credit; at USD 0.006/min, 800 standard Linux job minutes represent USD 4.80 of eligible usage, subject to shared account allowance and storage costs. Reconfirmed official GitHub billing documentation on 2026-12-09. No expenditure authorized.


## STEP-006-CP-008 — Testing strategy proposal (2026-12-09)

### TST-PLAN-001–002 — Scope and test levels

Trace to CI-R01–09/12, TST-001–012, BR-040–046, VR-030–036 and Issue #7. The initial v0.1.0 foundation covers Python package, PluginConfig, navigation, landing page, native installation and repeatable PR validation. Future IPAM write workflows are not implemented or assumed available. The following layered strategy is proposed for maintainer approval (AC-005); no test framework is selected definitively.

| Level | Purpose | Candidate execution |
|---|---|---|
| Unit | Pure logic, configuration validation and boundaries without external services where feasible | Python unittest or pytest; choose after package/runtime discovery |
| Integration | Real NetBox/Django registration, URL resolution, templates, database and permissions | Native Django test runner/TestCase or pytest-django with compatible NetBox bootstrap |
| Smoke | Build/install package, load plugin, system check, landing page and navigation | Isolated CI runtime where supported; repeat relevant checks on native instance |
| Regression | Reproduce defects and protect previously validated behavior | Add targeted tests at appropriate level, retain them in future runs |
| Installation/lifecycle | Native install, activation, restart, upgrade/removal/rollback as applicable | Authorized isolated NetBox test instance; exact installed revision verified |
| Compatibility | Validate explicitly declared runtime combinations | Controlled version matrix only after target versions discovered |

Django native testing is a strong candidate because NetBox is a Django application; pytest and pytest-django are alternatives, not selected dependencies. Django TestCase is suitable for many ORM scenarios; TransactionTestCase or equivalent real transaction-boundary testing is needed where commit/rollback or concurrent visibility is material. Never infer transactional correctness from a test wrapper that itself rolls back. Mock only external boundaries or isolated unit dependencies; do not mock away the actual integration behavior under test. No arbitrary coverage percentage mandated. Official references consulted 2026-12-09: https://netbox.readthedocs.io/en/stable/plugins/development/ ; https://netbox.readthedocs.io/en/stable/development/getting-started/ ; https://docs.djangoproject.com/en/5.2/topics/testing/tools/ ; https://netbox.readthedocs.io/en/stable/plugins/installation/ . Django 5.2 source illustrates test APIs; it is not a selected or verified target version. Match documentation to actual NetBox runtime before implementation.

### TST-PLAN-003–004 — Scenario inventory

Local planning identifiers, not executed tests or new approved requirements. Applicability follows actual scope and existing governance.

| ID | Scenario and expected evidence | Phase / trace |
|---|---|---|
| TP-001 | Package builds, metadata consistent, expected package data included, install/import from clean environment | Foundation; #2/#7, TST-002/008 |
| TP-002 | PluginConfig registered, configuration loads, system checks succeed | Foundation; #3/#7, TST-002 |
| TP-003 | Navigation and named routes resolve; landing page renders using native conventions; no unsupported feature claims | Foundation; #4/#5/#7, TST-003 |
| TP-004 | Anonymous and unauthorized users cannot bypass applicable authorization via direct URLs; permitted users obtain intended access; navigation visibility consistent with actual policy | Foundation; #4/#5/#7, TST-005 |
| TP-005 | Valid and invalid configuration/input behavior and boundaries as applicable; no unexpected exceptions | Foundation/ongoing; TST-004/008 |
| TP-006 | Regression reproduces known defect before fix where feasible, verifies fix and retains test | Ongoing; TST-004 |
| TP-007 | Native install/enable/restart and running revision confirmed; removal/recovery checked according to approved procedure | #6/#8, TST-002/008, BR-045 |
| TP-008 | Repeat checks for each declared NetBox/Python/deployment combination; record actual versions and results | #8/release, TST-009, VR-030–036 |
| TP-009 | Future writes: dry-run changes no persistent data, including related objects and relevant side effects; confirmation required and stale plans revalidated | Future applicable write scope; TST-006 |
| TP-010 | Future writes: validate permissions on every affected object/action, invalid input and direct auxiliary endpoint access; denied operations leave state unchanged | Future applicable write scope; TST-005–007 |
| TP-011 | Future writes: force failure mid-operation and verify atomic rollback; reuse existing objects without silent changes; verify native uniqueness and duplicate handling | Future applicable write scope; TST-006/007 |
| TP-012 | Future writes: test relevant simultaneous operations, transaction visibility and conflicts using isolated connections and realistic backend; no unsupported concurrency claim | Future applicable write scope; TST-007 |
| TP-013 | Upgrade/removal and migration recovery where relevant, explicit irreversible operations and backup/restore requirements | Applicable lifecycle scope; TST-008, VR-035 |
| TP-014 | Documentary-only diff: accuracy, links, identifiers, provenance, scope and unchanged approved wording | Documentary PR; TST-011 |
| TP-015 | Final integrated release revision revalidated, artifact content/integrity and install evidence tied to exact commit | Release scope; RLG-003–010 |

TP-009–012 are deferred in implementation scope until relevant functionality exists, not waived. No production data, employer materials, shared production database or real credentials in tests. Synthetic fixtures, isolated test databases and separate service configuration required. Verify actual permission model before defining expected HTTP status codes or permission names. No claims of tested scenarios.

### TST-PLAN-005 — Environment and compatibility strategy

Three distinct roles: development workstation authors/publishes; isolated automated runner validates repeatable checks against exact revision; authorized native NetBox test instance validates installation, activation, real runtime and lifecycle. The two intended test instances are unverified and neither is configured here. Workplace authorization required. Do not equate runner success with native runtime success or claim two environments are required for every PR; validate every declared supported combination before support claim. Start with one verified native target as baseline candidate, expand matrix only after evidence and approval. Discover NetBox, Python, Django, PostgreSQL, Redis and relevant OS/deployment versions from actual environment and upstream requirements, not latest-version assumptions. No Docker deployment support introduced; isolated CI service containers, if later proposed, are test infrastructure only and do not imply plugin Docker support.

### TST-PLAN-006 — Evidence and gates

For each scenario record ID, related issue/requirement, exact commit SHA, environment/runtime/service versions, test method, actual command or manual procedure, expected/actual result, status, sanitized evidence reference and reviewer where applicable. Status Pass/Fail/Not run/Not applicable/Pending under GAT-001–009. Not applicable requires scope reason; unavailable applicable test is Not run, not Pass. Failed or missing mandatory applicable evidence blocks readiness; permitted non-blocking deferral requires explicit documented disposition and approval, never waives mandatory controls. Re-run affected tests after material changes and validate integrated release revision separately. PR automation reports evidence; maintainer retains merge authority. No automatic release/tag or Issue #7 closure.

### TST-PLAN-007–008 — Proposed material decision and disposition

Propose layered testing with automated repeatable unit/integration/smoke/regression validation and separate native installation/lifecycle validation, evidence-based compatibility matrix, mandatory applicable permission/data-integrity checks, no fixed coverage quota. This is a strategy approval, not approval of a specific runner, framework, version, infrastructure or cost. TST-PLAN-001–007 assessment and proposal completed; TST-PLAN-008 documentary verification pending readback and maintainer strategy approval. AC-005 pending approval. Preserve all prior decisions, risks and obligations, including RISK-001–007 open, RISK-008 previously tested scenarios only, IDEA-001 deferred, PC-013/014 deferred, automatic PR template loading and environments unverified. No executable files, tests, VM changes, workflows, merge or STEP-006.5. Initial CP-007 immediate equality readback returned false; subsequent independent read confirmed expected HEAD and full appended authorization text; no assumption of byte equality from that initial response. Continue using exact verified checkpoint.


## STEP-006-CP-009 — Testing strategy approval and closure (2026-12-09)

Maintainer explicitly approved the layered testing strategy, scenarios TP-001–015, complementary validation on NetBox instances, evidence requirements and absence of an arbitrary minimum coverage percentage. Authorized closure of TST-PLAN-008 and validation of AC-005 only. No definitive tool selection, CI/CD implementation, merge or STEP-006.5 authorization.

TST-PLAN-008 documentary validation: verified previous remote HEAD 52a9608d3d8a327b0b0c29b0d450e2ff5f1825f7 and blob 7e5fe50d003c753d1513d54c8d7a39611e00be94; all 15 scenario identifiers present once, in sequence. Approved scope and evidence requirements correspond to the proposal recorded at CP-008, including applicable permission and integrity safeguards, separate native installation validation, exact revision/runtime evidence, no unsupported compatibility claims, and no fixed coverage quota. No proposal content changed. Approval applies to strategy only, not framework, runner, versions, costs, or infrastructure. TST-PLAN-001–008 completed; AC-005 satisfied in planning/documentary scope. STEP-006.1–006.4 completed, AC-001–005 satisfied, AC-006–011 pending. Runtime tests not executed and remain subject to future applicable requirements. No test results or environment readiness claimed.

DEC-001–006, RISK-001–007 open, RISK-008 previously tested scenarios only, IDEA-001 deferred, PC-013/014 deferred, automatic PR template loading and both intended environments unverified; Issue #7 implementation pending Issues #2–5 and separate authorization. All previous checkpoints and the Global Execution Plan preserved. No new decision identifier assigned; approval recorded against existing strategy and AC-005. Next: STEP-006.5 only on explicit maintainer authorization.

## STEP-006-CP-010 — Quality and security assessment authorization (2026-12-09)

Maintainer recognized STEP-006.4 completed and AC-005 satisfied; authorized STEP-006.5 and QAS-001–008 only. Prior remote HEAD verified. QAS-001 baseline and traceability; QAS-002 formatting/linting; QAS-003 static analysis; QAS-004 dependency and vulnerability assessment; QAS-005 secret detection; QAS-006 package integrity; QAS-007 review/enforcement strategy and material proposal; QAS-008 validation and disposition. Prefer free solutions; preserve all decisions, risks and obligations. No implementation, merge or STEP-006.6 authorized. Tool choices remain provisional pending runtime compatibility and maintainer approval.


## STEP-006-CP-011 — Code quality and security strategy proposal (2026-12-09)

### QAS-001 — Baseline and traceability

CI-R07–10, Issue #7, MRG-003/004/007/009/011, TST-004/005/008/010/012, GAT-001–009, BR-040–046, VR-050–057, RLG-008–010 and SECURITY.md govern this assessment. Foundation code and package metadata do not yet exist. No scan or tool execution performed; no claim of vulnerability-free code. Candidate tools are free/open-source software, not a financial commitment; hosted execution consumes shared Actions allowance. Exact versions, license terms at adoption, target Python support, install source and configuration require verification before implementation.

### QAS-002–006 — Candidate comparison and recommended baseline

| ID | Area | Preferred candidate / approach | Alternative and rationale | Limits |
|---|---|---|---|---|
| QP-001 | Python formatting and linting | Ruff: unified formatter and lint checker, MIT | Black + Flake8 + isort: mature separate tools, more configuration and overlap; not preferred initially | Verify target Python syntax, style and NetBox conventions; run check-only in CI, no automatic edits |
| QP-002 | Static security analysis | Ruff security rule subset (S) as initial candidate, supplemented by human review | Bandit: dedicated Python AST scanner; evaluate incremental coverage before adding duplicate checks | Pattern analysis cannot prove authorization, data integrity or absence of vulnerabilities; review false positives, especially test fixtures |
| QP-003 | Static typing | Gradual type hints where useful; mypy optional candidate for later assessment | No mandatory strict type checking at foundation stage | Django/NetBox dynamic models and stubs require compatibility assessment; no blanket type-ignore policy |
| QP-004 | Dependency vulnerability audit | pip-audit against actual resolved authorized Python dependency set; separate compatible tool environment if needed | Dependabot alerts/updates as complementary capability if available and enabled; OSV service supported by pip-audit | Known advisory coverage only, not malware or arbitrary code detection; scan full resolved runtime graph including relevant transitive packages, identify upstream NetBox-managed dependencies without altering core; no automatic fix/install from untrusted input |
| QP-005 | Secret detection | Gitleaks CLI, local or isolated runner, redacted output; scan candidate changes and baseline history as authorized | GitHub native secret scanning unavailable in current private Free plan; Gitleaks Action wrapper has separate license terms, not necessary | Pattern detection imperfect; use synthetic fixtures; avoid posting detected value; real exposed credential requires revocation/rotation and separate remediation authorization |
| QP-006 | Package integrity | PyPA build and twine check candidates plus metadata/file inventory, clean install/import and SHA-256 digest recorded against exact source revision | Native build backend tooling once chosen in Issue #2 | twine check validates metadata/description, not security or authenticity; hash proves content identity only; no upload or publication; no assumption of reproducible bit-identical builds |
| QP-007 | Human review and enforcement | Check-only quality/security gates, explicit disposition of findings, maintainer review of exact revision | Paid integrated scanning or required branch checks not proposed | main unprotected; manual DEC-005 gates mandatory regardless of CI result |

Official upstream sources consulted 2026-12-09: https://docs.astral.sh/ruff/ and https://github.com/astral-sh/ruff (MIT, lint/format); https://bandit.readthedocs.io/en/latest/ and https://github.com/PyCQA/bandit (security AST analysis); https://mypy.readthedocs.io/en/stable/ (gradual typing); https://github.com/pypa/pip-audit (known dependency advisories, limitations, explicit vulnerability exclusions); https://github.com/gitleaks/gitleaks and https://gitleaks.io/ (secret scanner and personal-account action licensing); https://twine.readthedocs.io/en/stable/ (distribution metadata checking). PyPA build is a candidate subject to package discovery and upstream documentation validation; no tool version pinned or installed. No claim that all tools work with unverified target versions.

### QAS-007 — Review and enforcement proposal

Approve a minimal baseline profile: Ruff format/lint including scoped security rules, pip-audit, Gitleaks CLI, build/metadata/integrity checks and human review. Keep Bandit and mypy optional until demonstrated incremental benefit, not waive security or typing-related functional requirements. Tool names are preferred candidates only, not definitive selection or authorization to install. During implementation choose compatible versions, review licenses and distribution provenance, pin verified tool/action revisions and review updates. Prefer isolated tool environments to avoid changing NetBox runtime dependency constraints. Keep checks non-mutating; no auto-fixes, dependency upgrades, commits, merge, publishing or disclosure of sensitive findings by automation.

Mandatory applicable checks must pass before readiness; a scanner outage or failed invocation is Not run/Fail as appropriate, never a pass. Confirmed exposed secrets and unresolved material security defects block readiness. All findings reviewed for applicability and actual risk, including upstream dependency ownership and available compatible fixes. No blanket exclusions or severity-only automatic waiver; narrowly scoped false-positive dispositions require evidence and reviewer, permitted non-blocking residual risk follows GAT-005 (rationale, owner, follow-up, approval); mandatory security controls cannot be waived. Record tool/version/configuration, exact commit, scope, exit status, advisory identifiers and sanitized evidence. Scan output and artifacts must not disclose secrets. Review security-sensitive code manually for actual NetBox permissions, validation, transactional behavior and integrity; test strategy remains approved. Artifact evidence records source SHA, build inputs, file inventory, digest, install evidence; no claim of authenticity from digest alone. Retain the zero incremental expenditure constraint, no paid scanners or visibility changes. Future workflow design in STEP-006.6; implementation readiness in STEP-006.7. No executable config or new risk identifiers introduced.

### QAS-008 — Disposition

QAS-001–007 assessment and proposal completed; QAS-008 documentary verification and AC-006 pending maintainer strategy approval. Preserve DEC-001–006, approved TP-001–015, RISK-001–007 open, RISK-008 previously tested scenarios only, IDEA-001 deferred, PC-013/014 deferred, automatic PR template loading and environments unverified, Issue #7 pending #2–5. No technical checks executed, tools installed, settings changed, workflows created, merge performed or STEP-006.6 started. No definitive technology selection. Detailed thresholds, rule exclusions, runtime versions and automation configuration remain future implementation decisions. Material approval requested for the proposed minimal baseline profile and review policy only.


## STEP-006-CP-012 — Code quality and security strategy approval and closure (2026-12-09)

Maintainer explicitly approved the STEP-006.5 strategy, QP-001–007, initial candidate tools, optional improvements, and review and failure-handling principles. Authorized QAS-008 closure and AC-006 validation only. Definitive tool selection, CI/CD implementation, merge and STEP-006.6 remain unauthorized.

QAS-008 documentary validation: verified prior remote HEAD cb8cbb555b351a43d5317831daeb2da2a53cc030 and execution-record blob 5a7ae9c1363c88388da63e10084e51009d9de419. QP-001–007 each present once in sequence. Approval matches CP-011: Ruff, pip-audit, Gitleaks CLI and package build/metadata/integrity checks as initial candidates; Bandit and mypy optional subject to incremental benefit; mandatory applicable checks and documented findings disposition under DEC-005, human review and zero incremental expenditure retained. No proposal content changed. This is strategy approval, not definitive selection of tools, versions, rules, runner or infrastructure, and not authorization to install or execute them. QAS-001–008 completed; AC-006 satisfied in planning/documentary scope. STEP-006.1–006.5 completed; AC-001–006 satisfied, AC-007–011 pending. No technical checks executed or environment compatibility claimed.

Preserve DEC-001–006, TP-001–015, RISK-001–007 open, RISK-008 previously tested scenarios only, IDEA-001 deferred, PC-013/014 deferred, automatic PR template loading and both intended environments unverified. Issue #7 implementation pending Issues #2–5 and separate authorization. All prior checkpoints and the Global Execution Plan preserved. No new decision identifier assigned; approval recorded against the existing strategy and AC-006. No settings, code, workflows or other files changed; no merge. Next: STEP-006.6 only upon explicit maintainer authorization.

## STEP-006-CP-013 — Workflow design authorization (2026-12-09)

Maintainer recognized STEP-006.5 completed and AC-006 satisfied; authorized STEP-006.6 and WFD-001–008 only. Previous HEAD and record blob verified. WFD-001 baseline and traceability; WFD-002 trigger and scope design; WFD-003 validation stages and job dependencies; WFD-004 failures and human gates; WFD-005 permissions and isolation; WFD-006 caching, artifacts, cost and reproducibility; WFD-007 release preparation/publication separation and material proposal; WFD-008 documentary validation and disposition. Preserve all decisions, risks and obligations. No executable workflow creation or enablement, implementation, merge or STEP-006.7 authorized. No definitive tool, version, runner or infrastructure selection.


## STEP-006-CP-014 — Non-executable workflow design proposal (2026-12-09)

### WFD-001 — Baseline and traceability

CI-R01–12, approved TP-001–015 and QP-001–007, DEC-001–006, Issue #7 and its dependencies #2–5 govern the design. This is conceptual prose and job dependency documentation only. No YAML workflow, executable script, action configuration, runner, repository setting, or release automation created. Candidate mechanisms must be validated against actual repository settings and target runtime at implementation. Existing Free private repository main is unprotected; manual approval and evidence gate remain mandatory. No change of scope or approved risk disposition.

### WFD-002 — Proposed workflow inventory and triggers

| ID | Conceptual workflow | Trigger candidate | Purpose |
|---|---|---|---|
| WF-001 | Pull Request Validation | pull_request targeting main: opened, synchronize, reopened, ready_for_review | Validate candidate integration and relevant changes; report only |
| WF-002 | Integrated Revision Validation | push to main after authorized merge; optional manual rerun for exact integrated revision | Verify actual main revision and detect integration regressions; no publication |
| WF-003 | Release Candidate Preparation | Explicit maintainer-authorized manual dispatch after release preparation PR merge and integrated revision verification | Build candidate artifacts and evidence for exact approved revision; never tag or publish |

WF-001 and WF-002 are candidates for the later Issue #7 implementation, subject to readiness and scope; WF-003 is a future release-preparation design, not an Issue #7 requirement or authorization to implement publication. Manual dispatch requires workflow on default branch and appropriate permissions; supplied ref/input does not constitute release approval. Verify exact authorized revision and fail if mismatched; do not silently select latest main. No tag-triggered publication, scheduled jobs, deployment, external distribution or automatic dependency update/merge workflow proposed. Do not execute privileged PR code via pull_request_target or privileged downstream workflow_run. Avoid duplicate branch-push CI on ordinary feature branches. Draft PR heavy jobs may be deferred, but readiness requires all applicable checks; document skip reason. Conservative full validation when change classification is uncertain; docs-only profile only when no code/config/build/dependency/workflow changes or other relevant technical implications. Do not rely on path filters that silently suppress required validation. 

### WFD-003 — Job dependencies and check scope

| ID | Conceptual stage | Dependency / outcome |
|---|---|---|
| WJ-001 | Scope and revision identification | Entry; record event, PR head, base and actual tested merge SHA where applicable, or exact integrated SHA; determine applicable profile |
| WJ-002 | Documentary and repository checks | WJ-001; scope, references, approved wording and metadata checks as applicable |
| WJ-003 | Formatting, lint and static security | WJ-001; QP-001/002; optional extras not mandatory absent approval |
| WJ-004 | Secrets review | WJ-001; QP-005, candidate diff and authorized baseline history as applicable; redacted evidence |
| WJ-005 | Dependency resolution and audit | WJ-001; authorized resolved graph and QP-004; no automatic fix |
| WJ-006 | Package build and integrity | WJ-003–005 successful when applicable; package metadata, file inventory, digest, candidate wheel/sdist as appropriate |
| WJ-007 | Unit and regression tests | WJ-001 and compatible test dependency setup; relevant TP scenarios; may run independently of WJ-003–005 to surface failures |
| WJ-008 | Integration and smoke tests | WJ-006 and WJ-007 successful; isolated runtime with verified compatible services; install built candidate, plugin activation, system checks, routes and permissions |
| WJ-009 | Evidence summary and readiness recommendation | Evaluate all applicable job outcomes, including failures, cancelled, skipped and missing results; always attempt reporting when technically possible; never turn failure into pass |

For docs-only changes apply WJ-001/002/004/009 and any additional applicable checks. For technical changes run relevant WJ-002–008 under approved strategies; native environment validation remains separate human-reviewed evidence when applicable. Independent checks can run concurrently subject to quota; group jobs or sequence where cheaper without obscuring evidence. Do not assert jobs completed if runner or summary is cancelled. WF-002 repeats applicable checks against actual squash-merged revision; WF-003 requires approved integrated SHA and verified applicable evidence, builds from clean exact revision, validates package integrity and installation as applicable, reports candidate evidence without publication. No exact CI service configuration or executable dependency graph selected.

### WFD-004 — Failures and human approval

Mandatory applicable checks must pass before merge readiness, including separately recorded native validation. Failed, missing, cancelled, skipped or stale applicable checks are not success. Scope-based non-applicability recorded under GAT-003; unavailable checks Not run; permitted non-blocking deferral only under GAT-005. A newer PR revision may cancel superseded PR runs to save allowance; use PR-specific concurrency, never cancel an unrelated release or integrated validation. A rerun is evidence for its exact revision, not an automatic waiver. Reassess after base/head changes and material changes; pull_request default tested SHA is simulated merge revision, not necessarily head or final squash commit. Record actual checkout SHA plus head/base and event, and revalidate final integrated release revision. A green check is advisory on current plan; maintainer retains final decision and merge action. No automatic closing keywords or issue closure. A post-merge failure triggers documented investigation and separately authorized corrective PR, not automatic rollback or history rewrite.

### WFD-005 — Permissions and isolation

Proposed explicit least privilege: repository contents read only where necessary, other token scopes none by default; no write, release, package publication, identity token or deployment permissions needed for these conceptual workflows. Reassess exact action requirements before implementation; do not elevate solely for status reporting. No repository secrets, production credentials, workplace data or persistent VM runner access for PR validation. Treat PR code, dependencies and event metadata as untrusted; avoid interpolating uncontrolled inputs into shell commands, avoid privileged processing of PR outputs. Prefer isolated ephemeral hosted runner candidate, no self-hosted runner selection. Use synthetic fixtures, isolated test databases/services and sanitized logs. Review action publisher/source and pin verified full commit SHAs; review dependency/action updates. Repository Actions enablement, fork approval rules, available permissions and billing controls remain unverified and require maintainer authorization before any settings change.

### WFD-006 — Caching, artifacts, reproducibility and cost

Cache only non-sensitive downloaded dependencies where justified, key by OS/runtime/dependency manifest or resolved constraint digest, and ensure correctness on cache miss. Prefer no cache for first implementation until baseline measured; do not cache credentials, configuration with secrets, test databases or release artifacts. Treat restored cache as untrusted, preserve low-trust read-only restrictions, do not enable privileged cache writes from PR jobs. Keep artifacts distinct from cache: sanitized test reports, package file inventory, candidate build outputs and SHA-256 manifest, tied to run ID and source SHA. Artifact retention proposal: shortest useful duration (initial candidate 7 days for routine PR evidence, subject to settings and actual usage); retain durable approved evidence in repository records, not solely expiring artifacts. Release candidate retention to be determined at authorized release preparation; do not assume storage exemption. Never publish PR artifacts as release assets. Build candidate from clean exact revision with recorded tool, runtime, runner image and dependency constraints; validate install from candidate package, avoid reusing unrelated binaries. Record reproducibility inputs and limitations; no bit-identical build or cryptographic provenance claim without evidence. Private Free artifact attestations not assumed available. Bound job timeouts and concurrency, cancel stale PR runs, measure job minutes and storage, avoid unnecessary matrices; zero incremental spend constraint and effective budget controls must be verified before implementation. No numeric timeout or retention setting approved by this design alone.

### WFD-007 — Release separation and approval proposal

Propose three conceptual workflows WF-001–003 and nine stages WJ-001–009. Flow: PR validation -> applicable native evidence -> explicit maintainer review/merge -> exact integrated revision validation -> separately authorized candidate preparation when release-ready -> maintainer approval of exact release revision and artifacts -> separate tag authorization -> separate publication authorization -> post-publication verification under DEC-004/005. Candidate preparation does not create tags, release objects, publish packages, deploy or alter visibility. No executable publishing workflow proposed in this activity. Future publication automation requires separate design and explicit authorization; do not assume plan supports enforced approval gates. The material approval requested is architecture/behavior only, not executable configuration, infrastructure, expenditure or specific tool/version selection.

Official GitHub references consulted 2026-12-09: https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows (PR event types and simulated merge SHA); https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax (job dependencies, permissions, concurrency and cache modes); https://docs.github.com/en/actions/concepts/workflows-and-actions/dependency-caching and https://docs.github.com/en/actions/reference/workflows-and-actions/dependency-caching (cache isolation and security); https://docs.github.com/en/actions/concepts/workflows-and-actions/workflow-artifacts (artifact lifecycle); https://docs.github.com/en/actions/reference/security/secure-use (least privilege and pinned actions); https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository (settings and retention). These describe platform capabilities, not verified account configuration.

### WFD-008 — Disposition

WFD-001–007 assessed and proposed; WFD-008 and AC-007 pending maintainer strategy approval and documentary verification. Preserve DEC-001–006, TP-001–015, QP-001–007, RISK-001–007 open, RISK-008 previously tested scenarios only, IDEA-001 deferred, PC-013/014 deferred, automatic PR template loading and both environments unverified. Issue #7 pending #2–5 and separate authorization. No workflow files or executable configuration created, enabled or run, no settings changed, no costs committed, no merge, no release/tag, no STEP-006.7. No new governance decision identifier assigned. Detailed implementation choices remain deferred.


## STEP-006-CP-015 — Workflow design approval and closure (2026-12-09)

Maintainer explicitly approved the STEP-006.6 design, WF-001–003, WJ-001–009, execution, security, cost optimization and failure-handling principles, and separation of validation, integration, release preparation and publication. Authorized WFD-008 closure and AC-007 validation only. No CI/CD implementation, executable workflow creation or enablement, merge or STEP-006.7 authorization.

WFD-008 documentary validation: verified prior remote HEAD 28be884eaf7dc8fd9d8aaccd5c1bc2ba68dec343 and execution-record blob 9977919d813aa6b1a96d3c9602136a4bd3865646 using exact revision read. The initial CP-014 branch read had returned the previous blob; subsequent exact revision read confirmed the expected blob and inventory. WF-001–003 and WJ-001–009 each present once in sequence. Approval matches CP-014: PR validation, integrated revision validation, separately authorized release-candidate preparation, applicable native evidence and human merge gate, explicit separate tagging/publication approvals, least privilege, isolation, redacted evidence, revision traceability, cost controls and failure disposition. No proposal content changed. WFD-001–008 completed; AC-007 satisfied in documentary planning scope. STEP-006.1–006.6 completed; AC-001–007 satisfied, AC-008–011 pending. No definitive implementation choices approved; WF-003 remains future release-preparation scope, not an Issue #7 implementation requirement. No runtime tests or workflow executions claimed.

Preserve DEC-001–006, TP-001–015, QP-001–007, RISK-001–007 open, RISK-008 previously tested scenarios only, IDEA-001 deferred, PC-013/014 deferred, automatic PR template loading and both intended environments unverified. Issue #7 implementation pending Issues #2–5 and separate authorization. All prior checkpoints and Global Execution Plan preserved. No new governance decision identifier assigned. Only this execution record updated; no executable workflows, settings, code, release, tag or merge. Next: STEP-006.7 only upon explicit maintainer authorization.

## STEP-006-CP-016 — Technical implementation planning authorization (2026-12-09)

Maintainer recognized STEP-006.6 completed and AC-007 satisfied; authorized STEP-006.7 and IMP-001–006 only. Previous HEAD and record blob verified. IMP-001 dependency and baseline assessment; IMP-002 implementation readiness prerequisites; IMP-003 ordered implementation work packages mapped to Issue #7; IMP-004 outstanding technical decisions and ownership; IMP-005 implementation validation and completion gates; IMP-006 documentary validation and disposition. Preserve all decisions, risks, dependencies and obligations, including Issues #2–5. Only material decisions submitted for approval. No implementation, environment configuration, merge or STEP-006.8 authorized.


## STEP-006-CP-017 — Future CI implementation plan (2026-12-09)

### IMP-001 — Dependency assessment

Direct GitHub issue reads on 2026-12-09 confirm Issues #2–9 are open and their acceptance criteria remain unchecked. Issue #7 (Establish automated testing and CI) depends explicitly on #2 (package structure), #3 (PluginConfig), #4 (navigation) and #5 (landing page). #3 depends on #2; #4 on #3; #5 on #3/#4. #6 (native installation procedure) independently depends on #2–5; #8 (compatibility and installation) depends on #6/#7; #9 (release preparation) depends on #2–8. Preserve these exact dependencies; #6 is not a new Issue #7 prerequisite, although an appropriate verified native validation procedure is needed for applicable checks. Neither planning completion nor issue state alone establishes technical readiness. Future CI implementation remains within STEP-006, a cross-phase activity, with no new top-level STEP identifier. It is not authorized by this planning approval.

### IMP-002 — Readiness checklist

The following local implementation readiness identifiers are derived from approved governance, not new independent requirements. All remain pending or not yet verified in technical scope.

| ID | Readiness evidence | Status |
|---|---|---|
| IR-001 | Issues #2–5 implemented, reviewed, integrated, verified and their applicable acceptance criteria satisfied; exact baseline SHA | Blocked: issues open |
| IR-002 | Maintainer explicitly authorizes Issue #7 implementation, scope and dedicated task branch/record; inspect current repository and overlapping work | Pending |
| IR-003 | At least one authorized usable native NetBox test instance and suitable development workstation; verify access, isolation, workplace authorization if applicable and exact runtime/service versions | Unverified |
| IR-004 | Confirm actual package layout, pyproject/build backend, dependency constraints, NetBox plugin APIs and approved test scenarios against foundation baseline | Pending #2–5 |
| IR-005 | Approve compatible tool versions, test harness and runner/service setup; inspect provenance and licenses, pin dependencies/actions where appropriate | Pending |
| IR-006 | Verify GitHub Actions availability/settings, permissions, effective no-spend controls, remaining shared allowance and artifact limits; authorize any setting change separately | Unverified |
| IR-007 | Confirm synthetic fixtures, isolated test data/services and permission expectations; no production access or credentials | Pending |
| IR-008 | Reconcile DEC-001–006, TP-001–015, QP-001–007, WF-001–003/WJ-001–009, risks and obligations; initialize persistent checkpoint before executable changes | Pending implementation authorization |

Do not require both intended native instances to be configured to begin every technical task; validate actual environment prerequisites proportionately under BR-041–046/RDY-005. PC-013/014 remain deferred, RISK-006 unresolved. Declare support only for tested combinations. If any mandatory applicable prerequisite is unmet, record Blocked/Pending and obtain disposition rather than proceeding on assumptions.

### IMP-003 — Ordered future work packages

Local planning identifiers IW-001–008 map to Issue #7 acceptance criteria (AC labels below are descriptive references to its existing checklist, not replacement issue text). A future separately authorized task branch and execution record will be initialized from the then-current main; do not reuse this documentation branch after integration.

| ID | Work package | Dependencies / Issue #7 mapping |
|---|---|---|
| IW-001 | Reassess readiness IR-001–008; initialize implementation branch and record; inspect exact foundation baseline | All applicable readiness gates |
| IW-002 | Select and document compatible Python test harness, lint/security/build tools and version constraints; establish reproducible local check procedure | IW-001; select/document tooling |
| IW-003 | Implement foundation package/build/install/import, PluginConfig, routes/navigation/landing page and applicable authentication/permission tests with synthetic data | IW-002; package/plugin smoke and route/permission coverage; TP-001–006 |
| IW-004 | Implement check-only formatting/lint, dependency audit, secret detection and package integrity checks; validate representative findings and failure behavior without real secrets | IW-002; tooling and safe PR checks; QP-001–007 |
| IW-005 | Implement authorized WF-001 PR validation stages WJ-001–009 with correct applicability, isolated execution, least privilege and evidence reporting | IW-003/004; PR checks |
| IW-006 | Implement authorized WF-002 integrated revision validation, exact revision evidence and failure reporting; preserve human merge authority | IW-005; approved workflow design; integrated revision check after authorized merge |
| IW-007 | Execute applicable local, PR and native tests; verify check failure, skip/cancel/stale evidence handling, quota/storage behavior, permissions and sanitized logs; fix findings and re-run | IW-003–006; actual evidence for Issue #7 |
| IW-008 | Review documentation/changelog, reconcile acceptance criteria and DEC-005 gates, submit reviewed PR, obtain maintainer merge, verify integrated revision/checks and branch cleanup, reconcile Issue #7 and handover | IW-007; post-merge evidence cannot be required before merge |

IW-003/004 may proceed independently after tooling approval; validation must precede readiness. IW-006 integrated execution evidence is action-dependent after merge; before merge validate design/configuration and applicable PR checks, then verify actual integrated run afterward. WF-003 release-candidate preparation remains future separately authorized scope, not an Issue #7 implementation requirement. #6 native installation and #8 broader compatibility remain separate activities; #9 release preparation follows #2–8. Future IPAM dry-run/transaction/concurrency checks TP-009–012 apply when corresponding features exist, not waived or prematurely implemented. No Docker deployment support, PyPI publication, tags or automatic releases.

### IMP-004 — Outstanding decisions

| ID | Decision / evidence needed | Resolution point |
|---|---|---|
| IDP-001 | Actual NetBox/Python/Django/database/cache service versions and supported baseline | #2 and readiness review |
| IDP-002 | Test framework/bootstrap, fixtures and expected permission model | #3–5 evidence and IW-002/003 |
| IDP-003 | Final tool versions, rule sets, exclusions, dependency resolution and package build backend | #2 and IW-002/004; material choices approved by maintainer |
| IDP-004 | Hosted runner image/service topology, job separation, matrix, timeout, cache and retention settings | IW-001/005; based on measured usage and verified compatibility |
| IDP-005 | Actual Actions settings, account allowance and enforceable spending safeguards | Before workflow enablement, maintainer verification/authorization |
| IDP-006 | Native environment access and lifecycle procedure, compatibility expansion and release candidate preparation timing | Relevant authorized #2–6/#8/#9 activities |

No selection or configuration made now. Maintainer owns scope, material technology choices, budget authorization, settings, merge and release actions. Future implementation executor owns technical evidence, documentation and escalation; workplace access requires appropriate authorization. No new risk closure or risk identifier assigned.

### IMP-005 — Implementation completion evidence

Issue #7 original acceptance criteria remain authoritative: (1) compatible test/lint tooling selected and documented; (2) package/plugin smoke tests plus route and permission coverage as applicable; (3) actual PR checks with limitations documented and no secrets exposed. Map these respectively to IW-002/004, IW-003/007, IW-005/007. Also reconcile approved WF-002 integrated validation, applicable DEC-005 documentary/technical and post-integration gates, exact commit and runtime evidence, mandatory check outcomes and residual risks. Demonstrate success and controlled failure of applicable checks; distinguish Pass/Fail/Not run/Not applicable/Pending; no unsupported claim of enforced branch protection or complete vulnerability detection. Require maintainer review and merge, post-merge verification and handover. Issue #7 closure requires applicable criteria satisfied and explicit maintainer authorization; no automatic closing keyword or closure now. Technical STEP-006 completion cannot be claimed from planning PR alone.

### IMP-006 — Disposition

IMP-001–005 assessed and documented, IMP-006 documentary validation subject to independent checkpoint readback. AC-008 evidence prepared. No new material decision required: implementation order and readiness criteria operationalize existing approved requirements; outstanding technical choices are expressly deferred to their authorized resolution points. Preserve all decisions, risks, dependencies, limitations and obligations, including RISK-001–007 open, RISK-008 previously tested scenarios only, IDEA-001 deferred, PC-013/014 deferred, automatic PR template loading and both intended environments unverified. All Issues #2–9 remain open. No issue edits, executable files, environment configuration, tool installation, setting changes, expenditure, tags/releases, merge or STEP-006.8 performed. Next transition requires explicit maintainer authorization.

## STEP-006-CP-018 — Governance documentation authorization (2026-12-09)

Maintainer recognized STEP-006.7 completed and AC-008 satisfied; authorized STEP-006.8 and GOV-001–008 only. Previous HEAD and record blob verified. GOV-001 inventory and baseline; GOV-002 consolidate approved CI/CD strategy; GOV-003 reconcile documentation indexes and governance references; GOV-004 validate normative preservation; GOV-005 validate strategy traceability and dependencies; GOV-006 reconcile acceptance criteria and obligations; GOV-007 documentary scope and consistency checks; GOV-008 checkpoint and disposition. No implementation, PR creation, merge or STEP-006.9 authorized. Only material findings require maintainer approval.


## STEP-006-CP-019 — Governance consolidation and validation (2026-12-09)

GOV-001–003: baseline and comparison inspected; consolidated the approved planning strategy in [CI/CD Planning Strategy](../project/ci-cd-strategy.md), with explicit scope, authority, approval checkpoints, requirements, layered testing, quality/security candidates, conceptual workflows, future implementation readiness and deferred obligations. Updated AGENTS.md, documentation index, changelog, execution tracker and Project Control references. No new governance decision, technical selection or authorization introduced. Historical initial status tables remain historical; the current disposition below supersedes them.

GOV-004: independently compared baseline and working revision canonical policy documents. DEC-001 original content is an exact prefix; its 12 numbered rules unchanged. DEC-002–005 full contents differ only in post-merge integration status line; 46/44/57/73 rules respectively unchanged, total 232/232. CONT-001–010 present once in sequence. Global Execution Plan, risks, future ideas and PR template blob SHAs unchanged. DEC-006 provenance and limitations preserved.

GOV-005: inventory validated in execution record: CI-R01–12 (12), TP-001–015 (15), QP-001–007 (7), WF-001–003 (3), WJ-001–009 (9), IR-001–008 (8), IW-001–008 (8), IDP-001–006 (6), each sequence confirmed. Initial automated CI-R count expected an identifier-only cell; actual cells include descriptive text, so corrected the pattern and verified all 12 without editing identifiers. Consolidated strategy refers to approved checkpoints CP-009/012/015 and recognized CP-017; no change to approvals or dependencies. Issue #7 remains dependent on #2–5; WF-003 remains future separate scope. No new Issue #6 dependency.

GOV-006: current disposition AC-001–008 satisfied in documentary planning scope; AC-009 satisfied subject to verified closure checkpoint. AC-010/011 remain pending final PR, maintainer merge and post-merge verification/handover. RISK-001–007 open; RISK-008 previously tested scenarios only; IDEA-001, PC-013/014 deferred; automatic PR template loading, runtime and both intended environments unverified. No new risk closure or material decision. Technical implementation remains pending.

GOV-007: comparison at ee5344bcad18e876e7176fcbdc3fe4dca6fe2227 showed 39 commits ahead, zero behind, 14 changed paths all Markdown, 27 tracked files (two added), no executable workflow paths. Checked local Markdown link destinations in six principal governance/index documents against exact revision tree; zero missing file destinations. This is path validation, not exhaustive external URL or anchor validation. No runtime tests applicable to documentary scope; future technical tests remain unexecuted. Prior checkpoints retained, including CP-001 initial record and CP-002–018 headings.

GOV-008: documentary consolidation completed, no material findings requiring approval. STEP-006.1–006.8 completed subject to verified checkpoint; STEP-006.9 awaits explicit authorization. No PR created, merge, CI/CD implementation, workflow enablement, settings change, issue edit, tag or release. Planning is not yet closed: maintainer review/merge and post-merge verification remain mandatory.

## STEP-006-CP-020 — Final planning closure authorization (2026-12-09)

Maintainer recognized STEP-006.8 completed and AC-009 satisfied; authorized STEP-006.9 and CLOSE-001–008. CLOSE-001 baseline and overlap verification; CLOSE-002 final documentary and normative validation; CLOSE-003 acceptance criteria and obligations reconciliation; CLOSE-004 pre-merge gate assessment and final checkpoint; CLOSE-005 single documentation PR submission and verification; CLOSE-006 maintainer review/merge; CLOSE-007 integrated revision and branch cleanup verification; CLOSE-008 final Session Handover. Last three actions remain pending maintainer confirmation of merge as applicable. No merge, technical implementation or STEP-007 authorized. Previous HEAD and record blob verified; main remains 32843c319e79fce6c0553af58fde068822e0a22b, no open PR, Issue #7 open. Comparison: 40 commits ahead, zero behind, 14 changed paths all Markdown. No conflicting work found in this check.


## STEP-006-CP-021 — Final pre-merge documentary assessment (2026-12-09)

CLOSE-001–004 completed in authorized documentary scope. Rechecked exact baseline and working revision, no overlapping open PR, main unchanged, Issue #7 open with dependencies #2–5. Tree comparison: 27 tracked files, 14 changed Markdown paths (12 modified, two added), 13 unchanged, zero deletions and no executable workflow paths. Independently revalidated 232/232 DEC-001–005 rules unchanged, original DEC-001 content exact prefix, DEC-002–005 metadata-only changes; CONT-001–010 present. Global Execution Plan, risks, ideas, PR template and other unchanged paths verified by tree blob identity. All CI-R01–12, TP-001–015, QP-001–007, WF-001–003, WJ-001–009, IR-001–008, IW-001–008, IDP-001–006 and AC-001–011 identifiers confirmed in sequence; approval checkpoints retained. Prior GOV-007 path checks cover six principal documents (not exhaustive external URL/anchor verification). Tracker and Project Control pre-merge status reconciled and read back. No technical checks executed: not applicable to this documentary PR, future required technical checks remain not run.

DEC-005 pre-merge disposition: MRG-001–003 scope and approved requirements reconciled; MRG-004/005 documentary evidence satisfied; MRG-006 documentation/changelog updated, no technical configuration, migration, compatibility or rollback changes; MRG-007 documentary review, no intentionally introduced credentials, confidential production data or unauthorized material; no automated secret scan executed; MRG-008 baseline unchanged, no overlap detected; MRG-009 risks and deferred work retained, no identified material documentary blocker; MRG-010 PR submission pending; MRG-011 human review pending; MRG-012 maintainer squash merge pending. AC-001–009 satisfied; AC-010 PR/merge and AC-011 post-merge verification/handover remain pending. No claim of human review or merge readiness beyond documentary assessment. No release gate or technical readiness inferred.

Preserve RISK-001–007 open, RISK-008 previously tested scenarios only, IDEA-001 and PC-013/014 deferred, automatic PR template loading and runtime/environments unverified. No new deferrals, risks or material decisions. AI assistance materially contributed to documentation, repository operations and documentary validation. CLOSE-005 authorized single PR with non-closing reference to Issue #7; CLOSE-006–008 pending maintainer confirmation and subsequent verification/handover. No workflow creation, CI/CD implementation, merge, issue closure, release/tag or STEP-007.

## Post-merge administrative reconciliation — STEP-007.2 (2026-12-10)

Historical pre-merge checkpoints and acceptance tables above are retained unchanged. PR #15 merged by maintainer on 2026-12-09 at 14:49:59 UTC, merge commit 5b67ed6878d172a0c4d4023c170532921e554f7c; 14 changed files directly confirmed by PR metadata. Final reviewed revision 75016e770826f20d276700d6b5a7b500f75b1824 and CP-021; accepted predecessor handover records 14/14 changed files and 27/27 tracked files verified, zero discrepancies. Those historical file counts are handover evidence, not a fresh exhaustive byte comparison. Branch deletion independently confirmed by paginated branch enumeration in STEP-007.2. Project Control accepted final handover and authorized STEP-007 at PC-CHECKPOINT-008. AC-001–009 remain satisfied in planning scope; AC-010 (PR submission and maintainer merge) satisfied by PR #15; AC-011 (integration verification, branch cleanup, issue disposition and final handover) satisfied by accepted closure evidence and current confirmation. Final disposition: Planning Completed / Implementation Pending. DEC-006 integrated; all 68 planning elements and DEC-001–006 preserved. Issue #7 remains open, dependent on #2–5 and separate authorization. No executable CI/CD, technical tests, compatibility claim, settings changes, risk closure or new deferral. See [STEP-007 execution record](python-package-structure.md).
