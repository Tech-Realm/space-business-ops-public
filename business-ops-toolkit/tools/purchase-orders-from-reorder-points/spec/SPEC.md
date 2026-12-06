# Create purchase orders per supplier for every item at or below its reorder point

## Goal

Create purchase orders per supplier for every item at or below its reorder point.

## Steps

1. Export stock levels with reorder point, order-up-to level, supplier and cost.
2. Run the script.
3. Send POs after checking open orders already in transit.

## Edge cases

- Items already on order: subtract open PO quantities from the order.
- Minimum order quantities and pack sizes round the quantity up.

## Don'ts

- Don't auto-send POs without a human approval step.

## Routes (free first)

1. `python-stdlib`: `code/reorder.py` (no install).
