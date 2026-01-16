# API Table

| kind | qualified_name | signature | returns | file | line | method_type | decorators | bases |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| module | nf_app.feature_router |  |  | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/feature_router.py |  |  |  |  |
| class | nf_app.feature_router.FeatureSplit |  |  | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/feature_router.py | 10 |  |  |  |
| class | nf_app.feature_router.FeatureRouter |  |  | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/feature_router.py | 19 |  |  |  |
| method | nf_app.feature_router.FeatureRouter.__init__ | (self, rules: FeatureRuleSet \| None = None) |  | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/feature_router.py | 20 | instance |  |  |
| method | nf_app.feature_router.FeatureRouter.split_columns | (self, columns: Iterable[str]) -> FeatureSplit | FeatureSplit | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/feature_router.py | 23 | instance |  |  |
| module | nf_app.logging |  |  | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/logging.py |  |  |  |  |
| function | nf_app.logging.get_logger | (name: str = 'nf_app', run_context: RunContext \| None = None) -> logging.Logger | logging.Logger | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/logging.py | 26 |  |  |  |
| class | nf_app.logging.RunContext |  |  | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/logging.py | 8 |  |  |  |
| class | nf_app.logging._RunIdFilter |  |  | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/logging.py | 14 |  |  | logging.Filter |
| method | nf_app.logging._RunIdFilter.__init__ | (self, run_id: str) |  | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/logging.py | 15 | instance |  |  |
| method | nf_app.logging._RunIdFilter.filter | (self, record: logging.LogRecord) -> bool | bool | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/logging.py | 19 | instance |  |  |
| module | nf_app.cli |  |  | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/cli.py |  |  |  |  |
| function | nf_app.cli.main | (argv: list[str] \| None = None) -> int | int | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/cli.py | 8 |  |  |  |
| module | nf_app.preflight |  |  | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/preflight.py |  |  |  |  |
| function | nf_app.preflight.preflight | (df: pd.DataFrame) -> pd.DataFrame | pd.DataFrame | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/preflight.py | 9 |  |  |  |
| module | nf_app.model_runner |  |  | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/model_runner.py |  |  |  |  |
| function | nf_app.model_runner.fit_predict_neuralforecast | (df: pd.DataFrame, h: int, model_name: str = 'NHITS', futr_df: pd.DataFrame \| None = None, static_df: pd.DataFrame \| None = None, freq: str \| None = None) -> FitPredictResult | FitPredictResult | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/model_runner.py | 15 |  |  |  |
| class | nf_app.model_runner.FitPredictResult |  |  | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/model_runner.py | 11 |  |  |  |
| module | nf_app.config |  |  | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/config.py |  |  |  |  |
| class | nf_app.config.NFConfig |  |  | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/config.py | 8 |  |  |  |
| method | nf_app.config.NFConfig._getenv | (name: str, default: str \| None = None) -> str \| None | str \| None | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/config.py | 25 | staticmethod | staticmethod |  |
| method | nf_app.config.NFConfig.from_env | (cls, prefix: str = 'NF_') -> 'NFConfig' | 'NFConfig' | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/config.py | 32 | classmethod | classmethod |  |
| method | nf_app.config.NFConfig.is_dry | (self) -> bool | bool | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/config.py | 57 | instance |  |  |
| module | nf_app.transforms |  |  | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/transforms.py |  |  |  |  |
| function | nf_app.transforms.coerce_dtypes | (df: pd.DataFrame) -> pd.DataFrame | pd.DataFrame | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/transforms.py | 8 |  |  |  |
| module | nf_app |  |  | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/__init__.py |  |  |  |  |
| module | nf_app.feature_rules |  |  | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/feature_rules.py |  |  |  |  |
| class | nf_app.feature_rules.FeatureRuleSet |  |  | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/feature_rules.py | 7 |  |  |  |
| method | nf_app.feature_rules.FeatureRuleSet.from_mapping | (cls, mapping: dict[str, object]) -> 'FeatureRuleSet' | 'FeatureRuleSet' | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/feature_rules.py | 25 | classmethod | classmethod |  |
| module | nf_app.errors |  |  | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/errors.py |  |  |  |  |
| class | nf_app.errors.NFAppError |  |  | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/errors.py | 1 |  |  | Exception |
| class | nf_app.errors.DataError |  |  | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/errors.py | 5 |  |  | NFAppError |
| class | nf_app.errors.DBError |  |  | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/errors.py | 9 |  |  | NFAppError |
| class | nf_app.errors.ModelError |  |  | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/errors.py | 13 |  |  | NFAppError |
| module | nf_app.quality.basic_checks |  |  | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/quality/basic_checks.py |  |  |  |  |
| function | nf_app.quality.basic_checks.basic_checks | (df: pd.DataFrame) -> None | None | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/quality/basic_checks.py | 8 |  |  |  |
| module | nf_app.quality |  |  | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/quality/__init__.py |  |  |  |  |
| module | nf_app.builders.futr_builder |  |  | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/builders/futr_builder.py |  |  |  |  |
| function | nf_app.builders.futr_builder.build_futr_df | (raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame | pd.DataFrame | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/builders/futr_builder.py | 9 |  |  |  |
| function | nf_app.builders.futr_builder.build_future_dates | (last_ds: pd.Series, h: int, freq: str) -> pd.DataFrame | pd.DataFrame | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/builders/futr_builder.py | 30 |  |  |  |
| module | nf_app.builders.static_builder |  |  | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/builders/static_builder.py |  |  |  |  |
| function | nf_app.builders.static_builder.build_static_df | (raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame | pd.DataFrame | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/builders/static_builder.py | 8 |  |  |  |
| module | nf_app.builders |  |  | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/builders/__init__.py |  |  |  |  |
| module | nf_app.builders.df_builder |  |  | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/builders/df_builder.py |  |  |  |  |
| function | nf_app.builders.df_builder.build_df | (raw: pd.DataFrame, router: FeatureRouter) -> pd.DataFrame | pd.DataFrame | /mnt/e/env/ts/tsf/nf_app_pkg/src/nf_app/builders/df_builder.py | 12 |  |  |  |
