# Project Workflow

**Scope:** Project management, working sessions, activity closure, and session continuity.
**Excludes:** Git procedures, release procedures, product requirements, and technical specifications.

The `00 — Project Control` conversation coordinates project direction, priorities, scope, and activity transitions.

- The maintainer retains final authority over project decisions and activity authorization.
- GitHub Issues and Projects track work and progress.
- Pull requests and Git provide implementation and integration evidence.
- Working sessions focus on their authorized scope.
- Handovers communicate relevant progress, blockers, outstanding work, and recommended next steps.
- Project Control does not duplicate information already maintained in the repository or GitHub.

## Working sessions

- Define the objective and scope before starting work.
- Use dedicated conversations when useful, independently of branch and pull request lifecycles.
- Work incrementally, prioritizing functional progress.
- Record relevant decisions and update affected documentation as work progresses.
- Use GitHub to track implementation and outstanding work.

## Session continuity

- Prepare a concise handover before conversation continuity becomes difficult.
- Preserve the current scope, relevant decisions, validation results, limitations, and outstanding work.
- Resume from the existing repository state without unnecessarily repeating completed work.
- A session transition does not require a new branch, commit, or pull request and does not grant additional authorization.

## Activity closure

- Validate the implemented changes proportionately to their scope and risk.
- Update affected documentation and relevant GitHub Issues or Projects.
- Disclose outstanding work, limitations, and blockers.
- Distinguish implementation, integration, functional acceptance, and release readiness.
- Leave the repository and documentation in a coherent state.
- Provide a final handover when necessary for project continuity.

## Handovers

- Initialization: define the authorized scope, constraints, and starting point.
- Intermediate: summarize progress, relevant decisions, validation, blockers, and remaining work.
- Final: summarize the outcome, integration status, and outstanding work.
- Verify relevant repository state before resuming.
- Never assume new authorization or claim unverified results.
- Reference existing documentation instead of duplicating it.

## Handover template

- Activity / issue / status:
- Authorized scope and restrictions:
- Branch / current revision:
- Completed work and relevant decisions:
- Validation results:
- Pending work / risks / blockers:
- PR / merge status (if applicable):
- Next steps:

## Project management

- Use Kanban without mandatory sprints or artificial deadlines.
- Use GitHub Issues for tasks and GitHub Projects for progress tracking.
- Use existing project statuses, labels, priorities, and milestones.
- Mark work as Done when applicable acceptance criteria are met and required changes are merged.
- Canceled or duplicate issues do not count as completed work.