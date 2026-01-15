import pandas as pd
import pytest

from nf_app.errors import DataError
from nf_app.preflight import preflight


def test_preflight_returns_coerced(sample_raw_df):
    out = preflight(sample_raw_df)
    assert pd.api.types.is_datetime64_any_dtype(out["ds"])


def test_preflight_blocks_duplicate(sample_raw_df):
    dup = sample_raw_df.copy()
    dup.loc[1, "ds"] = dup.loc[0, "ds"]
    with pytest.raises(DataError):
        preflight(dup)
