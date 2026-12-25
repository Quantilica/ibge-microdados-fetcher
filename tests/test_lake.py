"""Conversor do lake: PNAD Contínua trimestral com recortes reais (largura fixa).

Os recortes são as primeiras 30 linhas de 2023-T3 e 24 de 2012-T1. A conferência de
fidelidade lê o ``.txt`` de novo, campo a campo, pela posição do leiaute oficial, e
compara com o Parquet: o que o conversor grava é o que o arquivo diz.
"""

from __future__ import annotations

import io
import zipfile
from decimal import Decimal
from pathlib import Path

import pytest
from conftest import FIXTURES, montar_zip_trimestre

pytest.importorskip("quantilica.analytics")

import polars as pl  # noqa: E402
from quantilica.analytics.lake import check_dataset  # noqa: E402
from quantilica.core import identifiers  # noqa: E402

from ibge_microdados_fetcher.lake import (  # noqa: E402
    COLECOES,
    DATASETS,
    DEFLATORES,
    PESOS,
    SOURCE_ID,
    TRIMESTRAL,
    V1_PESOS,
    V1_PONDERACAO,
    contrato,
    converter,
    particoes_do_trimestre,
)
from ibge_microdados_fetcher.leiaute import parse_leiaute  # noqa: E402

LEIAUTE = parse_leiaute(
    (FIXTURES / "input_PNADC_trimestral.txt").read_text(encoding="latin-1"), "20221031"
)
T3_2023 = {(2023, 3): ("PNADC_032023.txt", "PNADC_032023.txt")}
T1_2012 = {(2012, 1): ("PNADC_012012.txt", "PNADC_012012.txt")}


def linhas(fixture: str) -> list[str]:
    texto = (FIXTURES / fixture).read_bytes().decode("latin-1")
    return texto.split("\r\n")[:-1]


def parquet(lake: Path, dataset: str, ano: int, trimestre: int) -> pl.DataFrame:
    pasta = lake / SOURCE_ID / dataset / f"ano={ano}" / f"trimestre=T{trimestre}"
    return pl.read_parquet(sorted(pasta.glob("*.parquet")))


def converter_t3(escrever_bruto, tmp_path: Path):
    raiz = escrever_bruto(T3_2023)
    lake = tmp_path / "lake"
    return raiz, lake, converter.convert(raiz, lake)


def test_converter_metadata() -> None:
    assert converter.source_id == "ibge-microdados" == SOURCE_ID
    assert converter.datasets() == list(DATASETS)
    # A série atual e a ponderação anterior (v1) são datasets separados.
    assert list(DATASETS) == [
        TRIMESTRAL,
        PESOS,
        DEFLATORES,
        V1_PONDERACAO,
        V1_PESOS,
    ]


def test_converter_empty_dir(tmp_path: Path) -> None:
    raw_dir = tmp_path / "raw"
    raw_dir.mkdir()
    res = converter.convert(raw_dir, tmp_path / "lake")
    assert (res.converted, res.skipped, res.errors) == (0, 0, [])


def test_pastas_do_bruto_e_datasets_do_lake_se_ligam() -> None:
    """Duas coleções (``pnadc-trimestral`` e a ``-v1``, de ponderação anterior)."""
    sincronizadas = {"pnadc-trimestral", "pnadc-deflatores"}
    assert sincronizadas == {e["group"] for e in _catalogo()}
    # A pasta ``pnadc-trimestral-v1`` não é sincronizada (o IBGE não a serve mais): é
    # um acervo fechado, mas é pasta do bruto e se liga aos seus dois datasets.
    pastas = {*sincronizadas, "pnadc-trimestral-v1"}
    problemas = identifiers.check_lake_linkage(
        pastas, converter.datasets(), collections=COLECOES, strict=True
    )
    assert problemas == []
    for dataset in converter.datasets():
        colecao = next((c for c, ds in COLECOES.items() if dataset in ds), None)
        assert (
            identifiers.check_dataset_id(
                dataset, source_id=SOURCE_ID, collection=colecao, strict=True
            )
            == []
        ), dataset


def _catalogo() -> list[dict]:
    from ibge_microdados_fetcher.catalog import GROUPS

    return [{"group": grupo} for grupo in GROUPS]


def test_particoes_vem_do_nome_do_zip() -> None:
    nome = "pnadc-trimestral_2026-T3@20261118.zip"
    assert particoes_do_trimestre(nome) == {"ano": 2026, "trimestre": "T3"}
    with pytest.raises(Exception, match="fora da convenção"):
        particoes_do_trimestre("pnadc_202603@20261118.zip")


def test_trimestre_vira_dois_parquets_com_as_linhas_do_arquivo(
    escrever_bruto, tmp_path: Path
) -> None:
    _, lake, res = converter_t3(escrever_bruto, tmp_path)

    assert (res.converted, res.skipped, res.errors) == (2, 0, [])
    principal = parquet(lake, TRIMESTRAL, 2023, 3)
    pesos = parquet(lake, PESOS, 2023, 3)
    assert principal.height == pesos.height == len(linhas("PNADC_032023.txt")) == 30
    assert principal.width == 220 - 1  # `ano` é a partição e sai do Parquet
    assert pesos.width == 204
    # `trimestre` (T3 na partição) e o número do trimestre, coluna de dados.
    assert principal["numero_trimestre"].unique().to_list() == [3]


def test_tipos_do_contrato_no_parquet(escrever_bruto, tmp_path: Path) -> None:
    _, lake, _ = converter_t3(escrever_bruto, tmp_path)
    schema = parquet(lake, TRIMESTRAL, 2023, 3).schema

    assert schema["codigo_uf"] == pl.String
    assert schema["codigo_upa"] == pl.String  # zeros e dígitos: identificador
    assert schema["peso_com_calibracao"] == pl.Float64
    assert schema["projecao_populacao_sexo_idade"] == pl.Int64
    assert schema["idade_anos"] == pl.Int32
    assert schema["valor_rendimento_habitual_trabalho_principal"] == pl.Decimal(12, 2)
    assert schema["horas_habituais_todos_trabalhos"] == pl.Int32
    assert set(parquet(lake, PESOS, 2023, 3).schema.values()) <= {pl.String, pl.Float64}


@pytest.mark.parametrize(
    ("trimestres", "fixture", "ano", "tri"),
    [(T3_2023, "PNADC_032023.txt", 2023, 3), (T1_2012, "PNADC_012012.txt", 2012, 1)],
)
def test_parquet_confere_com_o_arquivo_de_largura_fixa(
    escrever_bruto, tmp_path: Path, trimestres, fixture: str, ano: int, tri: int
) -> None:
    """Lake = bruto: cada coluna, de cada linha, igual ao campo do arquivo."""
    raiz = escrever_bruto(trimestres)
    lake = tmp_path / "lake"
    assert converter.convert(raiz, lake).errors == []
    arquivo = linhas(fixture)

    for dataset in (TRIMESTRAL, PESOS):
        quadro = parquet(lake, dataset, ano, tri)
        for campo_contrato in contrato(dataset).fields:
            (fonte,) = campo_contrato.nome_na_fonte
            campo = LEIAUTE.campo(fonte.lower())
            if campo_contrato.name == "ano":
                continue  # vira a partição
            bruto = [
                linha[campo.start - 1 : campo.start - 1 + campo.width].strip()
                for linha in arquivo
            ]
            lido = quadro[campo_contrato.name].to_list()
            for texto, valor in zip(bruto, lido, strict=True):
                assert valor == _esperado(campo_contrato.dtype, texto), (
                    campo_contrato.name,
                    texto,
                    valor,
                )


def _esperado(dtype, texto: str):
    if texto == "":
        return None
    if dtype == pl.String or str(dtype) in ("string", "String"):
        return texto
    if str(dtype).startswith(("float", "Float")):
        return float(texto)
    if "ecimal" in str(dtype):
        return Decimal(texto)
    return int(texto)


def test_nenhuma_coluna_some_nem_vira_toda_nula_por_erro_de_leiaute(
    escrever_bruto, tmp_path: Path
) -> None:
    """Colunas obrigatórias do desenho (identificação, pesos) vêm preenchidas."""
    _, lake, _ = converter_t3(escrever_bruto, tmp_path)
    quadro = parquet(lake, TRIMESTRAL, 2023, 3)

    for coluna in (
        "codigo_uf", "codigo_upa", "codigo_estrato", "numero_selecao_domicilio",
        "painel", "numero_ordem_pessoa", "sexo", "idade_anos", "cor_ou_raca",
        "peso_com_calibracao", "peso_sem_calibracao", "condicao_no_domicilio",
    ):  # fmt: skip
        assert quadro[coluna].null_count() == 0, coluna
    # Branco é nulo (não texto vazio): nenhuma célula de texto vazia no Parquet.
    texto = quadro.select(pl.col(pl.String).str.len_chars().min())
    assert min(v for v in texto.row(0) if v is not None) >= 1
    pesos = parquet(lake, PESOS, 2023, 3)
    assert pesos["peso_replicado_001"].null_count() == 0
    assert pesos["peso_replicado_200"].null_count() == 0


def test_peso_na_escala_certa_e_soma_plausivel(escrever_bruto, tmp_path: Path) -> None:
    """``000319.51681682`` é 319,51681682 (ponto explícito, sem escala implícita)."""
    _, lake, _ = converter_t3(escrever_bruto, tmp_path)
    quadro = parquet(lake, TRIMESTRAL, 2023, 3)

    campo = LEIAUTE.campo("v1028")
    primeira = linhas("PNADC_032023.txt")[0]
    bruto = primeira[campo.start - 1 : campo.start - 1 + campo.width]
    assert quadro["peso_com_calibracao"][0] == float(bruto)
    assert 1 < quadro["peso_com_calibracao"][0] < 10_000  # peso de pessoa, não ×1e8


def test_segunda_execucao_nao_reconverte(escrever_bruto, tmp_path: Path) -> None:
    raiz, lake, primeira = converter_t3(escrever_bruto, tmp_path)
    assert primeira.converted == 2

    segunda = converter.convert(raiz, lake)

    assert (segunda.converted, segunda.skipped, segunda.errors) == (0, 2, [])


def test_trimestre_reponderado_vira_versao_nova_e_substitui_o_parquet(
    escrever_bruto, tmp_path: Path
) -> None:
    """Um ZIP novo do mesmo trimestre (outro carimbo e conteúdo) é reconvertido."""
    raiz, lake, _ = converter_t3(escrever_bruto, tmp_path)
    antigo = parquet(lake, TRIMESTRAL, 2023, 3)["peso_com_calibracao"][0]

    nova = linhas("PNADC_032023.txt")
    campo = LEIAUTE.campo("v1028")
    nova[0] = (
        nova[0][: campo.start - 1] + "000999.99999999" + nova[0][campo.start - 1 + 15 :]
    )
    pasta = raiz / "pnadc-trimestral"
    corpo = io.BytesIO()
    with zipfile.ZipFile(corpo, "w") as zf:
        zf.writestr("PNADC_032023.txt", ("\r\n".join(nova) + "\r\n").encode("latin-1"))
    (pasta / "pnadc-trimestral_2023-T3@20270301.zip").write_bytes(corpo.getvalue())

    res = converter.convert(raiz, lake)

    assert (res.converted, res.errors) == (2, [])
    atual = parquet(lake, TRIMESTRAL, 2023, 3)
    assert atual.height == 30  # uma versão só: a vigente substituiu a anterior
    assert atual["peso_com_calibracao"][0] == pytest.approx(999.99999999)
    assert antigo != atual["peso_com_calibracao"][0]


def test_dois_trimestres_de_eras_diferentes(escrever_bruto, tmp_path: Path) -> None:
    raiz = escrever_bruto({**T1_2012, **T3_2023})
    lake = tmp_path / "lake"

    res = converter.convert(raiz, lake)

    assert (res.converted, res.errors) == (4, [])
    antigo = parquet(lake, TRIMESTRAL, 2012, 1)
    novo = parquet(lake, TRIMESTRAL, 2023, 3)
    assert antigo.height == 24 and novo.height == 30
    assert antigo.columns == novo.columns  # mesmo esquema nas duas eras
    assert antigo["numero_trimestre"].unique().to_list() == [1]


def test_check_dataset_aprova_os_tres_datasets(escrever_bruto, tmp_path: Path) -> None:
    """Série atual: os três datasets (a ponderação v1 tem o teste dela)."""
    raiz = escrever_bruto(T3_2023)
    deflatores = raiz / "pnadc-deflatores"
    deflatores.mkdir()
    corpo = io.BytesIO()
    with zipfile.ZipFile(corpo, "w") as zf:
        zf.writestr(
            "deflator_PNADC_2023_trimestral_070809.xls",
            (FIXTURES / "deflator_PNADC_trimestral.xls").read_bytes(),
        )
    (deflatores / "pnadc-deflatores@20261118.zip").write_bytes(corpo.getvalue())
    lake = tmp_path / "lake"

    res = converter.convert(raiz, lake)

    assert (res.converted, res.errors) == (3, [])
    for dataset in (TRIMESTRAL, PESOS, DEFLATORES):
        assert check_dataset(lake / SOURCE_ID / dataset) == [], dataset
    tabela = pl.read_parquet(lake / SOURCE_ID / DEFLATORES / f"{DEFLATORES}.parquet")
    assert tabela.height == 12  # as 12 linhas de dados do recorte da planilha
    assert tabela.schema["deflator_habitual"] == pl.Float64
    assert tabela["codigo_uf"].to_list()[0] == "11"
    assert tabela["trimestre_movel"].to_list()[0] == "01-02-03"


# --- erros: o conversor para antes de gravar lixo ------------------------------------


def test_sem_leiaute_no_bruto_o_erro_manda_rodar_o_sync(
    escrever_bruto, tmp_path: Path
) -> None:
    raiz = escrever_bruto(T3_2023, leiaute=False)

    res = converter.convert(raiz, tmp_path / "lake")

    assert res.converted == 0
    assert len(res.errors) == 1 and "rode o sync" in res.errors[0]


def test_arquivo_truncado_nao_e_convertido(escrever_bruto, tmp_path: Path) -> None:
    raiz = escrever_bruto(T3_2023)
    bytes_ = (FIXTURES / "PNADC_032023.txt").read_bytes()[:-100]
    (raiz / "pnadc-trimestral" / "pnadc-trimestral_2023-T3@20261118.zip").write_bytes(
        _zip("PNADC_032023.txt", bytes_)
    )

    res = converter.convert(raiz, tmp_path / "lake")

    assert res.converted == 0
    assert "múltiplo do registro" in res.errors[0]


def test_leiaute_de_outra_largura_para_a_conversao(
    escrever_bruto, tmp_path: Path
) -> None:
    raiz = escrever_bruto(T3_2023)
    larga = b"".join(
        linha + b"  " + b"\r\n"
        for linha in (FIXTURES / "PNADC_032023.txt").read_bytes().split(b"\r\n")[:-1]
    )
    (raiz / "pnadc-trimestral" / "pnadc-trimestral_2023-T3@20261118.zip").write_bytes(
        _zip("PNADC_032023.txt", larga)
    )

    res = converter.convert(raiz, tmp_path / "lake")

    assert res.converted == 0
    assert "mudou o leiaute" in res.errors[0]


def test_zip_com_o_trimestre_errado_no_nome_e_erro(
    escrever_bruto, tmp_path: Path
) -> None:
    raiz = escrever_bruto({(2023, 4): ("PNADC_032023.txt", "PNADC_042023.txt")})

    res = converter.convert(raiz, tmp_path / "lake")

    assert res.converted == 0
    assert "2023-T3" in res.errors[0] and "2023-T4" in res.errors[0]


def test_dataset_desconhecido_e_erro(escrever_bruto, tmp_path: Path) -> None:
    res = converter.convert(escrever_bruto(T3_2023), tmp_path / "lake", datasets=["x"])
    assert res.errors == ["dataset desconhecido: x"]


def _zip(membro: str, corpo: bytes) -> bytes:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as zf:
        zf.writestr(membro, corpo)
    return buffer.getvalue()


def test_inventario_diz_o_destino_de_cada_arquivo(
    escrever_bruto, tmp_path: Path
) -> None:
    raiz = escrever_bruto(T3_2023)
    pasta = raiz / "pnadc-trimestral"
    (pasta / "pnadc-trimestral_2023-T3@20250101.zip").write_bytes(
        montar_zip_trimestre("PNADC_032023.txt", "PNADC_032023.txt")
    )

    plano = {p.path.name: p for p in converter.inventory(raiz)}

    assert plano["pnadc-trimestral_2023-T3@20261118.zip"].dataset == TRIMESTRAL
    assert plano["pnadc-trimestral_2023-T3@20250101.zip"].skip_reason == "superado"
    leiaute = plano["pnadc-trimestral_dicionario-e-input@20221031.zip"]
    assert leiaute.skip_reason == "nao_tabular"
