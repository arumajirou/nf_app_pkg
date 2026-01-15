from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

from nf_app.feature_rules import FeatureRuleSet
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
class FeatureSplit:
    """列の分類結果。"""

    hist: tuple[str, ...]
    futr: tuple[str, ...]
    stat: tuple[str, ...]
    meta: tuple[str, ...]


class FeatureRouter:
    def xǁFeatureRouterǁ__init____mutmut_orig(self, rules: FeatureRuleSet | None = None):
        self.rules = rules or FeatureRuleSet()
    def xǁFeatureRouterǁ__init____mutmut_1(self, rules: FeatureRuleSet | None = None):
        self.rules = None
    def xǁFeatureRouterǁ__init____mutmut_2(self, rules: FeatureRuleSet | None = None):
        self.rules = rules and FeatureRuleSet()
    
    xǁFeatureRouterǁ__init____mutmut_mutants : ClassVar[MutantDict] = {
    'xǁFeatureRouterǁ__init____mutmut_1': xǁFeatureRouterǁ__init____mutmut_1, 
        'xǁFeatureRouterǁ__init____mutmut_2': xǁFeatureRouterǁ__init____mutmut_2
    }
    
    def __init__(self, *args, **kwargs):
        result = _mutmut_trampoline(object.__getattribute__(self, "xǁFeatureRouterǁ__init____mutmut_orig"), object.__getattribute__(self, "xǁFeatureRouterǁ__init____mutmut_mutants"), args, kwargs, self)
        return result 
    
    __init__.__signature__ = _mutmut_signature(xǁFeatureRouterǁ__init____mutmut_orig)
    xǁFeatureRouterǁ__init____mutmut_orig.__name__ = 'xǁFeatureRouterǁ__init__'

    def xǁFeatureRouterǁsplit_columns__mutmut_orig(self, columns: Iterable[str]) -> FeatureSplit:
        hist: list[str] = []
        futr: list[str] = []
        stat: list[str] = []
        meta: list[str] = []

        for c in columns:
            if any(c.startswith(p) for p in self.rules.ignore_prefixes):
                meta.append(c)
                continue
            if c.startswith(self.rules.hist_prefix):
                hist.append(c)
            elif c.startswith(self.rules.futr_prefix):
                futr.append(c)
            elif c.startswith(self.rules.stat_prefix):
                stat.append(c)
            else:
                meta.append(c)

        return FeatureSplit(
            hist=tuple(hist),
            futr=tuple(futr),
            stat=tuple(stat),
            meta=tuple(meta),
        )

    def xǁFeatureRouterǁsplit_columns__mutmut_1(self, columns: Iterable[str]) -> FeatureSplit:
        hist: list[str] = None
        futr: list[str] = []
        stat: list[str] = []
        meta: list[str] = []

        for c in columns:
            if any(c.startswith(p) for p in self.rules.ignore_prefixes):
                meta.append(c)
                continue
            if c.startswith(self.rules.hist_prefix):
                hist.append(c)
            elif c.startswith(self.rules.futr_prefix):
                futr.append(c)
            elif c.startswith(self.rules.stat_prefix):
                stat.append(c)
            else:
                meta.append(c)

        return FeatureSplit(
            hist=tuple(hist),
            futr=tuple(futr),
            stat=tuple(stat),
            meta=tuple(meta),
        )

    def xǁFeatureRouterǁsplit_columns__mutmut_2(self, columns: Iterable[str]) -> FeatureSplit:
        hist: list[str] = []
        futr: list[str] = None
        stat: list[str] = []
        meta: list[str] = []

        for c in columns:
            if any(c.startswith(p) for p in self.rules.ignore_prefixes):
                meta.append(c)
                continue
            if c.startswith(self.rules.hist_prefix):
                hist.append(c)
            elif c.startswith(self.rules.futr_prefix):
                futr.append(c)
            elif c.startswith(self.rules.stat_prefix):
                stat.append(c)
            else:
                meta.append(c)

        return FeatureSplit(
            hist=tuple(hist),
            futr=tuple(futr),
            stat=tuple(stat),
            meta=tuple(meta),
        )

    def xǁFeatureRouterǁsplit_columns__mutmut_3(self, columns: Iterable[str]) -> FeatureSplit:
        hist: list[str] = []
        futr: list[str] = []
        stat: list[str] = None
        meta: list[str] = []

        for c in columns:
            if any(c.startswith(p) for p in self.rules.ignore_prefixes):
                meta.append(c)
                continue
            if c.startswith(self.rules.hist_prefix):
                hist.append(c)
            elif c.startswith(self.rules.futr_prefix):
                futr.append(c)
            elif c.startswith(self.rules.stat_prefix):
                stat.append(c)
            else:
                meta.append(c)

        return FeatureSplit(
            hist=tuple(hist),
            futr=tuple(futr),
            stat=tuple(stat),
            meta=tuple(meta),
        )

    def xǁFeatureRouterǁsplit_columns__mutmut_4(self, columns: Iterable[str]) -> FeatureSplit:
        hist: list[str] = []
        futr: list[str] = []
        stat: list[str] = []
        meta: list[str] = None

        for c in columns:
            if any(c.startswith(p) for p in self.rules.ignore_prefixes):
                meta.append(c)
                continue
            if c.startswith(self.rules.hist_prefix):
                hist.append(c)
            elif c.startswith(self.rules.futr_prefix):
                futr.append(c)
            elif c.startswith(self.rules.stat_prefix):
                stat.append(c)
            else:
                meta.append(c)

        return FeatureSplit(
            hist=tuple(hist),
            futr=tuple(futr),
            stat=tuple(stat),
            meta=tuple(meta),
        )

    def xǁFeatureRouterǁsplit_columns__mutmut_5(self, columns: Iterable[str]) -> FeatureSplit:
        hist: list[str] = []
        futr: list[str] = []
        stat: list[str] = []
        meta: list[str] = []

        for c in columns:
            if any(None):
                meta.append(c)
                continue
            if c.startswith(self.rules.hist_prefix):
                hist.append(c)
            elif c.startswith(self.rules.futr_prefix):
                futr.append(c)
            elif c.startswith(self.rules.stat_prefix):
                stat.append(c)
            else:
                meta.append(c)

        return FeatureSplit(
            hist=tuple(hist),
            futr=tuple(futr),
            stat=tuple(stat),
            meta=tuple(meta),
        )

    def xǁFeatureRouterǁsplit_columns__mutmut_6(self, columns: Iterable[str]) -> FeatureSplit:
        hist: list[str] = []
        futr: list[str] = []
        stat: list[str] = []
        meta: list[str] = []

        for c in columns:
            if any(c.startswith(None) for p in self.rules.ignore_prefixes):
                meta.append(c)
                continue
            if c.startswith(self.rules.hist_prefix):
                hist.append(c)
            elif c.startswith(self.rules.futr_prefix):
                futr.append(c)
            elif c.startswith(self.rules.stat_prefix):
                stat.append(c)
            else:
                meta.append(c)

        return FeatureSplit(
            hist=tuple(hist),
            futr=tuple(futr),
            stat=tuple(stat),
            meta=tuple(meta),
        )

    def xǁFeatureRouterǁsplit_columns__mutmut_7(self, columns: Iterable[str]) -> FeatureSplit:
        hist: list[str] = []
        futr: list[str] = []
        stat: list[str] = []
        meta: list[str] = []

        for c in columns:
            if any(c.startswith(p) for p in self.rules.ignore_prefixes):
                meta.append(None)
                continue
            if c.startswith(self.rules.hist_prefix):
                hist.append(c)
            elif c.startswith(self.rules.futr_prefix):
                futr.append(c)
            elif c.startswith(self.rules.stat_prefix):
                stat.append(c)
            else:
                meta.append(c)

        return FeatureSplit(
            hist=tuple(hist),
            futr=tuple(futr),
            stat=tuple(stat),
            meta=tuple(meta),
        )

    def xǁFeatureRouterǁsplit_columns__mutmut_8(self, columns: Iterable[str]) -> FeatureSplit:
        hist: list[str] = []
        futr: list[str] = []
        stat: list[str] = []
        meta: list[str] = []

        for c in columns:
            if any(c.startswith(p) for p in self.rules.ignore_prefixes):
                meta.append(c)
                break
            if c.startswith(self.rules.hist_prefix):
                hist.append(c)
            elif c.startswith(self.rules.futr_prefix):
                futr.append(c)
            elif c.startswith(self.rules.stat_prefix):
                stat.append(c)
            else:
                meta.append(c)

        return FeatureSplit(
            hist=tuple(hist),
            futr=tuple(futr),
            stat=tuple(stat),
            meta=tuple(meta),
        )

    def xǁFeatureRouterǁsplit_columns__mutmut_9(self, columns: Iterable[str]) -> FeatureSplit:
        hist: list[str] = []
        futr: list[str] = []
        stat: list[str] = []
        meta: list[str] = []

        for c in columns:
            if any(c.startswith(p) for p in self.rules.ignore_prefixes):
                meta.append(c)
                continue
            if c.startswith(None):
                hist.append(c)
            elif c.startswith(self.rules.futr_prefix):
                futr.append(c)
            elif c.startswith(self.rules.stat_prefix):
                stat.append(c)
            else:
                meta.append(c)

        return FeatureSplit(
            hist=tuple(hist),
            futr=tuple(futr),
            stat=tuple(stat),
            meta=tuple(meta),
        )

    def xǁFeatureRouterǁsplit_columns__mutmut_10(self, columns: Iterable[str]) -> FeatureSplit:
        hist: list[str] = []
        futr: list[str] = []
        stat: list[str] = []
        meta: list[str] = []

        for c in columns:
            if any(c.startswith(p) for p in self.rules.ignore_prefixes):
                meta.append(c)
                continue
            if c.startswith(self.rules.hist_prefix):
                hist.append(None)
            elif c.startswith(self.rules.futr_prefix):
                futr.append(c)
            elif c.startswith(self.rules.stat_prefix):
                stat.append(c)
            else:
                meta.append(c)

        return FeatureSplit(
            hist=tuple(hist),
            futr=tuple(futr),
            stat=tuple(stat),
            meta=tuple(meta),
        )

    def xǁFeatureRouterǁsplit_columns__mutmut_11(self, columns: Iterable[str]) -> FeatureSplit:
        hist: list[str] = []
        futr: list[str] = []
        stat: list[str] = []
        meta: list[str] = []

        for c in columns:
            if any(c.startswith(p) for p in self.rules.ignore_prefixes):
                meta.append(c)
                continue
            if c.startswith(self.rules.hist_prefix):
                hist.append(c)
            elif c.startswith(None):
                futr.append(c)
            elif c.startswith(self.rules.stat_prefix):
                stat.append(c)
            else:
                meta.append(c)

        return FeatureSplit(
            hist=tuple(hist),
            futr=tuple(futr),
            stat=tuple(stat),
            meta=tuple(meta),
        )

    def xǁFeatureRouterǁsplit_columns__mutmut_12(self, columns: Iterable[str]) -> FeatureSplit:
        hist: list[str] = []
        futr: list[str] = []
        stat: list[str] = []
        meta: list[str] = []

        for c in columns:
            if any(c.startswith(p) for p in self.rules.ignore_prefixes):
                meta.append(c)
                continue
            if c.startswith(self.rules.hist_prefix):
                hist.append(c)
            elif c.startswith(self.rules.futr_prefix):
                futr.append(None)
            elif c.startswith(self.rules.stat_prefix):
                stat.append(c)
            else:
                meta.append(c)

        return FeatureSplit(
            hist=tuple(hist),
            futr=tuple(futr),
            stat=tuple(stat),
            meta=tuple(meta),
        )

    def xǁFeatureRouterǁsplit_columns__mutmut_13(self, columns: Iterable[str]) -> FeatureSplit:
        hist: list[str] = []
        futr: list[str] = []
        stat: list[str] = []
        meta: list[str] = []

        for c in columns:
            if any(c.startswith(p) for p in self.rules.ignore_prefixes):
                meta.append(c)
                continue
            if c.startswith(self.rules.hist_prefix):
                hist.append(c)
            elif c.startswith(self.rules.futr_prefix):
                futr.append(c)
            elif c.startswith(None):
                stat.append(c)
            else:
                meta.append(c)

        return FeatureSplit(
            hist=tuple(hist),
            futr=tuple(futr),
            stat=tuple(stat),
            meta=tuple(meta),
        )

    def xǁFeatureRouterǁsplit_columns__mutmut_14(self, columns: Iterable[str]) -> FeatureSplit:
        hist: list[str] = []
        futr: list[str] = []
        stat: list[str] = []
        meta: list[str] = []

        for c in columns:
            if any(c.startswith(p) for p in self.rules.ignore_prefixes):
                meta.append(c)
                continue
            if c.startswith(self.rules.hist_prefix):
                hist.append(c)
            elif c.startswith(self.rules.futr_prefix):
                futr.append(c)
            elif c.startswith(self.rules.stat_prefix):
                stat.append(None)
            else:
                meta.append(c)

        return FeatureSplit(
            hist=tuple(hist),
            futr=tuple(futr),
            stat=tuple(stat),
            meta=tuple(meta),
        )

    def xǁFeatureRouterǁsplit_columns__mutmut_15(self, columns: Iterable[str]) -> FeatureSplit:
        hist: list[str] = []
        futr: list[str] = []
        stat: list[str] = []
        meta: list[str] = []

        for c in columns:
            if any(c.startswith(p) for p in self.rules.ignore_prefixes):
                meta.append(c)
                continue
            if c.startswith(self.rules.hist_prefix):
                hist.append(c)
            elif c.startswith(self.rules.futr_prefix):
                futr.append(c)
            elif c.startswith(self.rules.stat_prefix):
                stat.append(c)
            else:
                meta.append(None)

        return FeatureSplit(
            hist=tuple(hist),
            futr=tuple(futr),
            stat=tuple(stat),
            meta=tuple(meta),
        )

    def xǁFeatureRouterǁsplit_columns__mutmut_16(self, columns: Iterable[str]) -> FeatureSplit:
        hist: list[str] = []
        futr: list[str] = []
        stat: list[str] = []
        meta: list[str] = []

        for c in columns:
            if any(c.startswith(p) for p in self.rules.ignore_prefixes):
                meta.append(c)
                continue
            if c.startswith(self.rules.hist_prefix):
                hist.append(c)
            elif c.startswith(self.rules.futr_prefix):
                futr.append(c)
            elif c.startswith(self.rules.stat_prefix):
                stat.append(c)
            else:
                meta.append(c)

        return FeatureSplit(
            hist=None,
            futr=tuple(futr),
            stat=tuple(stat),
            meta=tuple(meta),
        )

    def xǁFeatureRouterǁsplit_columns__mutmut_17(self, columns: Iterable[str]) -> FeatureSplit:
        hist: list[str] = []
        futr: list[str] = []
        stat: list[str] = []
        meta: list[str] = []

        for c in columns:
            if any(c.startswith(p) for p in self.rules.ignore_prefixes):
                meta.append(c)
                continue
            if c.startswith(self.rules.hist_prefix):
                hist.append(c)
            elif c.startswith(self.rules.futr_prefix):
                futr.append(c)
            elif c.startswith(self.rules.stat_prefix):
                stat.append(c)
            else:
                meta.append(c)

        return FeatureSplit(
            hist=tuple(hist),
            futr=None,
            stat=tuple(stat),
            meta=tuple(meta),
        )

    def xǁFeatureRouterǁsplit_columns__mutmut_18(self, columns: Iterable[str]) -> FeatureSplit:
        hist: list[str] = []
        futr: list[str] = []
        stat: list[str] = []
        meta: list[str] = []

        for c in columns:
            if any(c.startswith(p) for p in self.rules.ignore_prefixes):
                meta.append(c)
                continue
            if c.startswith(self.rules.hist_prefix):
                hist.append(c)
            elif c.startswith(self.rules.futr_prefix):
                futr.append(c)
            elif c.startswith(self.rules.stat_prefix):
                stat.append(c)
            else:
                meta.append(c)

        return FeatureSplit(
            hist=tuple(hist),
            futr=tuple(futr),
            stat=None,
            meta=tuple(meta),
        )

    def xǁFeatureRouterǁsplit_columns__mutmut_19(self, columns: Iterable[str]) -> FeatureSplit:
        hist: list[str] = []
        futr: list[str] = []
        stat: list[str] = []
        meta: list[str] = []

        for c in columns:
            if any(c.startswith(p) for p in self.rules.ignore_prefixes):
                meta.append(c)
                continue
            if c.startswith(self.rules.hist_prefix):
                hist.append(c)
            elif c.startswith(self.rules.futr_prefix):
                futr.append(c)
            elif c.startswith(self.rules.stat_prefix):
                stat.append(c)
            else:
                meta.append(c)

        return FeatureSplit(
            hist=tuple(hist),
            futr=tuple(futr),
            stat=tuple(stat),
            meta=None,
        )

    def xǁFeatureRouterǁsplit_columns__mutmut_20(self, columns: Iterable[str]) -> FeatureSplit:
        hist: list[str] = []
        futr: list[str] = []
        stat: list[str] = []
        meta: list[str] = []

        for c in columns:
            if any(c.startswith(p) for p in self.rules.ignore_prefixes):
                meta.append(c)
                continue
            if c.startswith(self.rules.hist_prefix):
                hist.append(c)
            elif c.startswith(self.rules.futr_prefix):
                futr.append(c)
            elif c.startswith(self.rules.stat_prefix):
                stat.append(c)
            else:
                meta.append(c)

        return FeatureSplit(
            futr=tuple(futr),
            stat=tuple(stat),
            meta=tuple(meta),
        )

    def xǁFeatureRouterǁsplit_columns__mutmut_21(self, columns: Iterable[str]) -> FeatureSplit:
        hist: list[str] = []
        futr: list[str] = []
        stat: list[str] = []
        meta: list[str] = []

        for c in columns:
            if any(c.startswith(p) for p in self.rules.ignore_prefixes):
                meta.append(c)
                continue
            if c.startswith(self.rules.hist_prefix):
                hist.append(c)
            elif c.startswith(self.rules.futr_prefix):
                futr.append(c)
            elif c.startswith(self.rules.stat_prefix):
                stat.append(c)
            else:
                meta.append(c)

        return FeatureSplit(
            hist=tuple(hist),
            stat=tuple(stat),
            meta=tuple(meta),
        )

    def xǁFeatureRouterǁsplit_columns__mutmut_22(self, columns: Iterable[str]) -> FeatureSplit:
        hist: list[str] = []
        futr: list[str] = []
        stat: list[str] = []
        meta: list[str] = []

        for c in columns:
            if any(c.startswith(p) for p in self.rules.ignore_prefixes):
                meta.append(c)
                continue
            if c.startswith(self.rules.hist_prefix):
                hist.append(c)
            elif c.startswith(self.rules.futr_prefix):
                futr.append(c)
            elif c.startswith(self.rules.stat_prefix):
                stat.append(c)
            else:
                meta.append(c)

        return FeatureSplit(
            hist=tuple(hist),
            futr=tuple(futr),
            meta=tuple(meta),
        )

    def xǁFeatureRouterǁsplit_columns__mutmut_23(self, columns: Iterable[str]) -> FeatureSplit:
        hist: list[str] = []
        futr: list[str] = []
        stat: list[str] = []
        meta: list[str] = []

        for c in columns:
            if any(c.startswith(p) for p in self.rules.ignore_prefixes):
                meta.append(c)
                continue
            if c.startswith(self.rules.hist_prefix):
                hist.append(c)
            elif c.startswith(self.rules.futr_prefix):
                futr.append(c)
            elif c.startswith(self.rules.stat_prefix):
                stat.append(c)
            else:
                meta.append(c)

        return FeatureSplit(
            hist=tuple(hist),
            futr=tuple(futr),
            stat=tuple(stat),
            )

    def xǁFeatureRouterǁsplit_columns__mutmut_24(self, columns: Iterable[str]) -> FeatureSplit:
        hist: list[str] = []
        futr: list[str] = []
        stat: list[str] = []
        meta: list[str] = []

        for c in columns:
            if any(c.startswith(p) for p in self.rules.ignore_prefixes):
                meta.append(c)
                continue
            if c.startswith(self.rules.hist_prefix):
                hist.append(c)
            elif c.startswith(self.rules.futr_prefix):
                futr.append(c)
            elif c.startswith(self.rules.stat_prefix):
                stat.append(c)
            else:
                meta.append(c)

        return FeatureSplit(
            hist=tuple(None),
            futr=tuple(futr),
            stat=tuple(stat),
            meta=tuple(meta),
        )

    def xǁFeatureRouterǁsplit_columns__mutmut_25(self, columns: Iterable[str]) -> FeatureSplit:
        hist: list[str] = []
        futr: list[str] = []
        stat: list[str] = []
        meta: list[str] = []

        for c in columns:
            if any(c.startswith(p) for p in self.rules.ignore_prefixes):
                meta.append(c)
                continue
            if c.startswith(self.rules.hist_prefix):
                hist.append(c)
            elif c.startswith(self.rules.futr_prefix):
                futr.append(c)
            elif c.startswith(self.rules.stat_prefix):
                stat.append(c)
            else:
                meta.append(c)

        return FeatureSplit(
            hist=tuple(hist),
            futr=tuple(None),
            stat=tuple(stat),
            meta=tuple(meta),
        )

    def xǁFeatureRouterǁsplit_columns__mutmut_26(self, columns: Iterable[str]) -> FeatureSplit:
        hist: list[str] = []
        futr: list[str] = []
        stat: list[str] = []
        meta: list[str] = []

        for c in columns:
            if any(c.startswith(p) for p in self.rules.ignore_prefixes):
                meta.append(c)
                continue
            if c.startswith(self.rules.hist_prefix):
                hist.append(c)
            elif c.startswith(self.rules.futr_prefix):
                futr.append(c)
            elif c.startswith(self.rules.stat_prefix):
                stat.append(c)
            else:
                meta.append(c)

        return FeatureSplit(
            hist=tuple(hist),
            futr=tuple(futr),
            stat=tuple(None),
            meta=tuple(meta),
        )

    def xǁFeatureRouterǁsplit_columns__mutmut_27(self, columns: Iterable[str]) -> FeatureSplit:
        hist: list[str] = []
        futr: list[str] = []
        stat: list[str] = []
        meta: list[str] = []

        for c in columns:
            if any(c.startswith(p) for p in self.rules.ignore_prefixes):
                meta.append(c)
                continue
            if c.startswith(self.rules.hist_prefix):
                hist.append(c)
            elif c.startswith(self.rules.futr_prefix):
                futr.append(c)
            elif c.startswith(self.rules.stat_prefix):
                stat.append(c)
            else:
                meta.append(c)

        return FeatureSplit(
            hist=tuple(hist),
            futr=tuple(futr),
            stat=tuple(stat),
            meta=tuple(None),
        )
    
    xǁFeatureRouterǁsplit_columns__mutmut_mutants : ClassVar[MutantDict] = {
    'xǁFeatureRouterǁsplit_columns__mutmut_1': xǁFeatureRouterǁsplit_columns__mutmut_1, 
        'xǁFeatureRouterǁsplit_columns__mutmut_2': xǁFeatureRouterǁsplit_columns__mutmut_2, 
        'xǁFeatureRouterǁsplit_columns__mutmut_3': xǁFeatureRouterǁsplit_columns__mutmut_3, 
        'xǁFeatureRouterǁsplit_columns__mutmut_4': xǁFeatureRouterǁsplit_columns__mutmut_4, 
        'xǁFeatureRouterǁsplit_columns__mutmut_5': xǁFeatureRouterǁsplit_columns__mutmut_5, 
        'xǁFeatureRouterǁsplit_columns__mutmut_6': xǁFeatureRouterǁsplit_columns__mutmut_6, 
        'xǁFeatureRouterǁsplit_columns__mutmut_7': xǁFeatureRouterǁsplit_columns__mutmut_7, 
        'xǁFeatureRouterǁsplit_columns__mutmut_8': xǁFeatureRouterǁsplit_columns__mutmut_8, 
        'xǁFeatureRouterǁsplit_columns__mutmut_9': xǁFeatureRouterǁsplit_columns__mutmut_9, 
        'xǁFeatureRouterǁsplit_columns__mutmut_10': xǁFeatureRouterǁsplit_columns__mutmut_10, 
        'xǁFeatureRouterǁsplit_columns__mutmut_11': xǁFeatureRouterǁsplit_columns__mutmut_11, 
        'xǁFeatureRouterǁsplit_columns__mutmut_12': xǁFeatureRouterǁsplit_columns__mutmut_12, 
        'xǁFeatureRouterǁsplit_columns__mutmut_13': xǁFeatureRouterǁsplit_columns__mutmut_13, 
        'xǁFeatureRouterǁsplit_columns__mutmut_14': xǁFeatureRouterǁsplit_columns__mutmut_14, 
        'xǁFeatureRouterǁsplit_columns__mutmut_15': xǁFeatureRouterǁsplit_columns__mutmut_15, 
        'xǁFeatureRouterǁsplit_columns__mutmut_16': xǁFeatureRouterǁsplit_columns__mutmut_16, 
        'xǁFeatureRouterǁsplit_columns__mutmut_17': xǁFeatureRouterǁsplit_columns__mutmut_17, 
        'xǁFeatureRouterǁsplit_columns__mutmut_18': xǁFeatureRouterǁsplit_columns__mutmut_18, 
        'xǁFeatureRouterǁsplit_columns__mutmut_19': xǁFeatureRouterǁsplit_columns__mutmut_19, 
        'xǁFeatureRouterǁsplit_columns__mutmut_20': xǁFeatureRouterǁsplit_columns__mutmut_20, 
        'xǁFeatureRouterǁsplit_columns__mutmut_21': xǁFeatureRouterǁsplit_columns__mutmut_21, 
        'xǁFeatureRouterǁsplit_columns__mutmut_22': xǁFeatureRouterǁsplit_columns__mutmut_22, 
        'xǁFeatureRouterǁsplit_columns__mutmut_23': xǁFeatureRouterǁsplit_columns__mutmut_23, 
        'xǁFeatureRouterǁsplit_columns__mutmut_24': xǁFeatureRouterǁsplit_columns__mutmut_24, 
        'xǁFeatureRouterǁsplit_columns__mutmut_25': xǁFeatureRouterǁsplit_columns__mutmut_25, 
        'xǁFeatureRouterǁsplit_columns__mutmut_26': xǁFeatureRouterǁsplit_columns__mutmut_26, 
        'xǁFeatureRouterǁsplit_columns__mutmut_27': xǁFeatureRouterǁsplit_columns__mutmut_27
    }
    
    def split_columns(self, *args, **kwargs):
        result = _mutmut_trampoline(object.__getattribute__(self, "xǁFeatureRouterǁsplit_columns__mutmut_orig"), object.__getattribute__(self, "xǁFeatureRouterǁsplit_columns__mutmut_mutants"), args, kwargs, self)
        return result 
    
    split_columns.__signature__ = _mutmut_signature(xǁFeatureRouterǁsplit_columns__mutmut_orig)
    xǁFeatureRouterǁsplit_columns__mutmut_orig.__name__ = 'xǁFeatureRouterǁsplit_columns'
