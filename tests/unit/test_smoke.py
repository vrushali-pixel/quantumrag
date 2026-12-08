"""Smoke test: the app package imports and the toolchain runs."""

import app


def test_app_imports() -> None:
    assert app.__doc__ is not None
