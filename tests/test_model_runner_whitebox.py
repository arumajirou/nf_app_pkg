from __future__ import annotations

import sys
import types

import pandas as pd
import pytest

from nf_app.errors import ModelError
from nf_app.model_runner import FitPredictResult, fit_predict_neuralforecast


class _DummyModel:
    def __init__(self, h: int):
        self.h = h


class _DummyNeuralForecast:
    def __init__(self, models, freq=None):
        self.models = models
        self.freq = freq
        self.fit_calls = []
        self.predict_calls = []

    def fit(self, df: pd.DataFrame, static_df: pd.DataFrame | None = None):
        self.fit_calls.append((df.copy(), None if static_df is None else static_df.copy()))
        return self

    def predict(self, futr_df: pd.DataFrame | None = None):
        self.predict_calls.append(None if futr_df is None else futr_df.copy())
        # minimal predictable output
        return pd.DataFrame({"unique_id": ["A"], "ds": [pd.Timestamp("2025-01-03")], "yhat": [1.0]})


def _install_fake_neuralforecast(monkeypatch):
    """neuralforecast が無い環境でも成功経路を白箱で通すためのスタブ。"""

    nf_mod = types.ModuleType("neuralforecast")
    models_mod = types.ModuleType("neuralforecast.models")

    # model classes used by fit_predict_neuralforecast
    class NHITS(_DummyModel):
        pass

    class NBEATSx(_DummyModel):
        pass

    class AutoNHITS(_DummyModel):
        pass

    nf_mod.NeuralForecast = _DummyNeuralForecast
    models_mod.NHITS = NHITS
    models_mod.NBEATSx = NBEATSx
    models_mod.AutoNHITS = AutoNHITS

    monkeypatch.setitem(sys.modules, "neuralforecast", nf_mod)
    monkeypatch.setitem(sys.modules, "neuralforecast.models", models_mod)


def test_model_runner_raises_when_neuralforecast_missing(monkeypatch):
    """neuralforecast がインストール済みでも「未インストール相当」を再現して例外経路を通す。"""

    # 名前だけ存在して中身が足りないダミーモジュールで上書きすると、
    # `from neuralforecast import NeuralForecast` が ImportError になり ModelError に変換される。
    nf_mod = types.ModuleType("neuralforecast")
    models_mod = types.ModuleType("neuralforecast.models")
    monkeypatch.setitem(sys.modules, "neuralforecast", nf_mod)
    monkeypatch.setitem(sys.modules, "neuralforecast.models", models_mod)

    df = pd.DataFrame({
        "unique_id": ["A"],
        "ds": [pd.Timestamp("2025-01-01")],
        "y": [1.0],
    })

    with pytest.raises(ModelError) as e:
        fit_predict_neuralforecast(df=df, h=2, model_name="NHITS")

    assert "neuralforecast" in str(e.value).lower()


def test_model_runner_success_path_with_stub(monkeypatch):
    _install_fake_neuralforecast(monkeypatch)

    df = pd.DataFrame({
        "unique_id": ["A"],
        "ds": [pd.Timestamp("2025-01-01")],
        "y": [1.0],
    })

    res = fit_predict_neuralforecast(df=df, h=2, model_name="nhits", freq="D")
    assert isinstance(res, FitPredictResult)
    assert isinstance(res.preds, pd.DataFrame)
    assert set(res.preds.columns) >= {"unique_id", "ds"}


def test_model_runner_unknown_model_raises(monkeypatch):
    _install_fake_neuralforecast(monkeypatch)

    df = pd.DataFrame({
        "unique_id": ["A"],
        "ds": [pd.Timestamp("2025-01-01")],
        "y": [1.0],
    })

    with pytest.raises(ModelError):
        fit_predict_neuralforecast(df=df, h=2, model_name="FOO")


def test_model_runner_selects_nbeatsx(monkeypatch):
    _install_fake_neuralforecast(monkeypatch)

    df = pd.DataFrame({
        "unique_id": ["A"],
        "ds": [pd.Timestamp("2025-01-01")],
        "y": [1.0],
    })

    res = fit_predict_neuralforecast(df=df, h=2, model_name="NBEATSx", freq="D")
    assert isinstance(res, FitPredictResult)


def test_model_runner_selects_autonhits(monkeypatch):
    _install_fake_neuralforecast(monkeypatch)

    df = pd.DataFrame({
        "unique_id": ["A"],
        "ds": [pd.Timestamp("2025-01-01")],
        "y": [1.0],
    })

    res = fit_predict_neuralforecast(df=df, h=2, model_name="AutoNHITS", freq="D")
    assert isinstance(res, FitPredictResult)
