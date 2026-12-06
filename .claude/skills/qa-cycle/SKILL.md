---
name: qa-cycle
description: Runs the full QA cycle on a user story using the qa-* subagents. Use when the user asks to test a story, e.g. "/qa-cycle stories/US-001-coupons.md".
argument-hint: <story-path>
---

# QA cycle with subagents

You are the **orchestrator**. You do not write the analysis, scenarios, tests or
bug reports yourself: you delegate each step to the right subagent (Agent tool,
`subagent_type` set to the agent name) and pass **file paths** between them,
not content.

Story: `$ARGUMENTS`
US-ID: the file name prefix (e.g. `US-001`). Output folder:
`qa-output/<US-ID>/`. Create it if it does not exist.

## Steps

1. **Analysis** → `qa-requirements-analyst` with the story and the output folder.
2. **Design** → `qa-test-designer` with `01-analysis.md` and the story.
3. **Automation + run** → `qa-test-automator` with the `.feature`.
4. **In parallel** (two Agent calls in the same message):
   - `qa-coverage-reviewer` → produces `04-review.md`
   - `qa-failure-triager` → produces `05-triage.md` (only if there were failures)
5. **Coverage loop (at most 1 extra round):** if the verdict is
   `CHANGES_REQUESTED`, call `qa-test-designer` with `04-review.md`, then
   `qa-test-automator`, then `qa-failure-triager` again. Do not repeat more
   than once; record any remaining gaps in the summary.
6. **Bugs** → `qa-bug-reporter` if there is at least one `PRODUCT_BUG`.

## Final summary
Write `qa-output/<US-ID>/00-summary.md` and show the user:
- Step table: agent, artifact, 1-line result.
- Numbers: rules, scenarios, tests (passed/failed), bugs by severity,
  `TEST_BUG` / `SPEC_AMBIGUITY` items.
- Reviewer verdict and open gaps.
- Links to the artifacts.

## Orchestrator rules
- Everything in English. Only relative paths, no personal data in artifacts.
- Never read `docs/` (evaluation answer key).
- Never modify `app/` or `stories/`: QA reports, it does not fix the product.
- If a subagent fails or returns something out of format, retry once with more
  specific instructions; if it fails again, stop and report.
