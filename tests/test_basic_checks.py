import pytest

from nf_app.errors import DataError
from nf_app.quality.basic_checks import basic_checks
from nf_app.transforms import coerce_dtypes


def test_basic_checks_ok(sample_raw_df):
    df = coerce_dtypes(sample_raw_df)
    basic_checks(df)


def test_basic_checks_duplicate_raises(sample_raw_df):
    dup = sample_raw_df.copy()
    dup.loc[1, "ds"] = dup.loc[0, "ds"]  # duplicate (unique_id, ds)
    df = coerce_dtypes(dup)
    with pytest.raises(DataError):
        basic_checks(df)
