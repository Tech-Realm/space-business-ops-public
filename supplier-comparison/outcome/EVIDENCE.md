# Evidence: supplier-comparison

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check supplier-comparison`.

## Checks

```yaml
checks:
  - name: score-fixture
    run: "python3 code/score.py outcome/fixtures/w.json outcome/fixtures/s.csv"
    expect_regex: "1\\. South 3\\.70\\n2\\. North 3\\.70|1\\. North 3\\.70\\n2\\. South 3\\.70"
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:17:10 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.04 |
| 2026-12-04T00:17:10 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.03 |
| 2026-12-04T00:17:10 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.04 |
| 2026-12-04T10:10:49 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.04 |
| 2026-12-04T17:56:10 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.12 |
| 2026-12-04T17:56:10 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.15 |
| 2026-12-04T17:56:10 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T18:07:58 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T18:07:58 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.07 |
| 2026-12-04T18:07:58 | python-stdlib | default | darwin-a8f040c2 | PASS | 0.09 |

## Inputs (fixtures)

- `outcome/fixtures/s.csv`
- `outcome/fixtures/w.json`

