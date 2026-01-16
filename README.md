# nf-app

NeuralForecast（時系列予測ライブラリ）を **“DB駆動＋自動特徴（外生変数）ルーティング”** で運用するための、薄いユーティリティ群です。

このパッケージは、あなたがアップロードした設計メモ（NeuralForecast 自動モデル）で列挙されていた「設定/ロギング/例外/特徴分類/df生成/品質ゲート」の“最小実装”として作っています。

## インストール（開発）

```bash
python -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -e .[dev]
```

## テスト

```bash
pytest
```

## 使い方（例：prefixによる特徴分類）

```python
import pandas as pd
from nf_app.feature_rules import FeatureRuleSet
from nf_app.feature_router import FeatureRouter

rules = FeatureRuleSet(hist_prefix="hist_", futr_prefix="futr_", stat_prefix="stat_")
router = FeatureRouter(rules)

df = pd.DataFrame({
    "unique_id": ["A", "A"],
    "ds": ["2025-01-01", "2025-01-02"],
    "y": [1.0, 2.0],
    "hist_x1": [10, 11],
    "futr_x1": [100, 101],
    "stat_s1": [7, 7],
})

split = router.split_columns(df.columns)
print(split)
```

## CLI（スモーク）

```bash
nf-app --help
```
# nf_app_pkg
# nf_app_pkg
# nf_app_pkg
