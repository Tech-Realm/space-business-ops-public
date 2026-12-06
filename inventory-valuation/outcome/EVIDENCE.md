# Evidence: inventory-valuation

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check inventory-valuation`.

## Checks

```yaml
checks:
  - name: valuation-fixture
    run: "python3 code/valuation.py outcome/fixtures/mv.csv"
    expect_regex: "FIFO ending 54\\.00 cogs 106\\.00\\nWAVG ending 47\\.38 cogs 112\\.62"
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:17:08 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.03 |
| 2026-12-04T00:17:08 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.03 |
| 2026-12-04T00:17:08 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.03 |
| 2026-12-04T10:10:48 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.03 |
| 2026-12-04T17:56:09 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T17:56:09 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T17:56:09 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.12 |
| 2026-12-04T18:07:57 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T18:07:57 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T18:07:57 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.17 |

## Inputs (fixtures)

- `outcome/fixtures/mv.csv`

