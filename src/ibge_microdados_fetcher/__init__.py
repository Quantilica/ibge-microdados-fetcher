"""Coletor e conversor Lake Hive dos microdados do IBGE (PNAD Contínua trimestral)."""

from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("ibge-microdados-fetcher")
except PackageNotFoundError:
    __version__ = "0.0.0"

__all__ = ["__version__"]
