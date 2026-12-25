"""Regra de renomeação do acervo histórico da PNAD Contínua trimestral.

A fixture ``acervo/pnadc-trimestral-acervo.txt`` traz **só os nomes** (``find``) dos 107
arquivos de dado do acervo real (91 ZIPs de 47 trimestres e 16 documentos); nenhum dado.
``pnadc-trimestral-destinos.tsv`` é o plano que a regra produz sobre eles, revisto à
mão: se a regra mudar, o teste mostra o que mudou nos nomes reais.
"""

from __future__ import annotations

import importlib
import re
import tomllib
from collections import Counter
from pathlib import Path

import pytest
from quantilica.core import identifiers, renames
from quantilica.core.lake import file_key, select_current
from quantilica.core.storage import build_stamped_filename, format_partition_token

from ibge_microdados_fetcher.renomeacoes import (
    PASTA_V1,
    destino,
    planejar,
    renomear,
)

FIXTURES = Path(__file__).parent / "fixtures" / "acervo"
ACERVO = [
    linha
    for linha in (FIXTURES / "pnadc-trimestral-acervo.txt").read_text().splitlines()
    if linha
]
PREFIXO = "ibge-microdados/pnadc-trimestral"
V1 = "ibge-microdados/pnadc-trimestral-v1/pnadc-trimestral-v1"
DOC = "ibge-microdados/_documentacao/pnadc-trimestral/pnadc-trimestral"


def _destinos_esperados() -> list[tuple[str, str, str]]:
    linhas = (FIXTURES / "pnadc-trimestral-destinos.tsv").read_text().splitlines()
    return [tuple(linha.split("\t")) for linha in linhas]  # type: ignore[misc]


def test_a_fixture_e_o_acervo_real() -> None:
    zips = [c for c in ACERVO if re.search(r"/\d{4}/pnadc_\d{6}@\d{8}\.zip$", c)]
    docs = [c for c in ACERVO if "/documentacao/" in c]
    assert (len(ACERVO), len(zips), len(docs)) == (107, 91, 16)
    assert len({re.search(r"pnadc_(\d{6})@", c)[1] for c in zips}) == 47  # type: ignore[index]
    assert all(".." not in c and not c.startswith("/") for c in ACERVO)


def test_plano_dos_107_arquivos_sem_colisao_e_sem_perda() -> None:
    plano = planejar(ACERVO)
    assert len(plano) == len(ACERVO) == 107
    assert len({novo for _, novo, _ in plano}) == 107  # nenhum destino repetido
    assert {o for o, _, _ in plano} == set(ACERVO)  # nenhum arquivo ficou de fora
    assert plano == _destinos_esperados()


def test_planejar_e_deterministico_e_ignora_a_ordem() -> None:
    assert planejar(reversed(ACERVO)) == planejar(ACERVO)


def test_duas_versoes_do_mesmo_trimestre_continuam_duas_versoes() -> None:
    plano = {o: n for o, n, _ in planejar(ACERVO)}
    por_trimestre = Counter(
        re.search(r"pnadc_(\d{6})@", o)[1]  # type: ignore[index]
        for o in ACERVO
        if "/documentacao/" not in o
    )
    assert max(por_trimestre.values()) == 3  # 2019-T2 tem três versões
    destinos = Counter(
        re.search(r"_(\d{4}-T\d)@", n)[1]  # type: ignore[index]
        for o, n in plano.items()
        if "/documentacao/" not in o
    )
    assert sum(destinos.values()) == 91
    assert len(destinos) == 47
    assert sorted(destinos.values()) == sorted(por_trimestre.values())
    # as três versões de 2019-T2 e o par idêntico de 2022-T3 (mesmo sha, carimbos
    # diferentes) seguem como versões distintas
    assert {n.rsplit("@", 1)[1] for n in plano.values() if "_2019-T2@" in n} == {
        "20220224.zip",
        "20220916.zip",
        "20230410.zip",
    }
    assert {n.rsplit("@", 1)[1] for n in plano.values() if "_2022-T3@" in n} == {
        "20221117.zip",
        "20231117.zip",
    }


def test_o_carimbo_de_cada_versao_e_preservado() -> None:
    for origem, novo, _ in planejar(ACERVO):
        assert origem.rsplit("@", 1)[1] == novo.rsplit("@", 1)[1], origem


def test_exemplos_origem_destino() -> None:
    assert (
        renomear(f"{PREFIXO}/2012/pnadc_201201@20220224.zip")
        == f"{V1}_2012-T1@20220224.zip"
    )
    assert (
        renomear(f"{PREFIXO}/2023/pnadc_202303@20241122.zip")
        == f"{V1}_2023-T3@20241122.zip"
    )
    # o trimestre perde o zero e ganha o ``T``; o carimbo com hora também passa
    assert renomear(f"{PREFIXO}/2015/pnadc_201504@20220916T101500.zip") == (
        "ibge-microdados/pnadc-trimestral-v1/pnadc-trimestral-v1_2015-T4@20220916T101500.zip"
    )
    assert destino(f"{PREFIXO}/documentacao/Deflatores@20241122.zip") == (
        "ibge-microdados/pnadc-deflatores/pnadc-deflatores@20241122.zip",
        "pnadc-deflatores",
    )
    assert destino(f"{PREFIXO}/documentacao/Chaves_PNADC@20200302.pdf") == (
        "ibge-microdados/_documentacao/pnadc-trimestral/pnadc-trimestral_chaves@20200302.pdf",
        "pnadc-trimestral",
    )
    # a data do nome é o carimbo (cai) ou a edição do documento (fica no slug)
    assert destino(
        f"{PREFIXO}/documentacao/Dicionario_e_input_20221031@20221031.zip"
    ) == (
        "ibge-microdados/_documentacao/pnadc-trimestral/"
        "pnadc-trimestral_dicionario-e-input@20221031.zip",
        "pnadc-trimestral",
    )
    assert destino(
        f"{PREFIXO}/documentacao/Definicao_variaveis_derivadas_PNADC_20200211@20200302.pdf"
    ) == (
        "ibge-microdados/_documentacao/pnadc-trimestral/"
        "pnadc-trimestral_definicao-variaveis-derivadas-20200211@20200302.pdf",
        "pnadc-trimestral",
    )


def test_destinos_seguem_a_convencao_do_core() -> None:
    """Prefixo = pasta, token ``AAAA-T<n>`` e id da entrada, como o core os calcula."""
    for origem, novo, dataset_id in planejar(ACERVO):
        partes = novo.split("/")
        assert partes[0] == "ibge-microdados"
        nome = partes[-1]
        if partes[1] == "_documentacao":
            assert partes[2] == "pnadc-trimestral" and dataset_id == "pnadc-trimestral"
            assert nome.startswith("pnadc-trimestral_")
            continue
        assert partes[1] == dataset_id and len(partes) == 3  # plano, sem subpastas
        assert nome.startswith(f"{dataset_id}")
        if dataset_id == PASTA_V1:
            ano, tri = re.search(r"pnadc_(\d{4})0(\d)@", origem).groups()  # type: ignore[union-attr]
            token = format_partition_token({"year": int(ano), "quarter": int(tri)})
            carimbo = origem.rsplit("@", 1)[1].removesuffix(".zip")
            esperado = build_stamped_filename(
                identifiers.entry_id(PASTA_V1, token),
                ext="zip",
            ).replace(".zip", f"@{carimbo}.zip")
            assert nome == esperado
            assert file_key(nome) == f"{PASTA_V1}_{token}"
        assert (
            identifiers.check_dataset_id(dataset_id, source_id="ibge-microdados") == []
        )


def test_o_destino_ja_esta_na_convencao_e_a_regra_e_idempotente() -> None:
    for _, novo, _ in planejar(ACERVO):
        if "/pnadc-trimestral-v1/" in novo or "/pnadc-deflatores/" in novo:
            assert renomear(novo) is None, novo
        elif "/_documentacao/" in novo:
            assert renomear(novo) is None, novo


def test_o_protocolo_do_core_aceita_a_regra_nos_107() -> None:
    """``quantilica.core.renames.resolve`` valida cada resultado e o ``dataset_id``."""
    for origem, novo, dataset_id in _destinos_esperados():
        resolvido = renames.resolve(renomear, origem)
        assert resolvido is not None
        assert (resolvido.caminho, resolvido.dataset_id) == (novo, dataset_id)


def test_a_serie_atual_nao_muda() -> None:
    atual = "ibge-microdados/pnadc-trimestral/pnadc-trimestral_2026-T3@20261118.zip"
    assert renomear(atual) is None
    assert renomear(atual.replace("@20261118", "@20261118T120000")) is None
    assert (
        renomear("ibge-microdados/pnadc-deflatores/pnadc-deflatores@20261118.zip")
        is None
    )
    doc = f"{DOC}_dicionario-e-input@20261031.zip"
    assert renomear(doc) is None


def test_o_que_nao_e_do_acervo_nao_e_tocado() -> None:
    assert (
        renomear("outra-fonte/pnadc-trimestral/2012/pnadc_201201@20220224.zip") is None
    )
    assert (
        renomear("ibge-microdados/outra-pasta/2012/pnadc_201201@20220224.zip") is None
    )
    assert renomear("ibge-microdados/x.zip") is None
    assert renomear("ibge-microdados/_versoes/pnadc-trimestral/a.zip") is None


@pytest.mark.parametrize(
    "caminho",
    [
        # trimestre inválido, ano que não é o da pasta, extensão, token novo
        f"{PREFIXO}/2012/pnadc_201205@20220224.zip",
        f"{PREFIXO}/2012/pnadc_201300@20220224.zip",
        f"{PREFIXO}/2013/pnadc_201201@20220224.zip",
        f"{PREFIXO}/2012/pnadc_201201@20220224.rar",
        f"{PREFIXO}/2012/pnadc_201201.zip",  # sem carimbo: a regra não inventa
        f"{PREFIXO}/2012/pnadc_2012-T1@20220224.zip",
        f"{PREFIXO}/2012/PNADC_012012_20220224.zip",
        # profundidade e pastas desconhecidas
        f"{PREFIXO}/2012/extra/pnadc_201201@20220224.zip",
        f"{PREFIXO}/pnadc_201201@20220224.zip",
        f"{PREFIXO}/pnadc-trimestral_2012-T5@20220224.zip",
        f"{PREFIXO}/pnadc-trimestral_2012-T1.zip",
        f"{PREFIXO}/2012/LEIAME.txt",
        # documentos que a tabela não conhece, ou com outra extensão
        f"{PREFIXO}/documentacao/Documento_Novo@20200302.pdf",
        f"{PREFIXO}/documentacao/Chaves_PNADC@20200302.xls",
        f"{PREFIXO}/documentacao/Chaves_PNADC.pdf",
        f"{PREFIXO}/documentacao/Deflatores_20241122@20241122.zip",
        f"{PREFIXO}/documentacao/sub/Chaves_PNADC@20200302.pdf",
    ],
)
def test_nome_nao_reconhecido_e_erro(caminho: str) -> None:
    with pytest.raises(ValueError, match="fora do padrão"):
        renomear(caminho)


def test_o_plano_recusa_colisao_e_destino_existente() -> None:
    a = f"{PREFIXO}/2012/pnadc_201201@20220224.zip"
    novo = renomear(a)
    assert isinstance(novo, str)
    # o destino já existe no bruto (e não se move): recusa em vez de sobrescrever
    with pytest.raises(ValueError, match="já existe"):
        planejar([a, novo])
    with pytest.raises(ValueError, match="fora do padrão"):
        planejar([a, f"{PREFIXO}/2012/pnadc_201201_20220224.zip"])


def test_o_ponto_de_entrada_esta_declarado_e_carrega() -> None:
    raiz = Path(__file__).resolve().parents[1]
    projeto = tomllib.loads((raiz / "pyproject.toml").read_text(encoding="utf-8"))
    declarados = projeto["project"]["entry-points"][renames.ENTRY_POINT_GROUP]
    assert declarados == {
        "ibge-microdados": "ibge_microdados_fetcher.renomeacoes:renomear"
    }
    modulo, _, nome = declarados["ibge-microdados"].partition(":")
    assert getattr(importlib.import_module(modulo), nome) is renomear


def test_a_regra_nao_usa_so_o_trimestre_do_nome_para_a_versao() -> None:
    """``select_current`` do core escolhe a mais nova de cada trimestre do acervo."""
    novos = [n for _, n, d in planejar(ACERVO) if d == PASTA_V1]
    vigentes = select_current(novos)
    assert len(vigentes) == 47
    assert "pnadc-trimestral-v1_2019-T2@20230410.zip" in {
        Path(v).name for v in vigentes
    }
