"""Ponderação anterior (v1): o acervo histórico entra no lake sem tocar a série atual.

Os recortes são os mesmos de ``test_lake.py`` (24 linhas de 2012-T1 e 30 de 2023-T3,
registros reais). O acervo da ponderação anterior vive na pasta ``pnadc-trimestral-v1``
do bruto; a série atual, em ``pnadc-trimestral``.
"""

from __future__ import annotations

import io
import tomllib
import zipfile
from importlib import resources
from pathlib import Path

import pytest
from conftest import FIXTURES, montar_zip_input, montar_zip_trimestre

pytest.importorskip("quantilica.analytics")

import polars as pl  # noqa: E402
from quantilica.analytics.lake import check_dataset  # noqa: E402

from ibge_microdados_fetcher.lake import (  # noqa: E402
    PESOS,
    SOURCE_ID,
    TRIMESTRAL,
    V1_PESOS,
    V1_PONDERACAO,
    contrato,
    converter,
    particoes_do_trimestre,
)
from ibge_microdados_fetcher.leiaute import (  # noqa: E402
    leiautes_do_bruto,
    parse_leiaute,
)

LEIAUTE = parse_leiaute(
    (FIXTURES / "input_PNADC_trimestral.txt").read_text(encoding="latin-1"), "20221031"
)
CHAVE = ["codigo_upa", "numero_selecao_domicilio", "painel", "numero_ordem_pessoa"]
PESOS_AMOSTRAIS = [
    "peso_sem_calibracao",
    "peso_com_calibracao",
    "projecao_populacao_niveis_geograficos",
    "projecao_populacao_sexo_idade",
]
T3 = ("PNADC_032023.txt", 2023, 3)
T1 = ("PNADC_012012.txt", 2012, 1)


def linhas(fixture: str) -> list[str]:
    return (FIXTURES / fixture).read_bytes().decode("latin-1").split("\r\n")[:-1]


def com_peso_antigo(fixture: str, fator: float) -> bytes:
    """O recorte com ``V1028`` (e ``V1027``) multiplicados: a "outra" ponderação."""
    saida = []
    for linha in linhas(fixture):
        for nome in ("v1027", "v1028"):
            campo = LEIAUTE.campo(nome)
            ini = campo.start - 1
            valor = float(linha[ini : ini + campo.width]) * fator
            linha = (
                linha[:ini]
                + f"{valor:0{campo.width}.8f}"[: campo.width]
                + linha[ini + campo.width :]
            )
        saida.append(linha)
    return ("\r\n".join(saida) + "\r\n").encode("latin-1")


def zip_de(membro: str, corpo: bytes) -> bytes:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr(membro, corpo)
    return buffer.getvalue()


def escrever_v1(
    raiz: Path, versoes: dict[tuple[str, int, int, str], bytes | None]
) -> Path:
    """``{(fixture, ano, trimestre, carimbo): corpo}`` em ``pnadc-trimestral-v1/``."""
    pasta = raiz / "pnadc-trimestral-v1"
    pasta.mkdir(parents=True, exist_ok=True)
    for (fixture, ano, tri, carimbo), corpo in versoes.items():
        nome = f"pnadc-trimestral-v1_{ano}-T{tri}@{carimbo}.zip"
        conteudo = corpo if corpo is not None else (FIXTURES / fixture).read_bytes()
        (pasta / nome).write_bytes(zip_de(fixture, conteudo))
    doc = raiz / "_documentacao" / "pnadc-trimestral"
    doc.mkdir(parents=True, exist_ok=True)
    (doc / "pnadc-trimestral_dicionario-e-input@20221031.zip").write_bytes(
        montar_zip_input()
    )
    return raiz


def parquet(lake: Path, dataset: str, ano: int, tri: int) -> pl.DataFrame:
    pasta = lake / SOURCE_ID / dataset / f"ano={ano}" / f"trimestre=T{tri}"
    return pl.read_parquet(sorted(pasta.glob("*.parquet")))


@pytest.fixture
def bruto_v1(tmp_path: Path) -> Path:
    return escrever_v1(
        tmp_path / "raw",
        {(*T1[:1], 2012, 1, "20220916"): None, (*T3[:1], 2023, 3, "20241122"): None},
    )


def test_dois_trimestres_viram_ponderacao_e_pesos(
    bruto_v1: Path, tmp_path: Path
) -> None:
    lake = tmp_path / "lake"

    res = converter.convert(bruto_v1, lake, datasets=[V1_PONDERACAO, V1_PESOS])

    assert (res.converted, res.skipped, res.errors) == (4, 0, [])
    for fixture, ano, tri in (T1, T3):
        n = len(linhas(fixture))
        ponderacao = parquet(lake, V1_PONDERACAO, ano, tri)
        pesos = parquet(lake, V1_PESOS, ano, tri)
        assert ponderacao.height == pesos.height == n  # linhas do bruto = do Parquet
        assert ponderacao.width == 12 and pesos.width == 204
        assert "ano" not in ponderacao.columns  # `ano` é a partição
        assert {*CHAVE, *PESOS_AMOSTRAIS} <= set(ponderacao.columns)
        assert pesos.columns[:4] == [
            "codigo_upa",
            "numero_selecao_domicilio",
            "painel",
            "numero_ordem_pessoa",
        ]
    for dataset in (V1_PONDERACAO, V1_PESOS):
        assert check_dataset(lake / SOURCE_ID / dataset) == [], dataset


def test_ponderacao_confere_com_o_arquivo_de_largura_fixa(
    bruto_v1: Path, tmp_path: Path
) -> None:
    """Cada coluna do Parquet é o campo do arquivo, lido de novo pela posição."""
    lake = tmp_path / "lake"
    assert converter.convert(bruto_v1, lake).errors == []

    for fixture, ano, tri in (T1, T3):
        arquivo = linhas(fixture)
        for dataset in (V1_PONDERACAO, V1_PESOS):
            quadro = parquet(lake, dataset, ano, tri)
            for coluna in contrato(dataset).fields:
                (fonte,) = coluna.nome_na_fonte
                campo = LEIAUTE.campo(fonte.lower())
                bruto = [
                    linha[campo.start - 1 : campo.start - 1 + campo.width].strip()
                    for linha in arquivo
                ]
                lido = quadro[coluna.name].to_list()
                for texto, valor in zip(bruto, lido, strict=True):
                    if texto == "":
                        assert valor is None
                    elif "float" in str(coluna.dtype).lower():
                        assert valor == float(texto)
                    elif "int" in str(coluna.dtype).lower():
                        assert valor == int(texto)
                    else:
                        assert valor == texto


def test_soma_dos_pesos_plausivel_e_chave_unica(bruto_v1: Path, tmp_path: Path) -> None:
    lake = tmp_path / "lake"
    converter.convert(bruto_v1, lake, datasets=[V1_PONDERACAO])
    for _, ano, tri in (T1, T3):
        quadro = parquet(lake, V1_PONDERACAO, ano, tri)
        assert quadro.select(CHAVE).is_unique().all()  # a chave da pessoa é única
        pesos = quadro["peso_com_calibracao"]
        assert pesos.null_count() == 0
        assert 1 < pesos.min() and pesos.max() < 10_000  # peso de pessoa, não ×1e8
        assert quadro["peso_com_calibracao"].dtype == pl.Float64
        assert quadro["projecao_populacao_sexo_idade"].dtype == pl.Int64


def test_a_serie_atual_nao_muda_com_o_acervo_ao_lado(tmp_path: Path) -> None:
    """A conversão de ``pnadc-trimestral`` é a mesma com e sem a pasta ``-v1``."""
    sem = tmp_path / "sem"
    com = tmp_path / "com"
    for raiz in (sem, com):
        pasta = raiz / "pnadc-trimestral"
        pasta.mkdir(parents=True)
        (pasta / "pnadc-trimestral_2023-T3@20261118.zip").write_bytes(
            montar_zip_trimestre(T3[0], T3[0])
        )
        doc = raiz / "_documentacao" / "pnadc-trimestral"
        doc.mkdir(parents=True)
        (doc / "pnadc-trimestral_dicionario-e-input@20221031.zip").write_bytes(
            montar_zip_input()
        )
    # o acervo antigo do mesmo trimestre, com outro peso, e carimbo MAIS NOVO que o
    # da série atual: em outra pasta, nada disso pode vazar para a série atual
    escrever_v1(com, {(T3[0], 2023, 3, "20270101"): com_peso_antigo(T3[0], 0.9)})

    lake_sem, lake_com = tmp_path / "lake-sem", tmp_path / "lake-com"
    assert converter.convert(sem, lake_sem).errors == []
    res = converter.convert(com, lake_com)
    assert res.errors == []

    for dataset in (TRIMESTRAL, PESOS):
        a = parquet(lake_sem, dataset, 2023, 3)
        b = parquet(lake_com, dataset, 2023, 3)
        assert a.equals(b), dataset
    assert (lake_com / SOURCE_ID / V1_PONDERACAO).is_dir()


def test_comparacao_antes_e_depois_por_chave(tmp_path: Path) -> None:
    """A receita da documentação: junta v1 e atual pela chave da pessoa e razão."""
    raiz = tmp_path / "raw"
    pasta = raiz / "pnadc-trimestral"
    pasta.mkdir(parents=True)
    (pasta / "pnadc-trimestral_2023-T3@20261118.zip").write_bytes(
        zip_de(T3[0], (FIXTURES / T3[0]).read_bytes())
    )
    escrever_v1(raiz, {(T3[0], 2023, 3, "20241122"): com_peso_antigo(T3[0], 0.9)})
    lake = tmp_path / "lake"
    assert (
        converter.convert(raiz, lake, datasets=[TRIMESTRAL, V1_PONDERACAO]).errors == []
    )

    depois = parquet(lake, TRIMESTRAL, 2023, 3).select(
        *CHAVE, pl.col("peso_com_calibracao").alias("peso_depois")
    )
    antes = parquet(lake, V1_PONDERACAO, 2023, 3).select(
        *CHAVE, pl.col("peso_com_calibracao").alias("peso_antes")
    )
    junto = antes.join(depois, on=CHAVE, how="inner")

    assert junto.height == antes.height == depois.height == 30  # todas as chaves casam
    razao = (junto["peso_depois"] / junto["peso_antes"]).round(2)
    assert razao.unique().to_list() == [pytest.approx(1 / 0.9, abs=0.01)]


def test_versoes_do_acervo_so_a_mais_nova_entra_e_as_outras_sao_superadas(
    tmp_path: Path,
) -> None:
    raiz = escrever_v1(
        tmp_path / "raw",
        {
            (T1[0], 2012, 1, "20220224"): None,
            (T1[0], 2012, 1, "20220916"): com_peso_antigo(T1[0], 0.5),
        },
    )
    lake = tmp_path / "lake"

    res = converter.convert(raiz, lake, datasets=[V1_PONDERACAO])

    assert (res.converted, res.errors) == (1, [])
    quadro = parquet(lake, V1_PONDERACAO, 2012, 1)
    original = LEIAUTE.campo("v1028")
    primeiro = linhas(T1[0])[0]
    peso = float(primeiro[original.start - 1 : original.start - 1 + original.width])
    assert quadro["peso_com_calibracao"][0] == pytest.approx(peso * 0.5, rel=1e-6)

    plano = {p.path.name: p for p in converter.inventory(raiz)}
    assert plano["pnadc-trimestral-v1_2012-T1@20220916.zip"].dataset == V1_PONDERACAO
    assert plano["pnadc-trimestral-v1_2012-T1@20220224.zip"].skip_reason == "superado"


def test_segunda_execucao_nao_reconverte(bruto_v1: Path, tmp_path: Path) -> None:
    lake = tmp_path / "lake"
    assert converter.convert(bruto_v1, lake).converted == 4
    segunda = converter.convert(bruto_v1, lake)
    assert (segunda.converted, segunda.skipped, segunda.errors) == (0, 4, [])


def test_acervo_no_layout_antigo_e_recusado_em_voz_alta(tmp_path: Path) -> None:
    """Antes da renomeação do acervo, o conversor não engole o acervo nem o ignora."""
    raiz = tmp_path / "raw"
    antigo = raiz / "pnadc-trimestral" / "2012"
    antigo.mkdir(parents=True)
    (antigo / "pnadc_201201@20220224.zip").write_bytes(
        montar_zip_trimestre(T1[0], T1[0])
    )
    doc = raiz / "_documentacao" / "pnadc-trimestral"
    doc.mkdir(parents=True)
    (doc / "pnadc-trimestral_dicionario-e-input@20221031.zip").write_bytes(
        montar_zip_input()
    )
    lake = tmp_path / "lake"

    res = converter.convert(raiz, lake)

    assert res.converted == 0
    assert len(res.errors) == 1 and "fora da convenção" in res.errors[0]
    assert not (lake / SOURCE_ID / TRIMESTRAL).exists()


def test_prefixo_diferente_da_pasta_e_erro(tmp_path: Path) -> None:
    raiz = tmp_path / "raw"
    (raiz / "pnadc-trimestral-v1").mkdir(parents=True)
    (raiz / "pnadc-trimestral").mkdir()
    corpo = montar_zip_trimestre(T3[0], T3[0])
    # a série atual na pasta do acervo, e o acervo na pasta da série atual
    (
        raiz / "pnadc-trimestral-v1" / "pnadc-trimestral_2023-T3@20261118.zip"
    ).write_bytes(corpo)
    (
        raiz / "pnadc-trimestral" / "pnadc-trimestral-v1_2023-T3@20241122.zip"
    ).write_bytes(corpo)
    doc = raiz / "_documentacao" / "pnadc-trimestral"
    doc.mkdir(parents=True)
    (doc / "pnadc-trimestral_dicionario-e-input@20221031.zip").write_bytes(
        montar_zip_input()
    )

    res = converter.convert(raiz, tmp_path / "lake")

    assert res.converted == 0
    assert len(res.errors) == 2 and all("não é o da pasta" in e for e in res.errors)


def test_particoes_do_nome_do_acervo() -> None:
    nome = "pnadc-trimestral-v1_2012-T1@20220224.zip"
    assert particoes_do_trimestre(nome) == {"ano": 2012, "trimestre": "T1"}
    with pytest.raises(Exception, match="fora da convenção"):
        particoes_do_trimestre("pnadc-trimestral-v2_2012-T1@20220224.zip")


def test_inventario_dos_documentos_migrados(tmp_path: Path) -> None:
    """PDFs e planilhas de ``_documentacao`` são ``nao_tabular``; só o ZIP é leiaute."""
    raiz = escrever_v1(tmp_path / "raw", {(T1[0], 2012, 1, "20220916"): None})
    doc = raiz / "_documentacao" / "pnadc-trimestral"
    for nome in ("chaves@20200302.pdf", "variaveis@20230518.xls"):
        (doc / f"pnadc-trimestral_{nome}").write_bytes(b"%PDF")
    (doc / "pnadc-trimestral_chaves@20200302.pdf.manifest.json").write_text("{}")

    plano = {p.path.name: p for p in converter.inventory(raiz)}

    assert plano["pnadc-trimestral_chaves@20200302.pdf"].skip_reason == "nao_tabular"
    assert plano["pnadc-trimestral_variaveis@20230518.xls"].skip_reason == "nao_tabular"
    assert not any(n.endswith(".manifest.json") for n in plano)
    # o leiaute só olha o ZIP do dicionário, nunca os outros documentos
    assert [item.versao for item in leiautes_do_bruto(raiz)] == ["20221031"]


def test_contratos_v1_sao_recortes_dos_contratos_atuais() -> None:
    def colunas(dataset: str) -> dict[str, dict]:
        texto = (
            resources.files("ibge_microdados_fetcher")
            .joinpath(f"contratos/{dataset}.columns.toml")
            .read_text("utf-8")
        )
        return {c["nome"]: c for c in tomllib.loads(texto)["coluna"]}

    atual = {**colunas(TRIMESTRAL), **colunas(PESOS)}
    ponderacao, pesos = colunas(V1_PONDERACAO), colunas(V1_PESOS)

    assert set(ponderacao) == {
        *CHAVE,
        *PESOS_AMOSTRAIS,
        "codigo_uf",
        "codigo_estrato",
        "dominio_projecao_geografico",
        "dominio_projecao_sexo_idade",
    }
    assert list(pesos) == list(colunas(PESOS))
    for contrato_v1 in (ponderacao, pesos):
        for nome, coluna in contrato_v1.items():
            assert coluna == atual[nome], nome  # mesmo tipo, limpeza e descrição
