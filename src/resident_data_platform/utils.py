from __future__ import annotations

from pathlib import Path
import json
import csv

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data"
OUTPUT_DIR = ROOT / "outputs"

def ensure_output_dirs() -> None:
    for sub in ["sample_tables", "data_quality_reports", "pipeline_run_logs"]:
        (OUTPUT_DIR / sub).mkdir(parents=True, exist_ok=True)

def read_csv(path: Path):
    import pandas as pd
    return pd.read_csv(path)

def write_csv(df, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)

def read_json(path: Path):
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)

def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
