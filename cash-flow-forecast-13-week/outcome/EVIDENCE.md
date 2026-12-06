# Evidence: cash-flow-forecast-13-week

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check cash-flow-forecast-13-week`.

## Checks

```yaml
checks:
  - name: cashflow-fixture
    run: "python3 code/cashflow.py outcome/fixtures/f.csv --opening 3000 --floor 1000"
    expect_regex: "week  1 net    700\\.00 closing   3700\\.00[\\s\\S]*first_week_below_floor 4"
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:17:08 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T00:17:08 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T00:17:08 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T10:10:48 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T17:56:09 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.21 |
| 2026-12-04T17:56:09 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.17 |
| 2026-12-04T17:56:09 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T18:07:56 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.12 |
| 2026-12-04T18:07:57 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.29 |
| 2026-12-04T18:07:57 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.11 |

## Inputs (fixtures)

- `outcome/fixtures/f.csv`

