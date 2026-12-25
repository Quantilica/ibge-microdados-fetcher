"""Tests for ibge-microdados-fetcher catalog (grupos, descoberta e nomes do bruto)."""

from __future__ import annotations

import logging
from pathlib import Path

import pytest
from conftest import FIXTURES, FakeIbge, http_date, montar_zip_input
from quantilica.core.identifiers import check_dataset_id, entry_id
from quantilica.core.lake import file_key
from quantilica.core.storage import ConventionalDataRepository

from ibge_microdados_fetcher.catalog import (
    GROUP_ALIASES,
    GROUPS,
    list_datasets,
    resolve_group,
)
from ibge_microdados_fetcher.discover import (
    DescobertaError,
    descobrir_trimestres,
    parse_autoindex,
)
from ibge_microdados_fetcher.storage import DataRepository, path_for

LAST = "2025-08-15 10:20"


def publicar(
    fake: FakeIbge,
    anos: dict[int, list[tuple[str, str]]],
    *,
    leiaute: str = "Dicionario_e_input_20221031.zip",
) -> None:
    """Publica as pastas de ano e a ``Documentacao`` no servidor falso."""
    fake.indice(
        "",
        [(f"{ano}/", LAST, "-") for ano in sorted(anos)]
        + [("Documentacao/", "2026-07-01 14:55", "-"), ("LEIA-ME.pdf", LAST, "328K")],
    )
    for ano, arquivos in anos.items():
        fake.indice(f"{ano}/", [(nome, data, "207M") for nome, data in arquivos])
    fake.indice(
        "Documentacao/",
        [
            ("Chaves_PNADC.pdf", "2020-03-02 08:46", "108K"),
            ("Deflatores.zip", "2026-11-18 09:00", "255K"),
            (leiaute, "2022-10-31 16:34", "69K"),
            ("Variaveis_PNADC_Trimestral.xls", "2026-11-18 09:00", "388K"),
        ],
    )


ANOS_2026 = {
    2024: [
        ("PNADC_012024_20250815.zip", LAST),
        ("PNADC_022024_20260324.zip", "2026-03-23 09:24"),
    ],
    2025: [("PNADC_012025.zip", LAST), ("PNADC_022025.zip", "2025-08-25 09:00")],
    2026: [
        ("PNADC_012026.zip", "2026-04-24 08:33"),
        ("PNADC_022026.zip", "2026-08-14 09:00"),
    ],
}


def test_parse_da_listagem_real_do_servidor() -> None:
    """A listagem real de ``Microdados/`` (gravada em 25/12/2026) é lida inteira."""
    html = (FIXTURES / "autoindex_microdados.html").read_bytes().decode("latin-1")
    itens = parse_autoindex(html)
    pastas = [i.nome for i in itens if i.diretorio]
    assert pastas[:2] == ["2012/", "2013/"]
    assert {"2026/", "Documentacao/", "Projecoes_Anteriores/"} <= set(pastas)
    assert "Parent Directory" not in [i.nome for i in itens]
    arquivos = {i.nome: i for i in itens if not i.diretorio}
    assert arquivos["LEIA-ME.pdf"].tamanho == "328K"
    assert arquivos["LEIA-ME.pdf"].modificado == "2021-04-14 11:17"


def test_trimestres_vem_da_listagem_com_url_e_chave(
    fake_ibge: FakeIbge, cliente
) -> None:
    publicar(fake_ibge, ANOS_2026)

    entradas = descobrir_trimestres(
        cliente, "pnadc-trimestral", base=fake_ibge.microdados
    )

    assert [e.id for e in entradas] == [
        "pnadc-trimestral_2024-T1",
        "pnadc-trimestral_2024-T2",
        "pnadc-trimestral_2025-T1",
        "pnadc-trimestral_2025-T2",
        "pnadc-trimestral_2026-T1",
        "pnadc-trimestral_2026-T2",
    ]
    por_id = {e.id: e for e in entradas}
    # Até 2024 o nome leva a data da geração; de 2025 em diante, não.
    assert por_id["pnadc-trimestral_2024-T2"].url == (
        fake_ibge.microdados + "2024/PNADC_022024_20260324.zip"
    )
    assert por_id["pnadc-trimestral_2026-T2"].url.endswith("2026/PNADC_022026.zip")
    assert {e.ext for e in entradas} == {"zip"}
    assert (
        por_id["pnadc-trimestral_2026-T1"].year,
        por_id["pnadc-trimestral_2026-T1"].quarter,
    ) == (2026, 1)


def test_catalogo_completo_traz_trimestres_leiaute_e_deflatores(
    fake_ibge: FakeIbge, cliente
) -> None:
    publicar(fake_ibge, ANOS_2026)

    entradas = list_datasets(client=cliente, base=fake_ibge.microdados)

    por_grupo: dict[str, list[dict]] = {}
    for e in entradas:
        por_grupo.setdefault(e["group"], []).append(e)
    assert set(por_grupo) == set(GROUPS)
    docs = [e for e in por_grupo["pnadc-trimestral"] if e["documentacao"]]
    assert [d["id"] for d in docs] == ["pnadc-trimestral_dicionario-e-input"]
    assert docs[0]["url"].endswith("Documentacao/Dicionario_e_input_20221031.zip")
    assert [e["url"].rsplit("/", 1)[-1] for e in por_grupo["pnadc-deflatores"]] == [
        "Deflatores.zip"
    ]
    assert len(por_grupo["pnadc-trimestral"]) == 6 + 1


def test_leiaute_novo_substitui_o_antigo_na_pasta(fake_ibge: FakeIbge, cliente) -> None:
    publicar(fake_ibge, ANOS_2026)
    fake_ibge.indice(
        "Documentacao/",
        [
            ("Dicionario_e_input_20221031.zip", "2022-10-31 16:34", "69K"),
            ("Dicionario_e_input_20270301.zip", "2027-03-01 10:00", "70K"),
        ],
    )

    entradas = list_datasets(
        "pnadc-trimestral", client=cliente, base=fake_ibge.microdados
    )

    docs = [e for e in entradas if e["documentacao"]]
    assert [d["url"].rsplit("/", 1)[-1] for d in docs] == [
        "Dicionario_e_input_20270301.zip"
    ]


def test_dois_zips_do_mesmo_trimestre_ficam_com_o_mais_recente(
    fake_ibge: FakeIbge, cliente
) -> None:
    publicar(
        fake_ibge,
        {
            2024: [
                ("PNADC_022024_20250815.zip", LAST),
                ("PNADC_022024_20260324.zip", "2026-03-23 09:24"),
            ]
        },
    )

    entradas = descobrir_trimestres(
        cliente, "pnadc-trimestral", base=fake_ibge.microdados
    )

    assert [e.url.rsplit("/", 1)[-1] for e in entradas] == ["PNADC_022024_20260324.zip"]


def test_zip_desconhecido_ou_de_outro_ano_e_avisado_e_ignorado(
    fake_ibge: FakeIbge, cliente, caplog: pytest.LogCaptureFixture
) -> None:
    publicar(
        fake_ibge,
        {
            2025: [
                ("PNADC_012025.zip", LAST),
                ("PNADC_052025.zip", LAST),  # trimestre 5 não existe
                ("PNADC_012024.zip", LAST),  # ano diferente da pasta
                ("Leia-me.zip", LAST),
            ]
        },
    )

    with caplog.at_level(logging.WARNING, logger="ibge_microdados_fetcher.discover"):
        entradas = descobrir_trimestres(
            cliente, "pnadc-trimestral", base=fake_ibge.microdados
        )

    assert [e.id for e in entradas] == ["pnadc-trimestral_2025-T1"]
    assert caplog.text.count("ignorado") == 3


@pytest.mark.parametrize("quebra", ["404", "vazia"])
def test_listagem_quebrada_e_erro_nunca_catalogo_vazio(
    fake_ibge: FakeIbge, cliente, quebra: str
) -> None:
    if quebra == "vazia":  # 200 de manutenção, sem linhas
        fake_ibge.indice("", [])
    with pytest.raises(DescobertaError):
        descobrir_trimestres(cliente, "pnadc-trimestral", base=fake_ibge.microdados)


def test_pasta_de_ano_sem_zip_de_trimestre_e_erro(fake_ibge: FakeIbge, cliente) -> None:
    fake_ibge.indice("", [("2026/", LAST, "-")])
    fake_ibge.indice("2026/", [("LEIA-ME.txt", LAST, "1K")])
    with pytest.raises(DescobertaError, match="nenhum ZIP"):
        descobrir_trimestres(cliente, "pnadc-trimestral", base=fake_ibge.microdados)


# --- grupos, apelidos e nomes do bruto ----------------------------------------------


def test_apelidos_resolvem_para_grupos_do_catalogo() -> None:
    assert resolve_group("pnadc") == ["pnadc-trimestral", "pnadc-deflatores"]
    assert resolve_group("pnadc-deflatores") == ["pnadc-deflatores"]
    assert set(GROUP_ALIASES) == {"pnadc", "trimestral", "deflatores"}
    with pytest.raises(ValueError, match="Grupo desconhecido"):
        resolve_group("grupo_inexistente_xyz")


def test_grupos_sao_ids_de_dataset_validos() -> None:
    """O group é o dataset_id: kebab-case, sem período, sem repetir a fonte."""
    for group in GROUPS:
        assert check_dataset_id(group, source_id="ibge-microdados") == []


def test_arquivo_bruto_segue_a_norma(
    fake_ibge: FakeIbge, cliente, tmp_path: Path
) -> None:
    """Pasta = group, prefixo do arquivo = pasta e id da entrada = nome sem carimbo.

    O documento oficial (``documentacao``) tem o mesmo nome de arquivo, mas fica em
    ``_documentacao/<grupo>/``.
    """
    publicar(fake_ibge, ANOS_2026)
    entradas = list_datasets(client=cliente, base=fake_ibge.microdados)
    assert entradas, "o catálogo não tem entradas: o teste ficaria vazio"
    for entry in entradas:
        path = path_for(tmp_path, entry)
        relativo = path.relative_to(tmp_path).parts
        if entry["documentacao"]:
            assert relativo[:2] == ("_documentacao", entry["group"])
        else:
            assert relativo[0] == entry["group"]
        assert path.name.startswith(
            (f"{entry['group']}_", f"{entry['group']}@", f"{entry['group']}.")
        )
        assert file_key(path.name) == entry["id"]


def test_trimestre_sem_zero_a_esquerda(tmp_path: Path) -> None:
    """O token de trimestre é ``AAAA-T3`` (nunca ``T03``) e o id acompanha o nome."""
    entry = {"group": "pnadc-trimestral", "year": 2026, "quarter": 3, "ext": "zip"}
    path = path_for(tmp_path, entry)
    assert path == tmp_path / "pnadc-trimestral" / "pnadc-trimestral_2026-T3.zip"
    assert "T03" not in path.name
    assert file_key(path.name) == entry_id("pnadc-trimestral", "2026-T3")


def test_carimbo_vem_do_last_modified(tmp_path: Path) -> None:
    import datetime as dt

    entry = {"group": "pnadc-trimestral", "year": 2024, "quarter": 2, "ext": "zip"}
    path = path_for(tmp_path, entry, dt.date(2026, 3, 23))
    assert path.name == "pnadc-trimestral_2024-T2@20260323.zip"


def test_repositorio_herda_a_convencao_do_core() -> None:
    """O DataRepository não reimplementa o caminho: herda do core."""
    assert issubclass(DataRepository, ConventionalDataRepository)
    assert "path_for_entry" not in vars(DataRepository)


def test_zip_do_input_de_teste_tem_o_membro_esperado() -> None:
    import io
    import zipfile

    with zipfile.ZipFile(io.BytesIO(montar_zip_input())) as zf:
        assert zf.namelist() == ["input_PNADC_trimestral.txt"]
    assert http_date(2026, 11, 18).endswith("GMT")


def test_acervo_fechado_nao_e_grupo_de_coleta() -> None:
    pytest.importorskip("quantilica.analytics")
    from ibge_microdados_fetcher.catalog import ACERVOS_FECHADOS, GROUPS, resolve_group
    from ibge_microdados_fetcher.lake import COLECOES

    assert set(ACERVOS_FECHADOS) == {"pnadc-trimestral-v1"}
    assert not set(ACERVOS_FECHADOS) & set(GROUPS)
    assert set(ACERVOS_FECHADOS) <= set(COLECOES)  # mas é coleção do conversor
    with pytest.raises(ValueError, match="acervo fechado"):
        resolve_group("pnadc-trimestral-v1")
