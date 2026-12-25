"""Deriva os contratos de colunas da ponderação anterior (v1) dos contratos atuais.

Ferramenta de manutenção (não faz parte do pacote). O acervo da ponderação anterior
tem o mesmo leiaute da série atual (420 campos, registro de 3.478 caracteres), então
os contratos dos datasets ``pnadc-trimestral-v1-*`` são **recortes** dos de
``pnadc-trimestral`` e ``pnadc-trimestral-pesos``: as mesmas colunas (nome, tipo,
limpeza e descrição), só o ``id`` e o cabeçalho mudam. Rode de novo quando
``scripts/gerar_contratos.py`` regerar os contratos atuais; o teste
``tests/test_lake_v1.py`` confere que os recortes seguem iguais aos originais.

Uso (da raiz do repositório)::

    uv run python scripts/derivar_contratos_v1.py
"""

from __future__ import annotations

import re
from pathlib import Path

CONTRATOS = (
    Path(__file__).resolve().parents[1] / "src/ibge_microdados_fetcher/contratos"
)

#: Colunas do dataset de ponderação, na ordem do arquivo de origem.
PONDERACAO = (
    "codigo_uf",
    "codigo_upa",
    "codigo_estrato",
    "numero_selecao_domicilio",
    "painel",
    "peso_sem_calibracao",
    "peso_com_calibracao",
    "projecao_populacao_niveis_geograficos",
    "projecao_populacao_sexo_idade",
    "dominio_projecao_geografico",
    "dominio_projecao_sexo_idade",
    "numero_ordem_pessoa",
)

CABECALHO = """\
# Contrato de colunas do dataset ibge-microdados/{id}: {titulo}.
# Lido por ibge_microdados_fetcher.lake.contrato(). Derivado de {origem}.columns.toml
# por scripts/derivar_contratos_v1.py (as mesmas colunas, o mesmo tipo e a mesma
# limpeza: o acervo da ponderação anterior tem o leiaute da série atual).
# A chave da pessoa no trimestre é (codigo_upa, numero_selecao_domicilio, painel,
# numero_ordem_pessoa); é ela que junta esta ponderação à da série atual.
# colunas_extras = "erro": uma variável nova no leiaute derruba a conversão em
# vez de sumir (a quebra de leiaute tem de ser vista e declarada).

[dataset]
id = "{id}"
contract_version = 1
colunas_extras = "erro"

"""


def _blocos(texto: str) -> list[str]:
    """Os blocos ``[[coluna]]`` do contrato, cada um terminando em linha em branco."""
    partes = re.split(r"(?m)^\[\[coluna\]\]\n", texto)[1:]
    return ["[[coluna]]\n" + p.rstrip("\n") + "\n" for p in partes]


def _nome(bloco: str) -> str:
    achado = re.search(r'(?m)^nome = "([^"]+)"$', bloco)
    assert achado is not None
    return achado[1]


def derivar(origem: str, destino: str, titulo: str, colunas: tuple[str, ...]) -> None:
    """Escreve ``destino`` com as ``colunas`` de ``origem`` (na ordem pedida)."""
    blocos = {
        _nome(b): b
        for b in _blocos((CONTRATOS / f"{origem}.columns.toml").read_text("utf-8"))
    }
    faltam = [c for c in colunas if c not in blocos]
    if faltam:
        raise SystemExit(f"{origem}: sem as colunas {faltam}")
    texto = CABECALHO.format(id=destino, titulo=titulo, origem=origem)
    texto += "\n".join(blocos[c] for c in colunas)
    (CONTRATOS / f"{destino}.columns.toml").write_text(texto, encoding="utf-8")


def main() -> None:
    """Gera os dois contratos da ponderação anterior."""
    derivar(
        "pnadc-trimestral",
        "pnadc-trimestral-v1-ponderacao",
        "ponderação anterior (chave da pessoa, desenho e pesos amostrais)",
        PONDERACAO,
    )
    pesos = tuple(
        _nome(b)
        for b in _blocos(
            (CONTRATOS / "pnadc-trimestral-pesos.columns.toml").read_text("utf-8")
        )
    )
    derivar(
        "pnadc-trimestral-pesos",
        "pnadc-trimestral-v1-pesos",
        "pesos replicados da ponderação anterior (200 por pessoa)",
        pesos,
    )


if __name__ == "__main__":
    main()
