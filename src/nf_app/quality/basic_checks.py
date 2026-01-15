from __future__ import annotations

import pandas as pd

from nf_app.errors import DataError


def basic_checks(df: pd.DataFrame) -> None:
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
