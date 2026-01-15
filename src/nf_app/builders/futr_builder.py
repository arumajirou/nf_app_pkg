from __future__ import annotations

import pandas as pd

from nf_app.errors import DataError
from nf_app.feature_router import FeatureRouter


def build_futr_df(raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame:
    """predict(futr_df=...) 用の futr_df を生成します。

    最小仕様：
      - 必須列: unique_id, ds
      - futr_... を含む場合はそれらも含める

    注意：NeuralForecast の predict は、ホライズン（horizon）分の ds が
    きちんと揃っていることを前提にします。ここでは“形”だけ作り、
    揃っているかどうかは品質ゲート（preflight）で追加チェックする想定です。
    """

    if "unique_id" not in raw.columns or "ds" not in raw.columns:
        raise DataError("raw に unique_id / ds が必要です")

    split = router.split_columns(raw.columns)
    keep_cols = ["unique_id", "ds"] + list(split.futr)
    futr_df = raw.loc[:, keep_cols].copy()
    return futr_df


def build_future_dates(last_ds: pd.Series, h: int, freq: str) -> pd.DataFrame:
    """各 unique_id ごとの最後の ds から、未来の ds を h ステップ生成します。

    last_ds: index = unique_id, value = pandas.Timestamp
    """

    if h <= 0:
        raise ValueError("h must be positive")

    rows: list[dict[str, object]] = []
    for uid, last in last_ds.items():
        if not isinstance(last, pd.Timestamp):
            last = pd.to_datetime(last)
        future = pd.date_range(start=last, periods=h + 1, freq=freq)[1:]
        for ds in future:
            rows.append({"unique_id": uid, "ds": ds})
    return pd.DataFrame(rows)
