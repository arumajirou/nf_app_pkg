from __future__ import annotations

import pandas as pd

from nf_app.errors import DataError


def coerce_dtypes(df: pd.DataFrame) -> pd.DataFrame:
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
