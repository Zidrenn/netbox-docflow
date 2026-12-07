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

Residual administrative verification: full label/milestone inventories, general Project settings and some view settings are not independently verified. Project board evidence is maintainer-supplied.
