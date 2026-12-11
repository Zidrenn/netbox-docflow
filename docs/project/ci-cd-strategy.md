# CI/CD Planning Strategy

Status: Approved planning strategies consolidated during STEP-006.8; integrated into main through PR #15 (5b67ed6878d172a0c4d4023c170532921e554f7c), 2026-12-09. Technical implementation pending Issue #7 prerequisites and separate authorization.

## Authority and scope

This document consolidates the approved requirements, testing, quality/security and workflow design from the [STEP-006 execution record](../execution/ci-cd-planning.md), not a new independent decision. DEC-001–006, the [release gates](release-gates-definition-of-done.md), [branching](branching-strategy.md), [PR standards](commit-pull-request-standards.md), [versioning](versioning-release-strategy.md) and [security policy](../../SECURITY.md) remain authoritative. No executable workflow, tool installation, environment configuration, paid service or publication authorized by this document.

## Requirements and testing

CI-R01–12 (CP-006): mandatory applicable validation and evidence, not necessarily enforced GitHub checks; optional improvements remain optional. TP-001–015 (CP-008/009): layered unit, integration, smoke, regression, native installation/lifecycle and compatibility tests. Separate development workstation, isolated automated execution and authorized native NetBox test instance roles. Record exact revision, runtime/service versions, test method, expected/actual results and sanitized evidence. No arbitrary minimum coverage percentage. Permission and data-integrity checks mandatory where applicable; future write workflows require dry-run without persistent side effects, confirmation, revalidation, rollback, native constraints and relevant concurrency tests. No support declaration without actual evidence.

## Quality and security

QP-001–007 (CP-011/012): preferred candidates Ruff (format/lint and scoped security rules), pip-audit, Gitleaks CLI, package build/metadata/integrity checks; Bandit and mypy optional subject to incremental benefit. These are candidates, not definitive tools or versions. Non-mutating checks, review actual findings, no blanket exclusions or automatic waivers, no automatic fixes or dependency updates. Preserve human review and DEC-005 disposition. No real secrets or production data in tests or artifacts.

## Workflow architecture

WF-001–003 and WJ-001–009 (CP-014/015) approved as conceptual design only.

| Workflow | Trigger candidate | Scope |
|---|---|---|
| WF-001 Pull Request Validation | PR targeting main, opened/updated/reopened/ready for review | Applicable checks and evidence; no merge |
| WF-002 Integrated Revision Validation | Push to main following authorized integration; exact-revision rerun if appropriate | Verify integrated revision; no publication |
| WF-003 Release Candidate Preparation | Separately authorized manual dispatch | Build and validate candidate artifacts from approved integrated revision; future release scope, not Issue #7 implementation requirement |

Stages: WJ-001 scope/revision; WJ-002 documentary/repository checks; WJ-003 format/lint/static security; WJ-004 secrets; WJ-005 dependencies; WJ-006 package integrity; WJ-007 unit/regression; WJ-008 integration/smoke; WJ-009 evidence summary. Detailed dependencies and applicability are in CP-014. Missing, stale, cancelled or failed mandatory checks do not constitute a pass. Separate native validation where applicable. Maintainer approval and merge remain manual; tagging and publication require separate authorizations.

Use least privilege, isolated execution, reviewed immutable action revisions, synthetic data and redacted evidence. Avoid privileged processing of untrusted PR code. Avoid duplicate runs, cancel superseded runs only within the same PR, use caching only when justified, bound retention and execution, record exact tested revisions. Zero incremental expenditure required; actual shared allowance, billing controls and Actions settings must be verified before implementation. Free private repository main is unprotected; manual gates remain mandatory. No guaranteed zero bill or enforced status check claim.

## Implementation readiness and deferred work

IR-001–008, IW-001–008 and IDP-001–006 (CP-017) define readiness, ordered implementation and outstanding technical choices. Issue #7 depends on #2–5; #6 native installation independently depends on #2–5; #8 depends on #6/#7; #9 depends on #2–8. Preserve these dependencies and original issue criteria. No additional STEP identifier. Future separately authorized implementation must verify exact integrated foundation baseline, usable authorized environment, tools, services, permissions, spending controls and applicable test evidence. WF-003 and future publication automation require separate scope/authorization.

## Evidence and status

Planning approvals: CP-009 (testing), CP-012 (quality/security), CP-015 (workflow design); CP-017 implementation plan, recognized by maintainer at CP-018. Detailed traceability, sources, scenarios, job dependencies, risks, limitations and decision provenance remain in the execution record. RISK-001–007 open; RISK-008 resolved only for previously tested scenarios; IDEA-001 and PC-013/014 deferred; automatic PR template loading, runtime and both intended environments unverified. No technical tests executed during planning. Planning closure verified through PR #15, maintainer merge and Project Control acceptance at PC-CHECKPOINT-008; planning AC-001–011 satisfied. See the predecessor execution record for post-merge evidence. Issue #7 remains open; technical STEP-006 completion is pending.

[Execution tracker](execution-tracker.md) · [Global Execution Plan](global-execution-plan.md) · [Risk register](risks.md)
