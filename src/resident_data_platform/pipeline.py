from __future__ import annotations

from pathlib import Path
from datetime import datetime
import pandas as pd

from .utils import DATA_DIR, OUTPUT_DIR, ensure_output_dirs, write_csv, write_text
from .ingestion import load_csv, load_json_records
from .validation import validate_requests
from .transformations import standardise_requests, build_daily_summary
from .quality import quality_report

def run_pipeline() -> None:
    ensure_output_dirs()

    raw_path = DATA_DIR / "sample" / "resident_requests.csv"
    updates_path = DATA_DIR / "sample" / "service_updates.json"
    call_logs_path = DATA_DIR / "sample" / "call_logs.csv"
    lookup_path = DATA_DIR / "reference" / "service_lookup.csv"
    wards_path = DATA_DIR / "reference" / "ward_lookup.csv"

    raw_df = load_csv(raw_path)
    updates_df = load_json_records(updates_path)
    call_logs_df = load_csv(call_logs_path)
    lookup_df = load_csv(lookup_path)
    wards_df = load_csv(wards_path)

    combined = pd.concat(
        [
            raw_df,
            updates_df,
            call_logs_df,
        ],
        ignore_index=True,
        sort=False,
    )

    clean_df, issues_df = validate_requests(combined)
    transformed_df = standardise_requests(clean_df, lookup_df, wards_df)
    summary_df = build_daily_summary(transformed_df)
    report_df = quality_report(combined, transformed_df, issues_df)

    write_csv(transformed_df, OUTPUT_DIR / "sample_tables" / "silver_resident_requests.csv")
    write_csv(summary_df, OUTPUT_DIR / "sample_tables" / "gold_daily_summary.csv")
    write_csv(issues_df, OUTPUT_DIR / "data_quality_reports" / "validation_issues.csv")
    write_csv(report_df, OUTPUT_DIR / "data_quality_reports" / "quality_report.csv")

    log = (
        f"Pipeline completed at {datetime.utcnow().isoformat()}Z\n"
        f"Raw rows: {len(combined)}\n"
        f"Clean rows: {len(transformed_df)}\n"
        f"Issues rows: {len(issues_df)}\n"
    )
    write_text(OUTPUT_DIR / "pipeline_run_logs" / "latest_run.log", log)

    print(log)
