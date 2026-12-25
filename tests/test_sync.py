"""Sync com servidor falso: frescor por ``Last-Modified``/``ETag`` e versões novas.

A fonte reaplica pesos em lote (15/08/2025, 10/12/2025, 24/03/2026): o trimestre
antigo muda de ``Last-Modified`` (e, até 2024, de nome). Cada versão nova é um arquivo
novo no bruto (``@carimbo``) ao lado das anteriores: nada se apaga.
"""

from __future__ import annotations

import io
import zipfile
from pathlib import Path

import pytest
from conftest import FakeIbge, http_date, montar_zip_input
from quantilica.core.http import remote_zip_members
from quantilica.core.manifests import read_manifest_sidecar
from test_catalog import LAST, publicar

from ibge_microdados_fetcher import catalog
from ibge_microdados_fetcher.plugin import fetcher


def zip_de(texto: str) -> bytes:
    """Um ZIP válido (o sync confere a assinatura) com um membro de texto."""
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as zf:
        zf.writestr("PNADC.txt", texto)
    return buffer.getvalue()


ZIP_2024_T2_V1 = zip_de("versao-antiga-2024-t2")
ZIP_2024_T2_V2 = zip_de("versao-nova-2024-t2-reponderada")
ZIP_2026_T2 = zip_de("trimestre-2026-t2")


def servir(fake: FakeIbge, ano_t2_url: str, corpo: bytes, etag: str, dia: int) -> None:
    """Publica o trimestre 2024-T2 (nome com data) e o 2026-T2 (nome sem data)."""
    publicar(
        fake,
        {
            2024: [(ano_t2_url, f"2026-03-{dia} 09:24")],
            2026: [("PNADC_022026.zip", "2026-08-14 09:00")],
        },
    )
    fake.zip("2024/" + ano_t2_url, corpo, etag, http_date(2026, 3, dia))
    fake.zip("2026/PNADC_022026.zip", ZIP_2026_T2, '"c"', http_date(2026, 8, 14))
    fake.zip(
        "Documentacao/Dicionario_e_input_20221031.zip",
        montar_zip_input(),
        '"d"',
        http_date(2022, 10, 31),
    )


@pytest.fixture
def app(fake_ibge: FakeIbge, cliente, monkeypatch: pytest.MonkeyPatch):
    """O ``fetcher`` do pacote apontado para o servidor falso."""
    monkeypatch.setattr(fetcher, "client", cliente)
    monkeypatch.setattr(
        fetcher,
        "list_datasets",
        lambda group=None: catalog.list_datasets(
            group, client=cliente, base=fake_ibge.microdados
        ),
    )
    return fetcher


def sync(app, out: Path, grupo: str = "pnadc-trimestral"):
    entradas = app.list_datasets(grupo)
    resultado = app.download_datasets(entradas, out, workers=1)
    return resultado, app.last_download_stats.transferred


def arquivos(out: Path) -> list[str]:
    return sorted(str(p.relative_to(out)) for p in out.rglob("*.zip"))


def test_sync_baixa_trimestres_e_leiaute_nas_pastas_da_norma(
    app, fake_ibge: FakeIbge, tmp_path: Path
) -> None:
    out = tmp_path / "raw"
    servir(fake_ibge, "PNADC_022024_20260324.zip", ZIP_2024_T2_V1, '"a"', 23)

    (baixados, total, erros), transferidos = sync(app, out)

    assert (baixados, total, erros, transferidos) == (3, 3, [], 3)
    assert arquivos(out) == [
        "_documentacao/pnadc-trimestral/"
        "pnadc-trimestral_dicionario-e-input@20221031.zip",
        "pnadc-trimestral/pnadc-trimestral_2024-T2@20260323.zip",
        "pnadc-trimestral/pnadc-trimestral_2026-T2@20260814.zip",
    ]
    arquivo = out / "pnadc-trimestral" / "pnadc-trimestral_2024-T2@20260323.zip"
    manifesto = read_manifest_sidecar(arquivo)
    assert manifesto is not None
    assert manifesto.url.endswith("2024/PNADC_022024_20260324.zip")
    assert arquivo.read_bytes() == ZIP_2024_T2_V1


def test_nao_mudou_nao_baixa_de_novo(app, fake_ibge: FakeIbge, tmp_path: Path) -> None:
    out = tmp_path / "raw"
    servir(fake_ibge, "PNADC_022024_20260324.zip", ZIP_2024_T2_V1, '"a"', 23)
    sync(app, out)
    caminho = "/Trabalho_e_Rendimento/PNADC/Trimestral/Microdados/2026/PNADC_022026.zip"
    assert fake_ibge.count("GET", caminho) == 1

    (_, _, erros), transferidos = sync(app, out)  # nada mudou no servidor

    assert erros == []
    assert transferidos == 0  # conferido pelo HEAD, não transferido
    assert fake_ibge.count("GET", caminho) == 1
    assert fake_ibge.count("HEAD", caminho) >= 1
    assert len(arquivos(out)) == 3


def test_trimestre_antigo_reponderado_vira_versao_nova_ao_lado_da_anterior(
    app, fake_ibge: FakeIbge, tmp_path: Path
) -> None:
    """24/03/2026: 2024-T2 muda de nome e de ``Last-Modified``; a versão velha fica."""
    out = tmp_path / "raw"
    servir(fake_ibge, "PNADC_022024_20250815.zip", ZIP_2024_T2_V1, '"a"', 15)
    sync(app, out)
    assert "pnadc-trimestral/pnadc-trimestral_2024-T2@20260315.zip" in arquivos(out)

    # O IBGE republica: o nome antigo some (404) e o novo entra na listagem.
    fake_ibge.files.pop(
        "/Trabalho_e_Rendimento/PNADC/Trimestral/Microdados/2024/PNADC_022024_20250815.zip"
    )
    servir(fake_ibge, "PNADC_022024_20260324.zip", ZIP_2024_T2_V2, '"b"', 23)
    (baixados, _, erros), transferidos = sync(app, out)

    assert (erros, transferidos) == ([], 1)
    assert baixados == 3
    trimestre = sorted(p for p in arquivos(out) if "2024-T2" in p)
    assert trimestre == [
        "pnadc-trimestral/pnadc-trimestral_2024-T2@20260315.zip",
        "pnadc-trimestral/pnadc-trimestral_2024-T2@20260323.zip",
    ]
    antiga = out / trimestre[0]
    assert antiga.read_bytes() == ZIP_2024_T2_V1  # nada se apaga


def test_mesmo_nome_com_last_modified_novo_tambem_e_versao_nova(
    app, fake_ibge: FakeIbge, tmp_path: Path
) -> None:
    """De 2025 em diante o nome não leva data: só o ``Last-Modified`` avisa."""
    out = tmp_path / "raw"
    servir(fake_ibge, "PNADC_022024_20260324.zip", ZIP_2024_T2_V1, '"a"', 23)
    sync(app, out)

    caminho = "2026/PNADC_022026.zip"
    fake_ibge.zip(caminho, zip_de("reponderado"), '"novo"', http_date(2026, 12, 10))
    (_, _, erros), transferidos = sync(app, out)

    assert (erros, transferidos) == ([], 1)
    assert [p for p in arquivos(out) if "2026-T2" in p] == [
        "pnadc-trimestral/pnadc-trimestral_2026-T2@20260814.zip",
        "pnadc-trimestral/pnadc-trimestral_2026-T2@20261210.zip",
    ]


def test_deflatores_vao_para_a_pasta_do_proprio_grupo(
    app, fake_ibge: FakeIbge, tmp_path: Path
) -> None:
    out = tmp_path / "raw"
    publicar(fake_ibge, {2026: [("PNADC_012026.zip", LAST)]})
    fake_ibge.zip(
        "Documentacao/Deflatores.zip",
        zip_de("deflatores"),
        '"e"',
        http_date(2026, 11, 18),
    )

    (baixados, total, erros), _ = sync(app, out, "pnadc-deflatores")

    assert (baixados, total, erros) == (1, 1, [])
    assert arquivos(out) == ["pnadc-deflatores/pnadc-deflatores@20261118.zip"]


def test_fonte_aceita_range_e_o_indice_do_zip_se_le_pela_cauda(
    app, fake_ibge: FakeIbge
) -> None:
    servir(fake_ibge, "PNADC_022024_20260324.zip", ZIP_2024_T2_V1, '"a"', 23)
    corpo = montar_zip_input()
    fake_ibge.zip(
        "Documentacao/Dicionario_e_input_20221031.zip",
        corpo,
        '"d"',
        http_date(2022, 10, 31),
    )

    membros = remote_zip_members(
        app.client,
        fake_ibge.microdados + "Documentacao/Dicionario_e_input_20221031.zip",
    )

    assert [m.name for m in membros] == ["input_PNADC_trimestral.txt"]
