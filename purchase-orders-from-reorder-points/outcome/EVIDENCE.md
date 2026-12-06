# Evidence: purchase-orders-from-reorder-points

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check purchase-orders-from-reorder-points`.

## Checks

```yaml
checks:
  - name: reorder-fixture
    run: "python3 code/reorder.py outcome/fixtures/inv.csv"
    expect_regex: "PO North: A x35 = 87\\.50\\nPO South: C x12, D x6 = 144\\.00\\npurchase_orders 2"
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:17:09 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.04 |
| 2026-12-04T00:17:09 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.04 |
| 2026-12-04T00:17:09 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.03 |
| 2026-12-04T10:10:48 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T17:56:09 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T17:56:09 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.07 |
| 2026-12-04T17:56:10 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T18:07:57 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.33 |
| 2026-12-04T18:07:57 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T18:07:57 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.05 |

## Inputs (fixtures)

- `outcome/fixtures/inv.csv`

