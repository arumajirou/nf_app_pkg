# 詳細ホワイトテスト設計仕様書（nf_app）

- 文書名: 詳細ホワイトテスト設計仕様書（nf_app）
- 対象: `nf_app` パッケージ（周辺ユーティリティ群）
- テストフレームワーク: pytest（Python）
- 版: 1.0
- 作成日: 2026-01-16

---

## 1. 目的
本仕様書は、`nf_app` の内部ロジック（条件分岐・例外経路・副作用）を **ホワイトボックス（white-box）** 観点で検証するための設計書である。

狙いは次の3点。

1. **仕様の最小保証**：設定読み込み、特徴量prefix分類、DataFrame生成、品質ゲート（quality gate）、ロギング付与が最小要件を満たすこと。
2. **失敗の形が安定**：入力不備/型不整合/時系列破綻などが、期待した例外型で確実に落ちること。
3. **外部依存を隔離**：`neuralforecast` を optional dependency とする前提で、未導入/導入の両方をモック（mock）で検証できること。

---

## 2. テスト範囲（SUT: System Under Test）
対象モジュールと関数（クラス）。

- `nf_app/config.py`
  - `NFConfig._getenv()`
  - `NFConfig.from_env()`
- `nf_app/feature_rules.py`
  - `FeatureRuleSet.from_mapping()`
- `nf_app/feature_router.py`
  - `FeatureRouter.split_columns()`
- `nf_app/builders/df_builder.py`
  - `build_df()`
- `nf_app/builders/futr_builder.py`
  - `build_futr_df()`
  - `build_future_dates()`
- `nf_app/builders/static_builder.py`
  - `build_static_df()`
- `nf_app/quality/basic_checks.py`
  - `basic_checks()`
- `nf_app/transforms.py`
  - `coerce_dtypes()`
- `nf_app/preflight.py`
  - `preflight()`
- `nf_app/logging.py`
  - `_RunIdFilter.filter()`
  - `get_logger()`
- `nf_app/model_runner.py`
  - `fit_predict_neuralforecast()`

---

## 3. 品質目標（coverage 目標）
ホワイトボックスの観点で、次を目標とする。

- **命令網羅（statement coverage）**: 95% 以上
- **分岐網羅（branch coverage）**: 90% 以上
- **例外経路**: 主要な例外分岐（DataError/ModelError/ValueError）を全て検証

補足：
- 本件は小規模ライブラリのため、**実用的な分岐網羅**（if/elif/例外）を重視し、理論的な全経路網羅（path coverage）は求めない。

---

## 4. テスト設計方針（white-box 戦略）

### 4.1 分岐点の抽出
各関数の内部条件分岐（if/elif/continue/raise）を列挙し、
- 正常系
- 異常系（例外）
- 境界値（boundary）
を最小ケース数でカバーする。

### 4.2 副作用の検証
- logger の handler 多重付与回避（idempotent）
- run_id の LogRecord 注入
- static_df の groupby 集約
など、副作用を伴う処理を観察可能な形で検証する。

### 4.3 外部依存のモック
`fit_predict_neuralforecast()` は `neuralforecast` の import に依存する。
- **未インストール相当**：import を失敗させ `ModelError` を検証
- **インストール相当**：`sys.modules` に偽モジュールを注入し、モデル選択分岐と fit/predict 呼び出しを検証

---

## 5. テストデータ設計（DataFrame 設計）

### 5.1 共通サンプル（最小）
- `unique_id`: 文字列（系列ID）
- `ds`: 日付（datetimeに変換可能な文字列）
- `y`: 数値（float変換可能）

### 5.2 prefix 付き列
- `hist_*`: 学習dfに残す
- `futr_*`: futr_df にのみ残す
- `stat_*`: static_df に集約
- `meta_*` / `tmp_*`: ルール上 meta 扱い（ignore_prefixes）

---

## 6. テストケース一覧（設計）
テストIDは `WB-<モジュール>-<連番>` とし、下記の観点を満たす。

### 6.1 config
- WB-CFG-01: `_getenv` が env 未設定なら default を返す
- WB-CFG-02: env が空文字なら default を返す
- WB-CFG-03: env が値を持てばその値を返す
- WB-CFG-04: `from_env(prefix=...)` が prefix を尊重する

### 6.2 feature_rules / feature_router
- WB-FEAT-01: `from_mapping` が指定キーを反映し、`ignore_prefixes` が tuple 化される
- WB-FEAT-02: `split_columns` が hist/futr/stat/meta に正しく分類する
- WB-FEAT-03: ignore_prefix（meta_/tmp_）は他prefixより優先して meta に入る

### 6.3 builders
- WB-BLD-01: `build_df` 必須列欠落で DataError
- WB-BLD-02: `build_df` が required + hist のみ保持し futr/stat/meta を除外

- WB-BLD-03: `build_futr_df` が unique_id/ds 欠落で DataError
- WB-BLD-04: `build_futr_df` が unique_id/ds + futr のみ保持

- WB-BLD-05: `build_future_dates` が h<=0 で ValueError
- WB-BLD-06: `build_future_dates` が Timestamp 以外でも to_datetime で処理し、uid*h 行を生成

- WB-BLD-07: `build_static_df` が unique_id 欠落で ValueError
- WB-BLD-08: stat 列無しなら空 DataFrame
- WB-BLD-09: stat 列ありなら unique_id ごとに1行（first）へ集約

### 6.4 transforms / quality / preflight
- WB-TFM-01: `coerce_dtypes` が ds を datetime、y を float、unique_id を str に変換
- WB-TFM-02: ds が変換不可能なら例外（pandas 由来）
- WB-TFM-03: y が数値化不可なら例外（pandas 由来）
- WB-TFM-04: unique_id/ds 欠落なら DataError

- WB-QLT-01: `basic_checks` が必須列欠落で DataError
- WB-QLT-02: (unique_id, ds) 重複で DataError
- WB-QLT-03: ds 非昇順（unique_id単位）で DataError

- WB-PRE-01: `preflight` が正しい df を返す（型整形＋チェック通過）
- WB-PRE-02: `preflight` が重複などを検知して DataError

### 6.5 logging
- WB-LOG-01: `get_logger` が handler を二重追加しない（idempotent）
- WB-LOG-02: run_context 指定で run_id を注入する
- WB-LOG-03: 既に run_id を持つ LogRecord は上書きしない
- WB-LOG-04: filter を二重追加しない

### 6.6 model_runner
- WB-MDL-01: `neuralforecast` 未インストール相当で ModelError（メッセージ含む）
- WB-MDL-02: `model_name` 不明で ModelError
- WB-MDL-03: `NHITS` 分岐が選択され、fit/predict が呼ばれる（fake module で検証）
- WB-MDL-04: `NBEATSx` / `AutoNHITS` 分岐も同様

---

## 7. トレーサビリティ（テスト ↔ 実装分岐）
このリポジトリでは、各テストファイル名をモジュール単位に分け、
- 1ファイル = 1モジュール群
- 1テスト = 1分岐/1例外経路
の粒度で設計した。

実装が変更されても、差分が影響するテストを局所化しやすい。

---

## 8. 実行手順
`pt_tests/README.md` の通り。

---

## 9. 受け入れ基準（exit criteria）
- すべての pytest が成功（PASS）
- 例外分岐が意図通りに検出される
- ロガー/モックなどのテストが他テストに干渉しない（テスト独立性）
