"""Catálogo do ibge-microdados-fetcher, organizado por grupos de pesquisa.

Cada grupo é um ``dataset_id`` (norma de identificadores): pasta do bruto, pasta do lake
e página ``docs/datasets/<grupo>.md``. A R1 traz a PNAD Contínua trimestral:

- ``pnadc-trimestral``: os ZIPs trimestrais de microdados, **descobertos na listagem**
  do FTP do IBGE (sem ano final no código), mais o dicionário e o ``input`` (leiaute),
  que vão para ``_documentacao/pnadc-trimestral/``. É uma **coleção** (norma de
  identificadores, seção 4.3): o mesmo ZIP alimenta ``pnadc-trimestral`` (as 220
  variáveis) e ``pnadc-trimestral-pesos`` (os 200 pesos replicados), ver ``lake.py``;
- ``pnadc-deflatores``: o ZIP de deflatores do rendimento (planilha ``.xls``).

O Censo 2022 (e as demais pesquisas: POF, PNS, PeNSE, PNAD anual) entra depois como
outro grupo deste catálogo, com as suas próprias funções de descoberta.
"""

from __future__ import annotations

from typing import Any, Protocol

from ._catalog_base import DatasetEntry, GroupInfo
from .discover import (
    BASE_MICRODADOS,
    descobrir_deflatores,
    descobrir_leiaute,
    descobrir_trimestres,
)

__all__ = [
    "BASE_MICRODADOS",
    "DatasetEntry",
    "GROUPS",
    "GROUP_ALIASES",
    "GroupInfo",
    "list_datasets",
    "resolve_group",
]

GRUPO_TRIMESTRAL = "pnadc-trimestral"
GRUPO_DEFLATORES = "pnadc-deflatores"


class _Cliente(Protocol):
    def get(self, url: str, *args: Any, **kwargs: Any) -> Any: ...


# As entradas dos grupos vêm da fonte (``list_datasets``); aqui ficam só os nomes.
GROUPS: dict[str, dict[str, Any]] = {
    GRUPO_TRIMESTRAL: {
        "name": "PNAD Contínua trimestral (microdados, dicionário e leiaute)",
        "entries": [],
    },
    GRUPO_DEFLATORES: {
        "name": "PNAD Contínua: deflatores do rendimento",
        "entries": [],
    },
}

GROUP_ALIASES: dict[str, list[str]] = {
    "pnadc": [GRUPO_TRIMESTRAL, GRUPO_DEFLATORES],
    "trimestral": [GRUPO_TRIMESTRAL],
    "deflatores": [GRUPO_DEFLATORES],
}


def resolve_group(group: str) -> list[str]:
    """Os grupos que ``group`` (grupo ou apelido) nomeia, na ordem do catálogo."""
    if group in GROUPS:
        return [group]
    if group in GROUP_ALIASES:
        return list(GROUP_ALIASES[group])
    raise ValueError(f"Grupo desconhecido: {group!r}")


def _entradas(grupo: str, client: _Cliente, base: str) -> list[DatasetEntry]:
    if grupo == GRUPO_TRIMESTRAL:
        return [
            *descobrir_trimestres(client, grupo, base=base),
            *descobrir_leiaute(client, grupo, base=base),
        ]
    return descobrir_deflatores(grupo, base=base)


def list_datasets(
    group: str | None = None,
    *,
    client: _Cliente | None = None,
    base: str = BASE_MICRODADOS,
) -> list[dict[str, Any]]:
    """Entradas do catálogo, lidas da listagem do servidor.

    Args:
        group: Grupo ou apelido; ``None`` lista todos.
        client: Cliente HTTP do SDK (``default_client()``); sem ele, o cliente
            padrão do ``quantilica-core``.
        base: Pasta de microdados do servidor (os testes apontam para um servidor
            falso).

    Raises:
        ValueError: Grupo desconhecido.
        DescobertaError: A listagem não pôde ser lida (nunca devolve catálogo vazio
            em silêncio).
    """
    if client is None:
        from quantilica.core.http import HttpClient

        client = HttpClient(emulate_browser=True)
    grupos = list(GROUPS) if group is None else resolve_group(group)
    entradas: list[dict[str, Any]] = []
    for grupo in grupos:
        entradas.extend(e.to_dict() for e in _entradas(grupo, client, base))
    return entradas
