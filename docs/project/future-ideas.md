# Future Ideas

## IDEA-001 — Project Management Automation

Status: Deferred; non-blocking.

Maintainer requested future investigation into assistant access to GitHub Projects and automated coherence across issues, labels, milestones, project status, priorities, branches, pull requests, documentation and releases.

Evaluate GitHub GraphQL API, GitHub Actions and GitHub Apps, with least-privilege authentication. Investigate synchronization of priority labels and project fields, validation gates, and reconciliation reports. Preserve human approval of merges and releases. Do not expose credentials or assume the current connector can manage Projects. No implementation authorized by this record.

## IDEA-002 — Permissions & Access Control Discovery

Status: Deferred discovery topic; maintainer requested explicit preservation on 2026-12-14 during STEP-009.2.

Include a dedicated permissions section in the proposed future Product Discovery & Development Direction questionnaire for Project Control. Discuss menu and plugin access, native NetBox permissions versus plugin-specific permissions, module and operation granularity (view, simulate, create, change, delete), object-level scope constraints, potential approval workflows and audit requirements. These are discovery questions, not approved product requirements or architectural decisions. Preserve server-side enforcement and least privilege under existing governance. The provisional STEP-009 page is authenticated and contains no business data or write operations; its access policy does not establish the final product permission model. Carry this topic into the STEP-009 final handover. No additional feature implementation or roadmap amendment authorized.

### IDEA-002 status update (2026-12-14)

Conceptual discovery completed and approved: PAC-001–011 in the [questionnaire](product-discovery-questionnaire.md). Technical feasibility, exact native permission integration, auditing, and practical authorization tests remain pending; IDEA-002 is not implemented or closed as a technical obligation. Future action-level permissions, approval workflows, dedicated operation history and advanced policy profiles are optional possibilities, not committed backlog requirements. IDEA-001 remains deferred.


## IDEA-003 — Validation & Restrictions

Status: Maintainer-requested complementary product direction, pending separately authorized technical assessment after initial working documentation increment. See PD-Q039.5 and PD-Q041. Explore an accessible menu for managing native-first validation/restriction mechanisms, initially narrowly scoped, potentially extending across NetBox in later approved increments. Assess supported administration interfaces, enforcement scope, permissions, security and version compatibility. Alternate documentation and restriction improvements according to practical needs. No definitive architecture, global enforcement, implementation or release commitment. IDEA-001 and IDEA-002 obligations unchanged.

## Technical feasibility staging update (2026-12-14)

IDEA-002 remains open as a future implementation obligation. The maintainer approved native-only authorization for the first Network Documentation increment; dedicated DocFlow functionality grants and delegated configuration administration are deferred until after working functionality and must be reconsidered before release decisions requiring the combined model. Native security and auditing are mandatory from first writes. Exact future permission mechanism remains unselected. See [TFD-CP-003/004](../execution/technical-feasibility-development-planning.md). IDEA-001 remains deferred; IDEA-003 remains independently authorized future assessment only, with no restriction engine selected.
