from __future__ import annotations

from dataclasses import dataclass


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
