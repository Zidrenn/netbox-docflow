# Risks and Limitations

| ID | Risk or limitation | Treatment |
|---|---|---|
| RISK-001 | GitHub Free private repository branch protection not enforced | Follow PR-only workflow voluntarily; verify enforcement before public release. |
| RISK-002 | Current connector cannot directly inspect or modify GitHub Projects fields/workflows or create milestone definitions | Maintainer UI evidence and manual configuration; evaluate IDEA-001. |
| RISK-003 | Item closed workflow maps closed issues to Done even if canceled or duplicate | Correct non-completion closures manually; exclude from completed work reporting. |
| RISK-004 | Project Priority and priority labels can diverge | Reconcile manually until synchronization is validated. |
| RISK-005 | Historical prototype ownership and source accuracy not confirmed | Use as functional reference; obtain authorization before reuse of employer-owned code. |
| RISK-006 | NetBox/Python compatibility, runtime and installation not yet validated | Record exact test environment and test during foundation issues. |
| RISK-007 | Dedicated vulnerability reporting channel not yet established | Establish before public distribution. |
| RISK-008 | Workflow functional tests initially outstanding | Resolved for the tested scenarios: six tests passed; see execution record. Retest after workflow changes. |

STEP-004A reconciled the full label inventory directly and the milestone inventory, general Project settings and four views using maintainer UI evidence. Direct milestone/Projects API inspection remains unavailable; RISK-002 remains open. Full field selection menus, access membership and individual workflow definitions were not independently inspected. Preserve historical workflow and archive evidence. Current VM synchronization is deferred; the two intended development environments are unverified. RISK-006 remains open. No risk closure is implied by these administrative checks.

## STEP-008 evidence update (2026-12-14)

RISK-006 remains open but is reduced in scope by successful native registration and activation on NetBox 4.4.9 / Python 3.12.16 using the approved editable development workflow. Other versions, deployment combinations, personal environment and release artifacts remain unverified. RISK-001–005 and RISK-007 remain open; RISK-008 retains its limited resolution. Windows intermittent SSH connectivity was worked around using the official SSH-over-443 endpoint; cloud-file/hardlink issues were worked around using uv copy mode. Underlying causes unconfirmed; review if recurrence impedes development. See [STEP-008 execution record](../execution/plugin-configuration.md).

## Product discovery closure update (2026-12-14)

RISK-006 remains open, further reduced by STEP-009 native navigation, authenticated non-admin access and anonymous login redirect at 51b2b37c2b4c52751e03602748a2c1205163cb1b on NetBox 4.4.9 / Python 3.12.16. This is not a permission matrix or broader compatibility validation. RISK-001–007 remain open; RISK-008 retains its limited resolution. RISK-002 still prevents direct Project board inspection; maintainer confirmed Issue #4 Done on 2026-12-14, resolving this activity's board verification requirement without closing the general risk. Historical prototype concurrency, ownership/source uncertainty and current product technical feasibility remain unverified; assess in authorized discovery and implementation. No risk waived.


## Historical functional discovery update (2026-12-14)

RISK-005 remains open: both historical reports were reviewed through all 45 pages of extracted text, but raw bytes/page images were inaccessible; historical deployment/source accuracy and ownership remain unverified. RISK-006 remains open within previously recorded limits. Native duplicate/VRF constraints, custom fields, authorization, concurrency, rollback and supported restriction administration require later technical validation. No existing risk closed or waived. See [functional discovery](../execution/historical-prototype-functional-discovery.md).

## Technical feasibility planning update (2026-12-14)

RISK-001–007 remain open and RISK-008 retains its existing limited resolution. RISK-006 includes unresolved runtime validation of native-only authorization (constrained adds, menu visibility, selectors and auxiliary endpoints), custom fields/native validators, auditing/events, concurrency, rollback, environment synchronization and supported form composition. Documentary source inspection is not runtime evidence. Implementation must resolve material authorization/integrity blockers before writes, and verify exact tested revisions; no broader compatibility claim. IDEA-002 staged by maintainer, not waived. Existing quality/security, installation, CI, personal-environment and release obligations remain intact. See [technical feasibility](../execution/technical-feasibility-development-planning.md).

## Network Documentation - residual execution risk

Replay and concurrent submissions may cause unintended repeated
creation where native constraints permit it.

Status: Open; implementation deferred by maintainer.
Owner: Project maintainer.
Follow-up: Dedicated integrity refinement before release readiness.
No durable execution receipt or plugin-owned schema introduced.
Mandatory merge-gate disposition remains outstanding under DEC-005.
