"""Regra de renomeação do bruto do ibge-microdados (``quantilica.renomeacoes``).

Leva o **acervo histórico** da PNAD Contínua trimestral (versões anteriores à
reponderação de 15/08/2025, recuperadas de uma cópia antiga) para a convenção do
identificador de dataset. O acervo antigo tem este desenho::

    pnadc-trimestral/<ano>/pnadc_<AAAA><TT>@<carimbo>.zip      (TT = 01..04)
    pnadc-trimestral/documentacao/<Nome_Original>@<carimbo>.<ext>

e a regra o move para::

    pnadc-trimestral-v1/pnadc-trimestral-v1_<AAAA>-T<n>@<carimbo>.zip
    _documentacao/pnadc-trimestral/pnadc-trimestral_<slug>@<carimbo>.<ext>
    pnadc-deflatores/pnadc-deflatores@<carimbo>.zip            (os ``Deflatores@*.zip``)

**Por que uma pasta própria para os microdados antigos** (``pnadc-trimestral-v1``, e
não versões antigas em ``pnadc-trimestral``). O lake só enxerga a versão **vigente**
de cada arquivo (``select_current``; a visão do build monta só as vigentes), então
uma versão antiga na mesma pasta nunca chegaria ao conversor, e, antes de o IBGE
reponderado ser baixado, a versão antiga seria publicada como se fosse a série
atual. O sufixo ``-v1`` é o da gramática (quebra de metodologia por sufixo de
versão): ``v1`` é a ponderação anterior à de 15/08/2025; a série atual segue sem
sufixo. Dentro da pasta nova as versões do mesmo trimestre continuam versões
(``@carimbo`` diferentes), e o conversor usa a mais recente.

O carimbo ``@AAAAMMDD`` de cada versão é preservado exatamente como veio; o
``.manifest.json`` de cada arquivo acompanha o dado (o aplicador o move e reescreve
``path``, ``dataset_id`` e ``metadata.renomeacoes``). Quem aplica a renomeação é o
aplicador de renomeação do bruto do ecossistema; este módulo só diz o destino.

A regra é **idempotente** e **estrita**: o que já está na convenção, e o que é de
outra pasta, devolve ``None``; um arquivo sob ``pnadc-trimestral/`` que não é nem o
acervo antigo reconhecido nem um ZIP da convenção atual é erro (``ValueError``):
renomear só o que se reconhece deixaria o resto fora da convenção sem ninguém ver.
"""

from __future__ import annotations

import re
from collections.abc import Iterable

from quantilica.core.renames import Renomeacao

SOURCE_ID = "ibge-microdados"

#: Pasta do bruto da série atual (e da pasta do acervo antigo, que era a mesma).
PASTA_ATUAL = "pnadc-trimestral"
#: Pasta do bruto da ponderação anterior (v1): o acervo antigo dos trimestres.
PASTA_V1 = "pnadc-trimestral-v1"
PASTA_DEFLATORES = "pnadc-deflatores"
PASTA_DOCUMENTACAO = "_documentacao"

_CARIMBO = r"(?P<carimbo>@\d{8}(?:T\d{6})?)"
_ANO = r"(?:19|20)\d{2}"

#: ``pnadc_201201@20220224.zip``: o token do acervo é ``AAAATT`` (sem hífen nem ``T``).
_ACERVO_TRIMESTRE = re.compile(
    rf"^pnadc_(?P<ano>{_ANO})(?P<tri>0[1-4]){_CARIMBO}\.(?P<ext>zip)$"
)
#: O ZIP da série atual, já na convenção (``pnadc-trimestral_2026-T3@20261118.zip``).
_ATUAL_TRIMESTRE = re.compile(rf"^{PASTA_ATUAL}_{_ANO}-T[1-4]{_CARIMBO}\.zip$")

#: ``<Nome_Original>[_AAAAMMDD]@<carimbo>.<ext>`` da pasta ``documentacao/``.
_ACERVO_DOCUMENTO = re.compile(
    rf"^(?P<stem>[A-Za-z][A-Za-z0-9_]*?)(?:_(?P<data>\d{{8}}))?{_CARIMBO}"
    r"\.(?P<ext>[a-z]{3})$"
)

#: Documentos oficiais do acervo: nome original -> (slug no nome novo, extensão).
#: Tabela fechada de propósito: um nome fora dela é erro, a regra não adivinha.
_DOCUMENTOS: dict[str, tuple[str, str]] = {
    "Chaves_PNADC": ("chaves", "pdf"),
    "Definicao_variaveis_derivadas_PNADC": ("definicao-variaveis-derivadas", "pdf"),
    "Dicionario_e_input": ("dicionario-e-input", "zip"),
    "Estrutura_Atividade_CNAE_Domiciliar_2_0": (
        "estrutura-atividade-cnae-domiciliar-2-0",
        "xls",
    ),
    "Estrutura_Ocupacao_COD": ("estrutura-ocupacao-cod", "xls"),
    "Grupamentos_ocupacionais_atividades_PNADC": (
        "grupamentos-ocupacionais-atividades",
        "pdf",
    ),
    "PNADcIBGE_Deflator_Trimestral": ("deflator-trimestral", "pdf"),
    "Variaveis_PNADC_Trimestral": ("variaveis", "xls"),
}
#: O ``Deflatores@<carimbo>.zip`` do acervo é o mesmo arquivo do dataset
#: ``pnadc-deflatores``: vira versão anterior dele.
_DEFLATORES = "Deflatores"


def _erro(partes: list[str]) -> ValueError:
    return ValueError(
        f"Caminho fora do padrão em {PASTA_ATUAL}/: {'/'.join(partes[1:])!r}"
    )


def renomear(caminho: str) -> str | Renomeacao | None:
    """Destino do arquivo do acervo na convenção, ou ``None`` se não muda.

    Args:
        caminho: ``original_path`` relativo à raiz do bruto, por exemplo
            ``ibge-microdados/pnadc-trimestral/2012/pnadc_201201@20220224.zip``.

    Returns:
        O caminho novo (``str``, quando o ``dataset_id`` é a pasta nova) ou uma
        ``Renomeacao`` com o ``dataset_id`` explícito (documentos, em
        ``_documentacao/``, e os deflatores).

    Raises:
        ValueError: O arquivo está sob ``pnadc-trimestral/`` mas não é o acervo
            antigo reconhecido nem um arquivo da convenção atual.
    """
    partes = caminho.split("/")
    if len(partes) < 3 or partes[0] != SOURCE_ID or partes[1] != PASTA_ATUAL:
        return None
    nome = partes[-1]
    if len(partes) == 3:
        if _ATUAL_TRIMESTRE.match(nome):
            return None  # série atual, já na convenção
        raise _erro(partes)
    if len(partes) != 4:
        raise _erro(partes)
    if partes[2] == "documentacao":
        return _renomear_documento(partes)
    achado = _ACERVO_TRIMESTRE.match(nome)
    if achado is None or achado["ano"] != partes[2]:
        raise _erro(partes)
    novo = (
        f"{PASTA_V1}_{achado['ano']}-T{int(achado['tri'])}"
        f"{achado['carimbo']}.{achado['ext']}"
    )
    return f"{SOURCE_ID}/{PASTA_V1}/{novo}"


def _renomear_documento(partes: list[str]) -> Renomeacao:
    achado = _ACERVO_DOCUMENTO.match(partes[-1])
    if achado is None:
        raise _erro(partes)
    stem, data, carimbo = achado["stem"], achado["data"], achado["carimbo"]
    ext = achado["ext"]
    if stem == _DEFLATORES:
        if ext != "zip" or data:
            raise _erro(partes)
        return Renomeacao(
            f"{SOURCE_ID}/{PASTA_DEFLATORES}/{PASTA_DEFLATORES}{carimbo}.zip",
            PASTA_DEFLATORES,
        )
    documento = _DOCUMENTOS.get(stem)
    if documento is None or documento[1] != ext:
        raise _erro(partes)
    slug = documento[0]
    # A data embutida no nome é a edição do documento; quando é a mesma do carimbo
    # (o ``Dicionario_e_input_AAAAMMDD@AAAAMMDD``) é redundante e cai, senão fica
    # no slug para não perder a informação.
    if data and data != carimbo[1:9]:
        slug = f"{slug}-{data}"
    return Renomeacao(
        f"{SOURCE_ID}/{PASTA_DOCUMENTACAO}/{PASTA_ATUAL}/"
        f"{PASTA_ATUAL}_{slug}{carimbo}.{ext}",
        PASTA_ATUAL,
    )


def destino(caminho: str) -> tuple[str, str] | None:
    """``(caminho novo, dataset_id)`` da regra, ou ``None`` se o caminho não muda."""
    resultado = renomear(caminho)
    if resultado is None:
        return None
    if isinstance(resultado, Renomeacao):
        return resultado.caminho, str(resultado.dataset_id)
    return resultado, resultado.split("/")[1]


def planejar(caminhos: Iterable[str]) -> list[tuple[str, str, str]]:
    """Plano ``(origem, destino, dataset_id)`` de todos os caminhos que mudam.

    Confere que o plano é seguro antes de qualquer movimento: dois caminhos antigos
    não podem dar no mesmo novo (perderia uma versão), o novo não pode ser o antigo
    de outro par (cadeia) e nenhum destino pode ser um caminho que já existe e não
    se move. Sem cadeia nem colisão o plano é aplicável em qualquer ordem.

    Raises:
        ValueError: Caminho que a regra recusa, colisão ou cadeia.
    """
    todos = list(dict.fromkeys(caminhos))
    existentes = set(todos)
    plano: list[tuple[str, str, str]] = []
    novos: dict[str, str] = {}
    for origem in sorted(todos):
        resultado = destino(origem)
        if resultado is None:
            continue
        novo, dataset_id = resultado
        if novo in novos:
            raise ValueError(f"colisão: {novos[novo]!r} e {origem!r} dão em {novo!r}")
        novos[novo] = origem
        plano.append((origem, novo, dataset_id))
    origens = {origem for origem, _, _ in plano}
    for origem, novo, _ in plano:
        if novo in existentes and novo not in origens:
            raise ValueError(f"{origem!r} -> {novo!r}: o destino já existe")
        if novo in origens:
            raise ValueError(f"cadeia: {novo!r} é destino de {origem!r} e é movido")
    return plano
