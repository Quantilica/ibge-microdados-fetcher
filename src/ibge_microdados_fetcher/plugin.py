"""Typer plugin for quantilica-cli integration."""

from __future__ import annotations

import datetime as dt
from pathlib import Path
from typing import Any

from quantilica.cli.sdk import FetcherApp, make_resolve_groups
from quantilica.core.http import HttpClient
from quantilica.core.lazy_convert import lazy_lake_convert
from quantilica.core.registry import FetcherInfo
from quantilica.core.sync import FreshnessPolicy

from . import catalog
from .catalog import GROUP_ALIASES, GROUPS
from .storage import path_for

resolve_groups = make_resolve_groups(GROUPS, GROUP_ALIASES)


def path_builder(
    output_dir: Path, entry: dict[str, Any], last_modified: dt.date | None
) -> Path:
    """Build local storage path for a dataset entry."""
    return path_for(output_dir, entry, last_modified)


def list_datasets(group: str | None = None) -> list[dict[str, Any]]:
    """Entradas do catálogo, lidas da listagem do FTP pelo cliente do ``fetcher``.

    O catálogo não fixa ano final: cada chamada lê a listagem do servidor (uma
    requisição por pasta de ano, com a política de taxa do cliente), e uma listagem
    que não pode ser lida é erro, não catálogo vazio.
    """
    client = fetcher.client
    if not isinstance(client, HttpClient):
        raise TypeError("o catálogo do IBGE lê a listagem por HTTP")
    return catalog.list_datasets(group, client=client)


fetcher = FetcherApp(
    name="ibge-microdados",
    help=(
        "Coletor e conversor Lake Hive dos microdados do IBGE (PNAD "
        "Contínua trimestral)"
    ),
    info=FetcherInfo(
        id="ibge-microdados",
        nome="Instituto Brasileiro de Geografia e Estatística (microdados)",
        orgao="Instituto Brasileiro de Geografia e Estatística (IBGE)",
        licenca=(
            "Sem licença declarada; dados públicos pela Lei 12.527/2011 "
            "(LAI) e Decreto 8.777/2016"
        ),
        homepage="https://www.ibge.gov.br/estatisticas/downloads-estatisticas.html",
        cadencia="quarterly",
        dominio="trabalho",
    ),
    groups_dict=GROUPS,
    aliases_dict=GROUP_ALIASES,
    list_datasets=list_datasets,
    path_builder=path_builder,
    # Fase 0 de 25/12/2026: o FTP do IBGE (Apache estático) responde HEAD 200 com
    # Last-Modified, ETag (tamanho-mtime) e Content-Length, e aceita Range (206). Um
    # trimestre reponderado muda de Last-Modified (e, até 2024, de nome): é versão nova.
    freshness_policy=FreshnessPolicy.HEAD_OR_MANIFEST,
    # Sem default_output: a saída padrão (/data/<id>) é a do SDK.
)


convert = lazy_lake_convert(
    "ibge_microdados_fetcher",
    install_name="ibge-microdados",
    doc="Converte o bruto de ibge-microdados para o lake Hive (Parquet).",
)


fetcher.command_convert(convert)
fetcher.command_pipeline(convert)


app = fetcher.app
