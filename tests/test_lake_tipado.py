"""Parquet tipado do lake: contrato de colunas, tipos, rodapé e falhas de cast."""

from __future__ import annotations

import io
import json
import zipfile
from collections.abc import Callable
from importlib import resources
from pathlib import Path

import pytest
from conftest import FIXTURES

pytest.importorskip("quantilica.analytics.lake")

import pyarrow as pa  # noqa: E402
import pyarrow.parquet as pq  # noqa: E402
from quantilica.analytics.lake import check_dataset  # noqa: E402
from quantilica.analytics.lake_nomes import (  # noqa: E402
    nome_conforma,
    tipo_logico_de_arrow,
    tipos_logicos_esperados,
)
from quantilica.analytics.schema import DataContract  # noqa: E402
from quantilica.core import docs  # noqa: E402

from ibge_microdados_fetcher.lake import (  # noqa: E402
    DATASETS,
    PESOS,
    SOURCE_ID,
    TRIMESTRAL,
    contrato,
    converter,
)
from ibge_microdados_fetcher.leiaute import parse_leiaute  # noqa: E402

# Tipo do contrato -> tipo Arrow que o conversor grava.
ARROW = {
    "string": "string",
    "int32": "int32",
    "int64": "int64",
    "float64": "double",
    "decimal(12,2)": "decimal128(12, 2)",
}

BrutoEscrito = Callable[..., Path]
LEIAUTE = parse_leiaute(
    (FIXTURES / "input_PNADC_trimestral.txt").read_text(encoding="latin-1"), "x"
)


def _parquets(lake: Path, dataset_id: str) -> list[Path]:
    return sorted((lake / SOURCE_ID / dataset_id).rglob("*.parquet"))


def _converter(tmp_path: Path, escrever: BrutoEscrito) -> Path:
    raiz = escrever({(2023, 3): ("PNADC_032023.txt", "PNADC_032023.txt")})
    lake = tmp_path / "lake"
    resultado = converter.convert(raiz, lake, datasets=[TRIMESTRAL, PESOS])
    assert (resultado.converted, resultado.errors) == (2, [])
    return lake


# --- contratos empacotados ------------------------------------------------------------


def test_um_contrato_por_dataset() -> None:
    pasta = resources.files("ibge_microdados_fetcher") / "contratos"
    nomes = {
        item.name.removesuffix(".columns.toml")
        for item in pasta.iterdir()
        if item.name.endswith(".columns.toml")
    }
    assert nomes == set(DATASETS)  # sem contrato órfão nem dataset sem contrato


@pytest.mark.parametrize("dataset_id", DATASETS)
def test_contrato_empacotado_e_achado_por_importlib_resources(dataset_id: str) -> None:
    raiz = resources.files("ibge_microdados_fetcher")
    assert (raiz / "contratos" / f"{dataset_id}.columns.toml").is_file()

    c = contrato(dataset_id)

    assert isinstance(c, DataContract)
    assert c.dataset_id == dataset_id
    assert c.conformado
    assert c.colunas_extras == "erro"
    assert contrato(dataset_id) is c  # em cache


def test_contrato_ausente_e_erro() -> None:
    with pytest.raises(FileNotFoundError, match="nao-existe"):
        contrato("nao-existe")


@pytest.mark.parametrize("dataset_id", DATASETS)
def test_definicao_nomes_e_descricoes(dataset_id: str) -> None:
    c = contrato(dataset_id)

    c.check_definition()
    for f in c.fields:
        assert f.description, f"{dataset_id}.{f.name} sem descricao"
        assert f.description.rstrip().endswith((".", "?", ")")), (
            f"{dataset_id}.{f.name}"
        )
        assert f.nome_na_fonte, f"{dataset_id}.{f.name} sem nome_na_fonte"
        assert nome_conforma(f.name), f"{dataset_id}.{f.name} fora do padrão"
        assert len(f.name) <= 63, f.name
        assert f.tipo in ARROW, f"{dataset_id}.{f.name}: {f.tipo}"


def test_descricao_vem_do_dicionario_oficial() -> None:
    """A descrição de cada variável traz a pergunta, o período e as categorias."""
    por_nome = {f.name: f for f in contrato(TRIMESTRAL).fields}

    sexo = por_nome["sexo"].description
    assert "Sexo" in sexo and "Período" in sexo
    assert "1 = Homem" in sexo and "2 = Mulher" in sexo
    assert "Peso" in por_nome["peso_com_calibracao"].description


def test_nomes_unicos_e_codigo_da_fonte_preservado() -> None:
    for dataset_id in (TRIMESTRAL, PESOS):
        nomes = [f.name for f in contrato(dataset_id).fields]
        assert len(nomes) == len(set(nomes))
    c = contrato(TRIMESTRAL)
    assert {n for f in c.fields for n in f.nome_na_fonte} >= {
        "v2009",
        "vd4020",
        "v4010",
    }


@pytest.mark.parametrize("dataset_id", DATASETS)
def test_contrato_sobrevive_a_ida_e_volta_pelo_toml(dataset_id: str) -> None:
    c = contrato(dataset_id)

    de_novo = DataContract.from_toml(c.to_toml())

    assert de_novo.sha256() == c.sha256()
    assert [f.name for f in de_novo.fields] == [f.name for f in c.fields]


# --- uma conversão por dataset --------------------------------------------------------


@pytest.mark.parametrize("dataset_id", [TRIMESTRAL, PESOS])
def test_dataset_sai_com_os_nomes_e_tipos_do_contrato(
    tmp_path: Path, escrever_bruto: BrutoEscrito, dataset_id: str
) -> None:
    lake = _converter(tmp_path, escrever_bruto)

    [parquet] = _parquets(lake, dataset_id)
    assert parquet.parent.name == "trimestre=T3"
    assert parquet.parent.parent.name == "ano=2023"  # do nome do arquivo bruto
    schema = pq.read_schema(parquet)
    # ``ano`` é a partição: o escritor o tira do Parquet.
    campos = [f for f in contrato(dataset_id).fields if f.name != "ano"]
    assert schema.names == [f.name for f in campos]  # ordem do contrato
    for campo in campos:
        assert str(schema.field(campo.name).type) == ARROW[campo.tipo], campo.name
    for f in schema:
        assert not pa.types.is_large_string(f.type), f.name
        assert not pa.types.is_null(f.type), f.name
        assert not pa.types.is_dictionary(f.type), f.name
        esperado = tipos_logicos_esperados(f.name)
        if esperado is not None:
            assert tipo_logico_de_arrow(str(f.type)) in esperado, f.name
    assert check_dataset(lake / SOURCE_ID / dataset_id) == []


def test_rodape_registra_esquema_contrato_e_conversor(
    tmp_path: Path, escrever_bruto: BrutoEscrito
) -> None:
    lake = _converter(tmp_path, escrever_bruto)

    [parquet] = _parquets(lake, TRIMESTRAL)
    meta = {
        k.decode(): v.decode()
        for k, v in (pq.read_schema(parquet).metadata or {}).items()
    }
    assert meta["quantilica.schema_version"] == "2"
    assert meta["quantilica.contract.version"] == "1"
    assert meta["quantilica.contract.id"] == TRIMESTRAL
    assert meta["quantilica.contract.sha256"] == contrato(TRIMESTRAL).sha256()
    assert meta["quantilica.source_id"] == SOURCE_ID
    assert "ibge-microdados-fetcher" in meta["quantilica.converter"]
    assert not json.loads(meta.get("quantilica.cast_nulls", "{}"))
    descritor = json.loads(
        (lake / SOURCE_ID / TRIMESTRAL / "_dataset.json").read_text()
    )
    assert descritor["schema_version"] == 2
    assert descritor["partition_keys"] == ["ano", "trimestre"]
    assert descritor["partition_types"] == {"ano": "int", "trimestre": "varchar"}
    assert descritor["dataset_id"] == TRIMESTRAL


@pytest.mark.parametrize("dataset_id", [TRIMESTRAL, PESOS])
def test_esquema_de_referencia_da_documentacao_e_o_que_a_conversao_grava(
    tmp_path: Path, escrever_bruto: BrutoEscrito, dataset_id: str
) -> None:
    """``docs/datasets/<id>.schema.json`` acompanha o contrato e o Parquet."""
    lake = _converter(tmp_path, escrever_bruto)
    pagina = (
        Path(__file__).parents[1] / "docs" / "datasets" / f"{dataset_id}.schema.json"
    )

    gravado = json.loads(pagina.read_text(encoding="utf-8"))
    real = docs.schema_from_lake(lake, SOURCE_ID, dataset_id)

    assert gravado["particoes"] == real["particoes"]
    assert [(c["nome"], c["tipos"]) for c in gravado["colunas"]] == [
        (c["nome"], c["tipos"]) for c in real["colunas"]
    ]


# --- falhas ---------------------------------------------------------------------------


def _bruto_com_linha_alterada(
    escrever: BrutoEscrito, campo: str, valor: str, linhas: int = 30
) -> Path:
    """O recorte de 2023-T3 com ``valor`` em ``campo`` nas primeiras ``linhas``."""
    posicao = LEIAUTE.campo(campo)
    texto = (FIXTURES / "PNADC_032023.txt").read_bytes().decode("latin-1")
    registros = texto.split("\r\n")[:-1]
    for i in range(linhas):
        r = registros[i]
        registros[i] = (
            r[: posicao.start - 1]
            + valor.ljust(posicao.width)[: posicao.width]
            + r[posicao.start - 1 + posicao.width :]
        )
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as zf:
        zf.writestr(
            "PNADC_032023.txt", ("\r\n".join(registros) + "\r\n").encode("latin-1")
        )
    raiz = escrever({})
    arquivo = raiz / "pnadc-trimestral" / "pnadc-trimestral_2023-T3@20261118.zip"
    arquivo.write_bytes(buffer.getvalue())
    return raiz


def test_valor_que_nao_converte_derruba_o_dataset_com_a_coluna_na_mensagem(
    tmp_path: Path, escrever_bruto: BrutoEscrito
) -> None:
    """Idade com letra em todas as linhas: acima da tolerância, nada é gravado."""
    raiz = _bruto_com_linha_alterada(escrever_bruto, "v2009", "abc")

    resultado = converter.convert(raiz, tmp_path / "lake", datasets=[TRIMESTRAL])

    assert resultado.converted == 0
    assert "idade_anos" in resultado.errors[0]
    assert not _parquets(tmp_path / "lake", TRIMESTRAL)


def test_peso_com_virgula_decimal_tambem_falha_em_vez_de_virar_zero(
    tmp_path: Path, escrever_bruto: BrutoEscrito
) -> None:
    """O IBGE usa ponto: um peso com vírgula (leiaute novo?) não é lido em silêncio."""
    raiz = _bruto_com_linha_alterada(escrever_bruto, "v1028", "000319,51681682")

    resultado = converter.convert(raiz, tmp_path / "lake", datasets=[TRIMESTRAL])

    assert resultado.converted == 0
    assert "peso_com_calibracao" in resultado.errors[0]
