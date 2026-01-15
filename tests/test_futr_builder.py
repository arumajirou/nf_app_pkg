import pandas as pd

from nf_app.builders.futr_builder import build_future_dates, build_futr_df
from nf_app.feature_router import FeatureRouter


def test_build_futr_df(sample_raw_df):
    futr_df = build_futr_df(sample_raw_df, FeatureRouter())
    assert set(["unique_id", "ds", "futr_x1"]).issubset(futr_df.columns)


def test_build_future_dates_generates_horizon():
    last_ds = pd.Series({"A": pd.Timestamp("2025-01-02"), "B": pd.Timestamp("2025-01-31")})
    future = build_future_dates(last_ds=last_ds, h=3, freq="D")
    assert len(future) == 2 * 3
    assert future[future["unique_id"] == "A"]["ds"].iloc[0] == pd.Timestamp("2025-01-03")
