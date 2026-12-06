# Produce a customer quotation with line totals, discount, tax and a validity date

## Goal

Produce a customer quotation with line totals, discount, tax and a validity date.

## Steps

1. List items, quantities and unit prices in items.csv.
2. Run `python3 code/quote.py items.csv --customer NAME --discount X --tax Y`.
3. Render the markdown to PDF with the documents space (pdf-generation) and send.

## Edge cases

- Tax-inclusive price lists need converting to net first.
- Currency must be stated on the quote.

## Don'ts

- Don't quote below cost; check margins before sending.

## Routes (free first)

1. `python-stdlib`: `code/quote.py` (no install).
