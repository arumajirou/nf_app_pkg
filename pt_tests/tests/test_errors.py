from __future__ import annotations

from nf_app.errors import DBError, DataError, ModelError, NFAppError


def test_errors_inherit_from_nfapperror():
    assert issubclass(DataError, NFAppError)
    assert issubclass(DBError, NFAppError)
    assert issubclass(ModelError, NFAppError)
