# Evidence: quotation-generator

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check quotation-generator`.

## Checks

```yaml
checks:
  - name: quote-fixture
    run: "python3 code/quote.py outcome/fixtures/items.csv --customer Example --discount 10 --tax 17 --date 2026-12-04"
    expect_regex: "Valid until: 2026-12-18[\\s\\S]*Subtotal: 1120\\.00\\nDiscount: 112\\.00\\nTax: 171\\.36\\nTOTAL: 1179\\.36"
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:17:09 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T00:17:09 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.04 |
| 2026-12-04T00:17:09 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T10:10:49 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.04 |
| 2026-12-04T17:56:10 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.15 |
| 2026-12-04T17:56:10 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.2 |
| 2026-12-04T17:56:10 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.13 |
| 2026-12-04T18:07:57 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.31 |
| 2026-12-04T18:07:57 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T18:07:58 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.1 |

## Inputs (fixtures)

- `outcome/fixtures/items.csv`

