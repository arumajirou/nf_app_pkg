from __future__ import annotations

import pandas as pd

from nf_app.errors import DataError
from nf_app.feature_router import FeatureRouter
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


def x_build_futr_df__mutmut_orig(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """predict(futr_df=...) 用の futr_df を生成します。

    最小仕様：
      - 必須列: unique_id, ds
      - futr_... を含む場合はそれらも含める

    注意：NeuralForecast の predict は、ホライズン（horizon）分の ds が
    きちんと揃っていることを前提にします。ここでは“形”だけ作り、
    揃っているかどうかは品質ゲート（preflight）で追加チェックする想定です。
    """

    if "unique_id" not in raw.columns or "ds" not in raw.columns:
        raise DataError("raw に unique_id / ds が必要です")

    split = router.split_columns(raw.columns)
    keep_cols = ["unique_id", "ds"] + list(split.futr)
    futr_df = raw.loc[:, keep_cols].copy()
    return futr_df


def x_build_futr_df__mutmut_1(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """predict(futr_df=...) 用の futr_df を生成します。

    最小仕様：
      - 必須列: unique_id, ds
      - futr_... を含む場合はそれらも含める

    注意：NeuralForecast の predict は、ホライズン（horizon）分の ds が
    きちんと揃っていることを前提にします。ここでは“形”だけ作り、
    揃っているかどうかは品質ゲート（preflight）で追加チェックする想定です。
    """

    if "unique_id" not in raw.columns and "ds" not in raw.columns:
        raise DataError("raw に unique_id / ds が必要です")

    split = router.split_columns(raw.columns)
    keep_cols = ["unique_id", "ds"] + list(split.futr)
    futr_df = raw.loc[:, keep_cols].copy()
    return futr_df


def x_build_futr_df__mutmut_2(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """predict(futr_df=...) 用の futr_df を生成します。

    最小仕様：
      - 必須列: unique_id, ds
      - futr_... を含む場合はそれらも含める

    注意：NeuralForecast の predict は、ホライズン（horizon）分の ds が
    きちんと揃っていることを前提にします。ここでは“形”だけ作り、
    揃っているかどうかは品質ゲート（preflight）で追加チェックする想定です。
    """

    if "XXunique_idXX" not in raw.columns or "ds" not in raw.columns:
        raise DataError("raw に unique_id / ds が必要です")

    split = router.split_columns(raw.columns)
    keep_cols = ["unique_id", "ds"] + list(split.futr)
    futr_df = raw.loc[:, keep_cols].copy()
    return futr_df


def x_build_futr_df__mutmut_3(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """predict(futr_df=...) 用の futr_df を生成します。

    最小仕様：
      - 必須列: unique_id, ds
      - futr_... を含む場合はそれらも含める

    注意：NeuralForecast の predict は、ホライズン（horizon）分の ds が
    きちんと揃っていることを前提にします。ここでは“形”だけ作り、
    揃っているかどうかは品質ゲート（preflight）で追加チェックする想定です。
    """

    if "UNIQUE_ID" not in raw.columns or "ds" not in raw.columns:
        raise DataError("raw に unique_id / ds が必要です")

    split = router.split_columns(raw.columns)
    keep_cols = ["unique_id", "ds"] + list(split.futr)
    futr_df = raw.loc[:, keep_cols].copy()
    return futr_df


def x_build_futr_df__mutmut_4(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """predict(futr_df=...) 用の futr_df を生成します。

    最小仕様：
      - 必須列: unique_id, ds
      - futr_... を含む場合はそれらも含める

    注意：NeuralForecast の predict は、ホライズン（horizon）分の ds が
    きちんと揃っていることを前提にします。ここでは“形”だけ作り、
    揃っているかどうかは品質ゲート（preflight）で追加チェックする想定です。
    """

    if "unique_id" in raw.columns or "ds" not in raw.columns:
        raise DataError("raw に unique_id / ds が必要です")

    split = router.split_columns(raw.columns)
    keep_cols = ["unique_id", "ds"] + list(split.futr)
    futr_df = raw.loc[:, keep_cols].copy()
    return futr_df


def x_build_futr_df__mutmut_5(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """predict(futr_df=...) 用の futr_df を生成します。

    最小仕様：
      - 必須列: unique_id, ds
      - futr_... を含む場合はそれらも含める

    注意：NeuralForecast の predict は、ホライズン（horizon）分の ds が
    きちんと揃っていることを前提にします。ここでは“形”だけ作り、
    揃っているかどうかは品質ゲート（preflight）で追加チェックする想定です。
    """

    if "unique_id" not in raw.columns or "XXdsXX" not in raw.columns:
        raise DataError("raw に unique_id / ds が必要です")

    split = router.split_columns(raw.columns)
    keep_cols = ["unique_id", "ds"] + list(split.futr)
    futr_df = raw.loc[:, keep_cols].copy()
    return futr_df


def x_build_futr_df__mutmut_6(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """predict(futr_df=...) 用の futr_df を生成します。

    最小仕様：
      - 必須列: unique_id, ds
      - futr_... を含む場合はそれらも含める

    注意：NeuralForecast の predict は、ホライズン（horizon）分の ds が
    きちんと揃っていることを前提にします。ここでは“形”だけ作り、
    揃っているかどうかは品質ゲート（preflight）で追加チェックする想定です。
    """

    if "unique_id" not in raw.columns or "DS" not in raw.columns:
        raise DataError("raw に unique_id / ds が必要です")

    split = router.split_columns(raw.columns)
    keep_cols = ["unique_id", "ds"] + list(split.futr)
    futr_df = raw.loc[:, keep_cols].copy()
    return futr_df


def x_build_futr_df__mutmut_7(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """predict(futr_df=...) 用の futr_df を生成します。

    最小仕様：
      - 必須列: unique_id, ds
      - futr_... を含む場合はそれらも含める

    注意：NeuralForecast の predict は、ホライズン（horizon）分の ds が
    きちんと揃っていることを前提にします。ここでは“形”だけ作り、
    揃っているかどうかは品質ゲート（preflight）で追加チェックする想定です。
    """

    if "unique_id" not in raw.columns or "ds" in raw.columns:
        raise DataError("raw に unique_id / ds が必要です")

    split = router.split_columns(raw.columns)
    keep_cols = ["unique_id", "ds"] + list(split.futr)
    futr_df = raw.loc[:, keep_cols].copy()
    return futr_df


def x_build_futr_df__mutmut_8(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """predict(futr_df=...) 用の futr_df を生成します。

    最小仕様：
      - 必須列: unique_id, ds
      - futr_... を含む場合はそれらも含める

    注意：NeuralForecast の predict は、ホライズン（horizon）分の ds が
    きちんと揃っていることを前提にします。ここでは“形”だけ作り、
    揃っているかどうかは品質ゲート（preflight）で追加チェックする想定です。
    """

    if "unique_id" not in raw.columns or "ds" not in raw.columns:
        raise DataError(None)

    split = router.split_columns(raw.columns)
    keep_cols = ["unique_id", "ds"] + list(split.futr)
    futr_df = raw.loc[:, keep_cols].copy()
    return futr_df


def x_build_futr_df__mutmut_9(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """predict(futr_df=...) 用の futr_df を生成します。

    最小仕様：
      - 必須列: unique_id, ds
      - futr_... を含む場合はそれらも含める

    注意：NeuralForecast の predict は、ホライズン（horizon）分の ds が
    きちんと揃っていることを前提にします。ここでは“形”だけ作り、
    揃っているかどうかは品質ゲート（preflight）で追加チェックする想定です。
    """

    if "unique_id" not in raw.columns or "ds" not in raw.columns:
        raise DataError("XXraw に unique_id / ds が必要ですXX")

    split = router.split_columns(raw.columns)
    keep_cols = ["unique_id", "ds"] + list(split.futr)
    futr_df = raw.loc[:, keep_cols].copy()
    return futr_df


def x_build_futr_df__mutmut_10(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """predict(futr_df=...) 用の futr_df を生成します。

    最小仕様：
      - 必須列: unique_id, ds
      - futr_... を含む場合はそれらも含める

    注意：NeuralForecast の predict は、ホライズン（horizon）分の ds が
    きちんと揃っていることを前提にします。ここでは“形”だけ作り、
    揃っているかどうかは品質ゲート（preflight）で追加チェックする想定です。
    """

    if "unique_id" not in raw.columns or "ds" not in raw.columns:
        raise DataError("RAW に UNIQUE_ID / DS が必要です")

    split = router.split_columns(raw.columns)
    keep_cols = ["unique_id", "ds"] + list(split.futr)
    futr_df = raw.loc[:, keep_cols].copy()
    return futr_df


def x_build_futr_df__mutmut_11(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """predict(futr_df=...) 用の futr_df を生成します。

    最小仕様：
      - 必須列: unique_id, ds
      - futr_... を含む場合はそれらも含める

    注意：NeuralForecast の predict は、ホライズン（horizon）分の ds が
    きちんと揃っていることを前提にします。ここでは“形”だけ作り、
    揃っているかどうかは品質ゲート（preflight）で追加チェックする想定です。
    """

    if "unique_id" not in raw.columns or "ds" not in raw.columns:
        raise DataError("raw に unique_id / ds が必要です")

    split = None
    keep_cols = ["unique_id", "ds"] + list(split.futr)
    futr_df = raw.loc[:, keep_cols].copy()
    return futr_df


def x_build_futr_df__mutmut_12(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """predict(futr_df=...) 用の futr_df を生成します。

    最小仕様：
      - 必須列: unique_id, ds
      - futr_... を含む場合はそれらも含める

    注意：NeuralForecast の predict は、ホライズン（horizon）分の ds が
    きちんと揃っていることを前提にします。ここでは“形”だけ作り、
    揃っているかどうかは品質ゲート（preflight）で追加チェックする想定です。
    """

    if "unique_id" not in raw.columns or "ds" not in raw.columns:
        raise DataError("raw に unique_id / ds が必要です")

    split = router.split_columns(None)
    keep_cols = ["unique_id", "ds"] + list(split.futr)
    futr_df = raw.loc[:, keep_cols].copy()
    return futr_df


def x_build_futr_df__mutmut_13(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """predict(futr_df=...) 用の futr_df を生成します。

    最小仕様：
      - 必須列: unique_id, ds
      - futr_... を含む場合はそれらも含める

    注意：NeuralForecast の predict は、ホライズン（horizon）分の ds が
    きちんと揃っていることを前提にします。ここでは“形”だけ作り、
    揃っているかどうかは品質ゲート（preflight）で追加チェックする想定です。
    """

    if "unique_id" not in raw.columns or "ds" not in raw.columns:
        raise DataError("raw に unique_id / ds が必要です")

    split = router.split_columns(raw.columns)
    keep_cols = None
    futr_df = raw.loc[:, keep_cols].copy()
    return futr_df


def x_build_futr_df__mutmut_14(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """predict(futr_df=...) 用の futr_df を生成します。

    最小仕様：
      - 必須列: unique_id, ds
      - futr_... を含む場合はそれらも含める

    注意：NeuralForecast の predict は、ホライズン（horizon）分の ds が
    きちんと揃っていることを前提にします。ここでは“形”だけ作り、
    揃っているかどうかは品質ゲート（preflight）で追加チェックする想定です。
    """

    if "unique_id" not in raw.columns or "ds" not in raw.columns:
        raise DataError("raw に unique_id / ds が必要です")

    split = router.split_columns(raw.columns)
    keep_cols = ["unique_id", "ds"] - list(split.futr)
    futr_df = raw.loc[:, keep_cols].copy()
    return futr_df


def x_build_futr_df__mutmut_15(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """predict(futr_df=...) 用の futr_df を生成します。

    最小仕様：
      - 必須列: unique_id, ds
      - futr_... を含む場合はそれらも含める

    注意：NeuralForecast の predict は、ホライズン（horizon）分の ds が
    きちんと揃っていることを前提にします。ここでは“形”だけ作り、
    揃っているかどうかは品質ゲート（preflight）で追加チェックする想定です。
    """

    if "unique_id" not in raw.columns or "ds" not in raw.columns:
        raise DataError("raw に unique_id / ds が必要です")

    split = router.split_columns(raw.columns)
    keep_cols = ["XXunique_idXX", "ds"] + list(split.futr)
    futr_df = raw.loc[:, keep_cols].copy()
    return futr_df


def x_build_futr_df__mutmut_16(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """predict(futr_df=...) 用の futr_df を生成します。

    最小仕様：
      - 必須列: unique_id, ds
      - futr_... を含む場合はそれらも含める

    注意：NeuralForecast の predict は、ホライズン（horizon）分の ds が
    きちんと揃っていることを前提にします。ここでは“形”だけ作り、
    揃っているかどうかは品質ゲート（preflight）で追加チェックする想定です。
    """

    if "unique_id" not in raw.columns or "ds" not in raw.columns:
        raise DataError("raw に unique_id / ds が必要です")

    split = router.split_columns(raw.columns)
    keep_cols = ["UNIQUE_ID", "ds"] + list(split.futr)
    futr_df = raw.loc[:, keep_cols].copy()
    return futr_df


def x_build_futr_df__mutmut_17(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """predict(futr_df=...) 用の futr_df を生成します。

    最小仕様：
      - 必須列: unique_id, ds
      - futr_... を含む場合はそれらも含める

    注意：NeuralForecast の predict は、ホライズン（horizon）分の ds が
    きちんと揃っていることを前提にします。ここでは“形”だけ作り、
    揃っているかどうかは品質ゲート（preflight）で追加チェックする想定です。
    """

    if "unique_id" not in raw.columns or "ds" not in raw.columns:
        raise DataError("raw に unique_id / ds が必要です")

    split = router.split_columns(raw.columns)
    keep_cols = ["unique_id", "XXdsXX"] + list(split.futr)
    futr_df = raw.loc[:, keep_cols].copy()
    return futr_df


def x_build_futr_df__mutmut_18(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """predict(futr_df=...) 用の futr_df を生成します。

    最小仕様：
      - 必須列: unique_id, ds
      - futr_... を含む場合はそれらも含める

    注意：NeuralForecast の predict は、ホライズン（horizon）分の ds が
    きちんと揃っていることを前提にします。ここでは“形”だけ作り、
    揃っているかどうかは品質ゲート（preflight）で追加チェックする想定です。
    """

    if "unique_id" not in raw.columns or "ds" not in raw.columns:
        raise DataError("raw に unique_id / ds が必要です")

    split = router.split_columns(raw.columns)
    keep_cols = ["unique_id", "DS"] + list(split.futr)
    futr_df = raw.loc[:, keep_cols].copy()
    return futr_df


def x_build_futr_df__mutmut_19(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """predict(futr_df=...) 用の futr_df を生成します。

    最小仕様：
      - 必須列: unique_id, ds
      - futr_... を含む場合はそれらも含める

    注意：NeuralForecast の predict は、ホライズン（horizon）分の ds が
    きちんと揃っていることを前提にします。ここでは“形”だけ作り、
    揃っているかどうかは品質ゲート（preflight）で追加チェックする想定です。
    """

    if "unique_id" not in raw.columns or "ds" not in raw.columns:
        raise DataError("raw に unique_id / ds が必要です")

    split = router.split_columns(raw.columns)
    keep_cols = ["unique_id", "ds"] + list(None)
    futr_df = raw.loc[:, keep_cols].copy()
    return futr_df


def x_build_futr_df__mutmut_20(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """predict(futr_df=...) 用の futr_df を生成します。

    最小仕様：
      - 必須列: unique_id, ds
      - futr_... を含む場合はそれらも含める

    注意：NeuralForecast の predict は、ホライズン（horizon）分の ds が
    きちんと揃っていることを前提にします。ここでは“形”だけ作り、
    揃っているかどうかは品質ゲート（preflight）で追加チェックする想定です。
    """

    if "unique_id" not in raw.columns or "ds" not in raw.columns:
        raise DataError("raw に unique_id / ds が必要です")

    split = router.split_columns(raw.columns)
    keep_cols = ["unique_id", "ds"] + list(split.futr)
    futr_df = None
    return futr_df

x_build_futr_df__mutmut_mutants : ClassVar[MutantDict] = {
'x_build_futr_df__mutmut_1': x_build_futr_df__mutmut_1, 
    'x_build_futr_df__mutmut_2': x_build_futr_df__mutmut_2, 
    'x_build_futr_df__mutmut_3': x_build_futr_df__mutmut_3, 
    'x_build_futr_df__mutmut_4': x_build_futr_df__mutmut_4, 
    'x_build_futr_df__mutmut_5': x_build_futr_df__mutmut_5, 
    'x_build_futr_df__mutmut_6': x_build_futr_df__mutmut_6, 
    'x_build_futr_df__mutmut_7': x_build_futr_df__mutmut_7, 
    'x_build_futr_df__mutmut_8': x_build_futr_df__mutmut_8, 
    'x_build_futr_df__mutmut_9': x_build_futr_df__mutmut_9, 
    'x_build_futr_df__mutmut_10': x_build_futr_df__mutmut_10, 
    'x_build_futr_df__mutmut_11': x_build_futr_df__mutmut_11, 
    'x_build_futr_df__mutmut_12': x_build_futr_df__mutmut_12, 
    'x_build_futr_df__mutmut_13': x_build_futr_df__mutmut_13, 
    'x_build_futr_df__mutmut_14': x_build_futr_df__mutmut_14, 
    'x_build_futr_df__mutmut_15': x_build_futr_df__mutmut_15, 
    'x_build_futr_df__mutmut_16': x_build_futr_df__mutmut_16, 
    'x_build_futr_df__mutmut_17': x_build_futr_df__mutmut_17, 
    'x_build_futr_df__mutmut_18': x_build_futr_df__mutmut_18, 
    'x_build_futr_df__mutmut_19': x_build_futr_df__mutmut_19, 
    'x_build_futr_df__mutmut_20': x_build_futr_df__mutmut_20
}

def build_futr_df(*args, **kwargs):
    result = _mutmut_trampoline(x_build_futr_df__mutmut_orig, x_build_futr_df__mutmut_mutants, args, kwargs)
    return result 

build_futr_df.__signature__ = _mutmut_signature(x_build_futr_df__mutmut_orig)
x_build_futr_df__mutmut_orig.__name__ = 'x_build_futr_df'


def x_build_future_dates__mutmut_orig(last_ds: pd.Series, h: int, freq: str) -> pd.DataFrame:
    """各 unique_id ごとの最後の ds から、未来の ds を h ステップ生成します。

    last_ds: index = unique_id, value = pandas.Timestamp
    """

    if h <= 0:
        raise ValueError("h must be positive")

    rows: list[dict[str, object]] = []
    for uid, last in last_ds.items():
        if not isinstance(last, pd.Timestamp):
            last = pd.to_datetime(last)
        future = pd.date_range(start=last, periods=h + 1, freq=freq)[1:]
        for ds in future:
            rows.append({"unique_id": uid, "ds": ds})
    return pd.DataFrame(rows)


def x_build_future_dates__mutmut_1(last_ds: pd.Series, h: int, freq: str) -> pd.DataFrame:
    """各 unique_id ごとの最後の ds から、未来の ds を h ステップ生成します。

    last_ds: index = unique_id, value = pandas.Timestamp
    """

    if h < 0:
        raise ValueError("h must be positive")

    rows: list[dict[str, object]] = []
    for uid, last in last_ds.items():
        if not isinstance(last, pd.Timestamp):
            last = pd.to_datetime(last)
        future = pd.date_range(start=last, periods=h + 1, freq=freq)[1:]
        for ds in future:
            rows.append({"unique_id": uid, "ds": ds})
    return pd.DataFrame(rows)


def x_build_future_dates__mutmut_2(last_ds: pd.Series, h: int, freq: str) -> pd.DataFrame:
    """各 unique_id ごとの最後の ds から、未来の ds を h ステップ生成します。

    last_ds: index = unique_id, value = pandas.Timestamp
    """

    if h <= 1:
        raise ValueError("h must be positive")

    rows: list[dict[str, object]] = []
    for uid, last in last_ds.items():
        if not isinstance(last, pd.Timestamp):
            last = pd.to_datetime(last)
        future = pd.date_range(start=last, periods=h + 1, freq=freq)[1:]
        for ds in future:
            rows.append({"unique_id": uid, "ds": ds})
    return pd.DataFrame(rows)


def x_build_future_dates__mutmut_3(last_ds: pd.Series, h: int, freq: str) -> pd.DataFrame:
    """各 unique_id ごとの最後の ds から、未来の ds を h ステップ生成します。

    last_ds: index = unique_id, value = pandas.Timestamp
    """

    if h <= 0:
        raise ValueError(None)

    rows: list[dict[str, object]] = []
    for uid, last in last_ds.items():
        if not isinstance(last, pd.Timestamp):
            last = pd.to_datetime(last)
        future = pd.date_range(start=last, periods=h + 1, freq=freq)[1:]
        for ds in future:
            rows.append({"unique_id": uid, "ds": ds})
    return pd.DataFrame(rows)


def x_build_future_dates__mutmut_4(last_ds: pd.Series, h: int, freq: str) -> pd.DataFrame:
    """各 unique_id ごとの最後の ds から、未来の ds を h ステップ生成します。

    last_ds: index = unique_id, value = pandas.Timestamp
    """

    if h <= 0:
        raise ValueError("XXh must be positiveXX")

    rows: list[dict[str, object]] = []
    for uid, last in last_ds.items():
        if not isinstance(last, pd.Timestamp):
            last = pd.to_datetime(last)
        future = pd.date_range(start=last, periods=h + 1, freq=freq)[1:]
        for ds in future:
            rows.append({"unique_id": uid, "ds": ds})
    return pd.DataFrame(rows)


def x_build_future_dates__mutmut_5(last_ds: pd.Series, h: int, freq: str) -> pd.DataFrame:
    """各 unique_id ごとの最後の ds から、未来の ds を h ステップ生成します。

    last_ds: index = unique_id, value = pandas.Timestamp
    """

    if h <= 0:
        raise ValueError("H MUST BE POSITIVE")

    rows: list[dict[str, object]] = []
    for uid, last in last_ds.items():
        if not isinstance(last, pd.Timestamp):
            last = pd.to_datetime(last)
        future = pd.date_range(start=last, periods=h + 1, freq=freq)[1:]
        for ds in future:
            rows.append({"unique_id": uid, "ds": ds})
    return pd.DataFrame(rows)


def x_build_future_dates__mutmut_6(last_ds: pd.Series, h: int, freq: str) -> pd.DataFrame:
    """各 unique_id ごとの最後の ds から、未来の ds を h ステップ生成します。

    last_ds: index = unique_id, value = pandas.Timestamp
    """

    if h <= 0:
        raise ValueError("h must be positive")

    rows: list[dict[str, object]] = None
    for uid, last in last_ds.items():
        if not isinstance(last, pd.Timestamp):
            last = pd.to_datetime(last)
        future = pd.date_range(start=last, periods=h + 1, freq=freq)[1:]
        for ds in future:
            rows.append({"unique_id": uid, "ds": ds})
    return pd.DataFrame(rows)


def x_build_future_dates__mutmut_7(last_ds: pd.Series, h: int, freq: str) -> pd.DataFrame:
    """各 unique_id ごとの最後の ds から、未来の ds を h ステップ生成します。

    last_ds: index = unique_id, value = pandas.Timestamp
    """

    if h <= 0:
        raise ValueError("h must be positive")

    rows: list[dict[str, object]] = []
    for uid, last in last_ds.items():
        if isinstance(last, pd.Timestamp):
            last = pd.to_datetime(last)
        future = pd.date_range(start=last, periods=h + 1, freq=freq)[1:]
        for ds in future:
            rows.append({"unique_id": uid, "ds": ds})
    return pd.DataFrame(rows)


def x_build_future_dates__mutmut_8(last_ds: pd.Series, h: int, freq: str) -> pd.DataFrame:
    """各 unique_id ごとの最後の ds から、未来の ds を h ステップ生成します。

    last_ds: index = unique_id, value = pandas.Timestamp
    """

    if h <= 0:
        raise ValueError("h must be positive")

    rows: list[dict[str, object]] = []
    for uid, last in last_ds.items():
        if not isinstance(last, pd.Timestamp):
            last = None
        future = pd.date_range(start=last, periods=h + 1, freq=freq)[1:]
        for ds in future:
            rows.append({"unique_id": uid, "ds": ds})
    return pd.DataFrame(rows)


def x_build_future_dates__mutmut_9(last_ds: pd.Series, h: int, freq: str) -> pd.DataFrame:
    """各 unique_id ごとの最後の ds から、未来の ds を h ステップ生成します。

    last_ds: index = unique_id, value = pandas.Timestamp
    """

    if h <= 0:
        raise ValueError("h must be positive")

    rows: list[dict[str, object]] = []
    for uid, last in last_ds.items():
        if not isinstance(last, pd.Timestamp):
            last = pd.to_datetime(None)
        future = pd.date_range(start=last, periods=h + 1, freq=freq)[1:]
        for ds in future:
            rows.append({"unique_id": uid, "ds": ds})
    return pd.DataFrame(rows)


def x_build_future_dates__mutmut_10(last_ds: pd.Series, h: int, freq: str) -> pd.DataFrame:
    """各 unique_id ごとの最後の ds から、未来の ds を h ステップ生成します。

    last_ds: index = unique_id, value = pandas.Timestamp
    """

    if h <= 0:
        raise ValueError("h must be positive")

    rows: list[dict[str, object]] = []
    for uid, last in last_ds.items():
        if not isinstance(last, pd.Timestamp):
            last = pd.to_datetime(last)
        future = None
        for ds in future:
            rows.append({"unique_id": uid, "ds": ds})
    return pd.DataFrame(rows)


def x_build_future_dates__mutmut_11(last_ds: pd.Series, h: int, freq: str) -> pd.DataFrame:
    """各 unique_id ごとの最後の ds から、未来の ds を h ステップ生成します。

    last_ds: index = unique_id, value = pandas.Timestamp
    """

    if h <= 0:
        raise ValueError("h must be positive")

    rows: list[dict[str, object]] = []
    for uid, last in last_ds.items():
        if not isinstance(last, pd.Timestamp):
            last = pd.to_datetime(last)
        future = pd.date_range(start=None, periods=h + 1, freq=freq)[1:]
        for ds in future:
            rows.append({"unique_id": uid, "ds": ds})
    return pd.DataFrame(rows)


def x_build_future_dates__mutmut_12(last_ds: pd.Series, h: int, freq: str) -> pd.DataFrame:
    """各 unique_id ごとの最後の ds から、未来の ds を h ステップ生成します。

    last_ds: index = unique_id, value = pandas.Timestamp
    """

    if h <= 0:
        raise ValueError("h must be positive")

    rows: list[dict[str, object]] = []
    for uid, last in last_ds.items():
        if not isinstance(last, pd.Timestamp):
            last = pd.to_datetime(last)
        future = pd.date_range(start=last, periods=None, freq=freq)[1:]
        for ds in future:
            rows.append({"unique_id": uid, "ds": ds})
    return pd.DataFrame(rows)


def x_build_future_dates__mutmut_13(last_ds: pd.Series, h: int, freq: str) -> pd.DataFrame:
    """各 unique_id ごとの最後の ds から、未来の ds を h ステップ生成します。

    last_ds: index = unique_id, value = pandas.Timestamp
    """

    if h <= 0:
        raise ValueError("h must be positive")

    rows: list[dict[str, object]] = []
    for uid, last in last_ds.items():
        if not isinstance(last, pd.Timestamp):
            last = pd.to_datetime(last)
        future = pd.date_range(start=last, periods=h + 1, freq=None)[1:]
        for ds in future:
            rows.append({"unique_id": uid, "ds": ds})
    return pd.DataFrame(rows)


def x_build_future_dates__mutmut_14(last_ds: pd.Series, h: int, freq: str) -> pd.DataFrame:
    """各 unique_id ごとの最後の ds から、未来の ds を h ステップ生成します。

    last_ds: index = unique_id, value = pandas.Timestamp
    """

    if h <= 0:
        raise ValueError("h must be positive")

    rows: list[dict[str, object]] = []
    for uid, last in last_ds.items():
        if not isinstance(last, pd.Timestamp):
            last = pd.to_datetime(last)
        future = pd.date_range(periods=h + 1, freq=freq)[1:]
        for ds in future:
            rows.append({"unique_id": uid, "ds": ds})
    return pd.DataFrame(rows)


def x_build_future_dates__mutmut_15(last_ds: pd.Series, h: int, freq: str) -> pd.DataFrame:
    """各 unique_id ごとの最後の ds から、未来の ds を h ステップ生成します。

    last_ds: index = unique_id, value = pandas.Timestamp
    """

    if h <= 0:
        raise ValueError("h must be positive")

    rows: list[dict[str, object]] = []
    for uid, last in last_ds.items():
        if not isinstance(last, pd.Timestamp):
            last = pd.to_datetime(last)
        future = pd.date_range(start=last, freq=freq)[1:]
        for ds in future:
            rows.append({"unique_id": uid, "ds": ds})
    return pd.DataFrame(rows)


def x_build_future_dates__mutmut_16(last_ds: pd.Series, h: int, freq: str) -> pd.DataFrame:
    """各 unique_id ごとの最後の ds から、未来の ds を h ステップ生成します。

    last_ds: index = unique_id, value = pandas.Timestamp
    """

    if h <= 0:
        raise ValueError("h must be positive")

    rows: list[dict[str, object]] = []
    for uid, last in last_ds.items():
        if not isinstance(last, pd.Timestamp):
            last = pd.to_datetime(last)
        future = pd.date_range(start=last, periods=h + 1, )[1:]
        for ds in future:
            rows.append({"unique_id": uid, "ds": ds})
    return pd.DataFrame(rows)


def x_build_future_dates__mutmut_17(last_ds: pd.Series, h: int, freq: str) -> pd.DataFrame:
    """各 unique_id ごとの最後の ds から、未来の ds を h ステップ生成します。

    last_ds: index = unique_id, value = pandas.Timestamp
    """

    if h <= 0:
        raise ValueError("h must be positive")

    rows: list[dict[str, object]] = []
    for uid, last in last_ds.items():
        if not isinstance(last, pd.Timestamp):
            last = pd.to_datetime(last)
        future = pd.date_range(start=last, periods=h - 1, freq=freq)[1:]
        for ds in future:
            rows.append({"unique_id": uid, "ds": ds})
    return pd.DataFrame(rows)


def x_build_future_dates__mutmut_18(last_ds: pd.Series, h: int, freq: str) -> pd.DataFrame:
    """各 unique_id ごとの最後の ds から、未来の ds を h ステップ生成します。

    last_ds: index = unique_id, value = pandas.Timestamp
    """

    if h <= 0:
        raise ValueError("h must be positive")

    rows: list[dict[str, object]] = []
    for uid, last in last_ds.items():
        if not isinstance(last, pd.Timestamp):
            last = pd.to_datetime(last)
        future = pd.date_range(start=last, periods=h + 2, freq=freq)[1:]
        for ds in future:
            rows.append({"unique_id": uid, "ds": ds})
    return pd.DataFrame(rows)


def x_build_future_dates__mutmut_19(last_ds: pd.Series, h: int, freq: str) -> pd.DataFrame:
    """各 unique_id ごとの最後の ds から、未来の ds を h ステップ生成します。

    last_ds: index = unique_id, value = pandas.Timestamp
    """

    if h <= 0:
        raise ValueError("h must be positive")

    rows: list[dict[str, object]] = []
    for uid, last in last_ds.items():
        if not isinstance(last, pd.Timestamp):
            last = pd.to_datetime(last)
        future = pd.date_range(start=last, periods=h + 1, freq=freq)[2:]
        for ds in future:
            rows.append({"unique_id": uid, "ds": ds})
    return pd.DataFrame(rows)


def x_build_future_dates__mutmut_20(last_ds: pd.Series, h: int, freq: str) -> pd.DataFrame:
    """各 unique_id ごとの最後の ds から、未来の ds を h ステップ生成します。

    last_ds: index = unique_id, value = pandas.Timestamp
    """

    if h <= 0:
        raise ValueError("h must be positive")

    rows: list[dict[str, object]] = []
    for uid, last in last_ds.items():
        if not isinstance(last, pd.Timestamp):
            last = pd.to_datetime(last)
        future = pd.date_range(start=last, periods=h + 1, freq=freq)[1:]
        for ds in future:
            rows.append(None)
    return pd.DataFrame(rows)


def x_build_future_dates__mutmut_21(last_ds: pd.Series, h: int, freq: str) -> pd.DataFrame:
    """各 unique_id ごとの最後の ds から、未来の ds を h ステップ生成します。

    last_ds: index = unique_id, value = pandas.Timestamp
    """

    if h <= 0:
        raise ValueError("h must be positive")

    rows: list[dict[str, object]] = []
    for uid, last in last_ds.items():
        if not isinstance(last, pd.Timestamp):
            last = pd.to_datetime(last)
        future = pd.date_range(start=last, periods=h + 1, freq=freq)[1:]
        for ds in future:
            rows.append({"XXunique_idXX": uid, "ds": ds})
    return pd.DataFrame(rows)


def x_build_future_dates__mutmut_22(last_ds: pd.Series, h: int, freq: str) -> pd.DataFrame:
    """各 unique_id ごとの最後の ds から、未来の ds を h ステップ生成します。

    last_ds: index = unique_id, value = pandas.Timestamp
    """

    if h <= 0:
        raise ValueError("h must be positive")

    rows: list[dict[str, object]] = []
    for uid, last in last_ds.items():
        if not isinstance(last, pd.Timestamp):
            last = pd.to_datetime(last)
        future = pd.date_range(start=last, periods=h + 1, freq=freq)[1:]
        for ds in future:
            rows.append({"UNIQUE_ID": uid, "ds": ds})
    return pd.DataFrame(rows)


def x_build_future_dates__mutmut_23(last_ds: pd.Series, h: int, freq: str) -> pd.DataFrame:
    """各 unique_id ごとの最後の ds から、未来の ds を h ステップ生成します。

    last_ds: index = unique_id, value = pandas.Timestamp
    """

    if h <= 0:
        raise ValueError("h must be positive")

    rows: list[dict[str, object]] = []
    for uid, last in last_ds.items():
        if not isinstance(last, pd.Timestamp):
            last = pd.to_datetime(last)
        future = pd.date_range(start=last, periods=h + 1, freq=freq)[1:]
        for ds in future:
            rows.append({"unique_id": uid, "XXdsXX": ds})
    return pd.DataFrame(rows)


def x_build_future_dates__mutmut_24(last_ds: pd.Series, h: int, freq: str) -> pd.DataFrame:
    """各 unique_id ごとの最後の ds から、未来の ds を h ステップ生成します。

    last_ds: index = unique_id, value = pandas.Timestamp
    """

    if h <= 0:
        raise ValueError("h must be positive")

    rows: list[dict[str, object]] = []
    for uid, last in last_ds.items():
        if not isinstance(last, pd.Timestamp):
            last = pd.to_datetime(last)
        future = pd.date_range(start=last, periods=h + 1, freq=freq)[1:]
        for ds in future:
            rows.append({"unique_id": uid, "DS": ds})
    return pd.DataFrame(rows)


def x_build_future_dates__mutmut_25(last_ds: pd.Series, h: int, freq: str) -> pd.DataFrame:
    """各 unique_id ごとの最後の ds から、未来の ds を h ステップ生成します。

    last_ds: index = unique_id, value = pandas.Timestamp
    """

    if h <= 0:
        raise ValueError("h must be positive")

    rows: list[dict[str, object]] = []
    for uid, last in last_ds.items():
        if not isinstance(last, pd.Timestamp):
            last = pd.to_datetime(last)
        future = pd.date_range(start=last, periods=h + 1, freq=freq)[1:]
        for ds in future:
            rows.append({"unique_id": uid, "ds": ds})
    return pd.DataFrame(None)

x_build_future_dates__mutmut_mutants : ClassVar[MutantDict] = {
'x_build_future_dates__mutmut_1': x_build_future_dates__mutmut_1, 
    'x_build_future_dates__mutmut_2': x_build_future_dates__mutmut_2, 
    'x_build_future_dates__mutmut_3': x_build_future_dates__mutmut_3, 
    'x_build_future_dates__mutmut_4': x_build_future_dates__mutmut_4, 
    'x_build_future_dates__mutmut_5': x_build_future_dates__mutmut_5, 
    'x_build_future_dates__mutmut_6': x_build_future_dates__mutmut_6, 
    'x_build_future_dates__mutmut_7': x_build_future_dates__mutmut_7, 
    'x_build_future_dates__mutmut_8': x_build_future_dates__mutmut_8, 
    'x_build_future_dates__mutmut_9': x_build_future_dates__mutmut_9, 
    'x_build_future_dates__mutmut_10': x_build_future_dates__mutmut_10, 
    'x_build_future_dates__mutmut_11': x_build_future_dates__mutmut_11, 
    'x_build_future_dates__mutmut_12': x_build_future_dates__mutmut_12, 
    'x_build_future_dates__mutmut_13': x_build_future_dates__mutmut_13, 
    'x_build_future_dates__mutmut_14': x_build_future_dates__mutmut_14, 
    'x_build_future_dates__mutmut_15': x_build_future_dates__mutmut_15, 
    'x_build_future_dates__mutmut_16': x_build_future_dates__mutmut_16, 
    'x_build_future_dates__mutmut_17': x_build_future_dates__mutmut_17, 
    'x_build_future_dates__mutmut_18': x_build_future_dates__mutmut_18, 
    'x_build_future_dates__mutmut_19': x_build_future_dates__mutmut_19, 
    'x_build_future_dates__mutmut_20': x_build_future_dates__mutmut_20, 
    'x_build_future_dates__mutmut_21': x_build_future_dates__mutmut_21, 
    'x_build_future_dates__mutmut_22': x_build_future_dates__mutmut_22, 
    'x_build_future_dates__mutmut_23': x_build_future_dates__mutmut_23, 
    'x_build_future_dates__mutmut_24': x_build_future_dates__mutmut_24, 
    'x_build_future_dates__mutmut_25': x_build_future_dates__mutmut_25
}

def build_future_dates(*args, **kwargs):
    result = _mutmut_trampoline(x_build_future_dates__mutmut_orig, x_build_future_dates__mutmut_mutants, args, kwargs)
    return result 

build_future_dates.__signature__ = _mutmut_signature(x_build_future_dates__mutmut_orig)
x_build_future_dates__mutmut_orig.__name__ = 'x_build_future_dates'
