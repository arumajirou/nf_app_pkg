from __future__ import annotations

import pandas as pd

from nf_app.feature_router import FeatureRouter


def build_static_df(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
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
