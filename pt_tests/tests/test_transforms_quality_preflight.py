from __future__ import annotations

import pandas as pd
import pytest

from nf_app.errors import DataError
from nf_app.preflight import preflight
from nf_app.quality.basic_checks import basic_checks
from nf_app.transforms import coerce_dtypes


def test_coerce_dtypes_converts_and_required(sample_df_sorted):
    out = coerce_dtypes(sample_df_sorted)
    assert pd.api.types.is_datetime64_any_dtype(out["ds"])
    assert pd.api.types.is_float_dtype(out["y"])
    assert pd.api.types.is_object_dtype(out["unique_id"])


def test_coerce_dtypes_raises_when_missing_required():
    df = pd.DataFrame({"unique_id": ["A"], "y": [1]})
    with pytest.raises(DataError):
        coerce_dtypes(df)


def test_coerce_dtypes_raises_on_bad_ds():
    df = pd.DataFrame({"unique_id": ["A"], "ds": ["not-a-date"], "y": [1]})
    with pytest.raises(Exception):
        coerce_dtypes(df)


def test_coerce_dtypes_raises_on_bad_y():
    df = pd.DataFrame({"unique_id": ["A"], "ds": ["2024-01-01"], "y": ["bad"]})
    with pytest.raises(Exception):
        coerce_dtypes(df)


def test_basic_checks_missing_required_raises():
    df = pd.DataFrame({"unique_id": ["A"], "ds": [pd.Timestamp("2024-01-01")]})
    with pytest.raises(DataError):
        basic_checks(df)


def test_basic_checks_duplicate_raises():
    df = pd.DataFrame(
        {
            "unique_id": ["A", "A"],
            "ds": [pd.Timestamp("2024-01-01"), pd.Timestamp("2024-01-01")],
            "y": [1.0, 2.0],
        }
    )
    with pytest.raises(DataError):
        basic_checks(df)


def test_basic_checks_non_monotonic_raises():
    df = pd.DataFrame(
        {
            "unique_id": ["A", "A"],
            "ds": [pd.Timestamp("2024-01-02"), pd.Timestamp("2024-01-01")],
            "y": [1.0, 2.0],
        }
    )
    with pytest.raises(DataError):
        basic_checks(df)


def test_preflight_success(sample_df_sorted):
    out = preflight(sample_df_sorted)
    assert pd.api.types.is_datetime64_any_dtype(out["ds"])
    # unique_id は str 化される
    assert out["unique_id"].map(type).eq(str).all()


def test_preflight_detects_duplicate(sample_df_sorted):
    df = pd.concat([sample_df_sorted, sample_df_sorted.iloc[[0]]], ignore_index=True)
    with pytest.raises(DataError):
        preflight(df)
