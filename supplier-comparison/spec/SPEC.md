# Rank suppliers with a weighted scoring matrix (price, quality, delivery, terms)

## Goal

Rank suppliers with a weighted scoring matrix (price, quality, delivery, terms).

## Steps

1. Agree criteria and weights with the buyer before scoring.
2. Score each supplier 1-5 per criterion from quotes and references.
3. Run the script and attach the matrix to the purchase decision.

## Edge cases

- Ties: break with total landed cost.
- A knock-out criterion (e.g. certification) filters before scoring.

## Don'ts

- Don't change weights after seeing the scores.

## Routes (free first)

1. `python-stdlib`: `code/score.py` (no install).
