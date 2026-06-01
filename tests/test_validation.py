import sys
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from resident_data_platform.validation import validate_requests

def test_validate_requests_removes_invalid_rows():
    df = pd.DataFrame(
        [
            {"request_id": 1, "status": "Resolved", "channel": "Web", "request_date": "2026-01-01"},
            {"request_id": 1, "status": "Resolved", "channel": "Web", "request_date": "2026-01-01"},
            {"request_id": 2, "status": "BadStatus", "channel": "Web", "request_date": "2026-01-02"},
            {"request_id": 3, "status": "Closed", "channel": "BadChannel", "request_date": "2026-01-03"},
        ]
    )
    clean, issues = validate_requests(df)
    assert len(clean) == 1
    assert len(issues) >= 3
