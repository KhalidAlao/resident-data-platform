from __future__ import annotations

from pathlib import Path
import pandas as pd

def load_csv(path: Path) -> pd.DataFrame:
    return pd.read_csv(path)

def load_json_records(path: Path) -> pd.DataFrame:
    return pd.read_json(path)

def load_reference_csv(path: Path) -> pd.DataFrame:
    return pd.read_csv(path)
