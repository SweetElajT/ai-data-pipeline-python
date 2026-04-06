# AI Data Pipeline (Python)

Data engineering project showing ETL flow, feature preparation, and data quality checks.

## Problem

Before training ML models, business data must be cleaned, validated, and transformed into stable features.

## Architecture

- `data/raw/customers.csv` raw input data
- `src/pipeline.py` transformations raw -> cleaned -> features
- `src/quality_checks.py` validation rules and quality report
- `src/run_pipeline.py` one-command pipeline entrypoint

## Run

```bash
make setup
make run
```

Outputs are saved under `data/cleaned`, `data/features`, and `reports`.

## Data Quality Rules

- no missing IDs
- no duplicate IDs
- age in range 18..100
- monthly spend is non-negative
- target value in {0,1}

## CI

GitHub Actions runs lint + tests.
