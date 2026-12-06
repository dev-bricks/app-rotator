"""Pytest root configuration anchoring basetemp relative to repository root."""

from __future__ import annotations


def pytest_configure(config) -> None:
    if config.option.basetemp is None:
        config.option.basetemp = str(config.rootpath / ".pytest_temp")
