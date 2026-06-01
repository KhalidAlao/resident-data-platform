# Resident Services Data Platform

An Azure-style data engineering  project that simulates how a council could ingest, validate, transform and publish operational data for reporting.

## What this project demonstrates
- Python ETL pipeline design
- Data quality checks and troubleshooting
- SQL-based reporting layer
- Azure Data Factory / Databricks / Synapse-style architecture
- Documentation, testing and CI

## Architecture
The project follows a medallion-style pattern:

- **Bronze**: raw CSV/JSON inputs copied into storage
- **Silver**: cleaned and standardised data
- **Gold**: reporting tables and summary views

## Tech stack
- Python 3.10+
- pandas
- pytest
- Azure-style folder structure
- Bicep templates for infrastructure examples
- SQL scripts for Synapse-style reporting layers

## Folder overview
- `src/resident_data_platform/` — reusable ETL code
- `data/sample/` — sample data you can run locally
- `sql/` — table and reporting view definitions
- `infra/bicep/` — Azure infrastructure starter templates
- `tests/` — unit tests
- `docs/` — architecture and runbook docs

## Quick start

### 1) Create a virtual environment
```bash
python -m venv .venv
source .venv/bin/activate  # macOS/Linux
# .venv\Scripts\activate   # Windows
```

### 2) Install dependencies
```bash
pip install -r requirements.txt
```

### 3) Run the pipeline
```bash
python scripts/run_pipeline.py
```

### 4) Run tests
```bash
pytest
```

## Example outputs
The pipeline produces:
- cleaned datasets in `outputs/sample_tables/`
- data quality reports in `outputs/data_quality_reports/`
- run logs in `outputs/pipeline_run_logs/`


## Sample datasets
- `resident_requests.csv`
- `service_updates.json`
- `call_logs.csv`
- `service_lookup.csv`
- `ward_lookup.csv`
- `status_codes.csv`


