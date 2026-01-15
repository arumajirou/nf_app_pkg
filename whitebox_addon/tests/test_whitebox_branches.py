from __future__ import annotations

import pandas as pd
import pytest

from nf_app.builders.futr_builder import build_future_dates, build_futr_df
from nf_app.builders.static_builder import build_static_df
from nf_app.errors import DataError
from nf_app.feature_router import FeatureRouter
from nf_app.feature_rules import FeatureRuleSet
from nf_app.logging import RunContext, _RunIdFilter, get_logger
from nf_app.quality.basic_checks import basic_checks
from nf_app.transforms import coerce_dtypes


def test_build_futr_df_missing_columns_raises():
    raw = pd.DataFrame({"unique_id": ["A"], "y": [1.0]})
    with pytest.raises(DataError):
        build_futr_df(raw, FeatureRouter())


def test_build_future_dates_h_must_be_positive():
    last_ds = pd.Series({"A": pd.Timestamp("2025-01-02")})
    with pytest.raises(ValueError):
        build_future_dates(last_ds=last_ds, h=0, freq="D")


def test_build_future_dates_converts_non_timestamp():
    # last_ds values are strings -> should be coerced to Timestamp
    last_ds = pd.Series({"A": "2025-01-02"})
    out = build_future_dates(last_ds=last_ds, h=2, freq="D")
    assert out["ds"].dtype.kind in {"M"}  # datetime64
    assert out["ds"].iloc[0] == pd.Timestamp("2025-01-03")


def test_build_static_df_missing_unique_id_raises():
    raw = pd.DataFrame({"ds": ["2025-01-01"], "y": [1.0], "stat_s1": [9]})
    with pytest.raises(ValueError):
        build_static_df(raw, FeatureRouter())


def test_build_static_df_no_static_features_returns_empty(sample_raw_df):
    # remove stat_ columns
    raw = sample_raw_df.drop(columns=[c for c in sample_raw_df.columns if c.startswith("stat_")])
    static_df = build_static_df(raw, FeatureRouter())
    assert isinstance(static_df, pd.DataFrame)
    assert len(static_df) == 0
    assert list(static_df.columns) == []


def test_feature_rules_from_mapping_covers_branch():
    rules = FeatureRuleSet.from_mapping({
        "hist_prefix": "H_",
        "futr_prefix": "F_",
        "stat_prefix": "S_",
        "ignore_prefixes": ["X_", "Y_"],
    })
    assert rules.hist_prefix == "H_"
    assert rules.futr_prefix == "F_"
    assert rules.stat_prefix == "S_"
    assert rules.ignore_prefixes == ("X_", "Y_")


def test_basic_checks_missing_required_column_raises(sample_raw_df):
    df = coerce_dtypes(sample_raw_df).drop(columns=["y"])
    with pytest.raises(DataError):
        basic_checks(df)


def test_basic_checks_non_monotonic_raises(sample_raw_df):
    df = coerce_dtypes(sample_raw_df)
    # reverse order inside one unique_id to violate monotonic increasing
    a = df[df["unique_id"] == "A"].sort_values("ds", ascending=False)
    b = df[df["unique_id"] != "A"]
    bad = pd.concat([a, b], ignore_index=True)
    with pytest.raises(DataError):
        basic_checks(bad)


def test_coerce_dtypes_missing_required_raises():
    df = pd.DataFrame({"ds": ["2025-01-01"], "y": [1.0]})
    with pytest.raises(DataError):
        coerce_dtypes(df)


def test_logging_filter_respects_existing_run_id():
    f = _RunIdFilter("R_NEW")
    rec = get_logger("nf_app_test_logging").makeRecord(
        name="nf_app_test_logging",
        level=20,
        fn="x",
        lno=1,
        msg="m",
        args=(),
        exc_info=None,
    )
    rec.run_id = "R_OLD"
    assert f.filter(rec) is True
    assert rec.run_id == "R_OLD"


def test_get_logger_idempotent_handlers_and_filters():
    name = "nf_app_test_idempotent"
    logger1 = get_logger(name, RunContext(run_id="R1"))
    n_handlers_1 = len(logger1.handlers)
    n_filters_1 = len(logger1.filters)

    logger2 = get_logger(name, RunContext(run_id="R2"))
    assert logger2 is logger1
    assert len(logger2.handlers) == n_handlers_1  # no duplication
    assert len(logger2.filters) == n_filters_1    # no duplication


def test_get_logger_without_run_context_adds_no_filter():
    name = "nf_app_test_nocontext"
    logger = get_logger(name, None)
    assert all(not isinstance(f, _RunIdFilter) for f in logger.filters)


def test_coerce_dtypes_allows_missing_y():
    df = pd.DataFrame({
        "unique_id": ["A"],
        "ds": ["2025-01-01"],
    })
    out = coerce_dtypes(df)
    assert "y" not in out.columns
    assert out["unique_id"].iloc[0] == "A"


def test_coerce_dtypes_missing_ds_executes_false_branch_and_raises():
    df = pd.DataFrame({
        "unique_id": ["A"],
        "y": [1.0],
    })
    with pytest.raises(DataError):
        coerce_dtypes(df)
