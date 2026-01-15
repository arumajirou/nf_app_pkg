import pandas as pd

from nf_app.transforms import coerce_dtypes


def test_coerce_dtypes(sample_raw_df):
    out = coerce_dtypes(sample_raw_df)
    assert pd.api.types.is_datetime64_any_dtype(out["ds"])
    assert pd.api.types.is_float_dtype(out["y"])
