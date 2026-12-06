# business-ops-toolkit

**Saves:** Looking for and vetting 4 separate small packs: one install, one set of checks.
**Insight:** Each tool is small on its own; together, with fixtures and checks, they cover the routine business ops jobs an agent otherwise rewrites each time.

This pack merges 4 earlier single-purpose packs. Nothing was rewritten: each tool keeps its own folder, spec, code, fixture and check.

## Goal

Pick the tool for the job, read its own spec, run it from its folder.

## Tools

| Tool | What it does | Spec |
|---|---|---|
| `inventory-valuation` | value inventory and cost of goods sold with FIFO and weighted-average methods | `tools/inventory-valuation/spec/SPEC.md` |
| `purchase-orders-from-reorder-points` | create purchase orders per supplier for every item at or below its reorder point | `tools/purchase-orders-from-reorder-points/spec/SPEC.md` |
| `quotation-generator` | produce a customer quotation with line totals, discount, tax and a validity date | `tools/quotation-generator/spec/SPEC.md` |
| `supplier-comparison` | rank suppliers with a weighted scoring matrix (price, quality, delivery, terms) | `tools/supplier-comparison/spec/SPEC.md` |

## Routes (free first)

1. `local` (free): `cd tools/<tool>` and run the command in that tool's spec.

## Steps

1. Find the tool in the table.
2. `cd tools/<tool>` and follow `spec/SPEC.md` there (commands are written relative to that folder).
3. `lp pack check` on this pack runs every tool's check.

## Edge cases

- Each tool states its own limits in its spec.
- The old pack ids are archived, not deleted: `archive-2026-12/<tool>` holds the original pack.

## Don'ts

- Don't treat a tool's output as professional advice (legal, medical, engineering sign-off); they are calculators and checkers.

## Evidence

Every tool's original check runs unchanged from its folder; see `outcome/checks.yaml`.
