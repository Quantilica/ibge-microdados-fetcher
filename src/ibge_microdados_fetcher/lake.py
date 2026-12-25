"""Universal Hive Parquet Lake converter for ibge-microdados-fetcher.

R1: a PNAD Contínua trimestral, em três datasets do lake.

- ``pnadc-trimestral``: uma linha por pessoa e trimestre, com as 220 variáveis que não
  são pesos replicados (identificação, demografia, educação, trabalho, rendimento e as
  variáveis derivadas ``VD*``);
- ``pnadc-trimestral-pesos``: a chave da pessoa e os 200 pesos replicados
  (``V1028001`` a ``V1028200``), que ocupam 86 % do registro e por isso ficam à parte
  (a leitura comum não paga por eles); as linhas seguem a mesma ordem do dataset
  principal;
- ``pnadc-deflatores``: a tabela de deflatores do rendimento (``Deflatores.zip``);
- ``pnadc-trimestral-v1-ponderacao`` e ``pnadc-trimestral-v1-pesos``: a **ponderação
  anterior** à reponderação de 15/08/2025, derivada do acervo histórico dos trimestres
  (2012-T1 a 2023-T3), que fica na pasta própria ``pnadc-trimestral-v1`` do bruto.
  O primeiro traz a chave da pessoa, o desenho (estrato e pós-estratos) e os pesos
  amostrais (``V1027``, ``V1028``, ``V1029``, ``V1033``); o segundo, a chave e os 200
  pesos replicados. É a pasta própria que faz o acervo entrar no lake: o conversor
  (e a visão do build) só enxergam a versão vigente de cada arquivo, então versões
  antigas na pasta ``pnadc-trimestral`` nunca chegariam aqui, e a série atual não
  pode ser substituída por elas (ver ``docs/datasets/pnadc-trimestral-v1.md``).

O bruto do trimestre é um ZIP com um ``.txt`` de largura fixa (3.478 caracteres, CRLF,
~2 GB). A conversão extrai o ``.txt`` para a pasta de trabalho (``QUANTILICA_LAKE_
SCRATCH``, ou o próprio lake), lê os campos pelo leiaute oficial (``input`` SAS) com o
leitor de largura fixa do ``quantilica-analytics`` e entrega ao ``LakeWriter`` um frame
de **texto**: quem tipa é o contrato de colunas (``contratos/<dataset_id>.columns.
toml``), não o leitor (o número do IBGE traz ponto decimal explícito e o branco é nulo).

Partição ``ano=/trimestre=T1..T4`` vinda do nome do arquivo bruto
(``pnadc-trimestral_2026-T3@20261118.zip``). O ``LakeWriter`` não particiona por valor
de linha, e aqui não precisa: cada ZIP é um trimestre.

O Parquet é tipado (``quantilica.schema_version`` 2). Idempotência: o ``LakeWriter``
compara o ``sha256`` do ZIP, então o trimestre que não mudou não é lido nem extraído
de novo; o trimestre que o IBGE reponderou (ZIP novo, outro carimbo) é reconvertido.
"""

from __future__ import annotations

import dataclasses
import logging
import os
import re
import shutil
import tempfile
import zipfile
from pathlib import Path
from typing import Any

try:
    import duckdb
    import polars as pl
    from quantilica.analytics.fixed_width import fixed_width_sql
    from quantilica.analytics.lake import (
        SCHEMA_VERSION,
        ConvertResult,
        LakeError,
        LakeWriter,
    )
    from quantilica.analytics.lake_comum import load_packaged_contract, one_line
    from quantilica.analytics.schema import DataContract
    from quantilica.core.lake import (
        DatasetDescriptor,
        Planned,
        file_key,
        partition_types_for,
        select_current,
    )
except ImportError as exc:
    raise ImportError(
        "ibge_microdados_fetcher.lake requer o extra 'analysis': "
        "uv add 'ibge-microdados-fetcher[analysis]' "
        "--index https://index.quantilica.com/simple/"
    ) from exc

from ibge_microdados_fetcher import __version__
from ibge_microdados_fetcher.leiaute import (
    PASTA_LEIAUTE,
    Leiaute,
    escolher_leiaute,
    leiautes_do_bruto,
)
from ibge_microdados_fetcher.renomeacoes import PASTA_V1

__all__ = [
    "COLECOES",
    "DATASETS",
    "DEFLATORES",
    "PASTA_V1",
    "PESOS",
    "SOURCE_ID",
    "TRIMESTRAL",
    "V1_PESOS",
    "V1_PONDERACAO",
    "contrato",
    "converter",
    "particoes_do_trimestre",
]

logger = logging.getLogger("ibge_microdados_fetcher.lake")

SOURCE_ID = "ibge-microdados"
CONTRACTS_PACKAGE = "ibge_microdados_fetcher"

TRIMESTRAL = "pnadc-trimestral"
PESOS = "pnadc-trimestral-pesos"
DEFLATORES = "pnadc-deflatores"
# ``PASTA_V1``: pasta do bruto (coleção) da ponderação anterior à de 15/08/2025
# (acervo histórico); a mesma que a regra de renomeação grava.
V1_PONDERACAO = "pnadc-trimestral-v1-ponderacao"
V1_PESOS = "pnadc-trimestral-v1-pesos"
DATASETS = (TRIMESTRAL, PESOS, DEFLATORES, V1_PONDERACAO, V1_PESOS)

#: Coleções (norma de identificadores, seção 4.3): pasta do bruto -> datasets do lake.
COLECOES: dict[str, tuple[str, ...]] = {
    TRIMESTRAL: (TRIMESTRAL, PESOS),
    PASTA_V1: (V1_PONDERACAO, V1_PESOS),
}

#: Pasta do bruto de cada dataset de trimestre.
_PASTA_DO_DATASET: dict[str, str] = {
    TRIMESTRAL: TRIMESTRAL,
    PESOS: TRIMESTRAL,
    V1_PONDERACAO: PASTA_V1,
    V1_PESOS: PASTA_V1,
}

#: Sobe quando o que o conversor grava muda sem que o contrato mude.
CONVERTER_REVISION = 1

_PESO_REPLICADO = re.compile(r"^v1028\d{3}$")
#: Campos que identificam a pessoa no trimestre (chave do dataset de pesos).
_CHAVE_PESOS = ("upa", "v1008", "v1014", "v2003")
#: Os campos do dataset ``pnadc-trimestral-v1-ponderacao``: a chave da pessoa, a UF, o
#: desenho da amostra (estrato e pós-estratos) e os pesos amostrais.
_CAMPOS_PONDERACAO = frozenset(
    (*_CHAVE_PESOS, "uf", "estrato", "posest", "posest_sxi")
    + ("v1027", "v1028", "v1029", "v1033")
)
_ARQUIVO_TRIMESTRE = re.compile(
    rf"^(?P<pasta>{TRIMESTRAL}|{PASTA_V1})_(?P<ano>\d{{4}})-T(?P<tri>[1-4])$"
)
_RAW_SUFFIXES = frozenset({".zip"})

#: Memória e threads do DuckDB na leitura do ``.txt`` (a conversão corre ao lado de
#: coletas: teto conservador; o ``LakeWriter`` tem os seus próprios).
_DUCKDB_THREADS = 3
_DUCKDB_MEMORY = "2GB"
_CHUNK = 16 << 20


def contrato(dataset_id: str) -> DataContract:
    """Contrato de colunas empacotado de ``dataset_id`` (em cache).

    Raises:
        FileNotFoundError: O dataset não tem contrato empacotado.
        ContratoInvalido: O contrato quebra as regras de um contrato tipado.
    """
    return load_packaged_contract(CONTRACTS_PACKAGE, dataset_id)


def particoes_do_trimestre(path: Path | str) -> dict[str, str | int | None]:
    """``ano`` e ``trimestre`` (``T1``..``T4``) do nome do ZIP bruto do trimestre.

    O nome é o da convenção do bruto (``pnadc-trimestral_2026-T3@20261118.zip``; o
    acervo da ponderação anterior leva o prefixo ``pnadc-trimestral-v1``).

    Raises:
        LakeError: O nome não segue a convenção.
    """
    chave = file_key(Path(path).name)
    achado = _ARQUIVO_TRIMESTRE.match(chave)
    if achado is None:
        raise LakeError(
            f"{Path(path).name}: nome fora da convenção "
            "(esperava pnadc-trimestral[-v1]_AAAA-T<1-4>@carimbo.zip)"
        )
    return {"ano": int(achado["ano"]), "trimestre": f"T{achado['tri']}"}


# --- leitura do .txt de largura fixa ---------------------------------------------


def _pasta_de_trabalho(lake_dir: Path) -> Path:
    base = os.environ.get("QUANTILICA_LAKE_SCRATCH") or str(lake_dir)
    Path(base).mkdir(parents=True, exist_ok=True)
    return Path(tempfile.mkdtemp(prefix="lake-work-ibge-microdados-", dir=base))


def _extrair_txt(zip_path: Path, destino: Path) -> Path:
    """Extrai, em blocos, o único ``.txt`` do ZIP (sem carregá-lo na memória)."""
    with zipfile.ZipFile(zip_path) as zf:
        membros = [i for i in zf.infolist() if i.filename.lower().endswith(".txt")]
        if len(membros) != 1:
            raise LakeError(
                f"{zip_path.name}: esperava um .txt no ZIP, achei "
                f"{[m.filename for m in membros]}"
            )
        saida = destino / "microdados.txt"
        with zf.open(membros[0]) as origem, saida.open("wb") as fim:
            shutil.copyfileobj(origem, fim, _CHUNK)
    return saida


def _registro(txt: Path) -> tuple[int, int, int]:
    """``(largura, fim de linha, linhas)`` do ``.txt``, pelo primeiro registro.

    O arquivo de largura fixa tem de ser um múltiplo exato do registro: sobra ou falta
    de bytes é arquivo truncado ou formato novo, e a conversão para antes de ler.
    """
    with txt.open("rb") as f:
        inicio = f.read(1 << 16)
    quebra = inicio.find(b"\n")
    if quebra < 0:
        raise LakeError(f"{txt.name}: sem fim de linha nos primeiros 64 KB")
    eol = 2 if quebra > 0 and inicio[quebra - 1 : quebra] == b"\r" else 1
    largura = quebra + 1 - eol
    tamanho = txt.stat().st_size
    if tamanho % (largura + eol):
        raise LakeError(
            f"{txt.name}: {tamanho} bytes não é múltiplo do registro de "
            f"{largura} + {eol} caracteres (arquivo truncado ou leiaute novo)"
        )
    return largura, eol, tamanho // (largura + eol)


def _confere_periodo(txt: Path, leiaute: Leiaute, eol: int, particoes: dict) -> None:
    """O primeiro e o último registro são do ano e do trimestre do nome do ZIP."""
    ano, trimestre = leiaute.campo("ano"), leiaute.campo("trimestre")
    registro = leiaute.largura + eol
    with txt.open("rb") as f:
        primeiro = f.read(registro)
        f.seek(-registro, os.SEEK_END)
        ultimo = f.read(registro)
    esperado = (str(particoes["ano"]), str(particoes["trimestre"]).removeprefix("T"))
    for nome, linha in (("primeiro", primeiro), ("último", ultimo)):
        lido = (
            linha[ano.start - 1 : ano.start - 1 + ano.width].decode("latin-1").strip(),
            linha[trimestre.start - 1 : trimestre.start - 1 + trimestre.width]
            .decode("latin-1")
            .strip(),
        )
        if lido != esperado:
            raise LakeError(
                f"o {nome} registro é de {lido[0]}-T{lido[1]}, mas o nome do ZIP diz "
                f"{esperado[0]}-T{esperado[1]}"
            )


def _ler_campos(txt: Path, campos: list[Any], trabalho: Path) -> pl.LazyFrame:
    """Os ``campos`` do ``.txt`` como texto (aparado), na ordem do arquivo.

    Usa ``fixed_width_sql`` do ``quantilica-analytics`` com todos os campos como texto
    (``kind="str"``): o contrato tipa depois, e o número do IBGE (``000319.51681682``)
    tem ponto decimal explícito, sem a escala implícita que o leitor aplicaria.

    O resultado vai para um Parquet de texto na pasta de trabalho e volta como
    ``LazyFrame``: o ``LakeWriter`` tipa e grava por streaming. Um frame inteiro na
    memória custa ~8 GB de pico (a tipagem cria três cópias de cada coluna de um
    arquivo de 480 mil linhas e 220 colunas); assim o pico fica em ~2 a 3 GB.
    """
    campos_texto = [dataclasses.replace(c, kind="str", scale=0) for c in campos]
    consulta = fixed_width_sql(str(txt), campos_texto, encoding="latin-1")
    texto = trabalho / f"texto-{len(campos)}.parquet"
    conexao = duckdb.connect()
    try:
        conexao.execute(f"SET threads = {_DUCKDB_THREADS}")
        conexao.execute(f"SET memory_limit = '{_DUCKDB_MEMORY}'")
        temporario = (trabalho / "duckdb").as_posix().replace("'", "''")
        conexao.execute(f"SET temp_directory = '{temporario}'")
        destino = texto.as_posix().replace("'", "''")
        # Sem compressão: é um temporário lido uma vez, e o zstd dos pesos (200
        # decimais de 15 caracteres por linha) custava minutos de CPU.
        conexao.execute(
            f"COPY ({consulta}) TO '{destino}' "
            "(FORMAT PARQUET, COMPRESSION UNCOMPRESSED, ROW_GROUP_SIZE 16384)"
        )
    finally:
        conexao.close()
    return pl.scan_parquet(texto)


def _campos_do_dataset(dataset_id: str, leiaute: Leiaute) -> list[Any]:
    if dataset_id in (PESOS, V1_PESOS):
        chaves = [c for c in leiaute.campos if c.name in _CHAVE_PESOS]
        replicados = [c for c in leiaute.campos if _PESO_REPLICADO.match(c.name)]
        return [*chaves, *replicados]
    if dataset_id == V1_PONDERACAO:
        return [c for c in leiaute.campos if c.name in _CAMPOS_PONDERACAO]
    return [c for c in leiaute.campos if not _PESO_REPLICADO.match(c.name)]


# --- conversor --------------------------------------------------------------------


def _writer(
    lake_dir: Path,
    dataset_id: str,
    *,
    particoes: tuple[str, ...],
    force: bool,
    if_converter_older: bool | None,
) -> LakeWriter:
    descritor = DatasetDescriptor(
        source_id=SOURCE_ID,
        dataset_id=dataset_id,
        alias=dataset_id.replace("-", "_"),
        partition_keys=list(particoes),
        partition_types=partition_types_for(particoes),
        schema_version=SCHEMA_VERSION,
    )
    return LakeWriter(
        lake_dir / SOURCE_ID / dataset_id,
        descritor,
        force=force,
        converter_revision=CONVERTER_REVISION,
        if_converter_older=if_converter_older,
    )


def _confere_pasta(zip_path: Path, pasta: str) -> None:
    """O prefixo do arquivo é o da pasta onde ele está (norma: prefixo = pasta)."""
    prefixo = file_key(zip_path.name).split("_", 1)[0]
    if prefixo != pasta:
        raise LakeError(
            f"{zip_path.name}: o prefixo {prefixo!r} não é o da pasta {pasta!r}"
        )


def _arquivos(pasta: Path, sufixos: frozenset[str] | None = None) -> list[Path]:
    """Os arquivos de dado de ``pasta`` (sem sidecar nem oculto), do ``sufixos``."""
    if not pasta.is_dir():
        return []
    return sorted(
        p
        for p in pasta.rglob("*")
        if p.is_file()
        and (sufixos is None or p.suffix.lower() in sufixos)
        and not p.name.endswith(".manifest.json")
        and not p.name.startswith(".")
    )


def _zips(pasta: Path) -> list[Path]:
    return _arquivos(pasta, _RAW_SUFFIXES)


class IbgeMicrodadosLakeConverter:
    """Conversor do lake dos microdados do IBGE (``pnadc-*``)."""

    source_id = SOURCE_ID

    def __init__(self, version: str = __version__) -> None:
        self.version = version

    def datasets(self) -> list[str]:
        """Os datasets que o conversor grava."""
        return list(DATASETS)

    def convert(
        self,
        input_dir: Path | str,
        lake_dir: Path | str,
        *,
        datasets: list[str] | None = None,
        force: bool = False,
        if_converter_older: bool | None = None,
    ) -> ConvertResult:
        """Converte o bruto de ``input_dir`` para o lake de ``lake_dir``."""
        entrada, lake = Path(input_dir), Path(lake_dir)
        resultado = ConvertResult()
        if not entrada.is_dir():
            resultado.errors.append(f"diretório '{entrada}' não existe")
            return resultado
        pedidos = list(DATASETS) if datasets is None else list(dict.fromkeys(datasets))
        for nome in pedidos:
            if nome not in DATASETS:
                resultado.errors.append(f"dataset desconhecido: {nome}")
        pedidos = [nome for nome in pedidos if nome in DATASETS]
        opcoes = {"force": force, "if_converter_older": if_converter_older}
        for pasta in (TRIMESTRAL, PASTA_V1):
            trimestrais = [d for d in pedidos if _PASTA_DO_DATASET.get(d) == pasta]
            if trimestrais:
                self._converter_trimestres(
                    entrada, lake, pasta, trimestrais, resultado, opcoes
                )
        if DEFLATORES in pedidos:
            self._converter_deflatores(entrada, lake, resultado, opcoes)
        return resultado

    # -- trimestres ----------------------------------------------------------

    def _converter_trimestres(
        self,
        entrada: Path,
        lake: Path,
        pasta: str,
        datasets: list[str],
        resultado: ConvertResult,
        opcoes: dict[str, Any],
    ) -> None:
        zips = select_current(_zips(entrada / pasta))
        if not zips:
            return
        escritores = {
            d: _writer(lake, d, particoes=("ano", "trimestre"), **opcoes)
            for d in datasets
        }
        leiautes: list[Leiaute] | None = None
        for zip_path in zips:
            try:
                particoes = particoes_do_trimestre(zip_path)
                _confere_pasta(zip_path, pasta)
                pendentes = [
                    d
                    for d in datasets
                    if not escritores[d].is_current(
                        zip_path, partitions=particoes, contract=contrato(d)
                    )
                ]
                resultado.skipped += len(datasets) - len(pendentes)
                if not pendentes:
                    continue
                if leiautes is None:
                    leiautes = leiautes_do_bruto(entrada)
                self._converter_zip(
                    zip_path,
                    particoes,
                    pendentes,
                    escritores,
                    leiautes,
                    lake,
                    resultado,
                )
            except Exception as exc:
                resultado.errors.append(f"{zip_path.name}: {one_line(exc)}")

    def _converter_zip(  # noqa: PLR0913
        self,
        zip_path: Path,
        particoes: dict[str, Any],
        pendentes: list[str],
        escritores: dict[str, LakeWriter],
        leiautes: list[Leiaute],
        lake: Path,
        resultado: ConvertResult,
    ) -> None:
        trabalho = _pasta_de_trabalho(lake)
        try:
            txt = _extrair_txt(zip_path, trabalho)
            largura, eol, linhas = _registro(txt)
            leiaute = escolher_leiaute(leiautes, largura)
            logger.info(
                "%s: %d linhas, leiaute %s (%d campos)",
                zip_path.name,
                linhas,
                leiaute.versao,
                len(leiaute.campos),
            )
            _confere_periodo(txt, leiaute, eol, particoes)
            for dataset_id in pendentes:
                quadro = _ler_campos(
                    txt, _campos_do_dataset(dataset_id, leiaute), trabalho
                )
                lidas = quadro.select(pl.len()).collect().item()
                if lidas != linhas:
                    raise LakeError(
                        f"{dataset_id}: li {lidas} linhas de {linhas} "
                        "do arquivo de largura fixa"
                    )
                gravado = escritores[dataset_id].write_polars(
                    quadro,
                    zip_path,
                    partitions=particoes,
                    contract=contrato(dataset_id),
                    converter=f"{SOURCE_ID}-fetcher {self.version}",
                )
                del quadro
                if gravado.status == "skipped":
                    resultado.skipped += 1
                else:
                    resultado.converted += 1
                    if gravado.rows != linhas:
                        raise LakeError(
                            f"{dataset_id}: gravei {gravado.rows} linhas, o arquivo "
                            f"tem {linhas}"
                        )
        finally:
            shutil.rmtree(trabalho, ignore_errors=True)

    # -- deflatores ----------------------------------------------------------

    def _converter_deflatores(
        self,
        entrada: Path,
        lake: Path,
        resultado: ConvertResult,
        opcoes: dict[str, Any],
    ) -> None:
        zips = select_current(_zips(entrada / DEFLATORES))
        if not zips:
            return
        escritor = _writer(lake, DEFLATORES, particoes=(), **opcoes)
        for zip_path in zips:
            try:
                if escritor.is_current(
                    zip_path, partitions={}, contract=contrato(DEFLATORES)
                ):
                    resultado.skipped += 1
                    continue
                trabalho = _pasta_de_trabalho(lake)
                try:
                    quadro = _ler_deflatores(zip_path, trabalho)
                    gravado = escritor.write_polars(
                        quadro,
                        zip_path,
                        partitions={},
                        contract=contrato(DEFLATORES),
                        converter=f"{SOURCE_ID}-fetcher {self.version}",
                    )
                finally:
                    shutil.rmtree(trabalho, ignore_errors=True)
                if gravado.status == "skipped":
                    resultado.skipped += 1
                else:
                    resultado.converted += 1
            except Exception as exc:
                resultado.errors.append(f"{zip_path.name}: {one_line(exc)}")

    # -- inventário ----------------------------------------------------------

    def inventory(self, input_dir: Path) -> list[Planned]:
        """O que cada arquivo bruto vira: dataset, ou o motivo de não virar."""
        raiz = Path(input_dir)
        planejado: list[Planned] = []
        for pasta, dataset in (
            (TRIMESTRAL, TRIMESTRAL),
            (PASTA_V1, V1_PONDERACAO),
            (DEFLATORES, DEFLATORES),
        ):
            arquivos = _zips(raiz / pasta)
            vigentes = set(select_current(arquivos))
            planejado.extend(
                Planned(p, dataset=dataset)
                if p in vigentes
                else Planned(p, skip_reason="superado")
                for p in arquivos
            )
        # Os documentos oficiais (o ``input`` e o dicionário, e os PDFs e planilhas do
        # acervo) não são tabelas: ficam no inventário como ``nao_tabular``.
        planejado.extend(
            Planned(p, skip_reason="nao_tabular")
            for p in _arquivos(raiz / PASTA_LEIAUTE)
        )
        return planejado


def _ler_deflatores(zip_path: Path, trabalho: Path) -> pl.DataFrame:
    """A planilha ``.xls`` do ``Deflatores.zip`` como texto (o contrato tipa)."""
    with zipfile.ZipFile(zip_path) as zf:
        planilhas = [n for n in zf.namelist() if n.lower().endswith((".xls", ".xlsx"))]
        if len(planilhas) != 1:
            raise LakeError(
                f"{zip_path.name}: esperava uma planilha no ZIP, achei {planilhas}"
            )
        destino = trabalho / Path(planilhas[0]).name
        destino.write_bytes(zf.read(planilhas[0]))
    return pl.read_excel(destino, engine="calamine", infer_schema_length=0)


converter = IbgeMicrodadosLakeConverter()
