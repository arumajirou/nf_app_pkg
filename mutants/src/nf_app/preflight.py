from __future__ import annotations

import pandas as pd

from nf_app.quality.basic_checks import basic_checks
from nf_app.transforms import coerce_dtypes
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


def x_preflight__mutmut_orig(df: pd.DataFrame) -> pd.DataFrame:
    """実行前検査（preflight）。

    まずは最小の品質ゲートのみ：
    - 型変換（ds/y/unique_id）
    - 重複・時系列順序チェック

    将来的にはここに、リーク検査（leak audit）や署名（signature）を足します。
    """

    coerced = coerce_dtypes(df)
    basic_checks(coerced)
    return coerced


def x_preflight__mutmut_1(df: pd.DataFrame) -> pd.DataFrame:
    """実行前検査（preflight）。

    まずは最小の品質ゲートのみ：
    - 型変換（ds/y/unique_id）
    - 重複・時系列順序チェック

    将来的にはここに、リーク検査（leak audit）や署名（signature）を足します。
    """

    coerced = None
    basic_checks(coerced)
    return coerced


def x_preflight__mutmut_2(df: pd.DataFrame) -> pd.DataFrame:
    """実行前検査（preflight）。

    まずは最小の品質ゲートのみ：
    - 型変換（ds/y/unique_id）
    - 重複・時系列順序チェック

    将来的にはここに、リーク検査（leak audit）や署名（signature）を足します。
    """

    coerced = coerce_dtypes(None)
    basic_checks(coerced)
    return coerced


def x_preflight__mutmut_3(df: pd.DataFrame) -> pd.DataFrame:
    """実行前検査（preflight）。

    まずは最小の品質ゲートのみ：
    - 型変換（ds/y/unique_id）
    - 重複・時系列順序チェック

    将来的にはここに、リーク検査（leak audit）や署名（signature）を足します。
    """

    coerced = coerce_dtypes(df)
    basic_checks(None)
    return coerced

x_preflight__mutmut_mutants : ClassVar[MutantDict] = {
'x_preflight__mutmut_1': x_preflight__mutmut_1, 
    'x_preflight__mutmut_2': x_preflight__mutmut_2, 
    'x_preflight__mutmut_3': x_preflight__mutmut_3
}

def preflight(*args, **kwargs):
    result = _mutmut_trampoline(x_preflight__mutmut_orig, x_preflight__mutmut_mutants, args, kwargs)
    return result 

preflight.__signature__ = _mutmut_signature(x_preflight__mutmut_orig)
x_preflight__mutmut_orig.__name__ = 'x_preflight'
