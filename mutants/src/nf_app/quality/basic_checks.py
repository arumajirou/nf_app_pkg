from __future__ import annotations

import pandas as pd

from nf_app.errors import DataError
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


def x_basic_checks__mutmut_orig(df: pd.DataFrame) -> None:
    """最低限の品質チェック（quality gate）。

    - 必須列: unique_id, ds, y
    - (unique_id, ds) の重複なし
    - ds は unique_id ごとに昇順
    """

    for c in ("unique_id", "ds", "y"):
        if c not in df.columns:
            raise DataError(f"df に必須列がありません: {c}")

    dup = df.duplicated(subset=["unique_id", "ds"]).any()
    if dup:
        raise DataError("(unique_id, ds) が重複しています")

    # ds の単調増加をチェック（シリーズごと）
    for uid, g in df.groupby("unique_id"):
        if not g["ds"].is_monotonic_increasing:
            raise DataError(f"unique_id={uid} で ds が昇順ではありません")


def x_basic_checks__mutmut_1(df: pd.DataFrame) -> None:
    """最低限の品質チェック（quality gate）。

    - 必須列: unique_id, ds, y
    - (unique_id, ds) の重複なし
    - ds は unique_id ごとに昇順
    """

    for c in ("XXunique_idXX", "ds", "y"):
        if c not in df.columns:
            raise DataError(f"df に必須列がありません: {c}")

    dup = df.duplicated(subset=["unique_id", "ds"]).any()
    if dup:
        raise DataError("(unique_id, ds) が重複しています")

    # ds の単調増加をチェック（シリーズごと）
    for uid, g in df.groupby("unique_id"):
        if not g["ds"].is_monotonic_increasing:
            raise DataError(f"unique_id={uid} で ds が昇順ではありません")


def x_basic_checks__mutmut_2(df: pd.DataFrame) -> None:
    """最低限の品質チェック（quality gate）。

    - 必須列: unique_id, ds, y
    - (unique_id, ds) の重複なし
    - ds は unique_id ごとに昇順
    """

    for c in ("UNIQUE_ID", "ds", "y"):
        if c not in df.columns:
            raise DataError(f"df に必須列がありません: {c}")

    dup = df.duplicated(subset=["unique_id", "ds"]).any()
    if dup:
        raise DataError("(unique_id, ds) が重複しています")

    # ds の単調増加をチェック（シリーズごと）
    for uid, g in df.groupby("unique_id"):
        if not g["ds"].is_monotonic_increasing:
            raise DataError(f"unique_id={uid} で ds が昇順ではありません")


def x_basic_checks__mutmut_3(df: pd.DataFrame) -> None:
    """最低限の品質チェック（quality gate）。

    - 必須列: unique_id, ds, y
    - (unique_id, ds) の重複なし
    - ds は unique_id ごとに昇順
    """

    for c in ("unique_id", "XXdsXX", "y"):
        if c not in df.columns:
            raise DataError(f"df に必須列がありません: {c}")

    dup = df.duplicated(subset=["unique_id", "ds"]).any()
    if dup:
        raise DataError("(unique_id, ds) が重複しています")

    # ds の単調増加をチェック（シリーズごと）
    for uid, g in df.groupby("unique_id"):
        if not g["ds"].is_monotonic_increasing:
            raise DataError(f"unique_id={uid} で ds が昇順ではありません")


def x_basic_checks__mutmut_4(df: pd.DataFrame) -> None:
    """最低限の品質チェック（quality gate）。

    - 必須列: unique_id, ds, y
    - (unique_id, ds) の重複なし
    - ds は unique_id ごとに昇順
    """

    for c in ("unique_id", "DS", "y"):
        if c not in df.columns:
            raise DataError(f"df に必須列がありません: {c}")

    dup = df.duplicated(subset=["unique_id", "ds"]).any()
    if dup:
        raise DataError("(unique_id, ds) が重複しています")

    # ds の単調増加をチェック（シリーズごと）
    for uid, g in df.groupby("unique_id"):
        if not g["ds"].is_monotonic_increasing:
            raise DataError(f"unique_id={uid} で ds が昇順ではありません")


def x_basic_checks__mutmut_5(df: pd.DataFrame) -> None:
    """最低限の品質チェック（quality gate）。

    - 必須列: unique_id, ds, y
    - (unique_id, ds) の重複なし
    - ds は unique_id ごとに昇順
    """

    for c in ("unique_id", "ds", "XXyXX"):
        if c not in df.columns:
            raise DataError(f"df に必須列がありません: {c}")

    dup = df.duplicated(subset=["unique_id", "ds"]).any()
    if dup:
        raise DataError("(unique_id, ds) が重複しています")

    # ds の単調増加をチェック（シリーズごと）
    for uid, g in df.groupby("unique_id"):
        if not g["ds"].is_monotonic_increasing:
            raise DataError(f"unique_id={uid} で ds が昇順ではありません")


def x_basic_checks__mutmut_6(df: pd.DataFrame) -> None:
    """最低限の品質チェック（quality gate）。

    - 必須列: unique_id, ds, y
    - (unique_id, ds) の重複なし
    - ds は unique_id ごとに昇順
    """

    for c in ("unique_id", "ds", "Y"):
        if c not in df.columns:
            raise DataError(f"df に必須列がありません: {c}")

    dup = df.duplicated(subset=["unique_id", "ds"]).any()
    if dup:
        raise DataError("(unique_id, ds) が重複しています")

    # ds の単調増加をチェック（シリーズごと）
    for uid, g in df.groupby("unique_id"):
        if not g["ds"].is_monotonic_increasing:
            raise DataError(f"unique_id={uid} で ds が昇順ではありません")


def x_basic_checks__mutmut_7(df: pd.DataFrame) -> None:
    """最低限の品質チェック（quality gate）。

    - 必須列: unique_id, ds, y
    - (unique_id, ds) の重複なし
    - ds は unique_id ごとに昇順
    """

    for c in ("unique_id", "ds", "y"):
        if c in df.columns:
            raise DataError(f"df に必須列がありません: {c}")

    dup = df.duplicated(subset=["unique_id", "ds"]).any()
    if dup:
        raise DataError("(unique_id, ds) が重複しています")

    # ds の単調増加をチェック（シリーズごと）
    for uid, g in df.groupby("unique_id"):
        if not g["ds"].is_monotonic_increasing:
            raise DataError(f"unique_id={uid} で ds が昇順ではありません")


def x_basic_checks__mutmut_8(df: pd.DataFrame) -> None:
    """最低限の品質チェック（quality gate）。

    - 必須列: unique_id, ds, y
    - (unique_id, ds) の重複なし
    - ds は unique_id ごとに昇順
    """

    for c in ("unique_id", "ds", "y"):
        if c not in df.columns:
            raise DataError(None)

    dup = df.duplicated(subset=["unique_id", "ds"]).any()
    if dup:
        raise DataError("(unique_id, ds) が重複しています")

    # ds の単調増加をチェック（シリーズごと）
    for uid, g in df.groupby("unique_id"):
        if not g["ds"].is_monotonic_increasing:
            raise DataError(f"unique_id={uid} で ds が昇順ではありません")


def x_basic_checks__mutmut_9(df: pd.DataFrame) -> None:
    """最低限の品質チェック（quality gate）。

    - 必須列: unique_id, ds, y
    - (unique_id, ds) の重複なし
    - ds は unique_id ごとに昇順
    """

    for c in ("unique_id", "ds", "y"):
        if c not in df.columns:
            raise DataError(f"df に必須列がありません: {c}")

    dup = None
    if dup:
        raise DataError("(unique_id, ds) が重複しています")

    # ds の単調増加をチェック（シリーズごと）
    for uid, g in df.groupby("unique_id"):
        if not g["ds"].is_monotonic_increasing:
            raise DataError(f"unique_id={uid} で ds が昇順ではありません")


def x_basic_checks__mutmut_10(df: pd.DataFrame) -> None:
    """最低限の品質チェック（quality gate）。

    - 必須列: unique_id, ds, y
    - (unique_id, ds) の重複なし
    - ds は unique_id ごとに昇順
    """

    for c in ("unique_id", "ds", "y"):
        if c not in df.columns:
            raise DataError(f"df に必須列がありません: {c}")

    dup = df.duplicated(subset=None).any()
    if dup:
        raise DataError("(unique_id, ds) が重複しています")

    # ds の単調増加をチェック（シリーズごと）
    for uid, g in df.groupby("unique_id"):
        if not g["ds"].is_monotonic_increasing:
            raise DataError(f"unique_id={uid} で ds が昇順ではありません")


def x_basic_checks__mutmut_11(df: pd.DataFrame) -> None:
    """最低限の品質チェック（quality gate）。

    - 必須列: unique_id, ds, y
    - (unique_id, ds) の重複なし
    - ds は unique_id ごとに昇順
    """

    for c in ("unique_id", "ds", "y"):
        if c not in df.columns:
            raise DataError(f"df に必須列がありません: {c}")

    dup = df.duplicated(subset=["XXunique_idXX", "ds"]).any()
    if dup:
        raise DataError("(unique_id, ds) が重複しています")

    # ds の単調増加をチェック（シリーズごと）
    for uid, g in df.groupby("unique_id"):
        if not g["ds"].is_monotonic_increasing:
            raise DataError(f"unique_id={uid} で ds が昇順ではありません")


def x_basic_checks__mutmut_12(df: pd.DataFrame) -> None:
    """最低限の品質チェック（quality gate）。

    - 必須列: unique_id, ds, y
    - (unique_id, ds) の重複なし
    - ds は unique_id ごとに昇順
    """

    for c in ("unique_id", "ds", "y"):
        if c not in df.columns:
            raise DataError(f"df に必須列がありません: {c}")

    dup = df.duplicated(subset=["UNIQUE_ID", "ds"]).any()
    if dup:
        raise DataError("(unique_id, ds) が重複しています")

    # ds の単調増加をチェック（シリーズごと）
    for uid, g in df.groupby("unique_id"):
        if not g["ds"].is_monotonic_increasing:
            raise DataError(f"unique_id={uid} で ds が昇順ではありません")


def x_basic_checks__mutmut_13(df: pd.DataFrame) -> None:
    """最低限の品質チェック（quality gate）。

    - 必須列: unique_id, ds, y
    - (unique_id, ds) の重複なし
    - ds は unique_id ごとに昇順
    """

    for c in ("unique_id", "ds", "y"):
        if c not in df.columns:
            raise DataError(f"df に必須列がありません: {c}")

    dup = df.duplicated(subset=["unique_id", "XXdsXX"]).any()
    if dup:
        raise DataError("(unique_id, ds) が重複しています")

    # ds の単調増加をチェック（シリーズごと）
    for uid, g in df.groupby("unique_id"):
        if not g["ds"].is_monotonic_increasing:
            raise DataError(f"unique_id={uid} で ds が昇順ではありません")


def x_basic_checks__mutmut_14(df: pd.DataFrame) -> None:
    """最低限の品質チェック（quality gate）。

    - 必須列: unique_id, ds, y
    - (unique_id, ds) の重複なし
    - ds は unique_id ごとに昇順
    """

    for c in ("unique_id", "ds", "y"):
        if c not in df.columns:
            raise DataError(f"df に必須列がありません: {c}")

    dup = df.duplicated(subset=["unique_id", "DS"]).any()
    if dup:
        raise DataError("(unique_id, ds) が重複しています")

    # ds の単調増加をチェック（シリーズごと）
    for uid, g in df.groupby("unique_id"):
        if not g["ds"].is_monotonic_increasing:
            raise DataError(f"unique_id={uid} で ds が昇順ではありません")


def x_basic_checks__mutmut_15(df: pd.DataFrame) -> None:
    """最低限の品質チェック（quality gate）。

    - 必須列: unique_id, ds, y
    - (unique_id, ds) の重複なし
    - ds は unique_id ごとに昇順
    """

    for c in ("unique_id", "ds", "y"):
        if c not in df.columns:
            raise DataError(f"df に必須列がありません: {c}")

    dup = df.duplicated(subset=["unique_id", "ds"]).any()
    if dup:
        raise DataError(None)

    # ds の単調増加をチェック（シリーズごと）
    for uid, g in df.groupby("unique_id"):
        if not g["ds"].is_monotonic_increasing:
            raise DataError(f"unique_id={uid} で ds が昇順ではありません")


def x_basic_checks__mutmut_16(df: pd.DataFrame) -> None:
    """最低限の品質チェック（quality gate）。

    - 必須列: unique_id, ds, y
    - (unique_id, ds) の重複なし
    - ds は unique_id ごとに昇順
    """

    for c in ("unique_id", "ds", "y"):
        if c not in df.columns:
            raise DataError(f"df に必須列がありません: {c}")

    dup = df.duplicated(subset=["unique_id", "ds"]).any()
    if dup:
        raise DataError("XX(unique_id, ds) が重複していますXX")

    # ds の単調増加をチェック（シリーズごと）
    for uid, g in df.groupby("unique_id"):
        if not g["ds"].is_monotonic_increasing:
            raise DataError(f"unique_id={uid} で ds が昇順ではありません")


def x_basic_checks__mutmut_17(df: pd.DataFrame) -> None:
    """最低限の品質チェック（quality gate）。

    - 必須列: unique_id, ds, y
    - (unique_id, ds) の重複なし
    - ds は unique_id ごとに昇順
    """

    for c in ("unique_id", "ds", "y"):
        if c not in df.columns:
            raise DataError(f"df に必須列がありません: {c}")

    dup = df.duplicated(subset=["unique_id", "ds"]).any()
    if dup:
        raise DataError("(UNIQUE_ID, DS) が重複しています")

    # ds の単調増加をチェック（シリーズごと）
    for uid, g in df.groupby("unique_id"):
        if not g["ds"].is_monotonic_increasing:
            raise DataError(f"unique_id={uid} で ds が昇順ではありません")


def x_basic_checks__mutmut_18(df: pd.DataFrame) -> None:
    """最低限の品質チェック（quality gate）。

    - 必須列: unique_id, ds, y
    - (unique_id, ds) の重複なし
    - ds は unique_id ごとに昇順
    """

    for c in ("unique_id", "ds", "y"):
        if c not in df.columns:
            raise DataError(f"df に必須列がありません: {c}")

    dup = df.duplicated(subset=["unique_id", "ds"]).any()
    if dup:
        raise DataError("(unique_id, ds) が重複しています")

    # ds の単調増加をチェック（シリーズごと）
    for uid, g in df.groupby(None):
        if not g["ds"].is_monotonic_increasing:
            raise DataError(f"unique_id={uid} で ds が昇順ではありません")


def x_basic_checks__mutmut_19(df: pd.DataFrame) -> None:
    """最低限の品質チェック（quality gate）。

    - 必須列: unique_id, ds, y
    - (unique_id, ds) の重複なし
    - ds は unique_id ごとに昇順
    """

    for c in ("unique_id", "ds", "y"):
        if c not in df.columns:
            raise DataError(f"df に必須列がありません: {c}")

    dup = df.duplicated(subset=["unique_id", "ds"]).any()
    if dup:
        raise DataError("(unique_id, ds) が重複しています")

    # ds の単調増加をチェック（シリーズごと）
    for uid, g in df.groupby("XXunique_idXX"):
        if not g["ds"].is_monotonic_increasing:
            raise DataError(f"unique_id={uid} で ds が昇順ではありません")


def x_basic_checks__mutmut_20(df: pd.DataFrame) -> None:
    """最低限の品質チェック（quality gate）。

    - 必須列: unique_id, ds, y
    - (unique_id, ds) の重複なし
    - ds は unique_id ごとに昇順
    """

    for c in ("unique_id", "ds", "y"):
        if c not in df.columns:
            raise DataError(f"df に必須列がありません: {c}")

    dup = df.duplicated(subset=["unique_id", "ds"]).any()
    if dup:
        raise DataError("(unique_id, ds) が重複しています")

    # ds の単調増加をチェック（シリーズごと）
    for uid, g in df.groupby("UNIQUE_ID"):
        if not g["ds"].is_monotonic_increasing:
            raise DataError(f"unique_id={uid} で ds が昇順ではありません")


def x_basic_checks__mutmut_21(df: pd.DataFrame) -> None:
    """最低限の品質チェック（quality gate）。

    - 必須列: unique_id, ds, y
    - (unique_id, ds) の重複なし
    - ds は unique_id ごとに昇順
    """

    for c in ("unique_id", "ds", "y"):
        if c not in df.columns:
            raise DataError(f"df に必須列がありません: {c}")

    dup = df.duplicated(subset=["unique_id", "ds"]).any()
    if dup:
        raise DataError("(unique_id, ds) が重複しています")

    # ds の単調増加をチェック（シリーズごと）
    for uid, g in df.groupby("unique_id"):
        if g["ds"].is_monotonic_increasing:
            raise DataError(f"unique_id={uid} で ds が昇順ではありません")


def x_basic_checks__mutmut_22(df: pd.DataFrame) -> None:
    """最低限の品質チェック（quality gate）。

    - 必須列: unique_id, ds, y
    - (unique_id, ds) の重複なし
    - ds は unique_id ごとに昇順
    """

    for c in ("unique_id", "ds", "y"):
        if c not in df.columns:
            raise DataError(f"df に必須列がありません: {c}")

    dup = df.duplicated(subset=["unique_id", "ds"]).any()
    if dup:
        raise DataError("(unique_id, ds) が重複しています")

    # ds の単調増加をチェック（シリーズごと）
    for uid, g in df.groupby("unique_id"):
        if not g["XXdsXX"].is_monotonic_increasing:
            raise DataError(f"unique_id={uid} で ds が昇順ではありません")


def x_basic_checks__mutmut_23(df: pd.DataFrame) -> None:
    """最低限の品質チェック（quality gate）。

    - 必須列: unique_id, ds, y
    - (unique_id, ds) の重複なし
    - ds は unique_id ごとに昇順
    """

    for c in ("unique_id", "ds", "y"):
        if c not in df.columns:
            raise DataError(f"df に必須列がありません: {c}")

    dup = df.duplicated(subset=["unique_id", "ds"]).any()
    if dup:
        raise DataError("(unique_id, ds) が重複しています")

    # ds の単調増加をチェック（シリーズごと）
    for uid, g in df.groupby("unique_id"):
        if not g["DS"].is_monotonic_increasing:
            raise DataError(f"unique_id={uid} で ds が昇順ではありません")


def x_basic_checks__mutmut_24(df: pd.DataFrame) -> None:
    """最低限の品質チェック（quality gate）。

    - 必須列: unique_id, ds, y
    - (unique_id, ds) の重複なし
    - ds は unique_id ごとに昇順
    """

    for c in ("unique_id", "ds", "y"):
        if c not in df.columns:
            raise DataError(f"df に必須列がありません: {c}")

    dup = df.duplicated(subset=["unique_id", "ds"]).any()
    if dup:
        raise DataError("(unique_id, ds) が重複しています")

    # ds の単調増加をチェック（シリーズごと）
    for uid, g in df.groupby("unique_id"):
        if not g["ds"].is_monotonic_increasing:
            raise DataError(None)

x_basic_checks__mutmut_mutants : ClassVar[MutantDict] = {
'x_basic_checks__mutmut_1': x_basic_checks__mutmut_1, 
    'x_basic_checks__mutmut_2': x_basic_checks__mutmut_2, 
    'x_basic_checks__mutmut_3': x_basic_checks__mutmut_3, 
    'x_basic_checks__mutmut_4': x_basic_checks__mutmut_4, 
    'x_basic_checks__mutmut_5': x_basic_checks__mutmut_5, 
    'x_basic_checks__mutmut_6': x_basic_checks__mutmut_6, 
    'x_basic_checks__mutmut_7': x_basic_checks__mutmut_7, 
    'x_basic_checks__mutmut_8': x_basic_checks__mutmut_8, 
    'x_basic_checks__mutmut_9': x_basic_checks__mutmut_9, 
    'x_basic_checks__mutmut_10': x_basic_checks__mutmut_10, 
    'x_basic_checks__mutmut_11': x_basic_checks__mutmut_11, 
    'x_basic_checks__mutmut_12': x_basic_checks__mutmut_12, 
    'x_basic_checks__mutmut_13': x_basic_checks__mutmut_13, 
    'x_basic_checks__mutmut_14': x_basic_checks__mutmut_14, 
    'x_basic_checks__mutmut_15': x_basic_checks__mutmut_15, 
    'x_basic_checks__mutmut_16': x_basic_checks__mutmut_16, 
    'x_basic_checks__mutmut_17': x_basic_checks__mutmut_17, 
    'x_basic_checks__mutmut_18': x_basic_checks__mutmut_18, 
    'x_basic_checks__mutmut_19': x_basic_checks__mutmut_19, 
    'x_basic_checks__mutmut_20': x_basic_checks__mutmut_20, 
    'x_basic_checks__mutmut_21': x_basic_checks__mutmut_21, 
    'x_basic_checks__mutmut_22': x_basic_checks__mutmut_22, 
    'x_basic_checks__mutmut_23': x_basic_checks__mutmut_23, 
    'x_basic_checks__mutmut_24': x_basic_checks__mutmut_24
}

def basic_checks(*args, **kwargs):
    result = _mutmut_trampoline(x_basic_checks__mutmut_orig, x_basic_checks__mutmut_mutants, args, kwargs)
    return result 

basic_checks.__signature__ = _mutmut_signature(x_basic_checks__mutmut_orig)
x_basic_checks__mutmut_orig.__name__ = 'x_basic_checks'
