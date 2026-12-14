# variance-commentary

Compares actuals to budget and last month, flags lines over 10% and £1,000, splits revenue variances into volume and price and drafts commentary.

Part of the Finance Ops Skills Pack. Sample data is synthetic and the company is fictional.

## Principles
1. Every number is checked against its source (bank statement, ledger, trial balance, tax portal).
2. Anything that does not match is flagged to you, never silently fixed.
3. Nothing is posted, paid, filed or sent without your sign-off.

## Install
Copy this folder to `~/.claude/skills/variance-commentary/` (Claude Code, all projects) or `<project>/.claude/skills/variance-commentary/`. For a Claude Project, upload `SKILL.md` as project knowledge and the script in `scripts/`. Open `SKILL.md` for inputs, steps, checks, flags and the sign-off point. Python 3.9+ is needed; scripts use the standard library only.

## Try it on the sample data
The `examples/` folder holds fictional data for Northbridge Trading Ltd (October 2026). From this folder:

```
python scripts/variance.py examples/trial_balance.csv examples/budget.csv --period 2026-10 --volumes examples/volumes.csv
```

## About the author
Financial Reporting Manager (AFA, ICMAP) with seven years in financial reporting, FP&A, month-end close, VAT and Power BI.
LinkedIn: https://www.linkedin.com/in/muhammad-shahab-shoukat/ | Upwork: https://www.upwork.com/freelancers/~016c3cb8c0e7b55967
