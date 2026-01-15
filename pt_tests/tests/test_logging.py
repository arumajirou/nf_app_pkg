from __future__ import annotations

import logging

from nf_app.logging import RunContext, get_logger


def _count_stream_handlers(logger: logging.Logger) -> int:
    return sum(isinstance(h, logging.StreamHandler) for h in logger.handlers)


def test_get_logger_idempotent_handler_addition(clean_logger):
    name = clean_logger.name
    l1 = get_logger(name)
    assert _count_stream_handlers(l1) == 1

    l2 = get_logger(name)
    assert l2 is l1
    assert _count_stream_handlers(l2) == 1


def test_get_logger_adds_runid_filter_once(clean_logger):
    name = clean_logger.name
    l1 = get_logger(name, run_context=RunContext(run_id="r1"))
    assert sum(f.__class__.__name__ == "_RunIdFilter" for f in l1.filters) == 1

    # 2回呼んでも filter が増えない
    l2 = get_logger(name, run_context=RunContext(run_id="r2"))
    assert l2 is l1
    assert sum(f.__class__.__name__ == "_RunIdFilter" for f in l2.filters) == 1


def test_runid_filter_injects_when_missing(clean_logger):
    name = clean_logger.name
    logger = get_logger(name, run_context=RunContext(run_id="R"))

    record = logging.LogRecord(
        name=name,
        level=logging.INFO,
        pathname=__file__,
        lineno=1,
        msg="hello",
        args=(),
        exc_info=None,
    )

    # filter を手動で適用
    for f in logger.filters:
        assert f.filter(record) is True

    assert getattr(record, "run_id") == "R"


def test_runid_filter_does_not_override_existing(clean_logger):
    name = clean_logger.name
    logger = get_logger(name, run_context=RunContext(run_id="NEW"))

    record = logging.LogRecord(
        name=name,
        level=logging.INFO,
        pathname=__file__,
        lineno=1,
        msg="hello",
        args=(),
        exc_info=None,
    )
    record.run_id = "OLD"

    for f in logger.filters:
        assert f.filter(record) is True

    assert getattr(record, "run_id") == "OLD"
