# Turn a sales CSV into a weekly KPI report (revenue, orders, average order value, week-over-week change)

## Goal

Turn a sales CSV into a weekly KPI report (revenue, orders, average order value, week-over-week change).

## Steps

1. Export orders for the last N weeks.
2. Run the script; paste the table into the weekly update.
3. Comment on any week with a swing over 20%.

## Edge cases

- Refunds: subtract or report separately, but say which.
- Week 53 years exist in ISO calendars.

## Don'ts

- Don't compare partial current weeks with full weeks without saying so.

## Routes (free first)

1. `python-stdlib`: `code/kpi.py` (no install).
