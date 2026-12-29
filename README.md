# Expense Claim Policy Checker

**Pre-payment checks against category limits and receipt rules with an exception list.**

By **Kabilan Ramachandran** — FP&A Analyst / Senior Accountant · MSc Business Analysis · CIMA in progress (Management Case Study level) · 7+ years UAE & Sri Lanka finance
Category: Python Automation & AI-Assisted Finance · Tools: Python, pandas

> One view: headline numbers, chart, insight. Code below.

![Expense Claim Policy Checker — dashboard summary from sample data](outputs/dashboard.png)
*Sample data only: every figure above was computed by running this project.*

![Expense Claim Policy Checker — chart from sample data](outputs/chart.png)
*Chart computed from this project's synthetic sample data by running the code — not real company results.*

## Headline results (sample data)

| Metric | Sample value |
|---|---:|
| Claims checked | 75 |
| Violations flagged | 55 |
| Violation rate % | 73.33% |
| Over-limit claims | 45 |
| Missing-receipt claims | 21 |
| Total claimed (AED) | 127,815 |

> **Insight:** Rules: claim above its category limit, or no receipt attached. Both are pre-payment checks, not after-the-fact audit findings.

## The business problem
Expense policy is enforced after payment, when recovery is awkward and audit findings follow.

## How it works
1. Compare each claim with its category limit.
2. Flag missing receipts.
3. Produce the pre-payment exception list.

## What this shows — hire me for
This project demonstrates anomaly detection over journal entries — and expense-policy checking before payment. The method transfers directly to live ERP/reporting data; the sample dataset is only there so you can verify the logic yourself.

Want this built on your data? See my services and contact options: **[https://kabilanramachandran.github.io/](https://kabilanramachandran.github.io/)**

## Run it yourself
```bash
pip install -r requirements.txt
python expense_claim_policy_checker.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data & honesty note
> **Sample / synthetic portfolio project.** `data/sample_data.csv` (75 rows) is invented and labelled in `data/SAMPLE-DATA-NOTICE.txt`; every number above was produced by actually running this code on that dataset. No real clients, employers or results are claimed. Amounts are in AED where stated, reflecting a UAE finance context.

## Files
- `expense_claim_policy_checker.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail
- `outputs/chart.png` — chart rendered from the computed sample outputs

## Skills shown
Python automation, Controls, Exception reporting · Python, pandas

## Limitations
Sample data and simplified rules: thresholds, rates and weights are documented in the code and must be replaced with live policy/ERP data before any real decision. Tax projects are estimators, not tax advice.

---
Related projects: [invoice-extraction-ai-pipeline-sample](https://github.com/kabilanramachandran/invoice-extraction-ai-pipeline-sample) · [journal-entry-anomaly-detector](https://github.com/kabilanramachandran/journal-entry-anomaly-detector)
