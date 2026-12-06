#!/usr/bin/env python3
"""usage: kpi.py orders.csv"""
import csv, sys, collections, datetime as dt
wk = collections.OrderedDict()
for r in sorted(csv.DictReader(open(sys.argv[1])), key=lambda r: r["date"]):
    y, w, _ = dt.date.fromisoformat(r["date"]).isocalendar(); k = "%d-W%02d" % (y, w)
    rev, n = wk.get(k, (0.0, 0)); wk[k] = (rev + float(r["amount"]), n + 1)
prev = None
print("| week | revenue | orders | AOV | WoW |\n|---|---:|---:|---:|---:|")
for k, (rev, n) in wk.items():
    wow = "" if prev is None else "%+.1f%%" % ((rev - prev) / prev * 100)
    print("| %s | %.2f | %d | %.2f | %s |" % (k, rev, n, rev / n, wow)); prev = rev
