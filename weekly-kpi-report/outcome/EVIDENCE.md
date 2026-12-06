# Evidence: weekly-kpi-report

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check weekly-kpi-report`.

## Checks

```yaml
checks:
  - name: kpi-fixture
    run: "python3 code/kpi.py outcome/fixtures/o.csv"
    expect_regex: "\\| 2026-W48 \\| 160\\.00 \\| 2 \\| 80\\.00 \\|  \\|\\n\\| 2026-W49 \\| 240\\.00 \\| 3 \\| 80\\.00 \\| \\+50\\.0% \\|"
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:17:10 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.04 |
| 2026-12-04T00:17:10 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.03 |
| 2026-12-04T00:17:10 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.03 |
| 2026-12-04T10:10:49 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.03 |
| 2026-12-04T17:56:10 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.11 |
| 2026-12-04T17:56:10 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.13 |
| 2026-12-04T17:56:10 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T18:07:58 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.12 |
| 2026-12-04T18:07:58 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.12 |
| 2026-12-04T18:07:58 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.06 |

## Inputs (fixtures)

- `outcome/fixtures/o.csv`

