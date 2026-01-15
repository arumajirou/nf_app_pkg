from __future__ import annotations

from dataclasses import dataclass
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
class FeatureRuleSet:
    """列名 prefix による特徴分類ルール。

    - hist_ : 過去の外生特徴（historical exogenous）
    - futr_ : 未来の外生特徴（future exogenous）
    - stat_ : 静的特徴（static features）

    ※ NeuralForecast の用語に合わせています。
    """

    hist_prefix: str = "hist_"
    futr_prefix: str = "futr_"
    stat_prefix: str = "stat_"

    # 予測システムの都合で無視したい列 prefix があればここに追加
    ignore_prefixes: tuple[str, ...] = ("meta_", "tmp_")

    @classmethod
    def from_mapping(cls, mapping: dict[str, object]) -> "FeatureRuleSet":
        return cls(
            hist_prefix=str(mapping.get("hist_prefix", "hist_")),
            futr_prefix=str(mapping.get("futr_prefix", "futr_")),
            stat_prefix=str(mapping.get("stat_prefix", "stat_")),
            ignore_prefixes=tuple(mapping.get("ignore_prefixes", ("meta_", "tmp_"))),
        )
