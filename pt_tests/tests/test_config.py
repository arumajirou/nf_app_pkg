from __future__ import annotations

import os

import pytest

from nf_app.config import NFConfig


def test_getenv_default_when_unset(monkeypatch):
    monkeypatch.delenv("NF_X", raising=False)
    assert NFConfig._getenv("NF_X", "d") == "d"


def test_getenv_default_when_empty(monkeypatch):
    monkeypatch.setenv("NF_X", "")
    assert NFConfig._getenv("NF_X", "d") == "d"


def test_getenv_value_when_set(monkeypatch):
    monkeypatch.setenv("NF_X", "v")
    assert NFConfig._getenv("NF_X", "d") == "v"


def test_from_env_defaults(monkeypatch):
    # 既存環境の影響を避ける
    for k in list(os.environ.keys()):
        if k.startswith("NF_"):
            monkeypatch.delenv(k, raising=False)

    cfg = NFConfig.from_env()
    assert cfg.run_mode == "prod"
    assert cfg.artifact_root == "./artifacts"
    assert cfg.timezone == "Asia/Tokyo"
    assert cfg.model_db_url is None
    assert cfg.dataset_db_url is None


def test_from_env_custom_prefix(monkeypatch):
    monkeypatch.setenv("X_RUN_MODE", "dry")
    monkeypatch.setenv("X_ARTIFACT_ROOT", "/tmp/a")
    monkeypatch.setenv("X_TIMEZONE", "UTC")
    monkeypatch.setenv("X_MODEL_DB_URL", "postgresql://m")
    monkeypatch.setenv("X_DATASET_DB_URL", "postgresql://d")

    cfg = NFConfig.from_env(prefix="X_")
    assert cfg.run_mode == "dry"
    assert cfg.artifact_root == "/tmp/a"
    assert cfg.timezone == "UTC"
    assert cfg.model_db_url == "postgresql://m"
    assert cfg.dataset_db_url == "postgresql://d"
