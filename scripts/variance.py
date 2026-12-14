#!/usr/bin/env python3
"""Budget vs actual and month vs last month, with flags and a volume/price split.

Usage:
  python variance.py trial_balance.csv budget.csv --period 2026-10 [--volumes volumes.csv] [--out outdir]

trial_balance.csv: period, account_code, account_name, category, debit, credit
  P&L balances are year-to-date, so month activity = this period YTD - previous period YTD.
budget.csv: period, account_code, account_name, budget_amount, budget_volume (optional)
volumes.csv (optional): period, account_code, unit, actual_volume

Costs are shown as positive numbers. Favourable/adverse: revenue up = favourable, cost up = adverse.
A line is flagged when BOTH |variance| > 10% AND |variance| > £1,000 (edit the constants below).
"""
import argparse, csv, os, sys
from decimal import Decimal as D

PCT_LIMIT, GBP_LIMIT = D("10"), D("1000")
PL_CATS = {"Revenue", "Cost of sales", "Overheads"}


def read(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def prev_period(p):
    y, m = map(int, p.split("-"))
    return f"{y-1}-12" if m == 1 else f"{y}-{m-1:02d}"


def ytd_map(tb, period):
    out = {}
    for r in tb:
        if r["period"] == period and r["category"] in PL_CATS:
            v = D(r["debit"]) - D(r["credit"])
            out[r["account_code"]] = (r["account_name"], r["category"], -v if r["category"] == "Revenue" else v)
    return out


def classify(cat, var):
    if var == 0:
        return "-"
    good = var > 0 if cat == "Revenue" else var < 0
    return "Fav" if good else "Adv"


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("tb"); ap.add_argument("budget")
    ap.add_argument("--period", required=True); ap.add_argument("--volumes")
    ap.add_argument("--out", default="variance_output")
    a = ap.parse_args()
    tb, bud = read(a.tb), read(a.budget)
    cur, prv = ytd_map(tb, a.period), ytd_map(tb, prev_period(a.period))
    budget = {r["account_code"]: r for r in bud if r["period"] == a.period}
    vols = {}
    if a.volumes:
        for r in read(a.volumes):
            vols[(r["period"], r["account_code"])] = (D(r["actual_volume"]), r["unit"])

    rows = []
    for code, (name, cat, ytd_now) in sorted(cur.items()):
        month = ytd_now - prv.get(code, (None, None, D(0)))[2]
        last = (prv[code][2] - ytd_map(tb, prev_period(prev_period(a.period))).get(code, (0, 0, D(0)))[2]) \
            if code in prv else D(0)
        b = D(budget[code]["budget_amount"]) if code in budget else D(0)
        rows.append((code, name, cat, month, b, last))

    def pct(v, base):
        return (v / base * 100) if base else D(0)

    flagged, table = [], []
    for code, name, cat, month, b, last in rows:
        vb, vl = month - b, month - last
        fb = abs(pct(vb, b)) > PCT_LIMIT and abs(vb) > GBP_LIMIT
        fl = abs(pct(vl, last)) > PCT_LIMIT and abs(vl) > GBP_LIMIT
        table.append([code, name, month, b, vb, pct(vb, b), classify(cat, vb), last, vl, pct(vl, last), classify(cat, vl)])
        if fb or fl:
            flagged.append((code, name, cat, month, b, last, vb, vl, fb, fl))

    os.makedirs(a.out, exist_ok=True)
    with open(f"{a.out}/variance_table.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["code", "account", "actual", "budget", "var_vs_budget", "pct_vs_budget", "fav_adv_budget",
                    "last_month", "var_vs_last_month", "pct_vs_last_month", "fav_adv_last_month"])
        for r in table:
            w.writerow([r[0], r[1]] + [f"{x:.2f}" if isinstance(x, D) else x for x in r[2:]])

    md = [f"# Variance flags - {a.period}", "",
          f"Rule: flag when variance is over {PCT_LIMIT}% AND over £{GBP_LIMIT:,.0f}. Costs shown positive.", "",
          "| Account | Actual | Budget | Var vs budget | Last month | Var vs last month | Reason flagged | Suggested action |",
          "|---|---:|---:|---:|---:|---:|---|---|"]
    for code, name, cat, month, b, last, vb, vl, fb, fl in flagged:
        why = " & ".join(x for x, f in (("budget", fb), ("last month", fl)) if f)
        md.append(f"| {code} {name} | {month:,.2f} | {b:,.2f} | {vb:,.2f} ({pct(vb, b):.1f}%) | {last:,.2f} | "
                  f"{vl:,.2f} ({pct(vl, last):.1f}%) | Over threshold vs {why} | Ask budget holder for the driver |")
    if not flagged:
        md.append("| none | | | | | | | |")

    # Volume / price split for revenue lines with a budget volume and actual volume
    md += ["", "## Volume / price split (revenue lines with volume data)", "",
           "| Account | Budget vol | Actual vol | Budget price | Actual price | Volume effect | Price effect | Total |",
           "|---|---:|---:|---:|---:|---:|---:|---:|"]
    any_split = False
    for code, name, cat, month, b, last in rows:
        bv = budget.get(code, {}).get("budget_volume", "")
        if cat != "Revenue" or not bv or (a.period, code) not in vols:
            continue
        bv = D(bv); av = vols[(a.period, code)][0]
        bp, ap_ = b / bv, month / av
        vol_eff, price_eff = (av - bv) * bp, (ap_ - bp) * av
        assert (vol_eff + price_eff - (month - b)).copy_abs() < D("0.01")
        md.append(f"| {code} {name} | {bv:,.0f} | {av:,.0f} | {bp:,.2f} | {ap_:,.2f} | {vol_eff:,.2f} | {price_eff:,.2f} | {vol_eff+price_eff:,.2f} |")
        any_split = True
    if not any_split:
        md.append("| n/a - no volume data supplied | | | | | | | |")
    md += ["", "Volume effect = (actual volume - budget volume) x budget price. "
           "Price effect = (actual price - budget price) x actual volume. They sum to the total variance.",
           "", "Commentary must be drafted from these flags and confirmed by the budget holder before it goes in a pack."]
    text = "\n".join(md) + "\n"
    with open(f"{a.out}/variance_flags.md", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"Files written to {a.out}/ (variance_table.csv, variance_flags.md)")


if __name__ == "__main__":
    main()
