"""Leiaute (``input`` SAS) da PNAD Contínua trimestral: leitura e versões.

Exige o extra ``analysis`` (usa o leitor de largura fixa do ``quantilica-analytics``).
"""

from __future__ import annotations

import io
import zipfile
from pathlib import Path

import pytest
from conftest import FIXTURES, montar_zip_input

pytest.importorskip("quantilica.analytics")

from quantilica.analytics.lake import LakeError  # noqa: E402

from ibge_microdados_fetcher.lake import PESOS, TRIMESTRAL, contrato  # noqa: E402
from ibge_microdados_fetcher.leiaute import (  # noqa: E402
    escolher_leiaute,
    leiautes_do_bruto,
    parse_leiaute,
)

INPUT = (FIXTURES / "input_PNADC_trimestral.txt").read_text(encoding="latin-1")


def test_input_oficial_tem_420_campos_contiguos_em_3478_caracteres() -> None:
    leiaute = parse_leiaute(INPUT, "20221031")

    assert len(leiaute.campos) == 420
    assert leiaute.largura == 3478
    assert leiaute.campos[0].name == "ano"
    assert leiaute.campo("v1028").start == 50
    replicados = [
        c for c in leiaute.campos if c.name.startswith("v1028") and len(c.name) > 5
    ]
    assert len(replicados) == 200
    assert sum(c.kind == "str" for c in leiaute.campos) == 180


def test_contratos_cobrem_exatamente_o_leiaute() -> None:
    """Nenhum campo do leiaute fica sem coluna nos contratos (fidelidade)."""
    leiaute = parse_leiaute(INPUT, "20221031")
    principal = {n for f in contrato(TRIMESTRAL).fields for n in f.nome_na_fonte}
    pesos = {n for f in contrato(PESOS).fields for n in f.nome_na_fonte}

    nomes = {c.name for c in leiaute.campos}
    assert {n.lower() for n in principal} | {n.lower() for n in pesos} == nomes
    # Os pesos replicados só existem no dataset de pesos.
    assert not {n for n in principal if n.lower().startswith("v1028") and len(n) > 5}


def test_lacuna_no_leiaute_e_erro() -> None:
    with pytest.raises(LakeError, match="lacuna ou sobreposição"):
        parse_leiaute("@0001 Ano $4.\n@0006 Trimestre $1.\n", "x")


def test_campo_repetido_e_leiaute_vazio_sao_erro() -> None:
    with pytest.raises(LakeError, match="repetido"):
        parse_leiaute("@0001 Ano $4.\n@0005 Ano $1.\n", "x")
    with pytest.raises(LakeError, match="nenhum campo"):
        parse_leiaute("/* só comentário */", "x")


def _bruto_com_versoes(tmp_path: Path, versoes: dict[str, str]) -> Path:
    pasta = tmp_path / "_documentacao" / "pnadc-trimestral"
    pasta.mkdir(parents=True)
    for carimbo, texto in versoes.items():
        buffer = io.BytesIO()
        with zipfile.ZipFile(buffer, "w") as zf:
            zf.writestr("dicionario_PNADC_microdados_trimestral.xls", b"xls")
            zf.writestr("input_PNADC_trimestral.txt", texto.encode("latin-1"))
        nome = f"pnadc-trimestral_dicionario-e-input@{carimbo}.zip"
        (pasta / nome).write_bytes(buffer.getvalue())
    return tmp_path


def test_versoes_do_leiaute_vem_do_carimbo_da_mais_nova_para_a_mais_antiga(
    tmp_path: Path,
) -> None:
    com_campo_novo = INPUT.replace(";\nrun;", "@3479 XNOVO $2.\n;\nrun;")
    raiz = _bruto_com_versoes(tmp_path, {"20221031": INPUT, "20270301": com_campo_novo})

    leiautes = leiautes_do_bruto(raiz)

    assert [(item.versao, item.largura) for item in leiautes] == [
        ("20270301", 3480),
        ("20221031", 3478),
    ]


def test_registro_escolhe_a_versao_pela_largura(tmp_path: Path) -> None:
    """Trimestres de 3.478 e de 3.480 caracteres convivem, cada um no seu leiaute."""
    com_campo_novo = INPUT.replace(";\nrun;", "@3479 XNOVO $2.\n;\nrun;")
    leiautes = leiautes_do_bruto(
        _bruto_com_versoes(tmp_path, {"20221031": INPUT, "20270301": com_campo_novo})
    )

    assert escolher_leiaute(leiautes, 3478).versao == "20221031"
    assert escolher_leiaute(leiautes, 3480).versao == "20270301"
    with pytest.raises(LakeError, match="mudou o leiaute"):
        escolher_leiaute(leiautes, 3500)


def test_sem_leiaute_no_bruto_manda_rodar_o_sync(tmp_path: Path) -> None:
    assert leiautes_do_bruto(tmp_path) == []
    with pytest.raises(LakeError, match="rode o sync"):
        escolher_leiaute([], 3478)


def test_zip_sem_input_e_erro(tmp_path: Path) -> None:
    pasta = tmp_path / "_documentacao" / "pnadc-trimestral"
    pasta.mkdir(parents=True)
    (pasta / "pnadc-trimestral_dicionario-e-input@20221031.zip").write_bytes(
        montar_zip_input(carimbo_input="leia-me.txt")
    )
    with pytest.raises(LakeError, match="input_"):
        leiautes_do_bruto(tmp_path)
