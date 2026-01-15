# pt_tests

このディレクトリは **nf_app（別zipで配布したパッケージ）** に対して、ホワイトボックス（white-box）テストを実行するためのテスト群と設計仕様書を提供します。

## 前提
- Python 3.10+ 推奨
- `pandas` と `pytest` が利用可能
- `nf_app` が import できること（推奨：編集可能インストール）

## すぐに実行する（推奨）
同じ階層に `nf_app_pkg/` がある想定（このテストはそれも自動検出して `sys.path` に追加します）。

```bash
python -m pip install -U pip
python -m pip install pytest pandas
pytest -q
```

## きちんと実行する（より再現性が高い）
`nf_app_pkg` を editable install（開発用インストール）します。

```bash
cd ../nf_app_pkg
python -m pip install -e .

cd ../pt_tests
pytest -q
```

## 成果物
- `docs/WHITEBOX_TEST_SPEC.md` : 詳細ホワイトテスト設計仕様書
- `tests/` : pytest テスト
- `pytest.ini` : pytest 設定

