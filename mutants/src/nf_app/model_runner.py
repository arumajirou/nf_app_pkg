from __future__ import annotations

from dataclasses import dataclass

import pandas as pd

from nf_app.errors import ModelError
from inspect import signature as _mutmut_signature
from typing import Annotated
from typing import Callable
from typing import ClassVar


MutantDict = Annotated[dict[str, Callable], "Mutant"]


def _mutmut_trampoline(orig, mutants, call_args, call_kwargs, self_arg = None):
    """Forward call to original or mutated function, depending on the environment"""
    import os
    mutant_under_test = os.environ['MUTANT_UNDER_TEST']
    if mutant_under_test == 'fail':
        from mutmut.__main__ import MutmutProgrammaticFailException
        raise MutmutProgrammaticFailException('Failed programmatically')      
    elif mutant_under_test == 'stats':
        from mutmut.__main__ import record_trampoline_hit
        record_trampoline_hit(orig.__module__ + '.' + orig.__name__)
        result = orig(*call_args, **call_kwargs)
        return result
    prefix = orig.__module__ + '.' + orig.__name__ + '__mutmut_'
    if not mutant_under_test.startswith(prefix):
        result = orig(*call_args, **call_kwargs)
        return result
    mutant_name = mutant_under_test.rpartition('.')[-1]
    if self_arg is not None:
        # call to a class method where self is not bound
        result = mutants[mutant_name](self_arg, *call_args, **call_kwargs)
    else:
        result = mutants[mutant_name](*call_args, **call_kwargs)
    return result


@dataclass(frozen=True)
class FitPredictResult:
    preds: pd.DataFrame


def x_fit_predict_neuralforecast__mutmut_orig(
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


def x_fit_predict_neuralforecast__mutmut_1(
    df: pd.DataFrame,
    h: int,
    model_name: str = "XXNHITSXX",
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


def x_fit_predict_neuralforecast__mutmut_2(
    df: pd.DataFrame,
    h: int,
    model_name: str = "nhits",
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


def x_fit_predict_neuralforecast__mutmut_3(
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
            None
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


def x_fit_predict_neuralforecast__mutmut_4(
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
            "XXneuralforecast がインストールされていません。\nXX"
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


def x_fit_predict_neuralforecast__mutmut_5(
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
            "NEURALFORECAST がインストールされていません。\n"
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


def x_fit_predict_neuralforecast__mutmut_6(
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
            "XXpip install -e .[neuralforecast] を実行してください。XX"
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


def x_fit_predict_neuralforecast__mutmut_7(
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
            "PIP INSTALL -E .[NEURALFORECAST] を実行してください。"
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


def x_fit_predict_neuralforecast__mutmut_8(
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
    if model_name.lower() == "NHITS":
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


def x_fit_predict_neuralforecast__mutmut_9(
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
    if model_name.upper() != "NHITS":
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


def x_fit_predict_neuralforecast__mutmut_10(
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
    if model_name.upper() == "XXNHITSXX":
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


def x_fit_predict_neuralforecast__mutmut_11(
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
    if model_name.upper() == "nhits":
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


def x_fit_predict_neuralforecast__mutmut_12(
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
        model = None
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


def x_fit_predict_neuralforecast__mutmut_13(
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
        model = NHITS(h=None)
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


def x_fit_predict_neuralforecast__mutmut_14(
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
    elif model_name.lower() == "NBEATSX":
        model = NBEATSx(h=h)
    elif model_name.upper() == "AUTONHITS":
        model = AutoNHITS(h=h)
    else:
        raise ModelError(f"未知の model_name: {model_name}")

    nf = NeuralForecast(models=[model], freq=freq)
    nf.fit(df=df, static_df=static_df)
    preds = nf.predict(futr_df=futr_df)
    return FitPredictResult(preds=preds)


def x_fit_predict_neuralforecast__mutmut_15(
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
    elif model_name.upper() != "NBEATSX":
        model = NBEATSx(h=h)
    elif model_name.upper() == "AUTONHITS":
        model = AutoNHITS(h=h)
    else:
        raise ModelError(f"未知の model_name: {model_name}")

    nf = NeuralForecast(models=[model], freq=freq)
    nf.fit(df=df, static_df=static_df)
    preds = nf.predict(futr_df=futr_df)
    return FitPredictResult(preds=preds)


def x_fit_predict_neuralforecast__mutmut_16(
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
    elif model_name.upper() == "XXNBEATSXXX":
        model = NBEATSx(h=h)
    elif model_name.upper() == "AUTONHITS":
        model = AutoNHITS(h=h)
    else:
        raise ModelError(f"未知の model_name: {model_name}")

    nf = NeuralForecast(models=[model], freq=freq)
    nf.fit(df=df, static_df=static_df)
    preds = nf.predict(futr_df=futr_df)
    return FitPredictResult(preds=preds)


def x_fit_predict_neuralforecast__mutmut_17(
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
    elif model_name.upper() == "nbeatsx":
        model = NBEATSx(h=h)
    elif model_name.upper() == "AUTONHITS":
        model = AutoNHITS(h=h)
    else:
        raise ModelError(f"未知の model_name: {model_name}")

    nf = NeuralForecast(models=[model], freq=freq)
    nf.fit(df=df, static_df=static_df)
    preds = nf.predict(futr_df=futr_df)
    return FitPredictResult(preds=preds)


def x_fit_predict_neuralforecast__mutmut_18(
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
        model = None
    elif model_name.upper() == "AUTONHITS":
        model = AutoNHITS(h=h)
    else:
        raise ModelError(f"未知の model_name: {model_name}")

    nf = NeuralForecast(models=[model], freq=freq)
    nf.fit(df=df, static_df=static_df)
    preds = nf.predict(futr_df=futr_df)
    return FitPredictResult(preds=preds)


def x_fit_predict_neuralforecast__mutmut_19(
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
        model = NBEATSx(h=None)
    elif model_name.upper() == "AUTONHITS":
        model = AutoNHITS(h=h)
    else:
        raise ModelError(f"未知の model_name: {model_name}")

    nf = NeuralForecast(models=[model], freq=freq)
    nf.fit(df=df, static_df=static_df)
    preds = nf.predict(futr_df=futr_df)
    return FitPredictResult(preds=preds)


def x_fit_predict_neuralforecast__mutmut_20(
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
    elif model_name.lower() == "AUTONHITS":
        model = AutoNHITS(h=h)
    else:
        raise ModelError(f"未知の model_name: {model_name}")

    nf = NeuralForecast(models=[model], freq=freq)
    nf.fit(df=df, static_df=static_df)
    preds = nf.predict(futr_df=futr_df)
    return FitPredictResult(preds=preds)


def x_fit_predict_neuralforecast__mutmut_21(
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
    elif model_name.upper() != "AUTONHITS":
        model = AutoNHITS(h=h)
    else:
        raise ModelError(f"未知の model_name: {model_name}")

    nf = NeuralForecast(models=[model], freq=freq)
    nf.fit(df=df, static_df=static_df)
    preds = nf.predict(futr_df=futr_df)
    return FitPredictResult(preds=preds)


def x_fit_predict_neuralforecast__mutmut_22(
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
    elif model_name.upper() == "XXAUTONHITSXX":
        model = AutoNHITS(h=h)
    else:
        raise ModelError(f"未知の model_name: {model_name}")

    nf = NeuralForecast(models=[model], freq=freq)
    nf.fit(df=df, static_df=static_df)
    preds = nf.predict(futr_df=futr_df)
    return FitPredictResult(preds=preds)


def x_fit_predict_neuralforecast__mutmut_23(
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
    elif model_name.upper() == "autonhits":
        model = AutoNHITS(h=h)
    else:
        raise ModelError(f"未知の model_name: {model_name}")

    nf = NeuralForecast(models=[model], freq=freq)
    nf.fit(df=df, static_df=static_df)
    preds = nf.predict(futr_df=futr_df)
    return FitPredictResult(preds=preds)


def x_fit_predict_neuralforecast__mutmut_24(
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
        model = None
    else:
        raise ModelError(f"未知の model_name: {model_name}")

    nf = NeuralForecast(models=[model], freq=freq)
    nf.fit(df=df, static_df=static_df)
    preds = nf.predict(futr_df=futr_df)
    return FitPredictResult(preds=preds)


def x_fit_predict_neuralforecast__mutmut_25(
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
        model = AutoNHITS(h=None)
    else:
        raise ModelError(f"未知の model_name: {model_name}")

    nf = NeuralForecast(models=[model], freq=freq)
    nf.fit(df=df, static_df=static_df)
    preds = nf.predict(futr_df=futr_df)
    return FitPredictResult(preds=preds)


def x_fit_predict_neuralforecast__mutmut_26(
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
        raise ModelError(None)

    nf = NeuralForecast(models=[model], freq=freq)
    nf.fit(df=df, static_df=static_df)
    preds = nf.predict(futr_df=futr_df)
    return FitPredictResult(preds=preds)


def x_fit_predict_neuralforecast__mutmut_27(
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

    nf = None
    nf.fit(df=df, static_df=static_df)
    preds = nf.predict(futr_df=futr_df)
    return FitPredictResult(preds=preds)


def x_fit_predict_neuralforecast__mutmut_28(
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

    nf = NeuralForecast(models=None, freq=freq)
    nf.fit(df=df, static_df=static_df)
    preds = nf.predict(futr_df=futr_df)
    return FitPredictResult(preds=preds)


def x_fit_predict_neuralforecast__mutmut_29(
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

    nf = NeuralForecast(models=[model], freq=None)
    nf.fit(df=df, static_df=static_df)
    preds = nf.predict(futr_df=futr_df)
    return FitPredictResult(preds=preds)


def x_fit_predict_neuralforecast__mutmut_30(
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

    nf = NeuralForecast(freq=freq)
    nf.fit(df=df, static_df=static_df)
    preds = nf.predict(futr_df=futr_df)
    return FitPredictResult(preds=preds)


def x_fit_predict_neuralforecast__mutmut_31(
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

    nf = NeuralForecast(models=[model], )
    nf.fit(df=df, static_df=static_df)
    preds = nf.predict(futr_df=futr_df)
    return FitPredictResult(preds=preds)


def x_fit_predict_neuralforecast__mutmut_32(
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
    nf.fit(df=None, static_df=static_df)
    preds = nf.predict(futr_df=futr_df)
    return FitPredictResult(preds=preds)


def x_fit_predict_neuralforecast__mutmut_33(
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
    nf.fit(df=df, static_df=None)
    preds = nf.predict(futr_df=futr_df)
    return FitPredictResult(preds=preds)


def x_fit_predict_neuralforecast__mutmut_34(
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
    nf.fit(static_df=static_df)
    preds = nf.predict(futr_df=futr_df)
    return FitPredictResult(preds=preds)


def x_fit_predict_neuralforecast__mutmut_35(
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
    nf.fit(df=df, )
    preds = nf.predict(futr_df=futr_df)
    return FitPredictResult(preds=preds)


def x_fit_predict_neuralforecast__mutmut_36(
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
    preds = None
    return FitPredictResult(preds=preds)


def x_fit_predict_neuralforecast__mutmut_37(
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
    preds = nf.predict(futr_df=None)
    return FitPredictResult(preds=preds)


def x_fit_predict_neuralforecast__mutmut_38(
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
    return FitPredictResult(preds=None)

x_fit_predict_neuralforecast__mutmut_mutants : ClassVar[MutantDict] = {
'x_fit_predict_neuralforecast__mutmut_1': x_fit_predict_neuralforecast__mutmut_1, 
    'x_fit_predict_neuralforecast__mutmut_2': x_fit_predict_neuralforecast__mutmut_2, 
    'x_fit_predict_neuralforecast__mutmut_3': x_fit_predict_neuralforecast__mutmut_3, 
    'x_fit_predict_neuralforecast__mutmut_4': x_fit_predict_neuralforecast__mutmut_4, 
    'x_fit_predict_neuralforecast__mutmut_5': x_fit_predict_neuralforecast__mutmut_5, 
    'x_fit_predict_neuralforecast__mutmut_6': x_fit_predict_neuralforecast__mutmut_6, 
    'x_fit_predict_neuralforecast__mutmut_7': x_fit_predict_neuralforecast__mutmut_7, 
    'x_fit_predict_neuralforecast__mutmut_8': x_fit_predict_neuralforecast__mutmut_8, 
    'x_fit_predict_neuralforecast__mutmut_9': x_fit_predict_neuralforecast__mutmut_9, 
    'x_fit_predict_neuralforecast__mutmut_10': x_fit_predict_neuralforecast__mutmut_10, 
    'x_fit_predict_neuralforecast__mutmut_11': x_fit_predict_neuralforecast__mutmut_11, 
    'x_fit_predict_neuralforecast__mutmut_12': x_fit_predict_neuralforecast__mutmut_12, 
    'x_fit_predict_neuralforecast__mutmut_13': x_fit_predict_neuralforecast__mutmut_13, 
    'x_fit_predict_neuralforecast__mutmut_14': x_fit_predict_neuralforecast__mutmut_14, 
    'x_fit_predict_neuralforecast__mutmut_15': x_fit_predict_neuralforecast__mutmut_15, 
    'x_fit_predict_neuralforecast__mutmut_16': x_fit_predict_neuralforecast__mutmut_16, 
    'x_fit_predict_neuralforecast__mutmut_17': x_fit_predict_neuralforecast__mutmut_17, 
    'x_fit_predict_neuralforecast__mutmut_18': x_fit_predict_neuralforecast__mutmut_18, 
    'x_fit_predict_neuralforecast__mutmut_19': x_fit_predict_neuralforecast__mutmut_19, 
    'x_fit_predict_neuralforecast__mutmut_20': x_fit_predict_neuralforecast__mutmut_20, 
    'x_fit_predict_neuralforecast__mutmut_21': x_fit_predict_neuralforecast__mutmut_21, 
    'x_fit_predict_neuralforecast__mutmut_22': x_fit_predict_neuralforecast__mutmut_22, 
    'x_fit_predict_neuralforecast__mutmut_23': x_fit_predict_neuralforecast__mutmut_23, 
    'x_fit_predict_neuralforecast__mutmut_24': x_fit_predict_neuralforecast__mutmut_24, 
    'x_fit_predict_neuralforecast__mutmut_25': x_fit_predict_neuralforecast__mutmut_25, 
    'x_fit_predict_neuralforecast__mutmut_26': x_fit_predict_neuralforecast__mutmut_26, 
    'x_fit_predict_neuralforecast__mutmut_27': x_fit_predict_neuralforecast__mutmut_27, 
    'x_fit_predict_neuralforecast__mutmut_28': x_fit_predict_neuralforecast__mutmut_28, 
    'x_fit_predict_neuralforecast__mutmut_29': x_fit_predict_neuralforecast__mutmut_29, 
    'x_fit_predict_neuralforecast__mutmut_30': x_fit_predict_neuralforecast__mutmut_30, 
    'x_fit_predict_neuralforecast__mutmut_31': x_fit_predict_neuralforecast__mutmut_31, 
    'x_fit_predict_neuralforecast__mutmut_32': x_fit_predict_neuralforecast__mutmut_32, 
    'x_fit_predict_neuralforecast__mutmut_33': x_fit_predict_neuralforecast__mutmut_33, 
    'x_fit_predict_neuralforecast__mutmut_34': x_fit_predict_neuralforecast__mutmut_34, 
    'x_fit_predict_neuralforecast__mutmut_35': x_fit_predict_neuralforecast__mutmut_35, 
    'x_fit_predict_neuralforecast__mutmut_36': x_fit_predict_neuralforecast__mutmut_36, 
    'x_fit_predict_neuralforecast__mutmut_37': x_fit_predict_neuralforecast__mutmut_37, 
    'x_fit_predict_neuralforecast__mutmut_38': x_fit_predict_neuralforecast__mutmut_38
}

def fit_predict_neuralforecast(*args, **kwargs):
    result = _mutmut_trampoline(x_fit_predict_neuralforecast__mutmut_orig, x_fit_predict_neuralforecast__mutmut_mutants, args, kwargs)
    return result 

fit_predict_neuralforecast.__signature__ = _mutmut_signature(x_fit_predict_neuralforecast__mutmut_orig)
x_fit_predict_neuralforecast__mutmut_orig.__name__ = 'x_fit_predict_neuralforecast'
