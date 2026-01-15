from __future__ import annotations

import pandas as pd

from nf_app.errors import DataError
from nf_app.feature_router import FeatureRouter


REQUIRED_COLS = ("unique_id", "ds", "y")


def build_df(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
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
