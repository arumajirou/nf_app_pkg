from __future__ import annotations

import pandas as pd
import pytest

from nf_app.builders.df_builder import build_df
from nf_app.builders.futr_builder import build_futr_df, build_future_dates
from nf_app.builders.static_builder import build_static_df
from nf_app.errors import DataError
from nf_app.feature_router import FeatureRouter


def test_build_df_missing_required_raises(sample_raw_df):
    router = FeatureRouter()
    raw = sample_raw_df.drop(columns=["y"])
    with pytest.raises(DataError):
        build_df(raw, router)


def test_build_df_keeps_required_and_hist_only(sample_raw_df):
    router = FeatureRouter()
    df = build_df(sample_raw_df, router)
    assert list(df.columns) == ["unique_id", "ds", "y", "hist_temp"]
    # 元の raw を破壊しない
    assert "futr_promo" in sample_raw_df.columns


def test_build_futr_df_requires_unique_id_and_ds(sample_raw_df):
    router = FeatureRouter()
    raw = sample_raw_df.drop(columns=["unique_id"])
    with pytest.raises(DataError):
        build_futr_df(raw, router)


def test_build_futr_df_keeps_unique_id_ds_and_futr(sample_raw_df):
    router = FeatureRouter()
    futr_df = build_futr_df(sample_raw_df, router)
    assert list(futr_df.columns) == ["unique_id", "ds", "futr_promo"]


def test_build_future_dates_h_must_be_positive():
    s = pd.Series({"A": pd.Timestamp("2024-01-02")})
    with pytest.raises(ValueError):
        build_future_dates(s, h=0, freq="D")


def test_build_future_dates_generates_uid_times_h_rows_and_coerces_timestamp():
    # B の last_ds を文字列にして to_datetime 経路を踏ませる
    last = pd.Series({"A": pd.Timestamp("2024-01-02"), "B": "2024-01-05"})
    out = build_future_dates(last, h=3, freq="D")

    # 2 uid * 3 horizon
    assert len(out) == 6
    assert set(out.columns) == {"unique_id", "ds"}

    # uid ごとに3行ずつ
    assert (out["unique_id"] == "A").sum() == 3
    assert (out["unique_id"] == "B").sum() == 3

    # ds は Timestamp
    assert pd.api.types.is_datetime64_any_dtype(out["ds"])


def test_build_static_df_requires_unique_id(sample_raw_df):
    router = FeatureRouter()
    raw = sample_raw_df.drop(columns=["unique_id"])
    with pytest.raises(ValueError):
        build_static_df(raw, router)


def test_build_static_df_returns_empty_when_no_stat(sample_raw_df):
    router = FeatureRouter()
    raw = sample_raw_df.drop(columns=["stat_region"])
    out = build_static_df(raw, router)
    assert isinstance(out, pd.DataFrame)
    assert out.empty


def test_build_static_df_groups_first_when_stat_present(sample_raw_df):
    router = FeatureRouter()
    # A/B それぞれ2行あるので集約される
    static_df = build_static_df(sample_raw_df, router)
    assert list(static_df.columns) == ["unique_id", "stat_region"]
    assert len(static_df) == 2
    assert set(static_df["unique_id"]) == {"A", "B"}
