import sys
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from resident_data_platform.quality import quality_report

def test_quality_report_contains_core_metrics():
    raw = pd.DataFrame([{"request_id": 1, "request_date": "2026-01-01"}, {"request_id": 1, "request_date": None}])
    clean = raw.iloc[:1]
    issues = raw.iloc[1:]
    report = quality_report(raw, clean, issues)
    assert set(report["metric"]) >= {"raw_row_count", "clean_row_count", "issues_row_count"}
