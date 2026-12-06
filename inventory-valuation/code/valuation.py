#!/usr/bin/env python3
"""usage: valuation.py movements.csv"""
import csv, sys
mv = list(csv.DictReader(open(sys.argv[1])))
layers, cogs_f = [], 0.0
qty, avg, cogs_w = 0.0, 0.0, 0.0
for m in mv:
    q = float(m["qty"])
    if m["type"] == "in":
        c = float(m["unit_cost"]); layers.append([q, c]); avg = (qty * avg + q * c) / (qty + q); qty += q
    else:
        need = q
        while need > 1e-9:
            take = min(need, layers[0][0]); cogs_f += take * layers[0][1]; layers[0][0] -= take; need -= take
            if layers[0][0] <= 1e-9: layers.pop(0)
        cogs_w += q * avg; qty -= q
print("FIFO ending %.2f cogs %.2f" % (sum(a * b for a, b in layers), cogs_f))
print("WAVG ending %.2f cogs %.2f" % (qty * avg, cogs_w))
