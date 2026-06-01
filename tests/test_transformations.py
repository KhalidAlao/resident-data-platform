import sys
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from resident_data_platform.transformations import standardise_requests, build_daily_summary

def test_standardise_requests_adds_mapped_fields():
    df = pd.DataFrame(
        [{"request_id": 1, "service_code": "BIN", "ward_code": "W1", "status": "resolved", "channel": "web", "request_date": "2026-01-01", "resolved_date": "2026-01-03"}]
    )
    lookup = pd.DataFrame([{"service_code": "BIN", "service_name": "Bin Collection"}])
    wards = pd.DataFrame([{"ward_code": "W1", "ward_name": "Central"}])

    out = standardise_requests(df, lookup, wards)
    assert out.loc[0, "service_name"] == "Bin Collection"
    assert out.loc[0, "ward_name"] == "Central"
    assert out.loc[0, "days_to_resolve"] == 2

def test_build_daily_summary_returns_rows():
    df = pd.DataFrame(
        [
            {"request_id": 1, "service_name": "Bin Collection", "status": "Resolved", "request_date": "2026-01-01", "days_to_resolve": 2},
            {"request_id": 2, "service_name": "Bin Collection", "status": "Closed", "request_date": "2026-01-01", "days_to_resolve": 4},
        ]
    )
    summary = build_daily_summary(df)
    assert len(summary) == 1
    assert summary.loc[0, "total_requests"] == 2
