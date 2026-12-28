#!/usr/bin/env python3
"""Expense Claim Policy Checker

SAMPLE / SYNTHETIC PORTFOLIO PROJECT — all data is invented for demonstration.
No real clients, employers, transactions or results are represented.

Author: Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
Run:    python expense_claim_policy_checker.py
Output: outputs/results.md and outputs/summary.csv
"""
import math
import re
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent
DATA_FILE = BASE / "data" / "sample_data.csv"


def load_data() -> pd.DataFrame:
    """Load the synthetic sample dataset shipped with this project."""
    return pd.read_csv(DATA_FILE)


def write_outputs(metrics: dict, summary: pd.DataFrame, notes: list) -> None:
    out = BASE / "outputs"
    out.mkdir(exist_ok=True)
    lines = ["# Results — Expense Claim Policy Checker", "",
             "> SAMPLE / SYNTHETIC DATA — computed by running the code on the",
             "> invented dataset in `data/sample_data.csv`. Not real company results.", "",
             "## Headline metrics", ""]
    for key, value in metrics.items():
        lines.append(f"- **{key}:** {value}")
    lines += ["", "## Interpretation", ""] + [f"- {n}" if not n.startswith("-") else n for n in notes]
    lines += ["", "Full detail: `outputs/summary.csv`.", ""]
    (out / "results.md").write_text("\n".join(lines), encoding="utf-8")
    summary.to_csv(out / "summary.csv", index=False)
    for key, value in metrics.items():
        print(f"{key}: {value}")


def analyse_expense_claim_policy_checker():
    df = load_data()

    df["over_limit"] = df["claim_amount_aed"] > df["category_limit_aed"]
    df["missing_receipt"] = df["receipt_attached"].str.lower().isin(["no", "missing", ""])
    df["violation"] = df["over_limit"] | df["missing_receipt"]
    bad = df[df["violation"]]
    metrics = {"Claims checked": int(len(df)), "Violations flagged": int(len(bad)),
               "Violation rate %": round(float(len(bad) / len(df) * 100), 2),
               "Over-limit claims": int(df["over_limit"].sum()),
               "Missing-receipt claims": int(df["missing_receipt"].sum()),
               "Total claimed (AED)": round(float(df["claim_amount_aed"].sum()), 2),
               "Flagged value (AED)": round(float(bad["claim_amount_aed"].sum()), 2),
               "Categories": int(df["category"].nunique())}
    summary = bad.sort_values("claim_amount_aed", ascending=False).round(2) if len(bad) else df.head(0)
    notes = ["Rules: claim above its category limit, or no receipt attached. Both are pre-payment checks, not after-the-fact audit findings.",
             "Flagged claims route back to the claimant with the specific rule breached — the summary file is that exception list."]

    return metrics, summary, notes


if __name__ == "__main__":
    _metrics, _summary, _notes = analyse_expense_claim_policy_checker()
    write_outputs(_metrics, _summary, _notes)
