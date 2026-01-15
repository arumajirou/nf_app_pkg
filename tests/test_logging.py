from nf_app.logging import RunContext, get_logger


def test_logger_injects_run_id(caplog):
    logger = get_logger("nf_app_test", RunContext(run_id="R123"))
    with caplog.at_level("INFO"):
        logger.info("hello")

    # caplog.records の各 record に run_id が付与されている
    assert any(getattr(r, "run_id", None) == "R123" for r in caplog.records)
