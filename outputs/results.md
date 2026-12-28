# Results — Expense Claim Policy Checker

> SAMPLE / SYNTHETIC DATA — computed by running the code on the
> invented dataset in `data/sample_data.csv`. Not real company results.

## Headline metrics

- **Claims checked:** 75
- **Violations flagged:** 55
- **Violation rate %:** 73.33
- **Over-limit claims:** 45
- **Missing-receipt claims:** 21
- **Total claimed (AED):** 127814.71
- **Flagged value (AED):** 110340.45
- **Categories:** 7

## Interpretation

- Rules: claim above its category limit, or no receipt attached. Both are pre-payment checks, not after-the-fact audit findings.
- Flagged claims route back to the claimant with the specific rule breached — the summary file is that exception list.

Full detail: `outputs/summary.csv`.
