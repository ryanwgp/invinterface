"""Phase 0 placeholder so CI has something to run. Replaced by real tests in Phase 5."""

import sys


def test_python_version():
    assert sys.version_info >= (3, 12)


def test_core_imports():
    import numpy  # noqa: F401
    import pandas  # noqa: F401
