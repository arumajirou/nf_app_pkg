import pandas as pd
import pytest


@pytest.fixture()
def sample_raw_df() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "unique_id": ["A", "A", "B", "B"],
            "ds": [
                "2025-01-01",
                "2025-01-02",
                "2025-01-01",
                "2025-01-02",
            ],
            "y": [1.0, 2.0, 10.0, 11.0],
            "hist_x1": [10, 11, 20, 21],
            "futr_x1": [100, 101, 200, 201],
            "stat_s1": [7, 7, 9, 9],
            "meta_note": ["x", "y", "u", "v"],
        }
    )
