from __future__ import annotations

import pandas as pd

def standardise_requests(df: pd.DataFrame, lookup: pd.DataFrame, wards: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()

    out["request_date"] = pd.to_datetime(out["request_date"], errors="coerce")
    out["resolved_date"] = pd.to_datetime(out["resolved_date"], errors="coerce")
    out["days_to_resolve"] = (out["resolved_date"] - out["request_date"]).dt.days

    out["service_name"] = out["service_code"].map(
        lookup.set_index("service_code")["service_name"]
    )
    out["ward_name"] = out["ward_code"].map(
        wards.set_index("ward_code")["ward_name"]
    )

    out["status"] = out["status"].str.strip().str.title()
    out["channel"] = out["channel"].str.strip().str.title()

    out["days_to_resolve"] = out["days_to_resolve"].fillna(-1).astype(int)
    return out

def build_daily_summary(df: pd.DataFrame) -> pd.DataFrame:
    tmp = df.copy()
    tmp["request_date"] = pd.to_datetime(tmp["request_date"], errors="coerce")
    tmp["request_day"] = tmp["request_date"].dt.date
    summary = (
        tmp.groupby(["request_day", "service_name"], dropna=False)
        .agg(
            total_requests=("request_id", "count"),
            resolved_requests=("status", lambda s: (s.isin(["Resolved", "Closed"])).sum()),
            avg_days_to_resolve=("days_to_resolve", "mean"),
        )
        .reset_index()
        .sort_values(["request_day", "service_name"])
    )
    return summary
