# Project Management

## Methodology

Kanban with no mandatory sprints or release dates. Issues are the work items; pull requests provide implementation evidence. The board is private and named NetBox DocFlow — Development.

Statuses: Backlog (not ready), Ready (prerequisites met), In Progress, In Review, Testing, Done (acceptance criteria fulfilled and relevant changes merged). Review and testing may iterate. Blocked work uses status: blocked.

## Classification

Types: bug, feature, enhancement, documentation, maintenance, security, testing, accessibility (prefix type:).
Priorities: critical, high, medium, low (prefix priority:).
Areas: core, ipam, ui, configuration, deployment, ci-cd (prefix area:).
Special statuses: blocked, needs review, needs discussion (prefix status:).
Preserve duplicate, good first issue, help wanted, invalid, question, wontfix.
These are the agreed 27-label scheme; only labels applied to the eight issues have been directly verified by connector.

Project Priority single-select: P0 — Critical, P1 — High, P2 — Medium, P3 — Low. Keep aligned with priority labels. Size: XS, S, M, L, XL (relative complexity, not duration).

Milestones follow ROADMAP.md: v0.1.0 Plugin Foundation, v0.2.0 IPAM Documentation, v0.3.0 Interconnections & Advanced IPAM, v0.4.0 Customization, v0.5.0 Distribution, v1.0.0 Stable Release. No artificial deadlines. Milestone 1 association verified for issues #2–#9; other milestone definitions not independently verified.

## Views

- Development Board: Board grouped by Status; no filter; manual order; Priority, Size, Milestone on cards.
- Backlog: Table grouped by Status; status:Backlog,Ready; Priority ascending; Title, Status, Priority, Size, Labels, Milestone.
- Release Planning: Table grouped by Milestone; Priority ascending; Title, Status, Priority, Size, Milestone.
- Completed: Table grouped by Milestone; status:Done; Title, Status, Milestone, Assignees.

Four views evidenced by screenshots; some persistence and general settings remain to verify.

## Initial issue classification

| Issue | Priority | Size |
|---|---|---|
| #2 | P1 | S |
| #3 | P1 | M |
| #4 | P2 | S |
| #5 | P2 | M |
| #6 | P1 | M |
| #7 | P1 | L |
| #8 | P1 | L |
| #9 | P1 | M |

## Workflows

Enabled: Auto-add sub-issues to project; Auto-add to project (repository netbox-docflow, filter is:issue is:open); Item added to project (issue only → Backlog); Item closed (issue → Done); Item reopened (issue → Backlog).
Disabled: Sync with issue status, Auto-archive items, Auto-close issue, Code changes requested, Code review approved, Pull request linked to issue, Pull request merged.
Five enabled workflows evidenced by screenshots; two issue-only adjustments confirmed by maintainer but not independently re-inspected. All six workflow and cleanup tests passed on 2026-12-07 using maintainer UI evidence and connector issue operations; see [execution record](../execution/project-management.md). Test items #10 and #11 were closed without milestones and archived by the maintainer. The final board contains seven Backlog and one Ready development issues, with five active workflows.

Canceled/duplicate issues must not count as completed work. Correct their status manually if Item closed moves them to Done. Do not use automatic closing keywords in PRs before all acceptance criteria are met.

## Definition of Done (proposed)

Acceptance criteria fulfilled, code reviewed where applicable, applicable tests passed, documentation and changelog updated where applicable, risks recorded, and relevant PR approved and merged. The detailed checklist remains subject to maintainer confirmation. Do not mark an unverified task complete.

## Automation

See IDEA-001 in future-ideas.md.
