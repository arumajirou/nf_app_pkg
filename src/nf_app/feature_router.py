from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

from nf_app.feature_rules import FeatureRuleSet


@dataclass(frozen=True)
class FeatureSplit:
    """列の分類結果。"""

    hist: tuple[str, ...]
    futr: tuple[str, ...]
    stat: tuple[str, ...]
    meta: tuple[str, ...]


class FeatureRouter:
    def __init__(self, rules: FeatureRuleSet | None = None):
        self.rules = rules or FeatureRuleSet()

    def split_columns(self, columns: Iterable[str]) -> FeatureSplit:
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
