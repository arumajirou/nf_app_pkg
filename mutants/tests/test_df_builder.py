import pandas as pd
import pytest

from nf_app.builders.df_builder import build_df
from nf_app.errors import DataError
from nf_app.feature_router import FeatureRouter


def test_build_df_keeps_required_and_hist(sample_raw_df):
    df = build_df(sample_raw_df, FeatureRouter())
    assert list(df.columns) == ["unique_id", "ds", "y", "hist_x1"]


def test_build_df_requires_cols(sample_raw_df):
    broken = sample_raw_df.drop(columns=["y"])
    with pytest.raises(DataError):
        build_df(broken, FeatureRouter())
