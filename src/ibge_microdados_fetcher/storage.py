"""File location management for ibge-microdados-fetcher."""

from __future__ import annotations

from collections.abc import Mapping
from datetime import date, datetime
from pathlib import Path
from typing import Any

from quantilica.core.storage import ConventionalDataRepository

#: Pasta, na raiz do bruto, dos documentos oficiais (norma de identificadores, seção 5).
PASTA_DOCUMENTACAO = "_documentacao"


class DataRepository(ConventionalDataRepository):
    """Manages local storage for ibge-microdados-fetcher raw files.

    O caminho vem de ``ConventionalDataRepository`` (``quantilica-core``):
    cada dataset tem uma pasta com o nome do ``group`` (o ``dataset_id``) e o arquivo
    segue ``<pasta>_<token>[_<slug>]@<carimbo>.<ext>``; o token vem de
    ``format_partition_token`` (``2026-T3`` para o terceiro trimestre de 2026). O id da
    entrada é esse nome sem o carimbo e sem a extensão
    (``quantilica.core.identifiers.entry_id``). Não sobrescreva ``path_for_entry``: a
    convenção é a do core.
    """

    def __init__(self, root: Path | str) -> None:
        super().__init__(root)


def path_for(
    root: Path | str,
    entry: Mapping[str, Any],
    last_modified: date | datetime | None = None,
) -> Path:
    """Caminho local do arquivo bruto da entrada.

    Um documento oficial (``documentacao`` na entrada: o ZIP do dicionário e do
    ``input``) leva o nome da convenção, mas fica em ``_documentacao/<grupo>/``,
    separado das pastas de dados.
    """
    repo = DataRepository(root)
    caminho = repo.path_for_entry(entry, last_modified=last_modified)
    if not entry.get("documentacao"):
        return caminho
    return repo.storage.path_for(
        f"{PASTA_DOCUMENTACAO}/{entry['group']}/{caminho.name}"
    )
