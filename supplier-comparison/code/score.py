#!/usr/bin/env python3
"""usage: score.py weights.json suppliers.csv"""
import csv, json, sys
w = json.load(open(sys.argv[1])); assert abs(sum(w.values()) - 1) < 1e-6, "weights must sum to 1"
rows = [(r["supplier"], sum(float(r[k]) * v for k, v in w.items())) for r in csv.DictReader(open(sys.argv[2]))]
for i, (s, sc) in enumerate(sorted(rows, key=lambda x: -x[1]), 1): print("%d. %s %.2f" % (i, s, sc))
