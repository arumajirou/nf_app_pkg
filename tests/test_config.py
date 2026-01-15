from nf_app.config import NFConfig


def test_config_from_env(monkeypatch):
    monkeypatch.setenv("NF_RUN_MODE", "dry")
    monkeypatch.setenv("NF_ARTIFACT_ROOT", "/tmp/artifacts")
    cfg = NFConfig.from_env()
    assert cfg.is_dry()
    assert cfg.artifact_root == "/tmp/artifacts"
