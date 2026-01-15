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


def x_coerce_dtypes__mutmut_orig(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], errors="raise")

    if "y" in out.columns:
        out["y"] = pd.to_numeric(out["y"], errors="raise").astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_1(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = None

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], errors="raise")

    if "y" in out.columns:
        out["y"] = pd.to_numeric(out["y"], errors="raise").astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_2(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "XXdsXX" in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], errors="raise")

    if "y" in out.columns:
        out["y"] = pd.to_numeric(out["y"], errors="raise").astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_3(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "DS" in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], errors="raise")

    if "y" in out.columns:
        out["y"] = pd.to_numeric(out["y"], errors="raise").astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_4(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" not in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], errors="raise")

    if "y" in out.columns:
        out["y"] = pd.to_numeric(out["y"], errors="raise").astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_5(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = None

    if "y" in out.columns:
        out["y"] = pd.to_numeric(out["y"], errors="raise").astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_6(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["XXdsXX"] = pd.to_datetime(out["ds"], errors="raise")

    if "y" in out.columns:
        out["y"] = pd.to_numeric(out["y"], errors="raise").astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_7(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["DS"] = pd.to_datetime(out["ds"], errors="raise")

    if "y" in out.columns:
        out["y"] = pd.to_numeric(out["y"], errors="raise").astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_8(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(None, errors="raise")

    if "y" in out.columns:
        out["y"] = pd.to_numeric(out["y"], errors="raise").astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_9(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], errors=None)

    if "y" in out.columns:
        out["y"] = pd.to_numeric(out["y"], errors="raise").astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_10(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(errors="raise")

    if "y" in out.columns:
        out["y"] = pd.to_numeric(out["y"], errors="raise").astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_11(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], )

    if "y" in out.columns:
        out["y"] = pd.to_numeric(out["y"], errors="raise").astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_12(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(out["XXdsXX"], errors="raise")

    if "y" in out.columns:
        out["y"] = pd.to_numeric(out["y"], errors="raise").astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_13(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(out["DS"], errors="raise")

    if "y" in out.columns:
        out["y"] = pd.to_numeric(out["y"], errors="raise").astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_14(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], errors="XXraiseXX")

    if "y" in out.columns:
        out["y"] = pd.to_numeric(out["y"], errors="raise").astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_15(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], errors="RAISE")

    if "y" in out.columns:
        out["y"] = pd.to_numeric(out["y"], errors="raise").astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_16(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], errors="raise")

    if "XXyXX" in out.columns:
        out["y"] = pd.to_numeric(out["y"], errors="raise").astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_17(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], errors="raise")

    if "Y" in out.columns:
        out["y"] = pd.to_numeric(out["y"], errors="raise").astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_18(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], errors="raise")

    if "y" not in out.columns:
        out["y"] = pd.to_numeric(out["y"], errors="raise").astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_19(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], errors="raise")

    if "y" in out.columns:
        out["y"] = None

    if "unique_id" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_20(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], errors="raise")

    if "y" in out.columns:
        out["XXyXX"] = pd.to_numeric(out["y"], errors="raise").astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_21(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], errors="raise")

    if "y" in out.columns:
        out["Y"] = pd.to_numeric(out["y"], errors="raise").astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_22(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], errors="raise")

    if "y" in out.columns:
        out["y"] = pd.to_numeric(out["y"], errors="raise").astype(None)

    if "unique_id" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_23(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], errors="raise")

    if "y" in out.columns:
        out["y"] = pd.to_numeric(None, errors="raise").astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_24(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], errors="raise")

    if "y" in out.columns:
        out["y"] = pd.to_numeric(out["y"], errors=None).astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_25(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], errors="raise")

    if "y" in out.columns:
        out["y"] = pd.to_numeric(errors="raise").astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_26(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], errors="raise")

    if "y" in out.columns:
        out["y"] = pd.to_numeric(out["y"], ).astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_27(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], errors="raise")

    if "y" in out.columns:
        out["y"] = pd.to_numeric(out["XXyXX"], errors="raise").astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_28(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], errors="raise")

    if "y" in out.columns:
        out["y"] = pd.to_numeric(out["Y"], errors="raise").astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_29(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], errors="raise")

    if "y" in out.columns:
        out["y"] = pd.to_numeric(out["y"], errors="XXraiseXX").astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_30(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], errors="raise")

    if "y" in out.columns:
        out["y"] = pd.to_numeric(out["y"], errors="RAISE").astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_31(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], errors="raise")

    if "y" in out.columns:
        out["y"] = pd.to_numeric(out["y"], errors="raise").astype(float)

    if "XXunique_idXX" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_32(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], errors="raise")

    if "y" in out.columns:
        out["y"] = pd.to_numeric(out["y"], errors="raise").astype(float)

    if "UNIQUE_ID" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_33(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], errors="raise")

    if "y" in out.columns:
        out["y"] = pd.to_numeric(out["y"], errors="raise").astype(float)

    if "unique_id" not in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_34(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], errors="raise")

    if "y" in out.columns:
        out["y"] = pd.to_numeric(out["y"], errors="raise").astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = None

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_35(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], errors="raise")

    if "y" in out.columns:
        out["y"] = pd.to_numeric(out["y"], errors="raise").astype(float)

    if "unique_id" in out.columns:
        out["XXunique_idXX"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_36(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], errors="raise")

    if "y" in out.columns:
        out["y"] = pd.to_numeric(out["y"], errors="raise").astype(float)

    if "unique_id" in out.columns:
        out["UNIQUE_ID"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_37(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], errors="raise")

    if "y" in out.columns:
        out["y"] = pd.to_numeric(out["y"], errors="raise").astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = out["unique_id"].astype(None)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_38(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], errors="raise")

    if "y" in out.columns:
        out["y"] = pd.to_numeric(out["y"], errors="raise").astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = out["XXunique_idXX"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_39(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], errors="raise")

    if "y" in out.columns:
        out["y"] = pd.to_numeric(out["y"], errors="raise").astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = out["UNIQUE_ID"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_40(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], errors="raise")

    if "y" in out.columns:
        out["y"] = pd.to_numeric(out["y"], errors="raise").astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = None
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_41(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], errors="raise")

    if "y" in out.columns:
        out["y"] = pd.to_numeric(out["y"], errors="raise").astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["XXunique_idXX", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_42(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], errors="raise")

    if "y" in out.columns:
        out["y"] = pd.to_numeric(out["y"], errors="raise").astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["UNIQUE_ID", "ds"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_43(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], errors="raise")

    if "y" in out.columns:
        out["y"] = pd.to_numeric(out["y"], errors="raise").astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "XXdsXX"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_44(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], errors="raise")

    if "y" in out.columns:
        out["y"] = pd.to_numeric(out["y"], errors="raise").astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "DS"] if c not in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_45(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], errors="raise")

    if "y" in out.columns:
        out["y"] = pd.to_numeric(out["y"], errors="raise").astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c in out.columns]
    if required:
        raise DataError(f"必須列がありません: {required}")

    return out


def x_coerce_dtypes__mutmut_46(df: pd.DataFrame) -> pd.DataFrame:
    """NeuralForecast に渡す前に、最低限の型を揃えます。

    - ds: datetime64[ns]
    - y: float64（欠損は NaN のまま）
    """

    out = df.copy()

    if "ds" in out.columns:
        out["ds"] = pd.to_datetime(out["ds"], errors="raise")

    if "y" in out.columns:
        out["y"] = pd.to_numeric(out["y"], errors="raise").astype(float)

    if "unique_id" in out.columns:
        out["unique_id"] = out["unique_id"].astype(str)

    required = [c for c in ["unique_id", "ds"] if c not in out.columns]
    if required:
        raise DataError(None)

    return out

x_coerce_dtypes__mutmut_mutants : ClassVar[MutantDict] = {
'x_coerce_dtypes__mutmut_1': x_coerce_dtypes__mutmut_1, 
    'x_coerce_dtypes__mutmut_2': x_coerce_dtypes__mutmut_2, 
    'x_coerce_dtypes__mutmut_3': x_coerce_dtypes__mutmut_3, 
    'x_coerce_dtypes__mutmut_4': x_coerce_dtypes__mutmut_4, 
    'x_coerce_dtypes__mutmut_5': x_coerce_dtypes__mutmut_5, 
    'x_coerce_dtypes__mutmut_6': x_coerce_dtypes__mutmut_6, 
    'x_coerce_dtypes__mutmut_7': x_coerce_dtypes__mutmut_7, 
    'x_coerce_dtypes__mutmut_8': x_coerce_dtypes__mutmut_8, 
    'x_coerce_dtypes__mutmut_9': x_coerce_dtypes__mutmut_9, 
    'x_coerce_dtypes__mutmut_10': x_coerce_dtypes__mutmut_10, 
    'x_coerce_dtypes__mutmut_11': x_coerce_dtypes__mutmut_11, 
    'x_coerce_dtypes__mutmut_12': x_coerce_dtypes__mutmut_12, 
    'x_coerce_dtypes__mutmut_13': x_coerce_dtypes__mutmut_13, 
    'x_coerce_dtypes__mutmut_14': x_coerce_dtypes__mutmut_14, 
    'x_coerce_dtypes__mutmut_15': x_coerce_dtypes__mutmut_15, 
    'x_coerce_dtypes__mutmut_16': x_coerce_dtypes__mutmut_16, 
    'x_coerce_dtypes__mutmut_17': x_coerce_dtypes__mutmut_17, 
    'x_coerce_dtypes__mutmut_18': x_coerce_dtypes__mutmut_18, 
    'x_coerce_dtypes__mutmut_19': x_coerce_dtypes__mutmut_19, 
    'x_coerce_dtypes__mutmut_20': x_coerce_dtypes__mutmut_20, 
    'x_coerce_dtypes__mutmut_21': x_coerce_dtypes__mutmut_21, 
    'x_coerce_dtypes__mutmut_22': x_coerce_dtypes__mutmut_22, 
    'x_coerce_dtypes__mutmut_23': x_coerce_dtypes__mutmut_23, 
    'x_coerce_dtypes__mutmut_24': x_coerce_dtypes__mutmut_24, 
    'x_coerce_dtypes__mutmut_25': x_coerce_dtypes__mutmut_25, 
    'x_coerce_dtypes__mutmut_26': x_coerce_dtypes__mutmut_26, 
    'x_coerce_dtypes__mutmut_27': x_coerce_dtypes__mutmut_27, 
    'x_coerce_dtypes__mutmut_28': x_coerce_dtypes__mutmut_28, 
    'x_coerce_dtypes__mutmut_29': x_coerce_dtypes__mutmut_29, 
    'x_coerce_dtypes__mutmut_30': x_coerce_dtypes__mutmut_30, 
    'x_coerce_dtypes__mutmut_31': x_coerce_dtypes__mutmut_31, 
    'x_coerce_dtypes__mutmut_32': x_coerce_dtypes__mutmut_32, 
    'x_coerce_dtypes__mutmut_33': x_coerce_dtypes__mutmut_33, 
    'x_coerce_dtypes__mutmut_34': x_coerce_dtypes__mutmut_34, 
    'x_coerce_dtypes__mutmut_35': x_coerce_dtypes__mutmut_35, 
    'x_coerce_dtypes__mutmut_36': x_coerce_dtypes__mutmut_36, 
    'x_coerce_dtypes__mutmut_37': x_coerce_dtypes__mutmut_37, 
    'x_coerce_dtypes__mutmut_38': x_coerce_dtypes__mutmut_38, 
    'x_coerce_dtypes__mutmut_39': x_coerce_dtypes__mutmut_39, 
    'x_coerce_dtypes__mutmut_40': x_coerce_dtypes__mutmut_40, 
    'x_coerce_dtypes__mutmut_41': x_coerce_dtypes__mutmut_41, 
    'x_coerce_dtypes__mutmut_42': x_coerce_dtypes__mutmut_42, 
    'x_coerce_dtypes__mutmut_43': x_coerce_dtypes__mutmut_43, 
    'x_coerce_dtypes__mutmut_44': x_coerce_dtypes__mutmut_44, 
    'x_coerce_dtypes__mutmut_45': x_coerce_dtypes__mutmut_45, 
    'x_coerce_dtypes__mutmut_46': x_coerce_dtypes__mutmut_46
}

def coerce_dtypes(*args, **kwargs):
    result = _mutmut_trampoline(x_coerce_dtypes__mutmut_orig, x_coerce_dtypes__mutmut_mutants, args, kwargs)
    return result 

coerce_dtypes.__signature__ = _mutmut_signature(x_coerce_dtypes__mutmut_orig)
x_coerce_dtypes__mutmut_orig.__name__ = 'x_coerce_dtypes'
