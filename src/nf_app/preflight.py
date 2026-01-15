from __future__ import annotations

import pandas as pd

from nf_app.quality.basic_checks import basic_checks
from nf_app.transforms import coerce_dtypes


def preflight(df: pd.DataFrame) -> pd.DataFrame:
    """実行前検査（preflight）。

    まずは最小の品質ゲートのみ：
    - 型変換（ds/y/unique_id）
    - 重複・時系列順序チェック

    将来的にはここに、リーク検査（leak audit）や署名（signature）を足します。
    """

    coerced = coerce_dtypes(df)
    basic_checks(coerced)
    return coerced
