# Project Execution, Documentation & Continuity Protocol

Status: Approved (DEC-001). Adopted for subsequent activities; repository integration is subject to maintainer merge verification in the execution tracker.

## Rules

1. Maintain a central conversation named 00 — Project Control.
2. Use independent dedicated conversations for each phase or implementation.
3. Create a task-specific branch at the start of each authorized activity, after inspecting the repository and checking for overlapping work.
4. Initialize documentation before technical execution, including scope, plan, prerequisites and checkpoint.
5. Update documentation and publish checkpoints incrementally on the working branch, not just at the end.
6. Record approved decisions during execution, distinguishing proposals, approvals and verified facts.
7. Preserve risks, limitations, dependencies and deferred ideas.
8. Reconcile documentation, implementation, acceptance criteria and validation evidence before closure.
9. Submit a pull request and obtain human approval before merge. The maintainer performs or explicitly authorizes merges and releases.
10. Deliver a Session Handover to Project Control, which verifies merge and reconciles global status. An open PR is not completion.
11. GitHub is the authoritative project record; conversations are working spaces.
12. Use English for official documentation and code; working discussions may be in Portuguese.

## Execution

Project Control defines the authorized scope and prerequisites. A dedicated session reads the latest main documentation, creates its branch, initializes an execution record under docs/execution/, then executes incrementally. Resume interrupted work from the existing branch and checkpoint rather than restarting. Do not silently overwrite other work. Record exact test results, failures, unverified claims and remaining obligations. Commit meaningful checkpoints and use focused Conventional Commits.

Before the PR, reconcile all records and explain any deviation. After maintainer merge, verify the integrated state and provide the final handover to Project Control. If a merge is pending, report it as pending, not completed.

## Handover template

- Project, activity identifier and title
- Repository and branch
- Execution status: Completed / Partial / Blocked
- Scope and completed activities
- Approved decisions
- Documentation and implementation changes
- Validation results and evidence
- Risks and limitations
- Outstanding activities
- Pull request and merge status
- Recommended next steps
