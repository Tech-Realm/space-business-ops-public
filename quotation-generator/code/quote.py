#!/usr/bin/env python3
"""usage: quote.py items.csv --customer NAME [--discount 5] [--tax 17] [--valid 14] [--date YYYY-MM-DD]"""
import argparse, csv, datetime as dt
ap = argparse.ArgumentParser(); ap.add_argument("items"); ap.add_argument("--customer", required=True)
ap.add_argument("--discount", type=float, default=0); ap.add_argument("--tax", type=float, default=0)
ap.add_argument("--valid", type=int, default=14); ap.add_argument("--date", default=dt.date.today().isoformat()); a = ap.parse_args()
lines = [(r["item"], float(r["qty"]), float(r["unit_price"])) for r in csv.DictReader(open(a.items))]
sub = sum(q * p for _, q, p in lines); disc = round(sub * a.discount / 100, 2); tax = round((sub - disc) * a.tax / 100, 2)
print("# Quotation for %s\n\nDate: %s  ·  Valid until: %s\n" % (a.customer, a.date, dt.date.fromisoformat(a.date) + dt.timedelta(days=a.valid)))
print("| Item | Qty | Unit | Total |\n|---|---:|---:|---:|")
for i, q, p in lines: print("| %s | %g | %.2f | %.2f |" % (i, q, p, q * p))
print("\nSubtotal: %.2f\nDiscount: %.2f\nTax: %.2f\nTOTAL: %.2f" % (sub, disc, tax, sub - disc + tax))
