# Build a 13-week cash flow forecast and flag the first week cash goes below a floor

## Goal

Build a 13-week cash flow forecast and flag the first week cash goes below a floor.

## Steps

1. List recurring receipts and payments with frequency in weeks.
2. Run with today's cash as --opening and your safety floor.
3. Act before the flagged week (chase receivables, delay spend).

## Edge cases

- One-off items: add with every_weeks larger than the horizon.
- Receipts are uncertain; run a pessimistic version too.

## Don'ts

- Don't treat the forecast as accounting; it is cash timing only.

## Routes (free first)

1. `python-stdlib`: `code/cashflow.py` (no install).
