# Commit & Pull Request Standards

Decision: DEC-003 — Option B (Structured Standards).
Status: Approved by maintainer on 2026-12-07; integrated into main through PR #14 (32843c319e79fce6c0553af58fde068822e0a22b).
Governing policies: [DEC-001](working-protocol.md) and [DEC-002](branching-strategy.md).


## Commit message standard

- CP-001 — Use Conventional Commits in English for authored commits and squash commit titles.
- CP-002 — Use the format `type[(scope)][!]: description`, with optional body and footers separated by blank lines.
- CP-003 — Use `feat` for new functionality and `fix` for defect corrections.
- CP-004 — Use `docs`, `test`, `refactor`, `perf`, `build`, `ci`, `chore`, `style` and `revert` for their corresponding documentation, testing, restructuring, performance, build/dependency, automation, maintenance, formatting-only and reversal changes.
- CP-005 — Scope is optional; when used, choose a concise lowercase component name, e.g. core, ipam, ui, deployment or governance.
- CP-006 — Use a concise imperative description, preferably no more than 72 characters for the entire header, without a trailing period.
- CP-007 — Use the body when rationale, behavior changes, non-obvious constraints or migration implications require explanation.
- CP-008 — Mark breaking changes with `!` and include an explicit `BREAKING CHANGE:` footer describing impact and migration where applicable.
- CP-009 — Reference related issues with non-closing references such as `Refs: #3` where applicable; governance work without an issue may reference its STEP or DEC identifier.
- CP-010 — A commit type or breaking-change marker does not itself authorize a version bump, tag or release.

## Commit content and checkpoints

- CP-011 — Keep commits logically focused and reviewable; avoid mixing unrelated changes.
- CP-012 — Inspect the staged diff and intended branch before committing; stage only intended files.
- CP-013 — Never commit secrets, private configuration, production data or unauthorized proprietary material.
- CP-014 — Include relevant tests and documentation with behavior changes, either in the same commit or related commits within the authorized activity.
- CP-015 — Publish meaningful incremental checkpoints under DEC-001 and DEC-002, including incomplete but coherent work needed for continuity or testing.
- CP-016 — Clearly record incomplete work, known failures and unexecuted tests; do not describe an unverified checkpoint as complete.
- CP-017 — Do not amend or rewrite published history without explicit maintainer authorization; preserve synchronization history and use corrective commits when needed.
- CP-018 — Revert integrated changes through a dedicated reviewed PR, documenting reason and impact; do not reset main.
- CP-019 — Git-generated synchronization commits may retain their generated message or use a descriptive message; record the synchronization and revalidate affected work under DEC-002.

## Pull Request structure and traceability

- CP-020 — Open one focused PR per authorized activity or independently authorized work item, targeting main under DEC-002.
- CP-021 — Use an English Conventional Commit title that accurately represents the net change and intended squash title.
- CP-022 — Identify the related issue(s), activity, milestone and relevant decisions where applicable; use non-closing references by default.
- CP-023 — Describe purpose, scope, out-of-scope items, changes and consequential design decisions.
- CP-024 — Provide acceptance criteria and validation evidence, distinguishing passed, failed, not run and not applicable checks.
- CP-025 — Record tested revisions and environments for technical validation in accordance with BR-044 and BR-045; documentation-only PRs identify their documentary checks instead.
- CP-026 — Describe compatibility, configuration, migration, security, data-integrity and rollback implications where applicable; identify non-applicable items explicitly.
- CP-027 — Record remaining risks, limitations, dependencies and deferred work; include sanitized screenshots for relevant UI changes.
- CP-028 — Draft PRs may be used when explicitly authorized for early feedback; they do not represent readiness, approval or completion. The current STEP-005 retains its single final PR requirement.
- CP-029 — Introduce a reusable Markdown PR template after approval, with sections for scope, traceability, changes, validation, implications, remaining obligations and review checklist.
- CP-030 — Update the PR description when material changes or validation results change.

## Review, merge and closure

- CP-031 — Review the full PR diff against authorized scope, applicable decisions and acceptance criteria before requesting merge.
- CP-032 — Resolve material review findings and conflicts, repeat affected checks, and document remaining limitations before requesting final approval.
- CP-033 — Failed mandatory checks or unresolved material blockers prevent merge readiness; unavailable checks require explicit documented disposition and must not be represented as passed.
- CP-034 — The maintainer retains final merge authority; assistants must not merge under the current activity authorization.
- CP-035 — Use squash merging into main and review the resulting proposed commit title and body for meaningful traceability.
- CP-036 — Use non-closing issue references by default. Automatic closing keywords may be used only with explicit maintainer authorization after all applicable acceptance criteria are met and closure at merge is appropriate.
- CP-037 — After maintainer merge, verify the integrated revision, expected files, branch cleanup and issue disposition; do not infer completion from an open or approved PR.
- CP-038 — Preserve DEC-001 handover and DEC-002 cleanup obligations; detailed Definition of Done and release gates remain subject to STEP-005.5.

## AI-assisted contributions and enforcement

- CP-039 — AI-assisted changes shall follow the same commit, review, validation and security standards as human-authored changes.
- CP-040 — Disclose material AI assistance, consequential assumptions, limitations and unverified outcomes in the execution record or PR as applicable; do not fabricate authorship, approval or test evidence.
- CP-041 — Assistants shall stay within authorized scope, preserve unrelated work, and request approval before material scope changes or destructive actions.
- CP-042 — Human review remains mandatory before integration; AI review or generated code does not replace maintainer approval.
- CP-043 — Apply standards manually until enforcement is separately authorized and implemented; do not claim branch protection, required checks, signed commits or hooks are enforced without verification.
- CP-044 — Future automated commit linting, PR checks and related tooling are subject to CI/CD planning and separate implementation authorization; no new dependencies or settings changes are approved by this proposal.

## Examples and application

Examples: `feat(core): add plugin configuration`; `docs(governance): record branching strategy approval`; `feat(ipam)!: change prefix workflow input` (include a `BREAKING CHANGE:` footer). Use `Refs: #3` as a non-closing reference where relevant. These are illustrative, not implementation claims. The 72-character recommendation is a preference, not a hard enforcement limit. The exception for generated synchronization commits is CP-019. Apply these standards manually until separately authorized automation is implemented. No merge or release authorization is implied.

Use the [Pull Request template](../../.github/pull_request_template.md). Approval provenance and historical proposal: [execution record](../execution/repository-release-strategy.md).

## DEC-012 closure clarification

CP-020 remains the default. A focused supplemental documentary PR is permitted only where material post-merge reconciliation requires canonical document changes; it belongs to the same activity and does not waive review or maintainer squash-merge authority. Apply CLS-001–010 and CP-037 before final handover. Record the supplemental PR's own integration evidence through GitHub and handover without recursive PRs. See [DEC-012](working-protocol.md#dec-012--self-contained-activity-closure).
