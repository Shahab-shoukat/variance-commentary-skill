---
name: variance-commentary
description: Use to compare actuals to budget and to last month, flag lines over 10% and £1,000, and draft plain-English commentary split into volume and price where data allows.
---

# Variance commentary

## 1. Purpose
Turn a trial balance and a budget into a short list of variances that matter, with draft explanations the budget holder can confirm. Use after the close, before the management pack.

## 2. Inputs
- `trial_balance.csv`: `period, account_code, account_name, category, debit, credit`. P&L balances are year-to-date; month activity is this period minus the previous one.
- `budget.csv`: `period, account_code, account_name, budget_amount, budget_volume` (volume optional).
- `volumes.csv` (optional): `period, account_code, unit, actual_volume`.
- Last month's actuals come from the same trial balance.

## 3. Steps
1. Check the trial balance for the period balances and the budget covers the same accounts.
2. Run the script to build actual, budget and last-month columns.
3. Flag a line when its variance is **both** more than 10% **and** more than £1,000. Show the variance as £ and %.
4. Mark each variance favourable or adverse (revenue above budget is favourable; costs above budget are adverse). Costs are shown positive.
5. For revenue lines with volume data, split the variance:
   - volume effect = (actual volume − budget volume) × budget price
   - price effect = (actual price − budget price) × actual volume
   The two add to the total variance.
6. For each flagged line draft two or three plain sentences: what moved, by how much, and the likely driver. Where the driver is not in the data, write "driver to be confirmed by [budget holder]" rather than guessing.
7. Check the commentary adds up: the sum of explained variances plus unflagged lines equals total variance.

```
python scripts/variance.py trial_balance.csv budget.csv --period 2026-10 --volumes volumes.csv --out variance_output
```

## 4. Checks
- Month actuals total equals the P&L profit for the month.
- Sum of line variances equals total budget variance.
- Volume effect + price effect equals the line variance exactly.
- Budget totals agree to the approved budget document.
- A flag in either comparison (budget or last month) is reported; near-misses (for example 9.7%) are not flagged but may be mentioned.

## 5. Flags

| Item | Amount | Reason | Suggested action |
|---|---:|---|---|
| Account | Variance £ and % | Over 10% and £1,000 vs budget / last month | Ask the budget holder for the driver |
| Account with no budget | Actual £ | Budget missing | Confirm whether budget was omitted |
| Commentary without a source | n/a | Driver unknown | Mark "to be confirmed", do not invent |

## 6. Sign-off point
Present the flagged table and draft commentary. Stop. Commentary goes into the management pack only after the user (and, ideally, the budget holder) approves the wording.

## 7. Output
- `variance_table.csv`: every P&L line with budget and last-month variances.
- `variance_flags.md`: flagged lines and the volume/price table.
- `commentary_draft.md`: draft sentences per flagged line, marked "draft for approval".
