# Answer key: planted bugs (NOT read by the agents)

This file is blocked from reading in `.claude/settings.json`. Use it only to
evaluate whether the QA cycle found the defects.

| # | Rule (US-001) | Defect in `app/cart.py` | Expected | Actual |
|---|---------------|-------------------------|----------|--------|
| 1 | 3 — SAVE10 from $100 | `subtotal() > 100` instead of `>= 100` | subtotal 100 → total 110.00 | total 120.00 |
| 2 | 4 — only one coupon per order | `apply_coupon` just appends, never rejects the 2nd | error on 2nd coupon | accepts both |
| 3 | 1 — quantity between 1 and 10 | only checks `qty > 10` | qty 0 or negative → error | accepted |

Suggested metrics: bugs found / 3, false positives (reported bugs that don't
exist) and coverage of rules 1–6 in the Gherkin scenarios.
