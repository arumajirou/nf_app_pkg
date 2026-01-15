from __future__ import annotations

import logging
from dataclasses import dataclass


@dataclass(frozen=True)
class RunContext:
    """run_id をログに差し込むためのコンテキスト（context）。"""

    run_id: str


class _RunIdFilter(logging.Filter):
    def __init__(self, run_id: str):
        super().__init__()
        self._run_id = run_id

    def filter(self, record: logging.LogRecord) -> bool:
        # 既に run_id がある場合は尊重
        if not hasattr(record, "run_id"):
            record.run_id = self._run_id
        return True


def get_logger(name: str = "nf_app", run_context: RunContext | None = None) -> logging.Logger:
    """標準 logger を返します。

    - 2重ハンドラを避ける（idempotent）
    - run_id を LogRecord に付与
    """

    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    if not any(isinstance(h, logging.StreamHandler) for h in logger.handlers):
        handler = logging.StreamHandler()
        fmt = logging.Formatter("%(asctime)s %(levelname)s [run_id=%(run_id)s] %(name)s: %(message)s")
        handler.setFormatter(fmt)
        logger.addHandler(handler)

    # 既存フィルタがあれば置換しない（多重付与を避ける）
    if run_context is not None:
        has_run_filter = any(isinstance(f, _RunIdFilter) for f in logger.filters)
        if not has_run_filter:
            logger.addFilter(_RunIdFilter(run_context.run_id))

    return logger
