from __future__ import annotations

import pandas as pd

from nf_app.errors import DataError
from nf_app.feature_router import FeatureRouter


REQUIRED_COLS = ("unique_id", "ds", "y")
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


def x_build_df__mutmut_orig(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """NeuralForecast.fit 用の df を生成します。

    仕様（最小）：
      - 必須列: unique_id, ds, y
      - hist_...: 学習 df に残す
      - futr_/stat_...: 学習 df から除外（別途 futr_df / static_df へ）
    """

    missing = [c for c in REQUIRED_COLS if c not in raw.columns]
    if missing:
        raise DataError(f"raw に必須列がありません: {missing}")

    split = router.split_columns(raw.columns)
    keep_cols = list(REQUIRED_COLS) + list(split.hist)

    df = raw.loc[:, keep_cols].copy()
    return df


def x_build_df__mutmut_1(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """NeuralForecast.fit 用の df を生成します。

    仕様（最小）：
      - 必須列: unique_id, ds, y
      - hist_...: 学習 df に残す
      - futr_/stat_...: 学習 df から除外（別途 futr_df / static_df へ）
    """

    missing = None
    if missing:
        raise DataError(f"raw に必須列がありません: {missing}")

    split = router.split_columns(raw.columns)
    keep_cols = list(REQUIRED_COLS) + list(split.hist)

    df = raw.loc[:, keep_cols].copy()
    return df


def x_build_df__mutmut_2(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """NeuralForecast.fit 用の df を生成します。

    仕様（最小）：
      - 必須列: unique_id, ds, y
      - hist_...: 学習 df に残す
      - futr_/stat_...: 学習 df から除外（別途 futr_df / static_df へ）
    """

    missing = [c for c in REQUIRED_COLS if c in raw.columns]
    if missing:
        raise DataError(f"raw に必須列がありません: {missing}")

    split = router.split_columns(raw.columns)
    keep_cols = list(REQUIRED_COLS) + list(split.hist)

    df = raw.loc[:, keep_cols].copy()
    return df


def x_build_df__mutmut_3(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """NeuralForecast.fit 用の df を生成します。

    仕様（最小）：
      - 必須列: unique_id, ds, y
      - hist_...: 学習 df に残す
      - futr_/stat_...: 学習 df から除外（別途 futr_df / static_df へ）
    """

    missing = [c for c in REQUIRED_COLS if c not in raw.columns]
    if missing:
        raise DataError(None)

    split = router.split_columns(raw.columns)
    keep_cols = list(REQUIRED_COLS) + list(split.hist)

    df = raw.loc[:, keep_cols].copy()
    return df


def x_build_df__mutmut_4(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """NeuralForecast.fit 用の df を生成します。

    仕様（最小）：
      - 必須列: unique_id, ds, y
      - hist_...: 学習 df に残す
      - futr_/stat_...: 学習 df から除外（別途 futr_df / static_df へ）
    """

    missing = [c for c in REQUIRED_COLS if c not in raw.columns]
    if missing:
        raise DataError(f"raw に必須列がありません: {missing}")

    split = None
    keep_cols = list(REQUIRED_COLS) + list(split.hist)

    df = raw.loc[:, keep_cols].copy()
    return df


def x_build_df__mutmut_5(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """NeuralForecast.fit 用の df を生成します。

    仕様（最小）：
      - 必須列: unique_id, ds, y
      - hist_...: 学習 df に残す
      - futr_/stat_...: 学習 df から除外（別途 futr_df / static_df へ）
    """

    missing = [c for c in REQUIRED_COLS if c not in raw.columns]
    if missing:
        raise DataError(f"raw に必須列がありません: {missing}")

    split = router.split_columns(None)
    keep_cols = list(REQUIRED_COLS) + list(split.hist)

    df = raw.loc[:, keep_cols].copy()
    return df


def x_build_df__mutmut_6(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """NeuralForecast.fit 用の df を生成します。

    仕様（最小）：
      - 必須列: unique_id, ds, y
      - hist_...: 学習 df に残す
      - futr_/stat_...: 学習 df から除外（別途 futr_df / static_df へ）
    """

    missing = [c for c in REQUIRED_COLS if c not in raw.columns]
    if missing:
        raise DataError(f"raw に必須列がありません: {missing}")

    split = router.split_columns(raw.columns)
    keep_cols = None

    df = raw.loc[:, keep_cols].copy()
    return df


def x_build_df__mutmut_7(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """NeuralForecast.fit 用の df を生成します。

    仕様（最小）：
      - 必須列: unique_id, ds, y
      - hist_...: 学習 df に残す
      - futr_/stat_...: 学習 df から除外（別途 futr_df / static_df へ）
    """

    missing = [c for c in REQUIRED_COLS if c not in raw.columns]
    if missing:
        raise DataError(f"raw に必須列がありません: {missing}")

    split = router.split_columns(raw.columns)
    keep_cols = list(REQUIRED_COLS) - list(split.hist)

    df = raw.loc[:, keep_cols].copy()
    return df


def x_build_df__mutmut_8(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """NeuralForecast.fit 用の df を生成します。

    仕様（最小）：
      - 必須列: unique_id, ds, y
      - hist_...: 学習 df に残す
      - futr_/stat_...: 学習 df から除外（別途 futr_df / static_df へ）
    """

    missing = [c for c in REQUIRED_COLS if c not in raw.columns]
    if missing:
        raise DataError(f"raw に必須列がありません: {missing}")

    split = router.split_columns(raw.columns)
    keep_cols = list(None) + list(split.hist)

    df = raw.loc[:, keep_cols].copy()
    return df


def x_build_df__mutmut_9(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """NeuralForecast.fit 用の df を生成します。

    仕様（最小）：
      - 必須列: unique_id, ds, y
      - hist_...: 学習 df に残す
      - futr_/stat_...: 学習 df から除外（別途 futr_df / static_df へ）
    """

    missing = [c for c in REQUIRED_COLS if c not in raw.columns]
    if missing:
        raise DataError(f"raw に必須列がありません: {missing}")

    split = router.split_columns(raw.columns)
    keep_cols = list(REQUIRED_COLS) + list(None)

    df = raw.loc[:, keep_cols].copy()
    return df


def x_build_df__mutmut_10(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """NeuralForecast.fit 用の df を生成します。

    仕様（最小）：
      - 必須列: unique_id, ds, y
      - hist_...: 学習 df に残す
      - futr_/stat_...: 学習 df から除外（別途 futr_df / static_df へ）
    """

    missing = [c for c in REQUIRED_COLS if c not in raw.columns]
    if missing:
        raise DataError(f"raw に必須列がありません: {missing}")

    split = router.split_columns(raw.columns)
    keep_cols = list(REQUIRED_COLS) + list(split.hist)

    df = None
    return df

x_build_df__mutmut_mutants : ClassVar[MutantDict] = {
'x_build_df__mutmut_1': x_build_df__mutmut_1, 
    'x_build_df__mutmut_2': x_build_df__mutmut_2, 
    'x_build_df__mutmut_3': x_build_df__mutmut_3, 
    'x_build_df__mutmut_4': x_build_df__mutmut_4, 
    'x_build_df__mutmut_5': x_build_df__mutmut_5, 
    'x_build_df__mutmut_6': x_build_df__mutmut_6, 
    'x_build_df__mutmut_7': x_build_df__mutmut_7, 
    'x_build_df__mutmut_8': x_build_df__mutmut_8, 
    'x_build_df__mutmut_9': x_build_df__mutmut_9, 
    'x_build_df__mutmut_10': x_build_df__mutmut_10
}

def build_df(*args, **kwargs):
    result = _mutmut_trampoline(x_build_df__mutmut_orig, x_build_df__mutmut_mutants, args, kwargs)
    return result 

build_df.__signature__ = _mutmut_signature(x_build_df__mutmut_orig)
x_build_df__mutmut_orig.__name__ = 'x_build_df'
