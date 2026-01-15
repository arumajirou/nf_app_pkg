from __future__ import annotations

import pandas as pd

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


def x_build_static_df__mutmut_orig(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """static_df（静的特徴）を生成します。

    - stat_... を unique_id ごとに1行へ集約（まずは先頭を採用）
    - stat_ が無い場合は空 DataFrame を返す（NeuralForecast に渡さない）
    """

    if "unique_id" not in raw.columns:
        raise ValueError("raw に unique_id が必要です")

    split = router.split_columns(raw.columns)
    if len(split.stat) == 0:
        return pd.DataFrame()

    cols = ["unique_id"] + list(split.stat)
    static_df = raw.loc[:, cols].copy()
    static_df = static_df.groupby("unique_id", as_index=False).first()
    return static_df


def x_build_static_df__mutmut_1(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """static_df（静的特徴）を生成します。

    - stat_... を unique_id ごとに1行へ集約（まずは先頭を採用）
    - stat_ が無い場合は空 DataFrame を返す（NeuralForecast に渡さない）
    """

    if "XXunique_idXX" not in raw.columns:
        raise ValueError("raw に unique_id が必要です")

    split = router.split_columns(raw.columns)
    if len(split.stat) == 0:
        return pd.DataFrame()

    cols = ["unique_id"] + list(split.stat)
    static_df = raw.loc[:, cols].copy()
    static_df = static_df.groupby("unique_id", as_index=False).first()
    return static_df


def x_build_static_df__mutmut_2(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """static_df（静的特徴）を生成します。

    - stat_... を unique_id ごとに1行へ集約（まずは先頭を採用）
    - stat_ が無い場合は空 DataFrame を返す（NeuralForecast に渡さない）
    """

    if "UNIQUE_ID" not in raw.columns:
        raise ValueError("raw に unique_id が必要です")

    split = router.split_columns(raw.columns)
    if len(split.stat) == 0:
        return pd.DataFrame()

    cols = ["unique_id"] + list(split.stat)
    static_df = raw.loc[:, cols].copy()
    static_df = static_df.groupby("unique_id", as_index=False).first()
    return static_df


def x_build_static_df__mutmut_3(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """static_df（静的特徴）を生成します。

    - stat_... を unique_id ごとに1行へ集約（まずは先頭を採用）
    - stat_ が無い場合は空 DataFrame を返す（NeuralForecast に渡さない）
    """

    if "unique_id" in raw.columns:
        raise ValueError("raw に unique_id が必要です")

    split = router.split_columns(raw.columns)
    if len(split.stat) == 0:
        return pd.DataFrame()

    cols = ["unique_id"] + list(split.stat)
    static_df = raw.loc[:, cols].copy()
    static_df = static_df.groupby("unique_id", as_index=False).first()
    return static_df


def x_build_static_df__mutmut_4(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """static_df（静的特徴）を生成します。

    - stat_... を unique_id ごとに1行へ集約（まずは先頭を採用）
    - stat_ が無い場合は空 DataFrame を返す（NeuralForecast に渡さない）
    """

    if "unique_id" not in raw.columns:
        raise ValueError(None)

    split = router.split_columns(raw.columns)
    if len(split.stat) == 0:
        return pd.DataFrame()

    cols = ["unique_id"] + list(split.stat)
    static_df = raw.loc[:, cols].copy()
    static_df = static_df.groupby("unique_id", as_index=False).first()
    return static_df


def x_build_static_df__mutmut_5(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """static_df（静的特徴）を生成します。

    - stat_... を unique_id ごとに1行へ集約（まずは先頭を採用）
    - stat_ が無い場合は空 DataFrame を返す（NeuralForecast に渡さない）
    """

    if "unique_id" not in raw.columns:
        raise ValueError("XXraw に unique_id が必要ですXX")

    split = router.split_columns(raw.columns)
    if len(split.stat) == 0:
        return pd.DataFrame()

    cols = ["unique_id"] + list(split.stat)
    static_df = raw.loc[:, cols].copy()
    static_df = static_df.groupby("unique_id", as_index=False).first()
    return static_df


def x_build_static_df__mutmut_6(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """static_df（静的特徴）を生成します。

    - stat_... を unique_id ごとに1行へ集約（まずは先頭を採用）
    - stat_ が無い場合は空 DataFrame を返す（NeuralForecast に渡さない）
    """

    if "unique_id" not in raw.columns:
        raise ValueError("RAW に UNIQUE_ID が必要です")

    split = router.split_columns(raw.columns)
    if len(split.stat) == 0:
        return pd.DataFrame()

    cols = ["unique_id"] + list(split.stat)
    static_df = raw.loc[:, cols].copy()
    static_df = static_df.groupby("unique_id", as_index=False).first()
    return static_df


def x_build_static_df__mutmut_7(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """static_df（静的特徴）を生成します。

    - stat_... を unique_id ごとに1行へ集約（まずは先頭を採用）
    - stat_ が無い場合は空 DataFrame を返す（NeuralForecast に渡さない）
    """

    if "unique_id" not in raw.columns:
        raise ValueError("raw に unique_id が必要です")

    split = None
    if len(split.stat) == 0:
        return pd.DataFrame()

    cols = ["unique_id"] + list(split.stat)
    static_df = raw.loc[:, cols].copy()
    static_df = static_df.groupby("unique_id", as_index=False).first()
    return static_df


def x_build_static_df__mutmut_8(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """static_df（静的特徴）を生成します。

    - stat_... を unique_id ごとに1行へ集約（まずは先頭を採用）
    - stat_ が無い場合は空 DataFrame を返す（NeuralForecast に渡さない）
    """

    if "unique_id" not in raw.columns:
        raise ValueError("raw に unique_id が必要です")

    split = router.split_columns(None)
    if len(split.stat) == 0:
        return pd.DataFrame()

    cols = ["unique_id"] + list(split.stat)
    static_df = raw.loc[:, cols].copy()
    static_df = static_df.groupby("unique_id", as_index=False).first()
    return static_df


def x_build_static_df__mutmut_9(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """static_df（静的特徴）を生成します。

    - stat_... を unique_id ごとに1行へ集約（まずは先頭を採用）
    - stat_ が無い場合は空 DataFrame を返す（NeuralForecast に渡さない）
    """

    if "unique_id" not in raw.columns:
        raise ValueError("raw に unique_id が必要です")

    split = router.split_columns(raw.columns)
    if len(split.stat) != 0:
        return pd.DataFrame()

    cols = ["unique_id"] + list(split.stat)
    static_df = raw.loc[:, cols].copy()
    static_df = static_df.groupby("unique_id", as_index=False).first()
    return static_df


def x_build_static_df__mutmut_10(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """static_df（静的特徴）を生成します。

    - stat_... を unique_id ごとに1行へ集約（まずは先頭を採用）
    - stat_ が無い場合は空 DataFrame を返す（NeuralForecast に渡さない）
    """

    if "unique_id" not in raw.columns:
        raise ValueError("raw に unique_id が必要です")

    split = router.split_columns(raw.columns)
    if len(split.stat) == 1:
        return pd.DataFrame()

    cols = ["unique_id"] + list(split.stat)
    static_df = raw.loc[:, cols].copy()
    static_df = static_df.groupby("unique_id", as_index=False).first()
    return static_df


def x_build_static_df__mutmut_11(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """static_df（静的特徴）を生成します。

    - stat_... を unique_id ごとに1行へ集約（まずは先頭を採用）
    - stat_ が無い場合は空 DataFrame を返す（NeuralForecast に渡さない）
    """

    if "unique_id" not in raw.columns:
        raise ValueError("raw に unique_id が必要です")

    split = router.split_columns(raw.columns)
    if len(split.stat) == 0:
        return pd.DataFrame()

    cols = None
    static_df = raw.loc[:, cols].copy()
    static_df = static_df.groupby("unique_id", as_index=False).first()
    return static_df


def x_build_static_df__mutmut_12(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """static_df（静的特徴）を生成します。

    - stat_... を unique_id ごとに1行へ集約（まずは先頭を採用）
    - stat_ が無い場合は空 DataFrame を返す（NeuralForecast に渡さない）
    """

    if "unique_id" not in raw.columns:
        raise ValueError("raw に unique_id が必要です")

    split = router.split_columns(raw.columns)
    if len(split.stat) == 0:
        return pd.DataFrame()

    cols = ["unique_id"] - list(split.stat)
    static_df = raw.loc[:, cols].copy()
    static_df = static_df.groupby("unique_id", as_index=False).first()
    return static_df


def x_build_static_df__mutmut_13(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """static_df（静的特徴）を生成します。

    - stat_... を unique_id ごとに1行へ集約（まずは先頭を採用）
    - stat_ が無い場合は空 DataFrame を返す（NeuralForecast に渡さない）
    """

    if "unique_id" not in raw.columns:
        raise ValueError("raw に unique_id が必要です")

    split = router.split_columns(raw.columns)
    if len(split.stat) == 0:
        return pd.DataFrame()

    cols = ["XXunique_idXX"] + list(split.stat)
    static_df = raw.loc[:, cols].copy()
    static_df = static_df.groupby("unique_id", as_index=False).first()
    return static_df


def x_build_static_df__mutmut_14(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """static_df（静的特徴）を生成します。

    - stat_... を unique_id ごとに1行へ集約（まずは先頭を採用）
    - stat_ が無い場合は空 DataFrame を返す（NeuralForecast に渡さない）
    """

    if "unique_id" not in raw.columns:
        raise ValueError("raw に unique_id が必要です")

    split = router.split_columns(raw.columns)
    if len(split.stat) == 0:
        return pd.DataFrame()

    cols = ["UNIQUE_ID"] + list(split.stat)
    static_df = raw.loc[:, cols].copy()
    static_df = static_df.groupby("unique_id", as_index=False).first()
    return static_df


def x_build_static_df__mutmut_15(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """static_df（静的特徴）を生成します。

    - stat_... を unique_id ごとに1行へ集約（まずは先頭を採用）
    - stat_ が無い場合は空 DataFrame を返す（NeuralForecast に渡さない）
    """

    if "unique_id" not in raw.columns:
        raise ValueError("raw に unique_id が必要です")

    split = router.split_columns(raw.columns)
    if len(split.stat) == 0:
        return pd.DataFrame()

    cols = ["unique_id"] + list(None)
    static_df = raw.loc[:, cols].copy()
    static_df = static_df.groupby("unique_id", as_index=False).first()
    return static_df


def x_build_static_df__mutmut_16(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """static_df（静的特徴）を生成します。

    - stat_... を unique_id ごとに1行へ集約（まずは先頭を採用）
    - stat_ が無い場合は空 DataFrame を返す（NeuralForecast に渡さない）
    """

    if "unique_id" not in raw.columns:
        raise ValueError("raw に unique_id が必要です")

    split = router.split_columns(raw.columns)
    if len(split.stat) == 0:
        return pd.DataFrame()

    cols = ["unique_id"] + list(split.stat)
    static_df = None
    static_df = static_df.groupby("unique_id", as_index=False).first()
    return static_df


def x_build_static_df__mutmut_17(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """static_df（静的特徴）を生成します。

    - stat_... を unique_id ごとに1行へ集約（まずは先頭を採用）
    - stat_ が無い場合は空 DataFrame を返す（NeuralForecast に渡さない）
    """

    if "unique_id" not in raw.columns:
        raise ValueError("raw に unique_id が必要です")

    split = router.split_columns(raw.columns)
    if len(split.stat) == 0:
        return pd.DataFrame()

    cols = ["unique_id"] + list(split.stat)
    static_df = raw.loc[:, cols].copy()
    static_df = None
    return static_df


def x_build_static_df__mutmut_18(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """static_df（静的特徴）を生成します。

    - stat_... を unique_id ごとに1行へ集約（まずは先頭を採用）
    - stat_ が無い場合は空 DataFrame を返す（NeuralForecast に渡さない）
    """

    if "unique_id" not in raw.columns:
        raise ValueError("raw に unique_id が必要です")

    split = router.split_columns(raw.columns)
    if len(split.stat) == 0:
        return pd.DataFrame()

    cols = ["unique_id"] + list(split.stat)
    static_df = raw.loc[:, cols].copy()
    static_df = static_df.groupby(None, as_index=False).first()
    return static_df


def x_build_static_df__mutmut_19(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """static_df（静的特徴）を生成します。

    - stat_... を unique_id ごとに1行へ集約（まずは先頭を採用）
    - stat_ が無い場合は空 DataFrame を返す（NeuralForecast に渡さない）
    """

    if "unique_id" not in raw.columns:
        raise ValueError("raw に unique_id が必要です")

    split = router.split_columns(raw.columns)
    if len(split.stat) == 0:
        return pd.DataFrame()

    cols = ["unique_id"] + list(split.stat)
    static_df = raw.loc[:, cols].copy()
    static_df = static_df.groupby("unique_id", as_index=None).first()
    return static_df


def x_build_static_df__mutmut_20(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """static_df（静的特徴）を生成します。

    - stat_... を unique_id ごとに1行へ集約（まずは先頭を採用）
    - stat_ が無い場合は空 DataFrame を返す（NeuralForecast に渡さない）
    """

    if "unique_id" not in raw.columns:
        raise ValueError("raw に unique_id が必要です")

    split = router.split_columns(raw.columns)
    if len(split.stat) == 0:
        return pd.DataFrame()

    cols = ["unique_id"] + list(split.stat)
    static_df = raw.loc[:, cols].copy()
    static_df = static_df.groupby(as_index=False).first()
    return static_df


def x_build_static_df__mutmut_21(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """static_df（静的特徴）を生成します。

    - stat_... を unique_id ごとに1行へ集約（まずは先頭を採用）
    - stat_ が無い場合は空 DataFrame を返す（NeuralForecast に渡さない）
    """

    if "unique_id" not in raw.columns:
        raise ValueError("raw に unique_id が必要です")

    split = router.split_columns(raw.columns)
    if len(split.stat) == 0:
        return pd.DataFrame()

    cols = ["unique_id"] + list(split.stat)
    static_df = raw.loc[:, cols].copy()
    static_df = static_df.groupby("unique_id", ).first()
    return static_df


def x_build_static_df__mutmut_22(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """static_df（静的特徴）を生成します。

    - stat_... を unique_id ごとに1行へ集約（まずは先頭を採用）
    - stat_ が無い場合は空 DataFrame を返す（NeuralForecast に渡さない）
    """

    if "unique_id" not in raw.columns:
        raise ValueError("raw に unique_id が必要です")

    split = router.split_columns(raw.columns)
    if len(split.stat) == 0:
        return pd.DataFrame()

    cols = ["unique_id"] + list(split.stat)
    static_df = raw.loc[:, cols].copy()
    static_df = static_df.groupby("XXunique_idXX", as_index=False).first()
    return static_df


def x_build_static_df__mutmut_23(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """static_df（静的特徴）を生成します。

    - stat_... を unique_id ごとに1行へ集約（まずは先頭を採用）
    - stat_ が無い場合は空 DataFrame を返す（NeuralForecast に渡さない）
    """

    if "unique_id" not in raw.columns:
        raise ValueError("raw に unique_id が必要です")

    split = router.split_columns(raw.columns)
    if len(split.stat) == 0:
        return pd.DataFrame()

    cols = ["unique_id"] + list(split.stat)
    static_df = raw.loc[:, cols].copy()
    static_df = static_df.groupby("UNIQUE_ID", as_index=False).first()
    return static_df


def x_build_static_df__mutmut_24(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """static_df（静的特徴）を生成します。

    - stat_... を unique_id ごとに1行へ集約（まずは先頭を採用）
    - stat_ が無い場合は空 DataFrame を返す（NeuralForecast に渡さない）
    """

    if "unique_id" not in raw.columns:
        raise ValueError("raw に unique_id が必要です")

    split = router.split_columns(raw.columns)
    if len(split.stat) == 0:
        return pd.DataFrame()

    cols = ["unique_id"] + list(split.stat)
    static_df = raw.loc[:, cols].copy()
    static_df = static_df.groupby("unique_id", as_index=True).first()
    return static_df

x_build_static_df__mutmut_mutants : ClassVar[MutantDict] = {
'x_build_static_df__mutmut_1': x_build_static_df__mutmut_1, 
    'x_build_static_df__mutmut_2': x_build_static_df__mutmut_2, 
    'x_build_static_df__mutmut_3': x_build_static_df__mutmut_3, 
    'x_build_static_df__mutmut_4': x_build_static_df__mutmut_4, 
    'x_build_static_df__mutmut_5': x_build_static_df__mutmut_5, 
    'x_build_static_df__mutmut_6': x_build_static_df__mutmut_6, 
    'x_build_static_df__mutmut_7': x_build_static_df__mutmut_7, 
    'x_build_static_df__mutmut_8': x_build_static_df__mutmut_8, 
    'x_build_static_df__mutmut_9': x_build_static_df__mutmut_9, 
    'x_build_static_df__mutmut_10': x_build_static_df__mutmut_10, 
    'x_build_static_df__mutmut_11': x_build_static_df__mutmut_11, 
    'x_build_static_df__mutmut_12': x_build_static_df__mutmut_12, 
    'x_build_static_df__mutmut_13': x_build_static_df__mutmut_13, 
    'x_build_static_df__mutmut_14': x_build_static_df__mutmut_14, 
    'x_build_static_df__mutmut_15': x_build_static_df__mutmut_15, 
    'x_build_static_df__mutmut_16': x_build_static_df__mutmut_16, 
    'x_build_static_df__mutmut_17': x_build_static_df__mutmut_17, 
    'x_build_static_df__mutmut_18': x_build_static_df__mutmut_18, 
    'x_build_static_df__mutmut_19': x_build_static_df__mutmut_19, 
    'x_build_static_df__mutmut_20': x_build_static_df__mutmut_20, 
    'x_build_static_df__mutmut_21': x_build_static_df__mutmut_21, 
    'x_build_static_df__mutmut_22': x_build_static_df__mutmut_22, 
    'x_build_static_df__mutmut_23': x_build_static_df__mutmut_23, 
    'x_build_static_df__mutmut_24': x_build_static_df__mutmut_24
}

def build_static_df(*args, **kwargs):
    result = _mutmut_trampoline(x_build_static_df__mutmut_orig, x_build_static_df__mutmut_mutants, args, kwargs)
    return result 

build_static_df.__signature__ = _mutmut_signature(x_build_static_df__mutmut_orig)
x_build_static_df__mutmut_orig.__name__ = 'x_build_static_df'
