"""nf_app: NeuralForecast 周辺の薄いユーティリティ。

このパッケージは、NeuralForecast（Nixtla）そのものではなく、
- 設定（Config）
- ロギング（Logging）
- 例外設計（Errors）
- 特徴（外生変数）の prefix ルーティング
- df/futr_df/static_df の生成
- 品質ゲート（Quality gates）
などの“周辺部品”を提供します。
"""

__all__ = ["__version__"]

__version__ = "0.1.0"
