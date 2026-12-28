# Expense Claim Policy Checker

> **SAMPLE / SYNTHETIC PORTFOLIO PROJECT** — built to demonstrate method and
> skills. All data is invented; no real clients, employers or results.

**Author:** Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
**Category:** Python Automation & AI-Assisted Finance · **Tools:** Python, pandas

## Problem
Expense policy is enforced after payment, when recovery is awkward and audit findings follow.

## What this project does
Pre-payment checks against category limits and receipt rules with an exception list.

## Method
1. Compare each claim with its category limit.
2. Flag missing receipts.
3. Produce the pre-payment exception list.

## How to run
```bash
pip install -r requirements.txt
python expense_claim_policy_checker.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data
`data/sample_data.csv` (75 rows) is fully synthetic and labelled as
such in `data/SAMPLE-DATA-NOTICE.txt`. Amounts are in AED where stated,
reflecting a UAE finance context; entities and counterparties are invented.

## Files
- `expense_claim_policy_checker.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail

## Skills shown
Python automation, Controls, Exception reporting · Python, pandas

## Limitations
Sample data and simplified rules: thresholds, rates and weights are documented
in the code and must be replaced with live policy/ERP data before any real
decision. Tax projects are estimators, not tax advice.

## Sample results (synthetic data, verified by running the code)

- Claims checked: 75
- Violations flagged: 55
- Violation rate %: 73.33
- Over-limit claims: 45
- Missing-receipt claims: 21
- Total claimed (AED): 127814.71

Full results: `outputs/results.md`.
