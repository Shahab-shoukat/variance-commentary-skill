# variance-commentary

Compares actuals to budget and last month, flags lines over 10% and £1,000, splits revenue variances into volume and price and drafts commentary.

Part of the Finance Ops Skills Pack. Sample data is synthetic and the company is fictional.

## Principles

1. Every number is checked against its source (bank statement, ledger, trial balance, tax portal).
2. Anything that does not match is flagged to you, never silently fixed.
3. Nothing is posted, paid, filed or sent without your sign-off.

## How to use it
**1. Get it.** Click the green **Code** button, then **Download ZIP** and unzip it, or run `git clone`.

**2. Choose where to use it.**
- **Claude Project (easiest):** create a Project, upload `SKILL.md` as project knowledge (and the file in `scripts/` if code execution is on), then ask in plain words.
- **Claude Code:** copy this folder to `~/.claude/skills/variance-commentary/` (all projects) or `<your project>/.claude/skills/variance-commentary/` (one project). The folder must be named `variance-commentary` and contain `SKILL.md`. Claude uses it automatically when you ask for the task.
- **Claude app skills upload:** zip the folder so `variance-commentary/SKILL.md` is inside the zip, then upload it under Settings, Skills.

**3. Ask for the task.** Attach your files and try prompts like:
- "Compare October actuals to budget and to September. Flag anything over 10% and £1,000 and draft commentary."
- "Split the wholesale revenue variance into volume and price."

**4. Review and approve.** The skill lists every mismatch in a table (item, amount, reason, suggested action) and stops at its sign-off point. Nothing is posted, paid, filed or sent until you approve it.

Python 3.9+ is needed to run the script yourself. It uses the standard library only, so there is nothing to install.

**Your data:** keep your files on your own machine and check every flag yourself. Tax and accounting treatment depends on your circumstances, so confirm judgements with a qualified adviser where needed.

## Try it on the sample data

The `examples/` folder holds fictional data for Northbridge Trading Ltd (October 2026). From this folder:

```
python scripts/variance.py examples/trial_balance.csv examples/budget.csv --period 2026-10 --volumes examples/volumes.csv
```

## About the author
Financial Reporting Manager (AFA, ICMAP) with seven years in financial reporting, FP&A, month-end close, VAT and Power BI.
LinkedIn: https://www.linkedin.com/in/muhammad-shahab-shoukat/ | Upwork: https://www.upwork.com/freelancers/~016c3cb8c0e7b55967

## Disclaimer
This skill, its documentation and its sample data were generated with the help of AI and may contain mistakes. It is provided free, as it is, for general information only. It is not accounting, tax or financial advice, and the author accepts no liability for errors in the skill or its output. Check all figures and results yourself before relying on them.
