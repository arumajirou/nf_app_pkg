from __future__ import annotations

import logging
import sys
from pathlib import Path

import pandas as pd
import pytest


# ------------------------------------------------------------
# テスト実行環境の自動補助
# ------------------------------------------------------------
# `../nf_app_pkg/src` が存在するなら sys.path に追加して import を成立させる。
_THIS_DIR = Path(__file__).resolve().parent
_CANDIDATE = (_THIS_DIR.parent / "nf_app_pkg" / "src").resolve()
if _CANDIDATE.exists():
    sys.path.insert(0, str(_CANDIDATE))


@pytest.fixture()
def sample_raw_df() -> pd.DataFrame:
    """builders 用の生データ（raw）サンプル。"""
    return pd.DataFrame(
        {
            "unique_id": ["A", "A", "B", "B"],
            "ds": ["2024-01-01", "2024-01-02", "2024-01-01", "2024-01-02"],
            "y": [1, 2, 10, 20],
            "hist_temp": [0.1, 0.2, 1.0, 1.1],
            "futr_promo": [0, 1, 0, 1],
            "stat_region": ["east", "east", "west", "west"],
            "meta_note": ["n1", "n2", "n3", "n4"],
        }
    )


@pytest.fixture()
def sample_df_sorted() -> pd.DataFrame:
    """quality gate 用の整った df。ds は文字列だが preflight で datetime 化される。"""
    return pd.DataFrame(
        {
            "unique_id": ["A", "A", "B", "B"],
            "ds": ["2024-01-01", "2024-01-02", "2024-01-01", "2024-01-02"],
            "y": [1, 2, 10, 20],
        }
    )


@pytest.fixture()
def clean_logger(request):
    """テスト間で logger の handler/filter が汚染しないようにする。"""
    name = f"nf_app.tests.{request.node.name}"
    logger = logging.getLogger(name)
    # 既存の状態をクリア
    for h in list(logger.handlers):
        logger.removeHandler(h)
    for f in list(logger.filters):
        logger.removeFilter(f)
    logger.propagate = False
    yield logger
    # 後始末
    for h in list(logger.handlers):
        logger.removeHandler(h)
    for f in list(logger.filters):
        logger.removeFilter(f)
