#!/usr/bin/env python3
"""usage: reorder.py inventory.csv"""
import csv, sys, collections
po = collections.defaultdict(list)
for r in csv.DictReader(open(sys.argv[1])):
    oh, rp, up = float(r["on_hand"]), float(r["reorder_point"]), float(r["order_up_to"])
    if oh <= rp:
        po[r["supplier"]].append((r["sku"], up - oh, float(r["unit_cost"])))
for s, lines in sorted(po.items()):
    print("PO %s: " % s + ", ".join("%s x%g" % (k, q) for k, q, _ in lines) + " = %.2f" % sum(q * c for _, q, c in lines))
print("purchase_orders %d" % len(po))
