#!/usr/bin/env python3
"""usage: cashflow.py flows.csv --opening 5000 [--floor 1000] [--weeks 13]"""
import argparse, csv
ap = argparse.ArgumentParser(); ap.add_argument("flows"); ap.add_argument("--opening", type=float, required=True)
ap.add_argument("--floor", type=float, default=0); ap.add_argument("--weeks", type=int, default=13); a = ap.parse_args()
fl = list(csv.DictReader(open(a.flows))); cash = a.opening; low = None
for w in range(1, a.weeks + 1):
    net = sum(float(f["amount"]) for f in fl if w >= int(f["start_week"]) and (w - int(f["start_week"])) % int(f["every_weeks"]) == 0)
    cash += net; print("week %2d net %9.2f closing %9.2f" % (w, net, cash))
    if low is None and cash < a.floor: low = w
print("first_week_below_floor %s" % (low or "none"))
