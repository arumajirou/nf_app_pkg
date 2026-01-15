class NFAppError(Exception):
    """nf_app の基底例外（base exception）。"""


class DataError(NFAppError):
    """データ（data）由来の失敗。"""


class DBError(NFAppError):
    """DB（database）由来の失敗。"""


class ModelError(NFAppError):
    """モデル（model）由来の失敗。"""
