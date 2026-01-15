from __future__ import annotations

import sys
import types

import pandas as pd
import pytest

from nf_app.errors import ModelError
from nf_app.model_runner import fit_predict_neuralforecast


class _ImportBlocker:
    """neuralforecast の import を強制的に失敗させる blocker。"""

    def find_spec(self, fullname, path=None, target=None):  # noqa: ANN001
        if fullname == "neuralforecast" or fullname.startswith("neuralforecast."):
            raise ImportError("blocked for test")
        return None


def _install_fake_neuralforecast(monkeypatch):
    """sys.modules に fake な neuralforecast を注入する。"""

    nf_mod = types.ModuleType("neuralforecast")
    models_mod = types.ModuleType("neuralforecast.models")

    class _BaseModel:
        def __init__(self, h: int):
            self.h = h

    class NHITS(_BaseModel):
        pass

    class NBEATSx(_BaseModel):
        pass

    class AutoNHITS(_BaseModel):
        pass

    class NeuralForecast:
        def __init__(self, models, freq=None):  # noqa: ANN001
            self.models = models
            self.freq = freq
            self.fit_called_with = None
            self.predict_called_with = None
            # テストから参照できるように最後のインスタンスを置く
            nf_mod._last_instance = self  # type: ignore[attr-defined]

        def fit(self, df, static_df=None):  # noqa: ANN001
            self.fit_called_with = {"df": df, "static_df": static_df}

        def predict(self, futr_df=None):  # noqa: ANN001
            self.predict_called_with = {"futr_df": futr_df}
            return pd.DataFrame(
                {
                    "unique_id": ["A"],
                    "ds": [pd.Timestamp("2024-01-03")],
                    "yhat1": [0.0],
                }
            )

    nf_mod.NeuralForecast = NeuralForecast
    models_mod.NHITS = NHITS
    models_mod.NBEATSx = NBEATSx
    models_mod.AutoNHITS = AutoNHITS

    monkeypatch.setitem(sys.modules, "neuralforecast", nf_mod)
    monkeypatch.setitem(sys.modules, "neuralforecast.models", models_mod)

    return nf_mod, models_mod


def _min_df():
    return pd.DataFrame(
        {
            "unique_id": ["A", "A"],
            "ds": [pd.Timestamp("2024-01-01"), pd.Timestamp("2024-01-02")],
            "y": [1.0, 2.0],
        }
    )


def test_model_runner_raises_modelerror_when_neuralforecast_missing(monkeypatch):
    # 既存の import 状態に依存しないように、sys.modules から消して meta_path で遮断
    monkeypatch.delitem(sys.modules, "neuralforecast", raising=False)
    monkeypatch.delitem(sys.modules, "neuralforecast.models", raising=False)

    blocker = _ImportBlocker()
    sys.meta_path.insert(0, blocker)
    try:
        with pytest.raises(ModelError) as e:
            fit_predict_neuralforecast(df=_min_df(), h=1, model_name="NHITS")
        assert "pip install" in str(e.value)
        assert "neuralforecast" in str(e.value)
    finally:
        # meta_path を元に戻す
        sys.meta_path.remove(blocker)


def test_model_runner_raises_on_unknown_model_name(monkeypatch):
    _install_fake_neuralforecast(monkeypatch)
    with pytest.raises(ModelError):
        fit_predict_neuralforecast(df=_min_df(), h=1, model_name="UNKNOWN")


def test_model_runner_selects_nhits_and_calls_fit_predict(monkeypatch):
    nf_mod, models_mod = _install_fake_neuralforecast(monkeypatch)

    futr_df = pd.DataFrame({"unique_id": ["A"], "ds": [pd.Timestamp("2024-01-03")]})
    static_df = pd.DataFrame({"unique_id": ["A"], "stat_region": ["east"]})

    res = fit_predict_neuralforecast(
        df=_min_df(),
        h=1,
        model_name="NHITS",
        futr_df=futr_df,
        static_df=static_df,
        freq="D",
    )

    inst = nf_mod._last_instance  # type: ignore[attr-defined]
    assert isinstance(inst.models[0], models_mod.NHITS)
    assert inst.freq == "D"
    assert inst.fit_called_with["static_df"].equals(static_df)
    assert inst.predict_called_with["futr_df"].equals(futr_df)
    assert isinstance(res.preds, pd.DataFrame)


def test_model_runner_selects_nbeatsx(monkeypatch):
    nf_mod, models_mod = _install_fake_neuralforecast(monkeypatch)
    fit_predict_neuralforecast(df=_min_df(), h=2, model_name="NBEATSx")
    inst = nf_mod._last_instance  # type: ignore[attr-defined]
    assert isinstance(inst.models[0], models_mod.NBEATSx)
    assert inst.models[0].h == 2


def test_model_runner_selects_autonhits(monkeypatch):
    nf_mod, models_mod = _install_fake_neuralforecast(monkeypatch)
    fit_predict_neuralforecast(df=_min_df(), h=3, model_name="AutoNHITS")
    inst = nf_mod._last_instance  # type: ignore[attr-defined]
    assert isinstance(inst.models[0], models_mod.AutoNHITS)
    assert inst.models[0].h == 3
