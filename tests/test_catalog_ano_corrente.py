"""O catálogo enxerga o ano novo sozinho: lê a listagem do servidor, não um ano final.

No dia em que o IBGE publicar ``2027/PNADC_012027.zip``, o catálogo o lista sem edição
de código (o inverso do erro de fixar ``range(2012, 2027)``). Os testes mudam a listagem
do servidor falso entre duas chamadas do mesmo catálogo; a guarda por AST impede um ano
final literal nos módulos do catálogo.
"""

from __future__ import annotations

import ast
from pathlib import Path

import pytest
from conftest import FakeIbge
from test_catalog import ANOS_2026, LAST, publicar

from ibge_microdados_fetcher import catalog, discover
from ibge_microdados_fetcher.catalog import list_datasets

SRC = Path(catalog.__file__).parent


def _trimestres(entradas: list[dict]) -> list[tuple[int, int]]:
    return [
        (e["year"], e["quarter"])
        for e in entradas
        if e["group"] == "pnadc-trimestral" and not e["documentacao"]
    ]


def test_virada_de_ano_aparece_sem_editar_o_catalogo(
    fake_ibge: FakeIbge, cliente
) -> None:
    publicar(fake_ibge, ANOS_2026)
    antes = _trimestres(list_datasets(client=cliente, base=fake_ibge.microdados))
    assert antes[-1] == (2026, 2)
    assert (2027, 1) not in antes

    # O IBGE publica o primeiro trimestre de 2027 (pasta nova) e o terceiro de 2026.
    novos = {
        **ANOS_2026,
        2026: [*ANOS_2026[2026], ("PNADC_032026.zip", "2026-11-18 09:00")],
        2027: [("PNADC_012027.zip", "2027-05-14 09:00")],
    }
    publicar(fake_ibge, novos)
    depois = list_datasets(client=cliente, base=fake_ibge.microdados)

    assert _trimestres(depois)[-2:] == [(2026, 3), (2027, 1)]
    entrada = next(e for e in depois if e["id"] == "pnadc-trimestral_2027-T1")
    assert entrada["url"] == fake_ibge.microdados + "2027/PNADC_012027.zip"
    assert entrada["group"] == "pnadc-trimestral"


def test_ano_novo_sem_o_primeiro_zip_nao_quebra_o_catalogo(
    fake_ibge: FakeIbge, cliente
) -> None:
    """Em janeiro a pasta do ano novo pode existir vazia: é o trimestre que falta."""
    publicar(fake_ibge, {**ANOS_2026, 2027: [("LEIA-ME.txt", LAST)]})
    entradas = list_datasets(
        "pnadc-trimestral", client=cliente, base=fake_ibge.microdados
    )
    assert _trimestres(entradas)[-1] == (2026, 2)


def test_trimestre_reponderado_troca_a_url_e_mantem_a_chave(
    fake_ibge: FakeIbge, cliente
) -> None:
    """Até 2024 o nome leva a data de geração: reponderar muda a URL, não o id."""
    publicar(fake_ibge, {2019: [("PNADC_022019_20250815.zip", LAST)]})
    antes = list_datasets(
        "pnadc-trimestral", client=cliente, base=fake_ibge.microdados
    )[0]

    publicar(fake_ibge, {2019: [("PNADC_022019_20260324.zip", "2026-03-23 09:24")]})
    depois = list_datasets(
        "pnadc-trimestral", client=cliente, base=fake_ibge.microdados
    )[0]

    assert antes["id"] == depois["id"] == "pnadc-trimestral_2019-T2"
    assert antes["url"].endswith("PNADC_022019_20250815.zip")
    assert depois["url"].endswith("PNADC_022019_20260324.zip")


# --- guarda: nenhum literal de ano final nos módulos do catálogo --------------------

ANO_RECENTE = 2025
"""De 2025 em diante, um limite literal é um ano final fixo (a fonte ainda estende)."""

_NOMES_DE_ANO_FINAL = ("ULTIMO", "LAST", "FIM", "END", "MAX")


def _valor_literal(no: ast.expr) -> int | None:
    if isinstance(no, ast.Constant) and isinstance(no.value, int):
        return no.value
    if isinstance(no, ast.UnaryOp) and isinstance(no.op, ast.USub):
        interno = _valor_literal(no.operand)
        return None if interno is None else -interno
    if isinstance(no, ast.BinOp) and isinstance(no.op, ast.Add | ast.Sub):
        esq, dir_ = _valor_literal(no.left), _valor_literal(no.right)
        if esq is not None and dir_ is not None:
            return esq + dir_ if isinstance(no.op, ast.Add) else esq - dir_
    return None


def _anos_finais_literais(arvore: ast.AST) -> list[tuple[int, int]]:
    """(linha, ano) de cada ``range`` com ano final literal e de cada ``ULTIMO_*``."""
    achados: list[tuple[int, int]] = []
    for no in ast.walk(arvore):
        if (
            isinstance(no, ast.Call)
            and isinstance(no.func, ast.Name)
            and no.func.id == "range"
            and len(no.args) >= 2
        ):
            fim = _valor_literal(no.args[1])
            if fim is not None and fim - 1 >= ANO_RECENTE:
                achados.append((no.lineno, fim - 1))
        elif isinstance(no, ast.Assign | ast.AnnAssign):
            alvos = no.targets if isinstance(no, ast.Assign) else [no.target]
            valor = _valor_literal(no.value) if no.value is not None else None
            for alvo in alvos:
                if (
                    isinstance(alvo, ast.Name)
                    and valor is not None
                    and valor >= ANO_RECENTE
                    and any(parte in alvo.id for parte in _NOMES_DE_ANO_FINAL)
                    and "MIN" not in alvo.id
                ):
                    achados.append((no.lineno, valor))
    return achados


def test_guarda_pega_ano_final_literal() -> None:
    ruim = ast.parse("a = range(2012, 2027)\nULTIMO_ANO = 2026")
    assert [ano for _, ano in _anos_finais_literais(ruim)] == [2026, 2026]
    bom = ast.parse("a = range(2012, hoje.year + 1)\nPRIMEIRO_ANO = 2012")
    assert _anos_finais_literais(bom) == []


@pytest.mark.parametrize("modulo", [catalog, discover])
def test_nenhum_ano_final_literal_no_catalogo(modulo) -> None:
    arquivo = Path(modulo.__file__)
    problemas = {
        f"{arquivo.name}:{linha}": ano
        for linha, ano in _anos_finais_literais(ast.parse(arquivo.read_text("utf-8")))
    }
    assert problemas == {}, (
        f"ano final literal em {arquivo.name}: o ano vem da listagem do servidor "
        f"({problemas})"
    )


def test_modulos_do_catalogo_existem_na_pasta_do_pacote() -> None:
    assert (SRC / "catalog.py").is_file() and (SRC / "discover.py").is_file()
