"""Shared types and helper constructors for ibge-microdados-fetcher catalogs.

O ``group`` é o ``dataset_id``: kebab-case, sem período e sem repetir o id da fonte
(``ibge-microdados``).
Ele é também o nome da pasta do bruto, da pasta do lake e da página
``docs/datasets``. O ``id`` da entrada não se escreve à mão: é o nome do arquivo bruto
sem o carimbo e sem a extensão, calculado por ``entry_id`` (norma de identificadores
de dataset).
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any

from quantilica.core.identifiers import entry_id
from quantilica.core.storage import format_partition_token


@dataclass(frozen=True)
class DatasetEntry:
    """Represents a single dataset entry to be downloaded."""

    id: str
    name: str
    url: str
    ext: str
    group: str
    source: str = "ibge-microdados"
    year: int | None = None
    quarter: int | None = None
    month: int | None = None
    slug: str | None = None
    documentacao: bool = False
    """Documento oficial do grupo (dicionário, leiaute): vai para ``_documentacao/``."""

    def to_dict(self) -> dict[str, Any]:
        """Convert entry to dict."""
        return asdict(self)


@dataclass(frozen=True)
class GroupInfo:
    """Represents a logical group of dataset entries."""

    name: str
    entries: list[DatasetEntry]

    def to_dict(self) -> dict[str, Any]:
        """Convert group to dict."""
        return {
            "name": self.name,
            "entries": [e.to_dict() for e in self.entries],
        }


def make_entry(
    group: str,
    *,
    name: str,
    url: str,
    ext: str = "csv",
    year: int | None = None,
    quarter: int | None = None,
    slug: str | None = None,
    documentacao: bool = False,
) -> DatasetEntry:
    """Construct an entry whose ``id`` is computed from folder, partition and slug."""
    token = format_partition_token({"year": year, "quarter": quarter})
    return DatasetEntry(
        id=entry_id(group, token, slug),
        name=name,
        url=url,
        ext=ext,
        group=group,
        year=year,
        quarter=quarter,
        slug=slug,
        documentacao=documentacao,
    )


def static_dataset(
    group: str,
    *,
    name: str,
    url: str,
    ext: str = "csv",
    slug: str | None = None,
    documentacao: bool = False,
) -> DatasetEntry:
    """Construct a static (single-file) dataset entry.

    Use ``slug`` para distinguir arquivos remotos diferentes dentro do mesmo grupo.
    """
    return make_entry(
        group, name=name, url=url, ext=ext, slug=slug, documentacao=documentacao
    )
