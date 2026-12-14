# Session Handover Protocol

Applies to any authorized agent under DEC-001, DEC-006, DEC-011 and DEC-012. GitHub is authoritative; prior conversations are not prerequisites. Use the [template](../templates/session-handover.md).

## Types

- Initialization: Project Control supplies exact authorization, scope, restrictions, predecessor disposition, canonical references and starting revision.
- Intermediate: publish and verify the activity checkpoint; retain the same branch, issue and execution record, exact authority and remaining tasks. Do not treat transition as closure.
- Final: satisfy DEC-012 reconciliation and verify maintainer merge, integrated revision, issue/Project disposition and closure evidence, or explicitly accepted limitations. Return to Project Control; no successor authority implied.

## Verification and continuity

Read AGENTS.md, working-protocol.md, decisions.md, project-control.md, execution-tracker.md, global-execution-plan.md, risks.md, future-ideas.md, release-gates-definition-of-done.md and activity-specific canonical documents (including product requirements and CI strategy when relevant). Verify remote branch, exact revision, open PRs, issue and checkpoint before resuming; stop on unexpected divergence. Inspect relevant source and evidence. Record missing access, external sources and verification limits explicitly. Preserve exact authorization, constraints, decisions, risks, evidence, deferred obligations and next action; reference permanent canonical content rather than copying it. Never claim an unverified checkpoint or merge. Follow CONT-001–010 and CLS-001–010 in full.
