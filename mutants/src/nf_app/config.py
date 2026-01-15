from __future__ import annotations

import os
from dataclasses import dataclass
from inspect import signature as _mutmut_signature
from typing import Annotated
from typing import Callable
from typing import ClassVar


MutantDict = Annotated[dict[str, Callable], "Mutant"]


def _mutmut_trampoline(orig, mutants, call_args, call_kwargs, self_arg = None):
    """Forward call to original or mutated function, depending on the environment"""
    import os
    mutant_under_test = os.environ['MUTANT_UNDER_TEST']
    if mutant_under_test == 'fail':
        from mutmut.__main__ import MutmutProgrammaticFailException
        raise MutmutProgrammaticFailException('Failed programmatically')      
    elif mutant_under_test == 'stats':
        from mutmut.__main__ import record_trampoline_hit
        record_trampoline_hit(orig.__module__ + '.' + orig.__name__)
        result = orig(*call_args, **call_kwargs)
        return result
    prefix = orig.__module__ + '.' + orig.__name__ + '__mutmut_'
    if not mutant_under_test.startswith(prefix):
        result = orig(*call_args, **call_kwargs)
        return result
    mutant_name = mutant_under_test.rpartition('.')[-1]
    if self_arg is not None:
        # call to a class method where self is not bound
        result = mutants[mutant_name](self_arg, *call_args, **call_kwargs)
    else:
        result = mutants[mutant_name](*call_args, **call_kwargs)
    return result


@dataclass(frozen=True)
class NFConfig:
    """設定（Config）。

    まずは環境変数（environment variables）だけで成立する最小形にしています。
    将来、.env / YAML / DB（PostgreSQL）などへ拡張しても、
    この dataclass を“単一の真実（single source of truth）”として扱う想定です。
    """

    run_mode: str = "prod"  # prod / dry
    artifact_root: str = "./artifacts"
    timezone: str = "Asia/Tokyo"

    # DB は optional（ユニットテストでは使わない）
    model_db_url: str | None = None
    dataset_db_url: str | None = None

    @staticmethod
    def _getenv(name: str, default: str | None = None) -> str | None:
        v = os.getenv(name)
        if v is None or v == "":
            return default
        return v

    @classmethod
    def from_env(cls, prefix: str = "NF_") -> "NFConfig":
        """環境変数から設定を生成します。

        例：
          - NF_RUN_MODE
          - NF_ARTIFACT_ROOT
          - NF_MODEL_DB_URL
          - NF_DATASET_DB_URL
        """

        run_mode = cls._getenv(prefix + "RUN_MODE", "prod")
        artifact_root = cls._getenv(prefix + "ARTIFACT_ROOT", "./artifacts")
        timezone = cls._getenv(prefix + "TIMEZONE", "Asia/Tokyo")

        model_db_url = cls._getenv(prefix + "MODEL_DB_URL", None)
        dataset_db_url = cls._getenv(prefix + "DATASET_DB_URL", None)

        return cls(
            run_mode=str(run_mode),
            artifact_root=str(artifact_root),
            timezone=str(timezone),
            model_db_url=model_db_url,
            dataset_db_url=dataset_db_url,
        )

    def is_dry(self) -> bool:
        return self.run_mode.lower() in {"dry", "dry-run", "dry_run"}
