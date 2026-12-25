"""Leiaute (posição e largura) do arquivo de microdados da PNAD Contínua trimestral.

O leiaute oficial é o ``input_PNADC_trimestral.txt`` do ZIP ``Dicionario_e_input_*.zip``
(programa de leitura em SAS: ``@0001 Ano $4.``). O ``sync`` o guarda em
``_documentacao/pnadc-trimestral/``; a conversão o lê de lá, com o leitor de largura
fixa do ``quantilica-analytics`` (:func:`layout_from_sas_input`).

**Versão de leiaute.** O IBGE publica um dicionário único para todos os trimestres e
mantém as mesmas variáveis em todos (as que não se aplicam a um período ficam em
branco), mas já trocou o ``input`` (31/10/2022: cabeçalho duplicado) e pode acrescentar
variáveis. Cada ZIP do ``input`` é uma **versão**, identificada pelo carimbo
``@AAAAMMDD``. A conversão confere a largura do registro do arquivo de dados com a de
cada versão e usa a mais recente que bate; nenhuma bate, é erro (o leiaute mudou e
precisa ser lido antes de converter).
"""

from __future__ import annotations

import re
import zipfile
from dataclasses import dataclass
from pathlib import Path

from quantilica.analytics.fixed_width import FixedField, layout_from_sas_input
from quantilica.analytics.lake import LakeError

__all__ = [
    "PASTA_LEIAUTE",
    "Leiaute",
    "escolher_leiaute",
    "leiautes_do_bruto",
    "parse_leiaute",
]

#: Pasta do ``input``, relativa à raiz do bruto.
PASTA_LEIAUTE = Path("_documentacao") / "pnadc-trimestral"

_CARIMBO = re.compile(r"@(\d{8})(?:T\d{6})?\.zip$")
_MEMBRO = re.compile(r"(^|/)input[^/]*\.txt$", re.IGNORECASE)


@dataclass(frozen=True)
class Leiaute:
    """Uma versão do leiaute: os campos, em ordem, e a largura do registro."""

    versao: str
    campos: tuple[FixedField, ...]

    @property
    def largura(self) -> int:
        """Largura do registro, em caracteres (sem o fim de linha)."""
        ultimo = self.campos[-1]
        return ultimo.start + ultimo.width - 1

    def campo(self, nome: str) -> FixedField:
        """O campo ``nome`` (em minúsculas, como o leitor o devolve)."""
        for campo in self.campos:
            if campo.name == nome:
                return campo
        raise KeyError(nome)


def parse_leiaute(texto: str, versao: str) -> Leiaute:
    """Lê o ``input`` SAS e confere que os campos são contíguos e de nome único.

    Raises:
        LakeError: Sem campos, com lacuna ou sobreposição, ou com nome repetido.
    """
    campos = tuple(layout_from_sas_input(texto))
    if not campos:
        raise LakeError(f"leiaute {versao}: o input não declara nenhum campo")
    posicao = 1
    vistos: set[str] = set()
    for campo in campos:
        if campo.start != posicao:
            raise LakeError(
                f"leiaute {versao}: o campo {campo.name} começa em {campo.start}, "
                f"esperava {posicao} (lacuna ou sobreposição)"
            )
        if campo.name in vistos:
            raise LakeError(f"leiaute {versao}: campo repetido: {campo.name}")
        vistos.add(campo.name)
        posicao = campo.start + campo.width
    return Leiaute(versao, campos)


def leiautes_do_bruto(raiz: Path) -> list[Leiaute]:
    """Todas as versões do ``input`` no bruto, da mais recente para a mais antiga."""
    pasta = Path(raiz) / PASTA_LEIAUTE
    if not pasta.is_dir():
        return []
    leiautes: list[Leiaute] = []
    # Só o ZIP do dicionário e do input: ``_documentacao/pnadc-trimestral`` guarda
    # também os PDFs e planilhas do acervo.
    for caminho in sorted(pasta.glob("*dicionario-e-input@*.zip"), reverse=True):
        achado = _CARIMBO.search(caminho.name)
        versao = achado[1] if achado else caminho.stem
        with zipfile.ZipFile(caminho) as zf:
            membros = [n for n in zf.namelist() if _MEMBRO.search(n)]
            if len(membros) != 1:
                raise LakeError(
                    f"{caminho.name}: esperava um input_*.txt, achei {membros}"
                )
            texto = zf.read(membros[0]).decode("latin-1")
        leiautes.append(parse_leiaute(texto, versao))
    return sorted(leiautes, key=lambda item: item.versao, reverse=True)


def escolher_leiaute(leiautes: list[Leiaute], largura_registro: int) -> Leiaute:
    """A versão mais recente cuja largura é a do registro do arquivo de dados.

    Raises:
        LakeError: Nenhuma versão do leiaute tem essa largura (ou não há leiaute no
            bruto: rode o ``sync`` do grupo ``pnadc-trimestral``).
    """
    if not leiautes:
        raise LakeError(
            "sem o leiaute no bruto (_documentacao/pnadc-trimestral): "
            "rode o sync do grupo pnadc-trimestral"
        )
    for leiaute in leiautes:
        if leiaute.largura == largura_registro:
            return leiaute
    conhecidas = ", ".join(f"{item.versao}={item.largura}" for item in leiautes)
    raise LakeError(
        f"o registro tem {largura_registro} caracteres e nenhuma versão do leiaute "
        f"tem essa largura ({conhecidas}): o IBGE mudou o leiaute"
    )
