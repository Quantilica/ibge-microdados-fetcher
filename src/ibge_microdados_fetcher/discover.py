"""Descoberta dos arquivos da PNAD Contínua trimestral na listagem do FTP do IBGE.

O servidor publica um índice Apache (autoindex) por pasta: ``Microdados/`` tem uma
subpasta por ano (``2012/``, ``2013/``, ...) e cada uma tem os ZIPs dos trimestres.
O catálogo **não** fixa o ano final: ele lê a listagem, então o primeiro ZIP de 2027
aparece sozinho, no dia em que o IBGE o publicar.

Os nomes dos ZIPs mudaram de padrão e mudam na republicação (Fase 0 de 25/12/2026):

- até 2024, ``PNADC_TTAAAA_AAAAMMDD.zip``, com a data da última geração no nome
  (``PNADC_022024_20260324.zip``: o segundo trimestre de 2024, regerado em 24/03/2026);
- de 2025 em diante, ``PNADC_TTAAAA.zip``, sem data (``PNADC_022026.zip``).

Quando o IBGE regera um trimestre antigo, o nome **e** o ``Last-Modified`` mudam; o
nome antigo some do servidor (404). Por isso a chave do trimestre é ``(ano,
trimestre)`` e a URL vem sempre da listagem; a versão do arquivo é o ``Last-Modified``
(o carimbo ``@AAAAMMDD`` do bruto), que o ``sync`` confere com um ``HEAD``.

O módulo só fala com o servidor pelo cliente que recebe (``default_client()`` do SDK
em produção, um servidor falso nos testes).
"""

from __future__ import annotations

import html
import logging
import re
from dataclasses import dataclass
from typing import Any, Protocol

from ._catalog_base import DatasetEntry, make_entry

__all__ = [
    "BASE_MICRODADOS",
    "DESCRICAO_TRIMESTRAL",
    "DescobertaError",
    "ItemListagem",
    "descobrir_deflatores",
    "descobrir_leiaute",
    "descobrir_trimestres",
    "parse_autoindex",
]

logger = logging.getLogger("ibge_microdados_fetcher.discover")

#: Pasta dos microdados trimestrais no FTP do IBGE (autoindex).
BASE_MICRODADOS = (
    "https://ftp.ibge.gov.br/Trabalho_e_Rendimento/"
    "Pesquisa_Nacional_por_Amostra_de_Domicilios_continua/Trimestral/Microdados/"
)

DESCRICAO_TRIMESTRAL = "PNAD Contínua trimestral"

_LINHA = re.compile(
    r'<td[^>]*><a href="(?P<href>[^"]+)">[^<]*</a>\s*</td>'
    r"\s*<td[^>]*>(?P<data>[^<]*)</td>"
    r"\s*<td[^>]*>(?P<tamanho>[^<]*)</td>",
    re.IGNORECASE,
)
_ANO = re.compile(r"^(\d{4})/$")
_ZIP_TRIMESTRE = re.compile(
    r"^PNADC_(?P<tri>0[1-4])(?P<ano>\d{4})(?:_(?P<data>\d{8}))?\.zip$", re.IGNORECASE
)
_LEIAUTE = re.compile(r"^Dicionario_e_input(?:_(?P<data>\d{8}))?\.zip$", re.IGNORECASE)


class DescobertaError(RuntimeError):
    """A listagem do servidor não pôde ser lida ou não parece uma listagem."""


class _Cliente(Protocol):
    def get(self, url: str, *args: Any, **kwargs: Any) -> Any: ...


@dataclass(frozen=True)
class ItemListagem:
    """Uma linha do índice do servidor."""

    nome: str
    modificado: str
    tamanho: str

    @property
    def diretorio(self) -> bool:
        """``True`` para uma subpasta (o nome termina em ``/``)."""
        return self.nome.endswith("/")


def parse_autoindex(texto: str) -> list[ItemListagem]:
    """Linhas de arquivo e de pasta de um índice Apache (a pasta-mãe não entra)."""
    itens: list[ItemListagem] = []
    for achado in _LINHA.finditer(texto):
        href = html.unescape(achado["href"])
        if href.startswith(("?", "/")) or "://" in href:
            continue  # cabeçalho de ordenação, pasta-mãe, link externo
        itens.append(
            ItemListagem(
                nome=href,
                modificado=html.unescape(achado["data"]).strip(),
                tamanho=html.unescape(achado["tamanho"]).strip(),
            )
        )
    return itens


def _listar(client: _Cliente, url: str) -> list[ItemListagem]:
    """Lê e interpreta uma pasta do servidor.

    Uma resposta ``200`` sem nenhuma linha (página de manutenção, mudança de formato)
    é erro, não "pasta vazia": o catálogo vazio faria o ``sync`` não baixar nada em
    silêncio.
    """
    try:
        resposta = client.get(url)
        corpo = resposta.content.decode("latin-1")
    except Exception as exc:
        raise DescobertaError(f"não consegui listar {url}: {exc}") from exc
    itens = parse_autoindex(corpo)
    if not itens:
        raise DescobertaError(
            f"a listagem de {url} não trouxe nenhuma linha "
            "(página de manutenção ou formato novo?)"
        )
    return itens


def _mais_recente(itens: list[ItemListagem]) -> ItemListagem:
    # ``AAAA-MM-DD HH:MM`` ordena como texto; o nome desempata.
    return max(itens, key=lambda item: (item.modificado, item.nome))


def descobrir_trimestres(
    client: _Cliente,
    grupo: str,
    *,
    base: str = BASE_MICRODADOS,
) -> list[DatasetEntry]:
    """Uma entrada por trimestre publicado, lida da listagem (sem ano final fixo).

    Percorre ``<base>`` (as pastas de ano) e cada pasta de ano (os ZIPs). Um ZIP cujo
    nome não segue o padrão, ou cujo ano não bate com a pasta, é avisado no log e
    ignorado: nunca vira entrada com ano chutado. Dois ZIPs do mesmo trimestre na
    mesma pasta (a versão velha ao lado da nova) ficam com o mais recente.

    Raises:
        DescobertaError: A listagem não pôde ser lida ou veio sem linhas.
    """
    base = base if base.endswith("/") else base + "/"
    anos = sorted(
        int(achado[1])
        for item in _listar(client, base)
        if item.diretorio and (achado := _ANO.match(item.nome))
    )
    if not anos:
        raise DescobertaError(f"{base} não lista nenhuma pasta de ano")

    entradas: list[DatasetEntry] = []
    for ano in anos:
        por_trimestre: dict[int, list[ItemListagem]] = {}
        for item in _listar(client, f"{base}{ano}/"):
            if item.diretorio or not item.nome.lower().endswith(".zip"):
                continue
            achado = _ZIP_TRIMESTRE.match(item.nome)
            if achado is None or int(achado["ano"]) != ano:
                logger.warning(
                    "ibge-microdados: %s/%s não é um ZIP de trimestre conhecido: "
                    "ignorado",
                    ano,
                    item.nome,
                )
                continue
            por_trimestre.setdefault(int(achado["tri"]), []).append(item)
        for trimestre in sorted(por_trimestre):
            item = _mais_recente(por_trimestre[trimestre])
            entradas.append(
                make_entry(
                    grupo,
                    name=f"{DESCRICAO_TRIMESTRAL} {ano}-T{trimestre}",
                    url=f"{base}{ano}/{item.nome}",
                    ext="zip",
                    year=ano,
                    quarter=trimestre,
                )
            )
    if not entradas:
        raise DescobertaError(f"{base} não lista nenhum ZIP de trimestre")
    return entradas


def descobrir_leiaute(
    client: _Cliente,
    grupo: str,
    *,
    base: str = BASE_MICRODADOS,
) -> list[DatasetEntry]:
    """O ZIP do dicionário e do ``input`` (leiaute) mais recente de ``Documentacao``.

    O IBGE nomeia o ZIP com a data (``Dicionario_e_input_20221031.zip``) e já o
    trocou por uma versão corrigida (31/10/2022: cabeçalho duplicado no ``input``).
    Com mais de um na pasta, vale o mais recente.
    """
    base = base if base.endswith("/") else base + "/"
    candidatos = [
        item
        for item in _listar(client, f"{base}Documentacao/")
        if not item.diretorio and _LEIAUTE.match(item.nome)
    ]
    if not candidatos:
        raise DescobertaError(
            f"{base}Documentacao/ não lista o ZIP do dicionário e do input"
        )
    item = _mais_recente(candidatos)
    return [
        make_entry(
            grupo,
            name="PNAD Contínua trimestral: dicionário e input (leiaute)",
            url=f"{base}Documentacao/{item.nome}",
            ext="zip",
            slug="dicionario-e-input",
            documentacao=True,
        )
    ]


def descobrir_deflatores(
    grupo: str,
    *,
    base: str = BASE_MICRODADOS,
) -> list[DatasetEntry]:
    """O ZIP de deflatores: nome fixo (``Deflatores.zip``), conteúdo que cresce."""
    base = base if base.endswith("/") else base + "/"
    return [
        make_entry(
            grupo,
            name="PNAD Contínua: deflatores do rendimento",
            url=f"{base}Documentacao/Deflatores.zip",
            ext="zip",
        )
    ]
