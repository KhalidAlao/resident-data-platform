from __future__ import annotations

import pandas as pd

VALID_STATUSES = {"New", "In Progress", "Resolved", "Closed"}
VALID_CHANNELS = {"Phone", "Web", "Email", "App"}

def validate_requests(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    issues = []

    if "request_id" in df.columns:
        dupes = df[df["request_id"].duplicated(keep=False)].copy()
        if not dupes.empty:
            dupes["issue"] = "duplicate_request_id"
            issues.append(dupes)

    if "status" in df.columns:
        invalid_status = df[~df["status"].isin(VALID_STATUSES)].copy()
        if not invalid_status.empty:
            invalid_status["issue"] = "invalid_status"
            issues.append(invalid_status)

    if "channel" in df.columns:
        invalid_channel = df[~df["channel"].isin(VALID_CHANNELS)].copy()
        if not invalid_channel.empty:
            invalid_channel["issue"] = "invalid_channel"
            issues.append(invalid_channel)

    if "request_date" in df.columns:
        missing_dates = df[df["request_date"].isna()].copy()
        if not missing_dates.empty:
            missing_dates["issue"] = "missing_request_date"
            issues.append(missing_dates)

    issues_df = pd.concat(issues, ignore_index=True) if issues else pd.DataFrame(columns=list(df.columns) + ["issue"])
    clean_df = df.drop_duplicates(subset=["request_id"]).copy()
    if "status" in clean_df.columns:
        clean_df = clean_df[clean_df["status"].isin(VALID_STATUSES)]
    if "channel" in clean_df.columns:
        clean_df = clean_df[clean_df["channel"].isin(VALID_CHANNELS)]
    if "request_date" in clean_df.columns:
        clean_df = clean_df[clean_df["request_date"].notna()]
    return clean_df, issues_df
