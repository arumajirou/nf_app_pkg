from __future__ import annotations

from dataclasses import dataclass

import pandas as pd

from nf_app.errors import ModelError


@dataclass(frozen=True)
class FitPredictResult:
    preds: pd.DataFrame


def fit_predict_neuralforecast(
    df: pd.DataFrame,
    h: int,
    model_name: str = "NHITS",
    futr_df: pd.DataFrame | None = None,
    static_df: pd.DataFrame | None = None,
    freq: str | None = None,
) -> FitPredictResult:
    """NeuralForecast を使った学習＋予測の最小ラッパ。

    このリポジトリでは NeuralForecast 依存を optional にしているため、
    neuralforecast が未インストールの場合は ModelError を出します。
    """

    try:
        from neuralforecast import NeuralForecast
        from neuralforecast.models import NHITS, NBEATSx, AutoNHITS
    except Exception as e:  # noqa: BLE001
        raise ModelError(
            "neuralforecast がインストールされていません。\n"
            "pip install -e .[neuralforecast] を実行してください。"
        ) from e

    # 最小のモデル選択（必要なら拡張）
    if model_name.upper() == "NHITS":
        model = NHITS(h=h)
    elif model_name.upper() == "NBEATSX":
        model = NBEATSx(h=h)
    elif model_name.upper() == "AUTONHITS":
        model = AutoNHITS(h=h)
    else:
        raise ModelError(f"未知の model_name: {model_name}")

    nf = NeuralForecast(models=[model], freq=freq)
    nf.fit(df=df, static_df=static_df)
    preds = nf.predict(futr_df=futr_df)
    return FitPredictResult(preds=preds)
