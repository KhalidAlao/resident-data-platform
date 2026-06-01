# Runbook

## Local execution
1. Install dependencies
2. Run `python scripts/run_pipeline.py`
3. Check outputs in `outputs/`

## Troubleshooting
- If a file is missing, verify the contents of `data/sample/`
- If validation removes too many rows, inspect `outputs/data_quality_reports/validation_issues.csv`
- If tests fail, run `pytest -q` and review transformation assumptions

## Operational notes
The project is designed to mirror a live data engineering workflow:
- ingest
- validate
- transform
- publish
- monitor
