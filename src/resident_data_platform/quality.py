from __future__ import annotations

import pandas as pd

def quality_report(raw_df: pd.DataFrame, clean_df: pd.DataFrame, issues_df: pd.DataFrame) -> pd.DataFrame:
    rows = [
        {"metric": "raw_row_count", "value": len(raw_df)},
        {"metric": "clean_row_count", "value": len(clean_df)},
        {"metric": "issues_row_count", "value": len(issues_df)},
        {"metric": "duplicate_request_ids", "value": int(raw_df["request_id"].duplicated().sum()) if "request_id" in raw_df else 0},
        {"metric": "missing_request_dates", "value": int(raw_df["request_date"].isna().sum()) if "request_date" in raw_df else 0},
    ]
    return pd.DataFrame(rows)
