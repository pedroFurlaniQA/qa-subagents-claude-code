# POC: QA with Claude Code + subagents

An orchestrator (the `/qa-cycle` skill) coordinates 6 specialized subagents
that analyze a user story, design Gherkin scenarios, automate them in pytest,
run them, review coverage, triage failures and write bug reports.

```
/qa-cycle stories/US-001-coupons.md
        │
        ▼
 qa-requirements-analyst (sonnet) ──► 01-analysis.md
        ▼
 qa-test-designer (sonnet) ─────────► 02-scenarios.feature
        ▼
 qa-test-automator (sonnet) ────────► tests/ + 03-test-run.txt
        ▼
 ┌────────── in parallel ──────────┐
 qa-coverage-reviewer (opus)    qa-failure-triager (opus)
   ► 04-review.md                 ► 05-triage.md
 └───────────────┬─────────────────┘
   CHANGES_REQUESTED? → 1 extra round of design + automation + triage
        ▼
 qa-bug-reporter (haiku) ───────────► 06-bugs.md
        ▼
 00-summary.md
```

## Why this design
- **Isolated context:** each subagent only sees what it needs; the orchestrator
  passes file paths, not content.
- **Cross-checking:** the reviewer and the triager are independent from whoever
  wrote the tests, and use a different model (opus).
- **Cost per step:** simple work on haiku, creative work on sonnet, critical
  work on opus.
- **Guardrails:** `.claude/settings.json` prevents changes to `app/` and
  `stories/` and blocks reading the answer key in `docs/`.

## Setup for each QA engineer

Everyone uses their **own** account and local configuration. Nothing personal
goes into the repository: credentials and preferences stay outside the project.

### 1. Prerequisites
- Python 3.10+ with pytest (`python -m pip install pytest`)
- Claude Code installed: https://docs.claude.com/en/docs/claude-code/setup
- A Claude account (Pro/Max/Team/Enterprise plan) or an Anthropic API key.

### 2. Clone and open

```powershell
git clone <repo-url>
```

```powershell
cd qa-subagents-claude-code
```

```powershell
claude
```

### 3. First run (once per machine)
1. **Trust the folder:** accept the "Do you trust the files in this folder?"
   prompt. Without it, the permissions in `.claude/settings.json` are ignored.
2. **Log in:** run `/login` inside Claude Code with your own account. If you use
   an API key, set `ANTHROPIC_API_KEY` in your own environment (never in a repo file).
3. Check the agents are loaded: `/agents` should list the 6 `qa-*` agents.

### 4. Run the cycle
Inside Claude Code:

```
/qa-cycle stories/US-001-coupons.md
```

Non-interactive (CI or terminal):

```powershell
claude -p "/qa-cycle stories/US-001-coupons.md" --permission-mode acceptEdits
```

Run only the generated tests:

```powershell
python -m pytest qa-output -q
```

### 5. Personal settings (optional)
- Settings just for you go in `.claude/settings.local.json` (already in
  `.gitignore`), e.g. a different model or extra permissions.
- Personal instructions go in `CLAUDE.local.md` (also ignored).
- Team-wide config lives in `.claude/settings.json`, `.claude/agents/`,
  `.claude/skills/` and `CLAUDE.md`, which are versioned.

### Never commit
Locally generated `qa-output/` runs, `.claude/settings.local.json`,
`CLAUDE.local.md`, `.env`, API keys and logs containing machine paths.

## Evaluation
The SUT has 3 planted bugs, described in `docs/answer-key.md` (the agents cannot
read that file). Compare it with `qa-output/US-001/06-bugs.md`: bugs found,
false positives and rule coverage.

## Possible next steps
- Add a new story in `stories/` and run the cycle again.
- Swap the SUT for a real API, or a UI tested with Playwright (new subagent).
- Have `qa-bug-reporter` create Jira issues through the Atlassian MCP.
- A hook that runs pytest automatically when a test file changes.
