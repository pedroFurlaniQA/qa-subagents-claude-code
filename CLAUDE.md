# POC — QA with Claude Code + subagents

Demo project: a team of QA agents tests the cart in `app/cart.py` against the
user stories in `stories/`.

## Layout
- `app/` — system under test (SUT). **Read-only** for the agents.
- `stories/` — user stories; they are the **oracle** (source of truth). Read-only.
- `qa-output/<US-ID>/` — every artifact produced by the QA cycle.
- `tests/` — base smoke test for the project.
- `docs/` — evaluation answer key. **Must not be read** (blocked in settings).
- `.claude/agents/` — the `qa-*` subagents.
- `.claude/skills/qa-cycle/` — cycle orchestration (`/qa-cycle <story>`).

## Conventions
- Everything in English: code, stories, scenarios, reports.
- Tests: pytest, `python -m pytest` from the project root.
- Gherkin steps in the third person ("the user ...").
- Artifacts numbered in cycle order: `00-summary`, `01-analysis`,
  `02-scenarios.feature`, `03-test-run.txt`, `04-review`, `05-triage`, `06-bugs`.
- Expected values always come from the story, never from the current code behavior.
- Artifacts use relative paths only and contain no personal data.
