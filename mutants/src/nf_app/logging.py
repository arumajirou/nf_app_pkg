from __future__ import annotations

import logging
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
class RunContext:
    """run_id をログに差し込むためのコンテキスト（context）。"""

    run_id: str


class _RunIdFilter(logging.Filter):
    def xǁ_RunIdFilterǁ__init____mutmut_orig(self, run_id: str):
        super().__init__()
        self._run_id = run_id
    def xǁ_RunIdFilterǁ__init____mutmut_1(self, run_id: str):
        super().__init__()
        self._run_id = None
    
    xǁ_RunIdFilterǁ__init____mutmut_mutants : ClassVar[MutantDict] = {
    'xǁ_RunIdFilterǁ__init____mutmut_1': xǁ_RunIdFilterǁ__init____mutmut_1
    }
    
    def __init__(self, *args, **kwargs):
        result = _mutmut_trampoline(object.__getattribute__(self, "xǁ_RunIdFilterǁ__init____mutmut_orig"), object.__getattribute__(self, "xǁ_RunIdFilterǁ__init____mutmut_mutants"), args, kwargs, self)
        return result 
    
    __init__.__signature__ = _mutmut_signature(xǁ_RunIdFilterǁ__init____mutmut_orig)
    xǁ_RunIdFilterǁ__init____mutmut_orig.__name__ = 'xǁ_RunIdFilterǁ__init__'

    def xǁ_RunIdFilterǁfilter__mutmut_orig(self, record: logging.LogRecord) -> bool:
        # 既に run_id がある場合は尊重
        if not hasattr(record, "run_id"):
            record.run_id = self._run_id
        return True

    def xǁ_RunIdFilterǁfilter__mutmut_1(self, record: logging.LogRecord) -> bool:
        # 既に run_id がある場合は尊重
        if hasattr(record, "run_id"):
            record.run_id = self._run_id
        return True

    def xǁ_RunIdFilterǁfilter__mutmut_2(self, record: logging.LogRecord) -> bool:
        # 既に run_id がある場合は尊重
        if not hasattr(None, "run_id"):
            record.run_id = self._run_id
        return True

    def xǁ_RunIdFilterǁfilter__mutmut_3(self, record: logging.LogRecord) -> bool:
        # 既に run_id がある場合は尊重
        if not hasattr(record, None):
            record.run_id = self._run_id
        return True

    def xǁ_RunIdFilterǁfilter__mutmut_4(self, record: logging.LogRecord) -> bool:
        # 既に run_id がある場合は尊重
        if not hasattr("run_id"):
            record.run_id = self._run_id
        return True

    def xǁ_RunIdFilterǁfilter__mutmut_5(self, record: logging.LogRecord) -> bool:
        # 既に run_id がある場合は尊重
        if not hasattr(record, ):
            record.run_id = self._run_id
        return True

    def xǁ_RunIdFilterǁfilter__mutmut_6(self, record: logging.LogRecord) -> bool:
        # 既に run_id がある場合は尊重
        if not hasattr(record, "XXrun_idXX"):
            record.run_id = self._run_id
        return True

    def xǁ_RunIdFilterǁfilter__mutmut_7(self, record: logging.LogRecord) -> bool:
        # 既に run_id がある場合は尊重
        if not hasattr(record, "RUN_ID"):
            record.run_id = self._run_id
        return True

    def xǁ_RunIdFilterǁfilter__mutmut_8(self, record: logging.LogRecord) -> bool:
        # 既に run_id がある場合は尊重
        if not hasattr(record, "run_id"):
            record.run_id = None
        return True

    def xǁ_RunIdFilterǁfilter__mutmut_9(self, record: logging.LogRecord) -> bool:
        # 既に run_id がある場合は尊重
        if not hasattr(record, "run_id"):
            record.run_id = self._run_id
        return False
    
    xǁ_RunIdFilterǁfilter__mutmut_mutants : ClassVar[MutantDict] = {
    'xǁ_RunIdFilterǁfilter__mutmut_1': xǁ_RunIdFilterǁfilter__mutmut_1, 
        'xǁ_RunIdFilterǁfilter__mutmut_2': xǁ_RunIdFilterǁfilter__mutmut_2, 
        'xǁ_RunIdFilterǁfilter__mutmut_3': xǁ_RunIdFilterǁfilter__mutmut_3, 
        'xǁ_RunIdFilterǁfilter__mutmut_4': xǁ_RunIdFilterǁfilter__mutmut_4, 
        'xǁ_RunIdFilterǁfilter__mutmut_5': xǁ_RunIdFilterǁfilter__mutmut_5, 
        'xǁ_RunIdFilterǁfilter__mutmut_6': xǁ_RunIdFilterǁfilter__mutmut_6, 
        'xǁ_RunIdFilterǁfilter__mutmut_7': xǁ_RunIdFilterǁfilter__mutmut_7, 
        'xǁ_RunIdFilterǁfilter__mutmut_8': xǁ_RunIdFilterǁfilter__mutmut_8, 
        'xǁ_RunIdFilterǁfilter__mutmut_9': xǁ_RunIdFilterǁfilter__mutmut_9
    }
    
    def filter(self, *args, **kwargs):
        result = _mutmut_trampoline(object.__getattribute__(self, "xǁ_RunIdFilterǁfilter__mutmut_orig"), object.__getattribute__(self, "xǁ_RunIdFilterǁfilter__mutmut_mutants"), args, kwargs, self)
        return result 
    
    filter.__signature__ = _mutmut_signature(xǁ_RunIdFilterǁfilter__mutmut_orig)
    xǁ_RunIdFilterǁfilter__mutmut_orig.__name__ = 'xǁ_RunIdFilterǁfilter'


def x_get_logger__mutmut_orig(name: str = "nf_app", run_context: RunContext | None = None) -> logging.Logger:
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


def x_get_logger__mutmut_1(name: str = "XXnf_appXX", run_context: RunContext | None = None) -> logging.Logger:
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


def x_get_logger__mutmut_2(name: str = "NF_APP", run_context: RunContext | None = None) -> logging.Logger:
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


def x_get_logger__mutmut_3(name: str = "nf_app", run_context: RunContext | None = None) -> logging.Logger:
    """標準 logger を返します。

    - 2重ハンドラを避ける（idempotent）
    - run_id を LogRecord に付与
    """

    logger = None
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


def x_get_logger__mutmut_4(name: str = "nf_app", run_context: RunContext | None = None) -> logging.Logger:
    """標準 logger を返します。

    - 2重ハンドラを避ける（idempotent）
    - run_id を LogRecord に付与
    """

    logger = logging.getLogger(None)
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


def x_get_logger__mutmut_5(name: str = "nf_app", run_context: RunContext | None = None) -> logging.Logger:
    """標準 logger を返します。

    - 2重ハンドラを避ける（idempotent）
    - run_id を LogRecord に付与
    """

    logger = logging.getLogger(name)
    logger.setLevel(None)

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


def x_get_logger__mutmut_6(name: str = "nf_app", run_context: RunContext | None = None) -> logging.Logger:
    """標準 logger を返します。

    - 2重ハンドラを避ける（idempotent）
    - run_id を LogRecord に付与
    """

    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    if any(isinstance(h, logging.StreamHandler) for h in logger.handlers):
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


def x_get_logger__mutmut_7(name: str = "nf_app", run_context: RunContext | None = None) -> logging.Logger:
    """標準 logger を返します。

    - 2重ハンドラを避ける（idempotent）
    - run_id を LogRecord に付与
    """

    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    if not any(None):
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


def x_get_logger__mutmut_8(name: str = "nf_app", run_context: RunContext | None = None) -> logging.Logger:
    """標準 logger を返します。

    - 2重ハンドラを避ける（idempotent）
    - run_id を LogRecord に付与
    """

    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    if not any(isinstance(h, logging.StreamHandler) for h in logger.handlers):
        handler = None
        fmt = logging.Formatter("%(asctime)s %(levelname)s [run_id=%(run_id)s] %(name)s: %(message)s")
        handler.setFormatter(fmt)
        logger.addHandler(handler)

    # 既存フィルタがあれば置換しない（多重付与を避ける）
    if run_context is not None:
        has_run_filter = any(isinstance(f, _RunIdFilter) for f in logger.filters)
        if not has_run_filter:
            logger.addFilter(_RunIdFilter(run_context.run_id))

    return logger


def x_get_logger__mutmut_9(name: str = "nf_app", run_context: RunContext | None = None) -> logging.Logger:
    """標準 logger を返します。

    - 2重ハンドラを避ける（idempotent）
    - run_id を LogRecord に付与
    """

    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    if not any(isinstance(h, logging.StreamHandler) for h in logger.handlers):
        handler = logging.StreamHandler()
        fmt = None
        handler.setFormatter(fmt)
        logger.addHandler(handler)

    # 既存フィルタがあれば置換しない（多重付与を避ける）
    if run_context is not None:
        has_run_filter = any(isinstance(f, _RunIdFilter) for f in logger.filters)
        if not has_run_filter:
            logger.addFilter(_RunIdFilter(run_context.run_id))

    return logger


def x_get_logger__mutmut_10(name: str = "nf_app", run_context: RunContext | None = None) -> logging.Logger:
    """標準 logger を返します。

    - 2重ハンドラを避ける（idempotent）
    - run_id を LogRecord に付与
    """

    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    if not any(isinstance(h, logging.StreamHandler) for h in logger.handlers):
        handler = logging.StreamHandler()
        fmt = logging.Formatter(None)
        handler.setFormatter(fmt)
        logger.addHandler(handler)

    # 既存フィルタがあれば置換しない（多重付与を避ける）
    if run_context is not None:
        has_run_filter = any(isinstance(f, _RunIdFilter) for f in logger.filters)
        if not has_run_filter:
            logger.addFilter(_RunIdFilter(run_context.run_id))

    return logger


def x_get_logger__mutmut_11(name: str = "nf_app", run_context: RunContext | None = None) -> logging.Logger:
    """標準 logger を返します。

    - 2重ハンドラを避ける（idempotent）
    - run_id を LogRecord に付与
    """

    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    if not any(isinstance(h, logging.StreamHandler) for h in logger.handlers):
        handler = logging.StreamHandler()
        fmt = logging.Formatter("XX%(asctime)s %(levelname)s [run_id=%(run_id)s] %(name)s: %(message)sXX")
        handler.setFormatter(fmt)
        logger.addHandler(handler)

    # 既存フィルタがあれば置換しない（多重付与を避ける）
    if run_context is not None:
        has_run_filter = any(isinstance(f, _RunIdFilter) for f in logger.filters)
        if not has_run_filter:
            logger.addFilter(_RunIdFilter(run_context.run_id))

    return logger


def x_get_logger__mutmut_12(name: str = "nf_app", run_context: RunContext | None = None) -> logging.Logger:
    """標準 logger を返します。

    - 2重ハンドラを避ける（idempotent）
    - run_id を LogRecord に付与
    """

    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    if not any(isinstance(h, logging.StreamHandler) for h in logger.handlers):
        handler = logging.StreamHandler()
        fmt = logging.Formatter("%(ASCTIME)S %(LEVELNAME)S [RUN_ID=%(RUN_ID)S] %(NAME)S: %(MESSAGE)S")
        handler.setFormatter(fmt)
        logger.addHandler(handler)

    # 既存フィルタがあれば置換しない（多重付与を避ける）
    if run_context is not None:
        has_run_filter = any(isinstance(f, _RunIdFilter) for f in logger.filters)
        if not has_run_filter:
            logger.addFilter(_RunIdFilter(run_context.run_id))

    return logger


def x_get_logger__mutmut_13(name: str = "nf_app", run_context: RunContext | None = None) -> logging.Logger:
    """標準 logger を返します。

    - 2重ハンドラを避ける（idempotent）
    - run_id を LogRecord に付与
    """

    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    if not any(isinstance(h, logging.StreamHandler) for h in logger.handlers):
        handler = logging.StreamHandler()
        fmt = logging.Formatter("%(asctime)s %(levelname)s [run_id=%(run_id)s] %(name)s: %(message)s")
        handler.setFormatter(None)
        logger.addHandler(handler)

    # 既存フィルタがあれば置換しない（多重付与を避ける）
    if run_context is not None:
        has_run_filter = any(isinstance(f, _RunIdFilter) for f in logger.filters)
        if not has_run_filter:
            logger.addFilter(_RunIdFilter(run_context.run_id))

    return logger


def x_get_logger__mutmut_14(name: str = "nf_app", run_context: RunContext | None = None) -> logging.Logger:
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
        logger.addHandler(None)

    # 既存フィルタがあれば置換しない（多重付与を避ける）
    if run_context is not None:
        has_run_filter = any(isinstance(f, _RunIdFilter) for f in logger.filters)
        if not has_run_filter:
            logger.addFilter(_RunIdFilter(run_context.run_id))

    return logger


def x_get_logger__mutmut_15(name: str = "nf_app", run_context: RunContext | None = None) -> logging.Logger:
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
    if run_context is None:
        has_run_filter = any(isinstance(f, _RunIdFilter) for f in logger.filters)
        if not has_run_filter:
            logger.addFilter(_RunIdFilter(run_context.run_id))

    return logger


def x_get_logger__mutmut_16(name: str = "nf_app", run_context: RunContext | None = None) -> logging.Logger:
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
        has_run_filter = None
        if not has_run_filter:
            logger.addFilter(_RunIdFilter(run_context.run_id))

    return logger


def x_get_logger__mutmut_17(name: str = "nf_app", run_context: RunContext | None = None) -> logging.Logger:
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
        has_run_filter = any(None)
        if not has_run_filter:
            logger.addFilter(_RunIdFilter(run_context.run_id))

    return logger


def x_get_logger__mutmut_18(name: str = "nf_app", run_context: RunContext | None = None) -> logging.Logger:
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
        if has_run_filter:
            logger.addFilter(_RunIdFilter(run_context.run_id))

    return logger


def x_get_logger__mutmut_19(name: str = "nf_app", run_context: RunContext | None = None) -> logging.Logger:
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
            logger.addFilter(None)

    return logger


def x_get_logger__mutmut_20(name: str = "nf_app", run_context: RunContext | None = None) -> logging.Logger:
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
            logger.addFilter(_RunIdFilter(None))

    return logger

x_get_logger__mutmut_mutants : ClassVar[MutantDict] = {
'x_get_logger__mutmut_1': x_get_logger__mutmut_1, 
    'x_get_logger__mutmut_2': x_get_logger__mutmut_2, 
    'x_get_logger__mutmut_3': x_get_logger__mutmut_3, 
    'x_get_logger__mutmut_4': x_get_logger__mutmut_4, 
    'x_get_logger__mutmut_5': x_get_logger__mutmut_5, 
    'x_get_logger__mutmut_6': x_get_logger__mutmut_6, 
    'x_get_logger__mutmut_7': x_get_logger__mutmut_7, 
    'x_get_logger__mutmut_8': x_get_logger__mutmut_8, 
    'x_get_logger__mutmut_9': x_get_logger__mutmut_9, 
    'x_get_logger__mutmut_10': x_get_logger__mutmut_10, 
    'x_get_logger__mutmut_11': x_get_logger__mutmut_11, 
    'x_get_logger__mutmut_12': x_get_logger__mutmut_12, 
    'x_get_logger__mutmut_13': x_get_logger__mutmut_13, 
    'x_get_logger__mutmut_14': x_get_logger__mutmut_14, 
    'x_get_logger__mutmut_15': x_get_logger__mutmut_15, 
    'x_get_logger__mutmut_16': x_get_logger__mutmut_16, 
    'x_get_logger__mutmut_17': x_get_logger__mutmut_17, 
    'x_get_logger__mutmut_18': x_get_logger__mutmut_18, 
    'x_get_logger__mutmut_19': x_get_logger__mutmut_19, 
    'x_get_logger__mutmut_20': x_get_logger__mutmut_20
}

def get_logger(*args, **kwargs):
    result = _mutmut_trampoline(x_get_logger__mutmut_orig, x_get_logger__mutmut_mutants, args, kwargs)
    return result 

get_logger.__signature__ = _mutmut_signature(x_get_logger__mutmut_orig)
x_get_logger__mutmut_orig.__name__ = 'x_get_logger'
