"""Gera os contratos de colunas da PNAD Contínua trimestral a partir do dicionário.

Ferramenta de manutenção (não faz parte do pacote). Lê o ``input`` SAS (posições e
larguras: o leiaute oficial) e o dicionário ``.xls`` do mesmo ZIP
(``Dicionario_e_input_*.zip``) e escreve, em ``src/ibge_microdados_fetcher/contratos/``,
um contrato tipado por dataset:

- ``pnadc-trimestral``: as 220 variáveis que não são pesos replicados;
- ``pnadc-trimestral-pesos``: a chave da pessoa e os 200 pesos replicados.

Uso (``xlrd`` só serve a esta ferramenta, por isso vem de ``--with``)::

    uv run --no-project --with xlrd --with quantilica-analytics python \
        scripts/gerar_contratos.py <pasta com o input e o dicionário .xls>

O resultado é revisto à mão: os nomes curados estão em ``NOMES`` (identificação,
demografia e as variáveis derivadas ``VD*``); as demais variáveis levam o código da
fonte e uma sigla da pergunta (``v4010_codigo_ocupacao``).
"""

from __future__ import annotations

import json
import re
import sys
import unicodedata
from pathlib import Path

import xlrd
from quantilica.analytics.fixed_width import layout_from_sas_input

CONTRATOS = (
    Path(__file__).resolve().parents[1] / "src/ibge_microdados_fetcher/contratos"
)
PESO_REPLICADO = re.compile(r"^v1028(\d{3})$")

#: Nome no lake das variáveis de identificação, demografia e derivadas.
NOMES: dict[str, str] = {
    "ano": "ano",
    "trimestre": "numero_trimestre",
    "uf": "codigo_uf",
    "capital": "codigo_municipio_capital",
    "rm_ride": "codigo_regiao_metropolitana",
    "upa": "codigo_upa",
    "estrato": "codigo_estrato",
    "v1008": "numero_selecao_domicilio",
    "v1014": "painel",
    "v1016": "numero_entrevista_domicilio",
    "v1022": "situacao_domicilio",
    "v1023": "tipo_area",
    "v1027": "peso_sem_calibracao",
    "v1028": "peso_com_calibracao",
    "v1029": "projecao_populacao_niveis_geograficos",
    "v1033": "projecao_populacao_sexo_idade",
    "posest": "dominio_projecao_geografico",
    "posest_sxi": "dominio_projecao_sexo_idade",
    "v2001": "quantidade_pessoas_domicilio",
    "v2003": "numero_ordem_pessoa",
    "v2005": "condicao_no_domicilio",
    "v2007": "sexo",
    "v2008": "dia_nascimento",
    "v20081": "mes_nascimento",
    "v20082": "ano_nascimento",
    "v2009": "idade_anos",
    "v2010": "cor_ou_raca",
    "vd2002": "condicao_no_domicilio_agregada",
    "vd2003": "quantidade_componentes_domicilio",
    "vd2004": "especie_unidade_domestica",
    "vd2006": "faixa_etaria_calibracao",
    "vd3004": "nivel_instrucao_mais_elevado",
    "vd3005": "anos_de_estudo",
    "vd3006": "grupo_anos_de_estudo",
    "vd4001": "condicao_forca_de_trabalho",
    "vd4002": "condicao_de_ocupacao",
    "vd4003": "forca_de_trabalho_potencial",
    "vd4004": "subocupacao_horas_efetivas",
    "vd4004a": "subocupacao_horas_habituais",
    "vd4005": "desalentado",
    "vd4007": "posicao_ocupacao_trabalho_principal_agregada",
    "vd4008": "posicao_ocupacao_trabalho_principal",
    "vd4009": "posicao_ocupacao_categoria_emprego",
    "vd4010": "grupamento_atividade_trabalho_principal",
    "vd4011": "grupamento_ocupacional_trabalho_principal",
    "vd4012": "contribuicao_previdencia_qualquer_trabalho",
    "vd4013": "faixa_horas_habituais_todos_trabalhos",
    "vd4014": "faixa_horas_efetivas_todos_trabalhos",
    "vd4015": "tipo_remuneracao_habitual_trabalho_principal",
    "vd4016": "valor_rendimento_habitual_trabalho_principal",
    "vd4017": "valor_rendimento_efetivo_trabalho_principal",
    "vd4018": "tipo_remuneracao_habitual_todos_trabalhos",
    "vd4019": "valor_rendimento_habitual_todos_trabalhos",
    "vd4020": "valor_rendimento_efetivo_todos_trabalhos",
    "vd4023": "motivo_nao_procura_trabalho_vd4023",
    "vd4030": "motivo_nao_procura_trabalho",
    "vd4031": "horas_habituais_todos_trabalhos",
    "vd4032": "horas_efetivas_trabalho_principal_derivada",
    "vd4033": "horas_efetivas_trabalho_secundario_derivada",
    "vd4034": "horas_efetivas_outros_trabalhos_derivada",
    "vd4035": "horas_efetivas_todos_trabalhos",
    "vd4036": "faixa_horas_habituais_trabalho_principal",
    "vd4037": "faixa_horas_efetivas_trabalho_principal",
    # Perguntas do questionário que o uso mais procura.
    "v3001": "sabe_ler_escrever",
    "v3002": "frequenta_escola",
    "v3002a": "rede_escola_frequentada",
    "v3003a": "curso_frequentado",
    "v3006": "ano_serie_frequentado",
    "v3009a": "curso_mais_elevado_frequentado_anteriormente",
    "v3013": "ultimo_ano_serie_concluido",
    "v3014": "concluiu_curso_frequentado_anteriormente",
    "v4009": "quantidade_trabalhos",
    "v4010": "codigo_ocupacao_trabalho_principal",
    "v4013": "codigo_atividade_trabalho_principal",
    "v4029": "carteira_trabalho_assinada",
    "v4032": "contribuinte_previdencia_trabalho_principal",
    "v4041": "codigo_ocupacao_trabalho_secundario",
    "v4044": "codigo_atividade_trabalho_secundario",
    "v403312": "valor_rendimento_habitual_dinheiro_trabalho_principal",
    "v403322": "valor_rendimento_habitual_produtos_trabalho_principal",
    "v403412": "valor_rendimento_efetivo_dinheiro_trabalho_principal",
    "v403422": "valor_rendimento_efetivo_produtos_trabalho_principal",
    "v405012": "valor_rendimento_habitual_dinheiro_trabalho_secundario",
    "v405022": "valor_rendimento_habitual_produtos_trabalho_secundario",
    "v405112": "valor_rendimento_efetivo_dinheiro_trabalho_secundario",
    "v405122": "valor_rendimento_efetivo_produtos_trabalho_secundario",
    "v405812": "valor_rendimento_habitual_dinheiro_outros_trabalhos",
    "v405822": "valor_rendimento_habitual_produtos_outros_trabalhos",
    "v405912": "valor_rendimento_efetivo_dinheiro_outros_trabalhos",
    "v405922": "valor_rendimento_efetivo_produtos_outros_trabalhos",
    "v4039": "horas_habituais_trabalho_principal",
    "v4039c": "horas_efetivas_trabalho_principal",
    "v4056": "horas_habituais_trabalho_secundario",
    "v4056c": "horas_efetivas_trabalho_secundario",
    "v4062": "horas_habituais_outros_trabalhos",
    "v4062c": "horas_efetivas_outros_trabalhos",
}

#: Tipo das variáveis numéricas (o resto do leiaute numérico é inteiro de 64 bits).
FLOAT_PESOS = {"v1027", "v1028"}
INT32 = {
    "v2001", "v2009", "vd2003",
    "v4039", "v4039c", "v4056", "v4056c", "v4062", "v4062c",
    "vd4031", "vd4032", "vd4033", "vd4034", "vd4035",
    "v40401", "v40402", "v40403", "v40081", "v40082", "v40083",
    "v40761", "v40762", "v40763",
}  # fmt: skip
DINHEIRO = {
    "v403312", "v403322", "v403412", "v403422",
    "v405012", "v405022", "v405112", "v405122",
    "v405812", "v405822", "v405912", "v405922",
    "vd4016", "vd4017", "vd4019", "vd4020",
}  # fmt: skip
HORAS = {"v4039", "v4039c", "v4056", "v4056c", "v4062", "v4062c"} | {
    f"vd403{i}" for i in range(1, 6)
}
CHAVE = {"codigo_uf", "codigo_upa", "numero_selecao_domicilio", "painel",
         "numero_ordem_pessoa", "numero_entrevista_domicilio"}  # fmt: skip

PARES_PESOS = ["upa", "v1008", "v1014", "v2003"]
PARADA = {"de", "da", "do", "das", "dos", "a", "o", "as", "os", "e", "em", "na", "no",
          "nas", "nos", "que", "para", "por", "com", "um", "uma", "ou", "ao", "foi",
          "era", "qual", "quais", "esse", "essa", "este", "esta", "nesse", "nessa",
          "desse", "dessa", "deste", "desta", "neste", "nesta", "semana", "referencia",
          "periodo", "dias", "dia", "tinha", "fazia", "fez", "recebia",
          "normalmente"}  # fmt: skip


def ascii_slug(texto: str, maximo: int = 5) -> str:
    """``snake_case`` ASCII com as primeiras palavras significativas."""
    texto = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    palavras = [p for p in re.findall(r"[a-z0-9]+", texto.lower()) if p not in PARADA]
    return "_".join(palavras[:maximo])


def ler_dicionario(caminho: Path) -> dict[str, dict]:
    """Variáveis do ``.xls`` do dicionário, por código em minúsculas."""
    folha = xlrd.open_workbook(str(caminho)).sheet_by_index(0)
    saida: dict[str, dict] = {}
    atual: dict | None = None
    for r in range(3, folha.nrows):
        linha = folha.row_values(r)
        if isinstance(linha[0], float):
            atual = {
                "pos": int(linha[0]),
                "tam": int(linha[1]),
                "descricao": " ".join(str(linha[4]).split()),
                "quesito": str(linha[3]).strip(),
                "periodo": " ".join(str(linha[7]).split()),
                "cats": [],
            }
            saida[str(linha[2]).strip().lower()] = atual
        if atual is not None and (linha[5] != "" or linha[6] != ""):
            codigo = linha[5]
            if isinstance(codigo, float) and codigo == int(codigo):
                codigo = int(codigo)
            atual["cats"].append((str(codigo).strip(), " ".join(str(linha[6]).split())))
    return saida


def descricao(var: dict, nome_fonte: str) -> str:
    """Texto da coluna: pergunta, quesito, período e categorias do dicionário."""
    partes = [var["descricao"] or f"Variável {nome_fonte.upper()} da PNAD Contínua"]
    texto = partes[0].rstrip(".?") + "."
    if var["quesito"] and var["quesito"] != "0.0":
        quesito = var["quesito"].removesuffix(".0")
        texto += f" Quesito {quesito}."
    if var["periodo"]:
        texto += f" Período: {var['periodo']}."
    cats = [c for c in var["cats"] if c[0] or c[1]]
    if 0 < len(cats) <= 12:
        texto += (
            " Categorias: " + "; ".join(f"{c} = {d}" if c else d for c, d in cats) + "."
        )
    elif len(cats) > 12:
        texto += f" {len(cats)} categorias (ver o dicionário oficial)."
    return texto


def tipo_e_extras(fonte: str, is_str: bool, nome: str) -> list[str]:
    """Linhas de tipo da coluna."""
    if fonte in FLOAT_PESOS or PESO_REPLICADO.match(fonte):
        return ['tipo = "float64"', 'separador_decimal = "."']
    if fonte in DINHEIRO:
        return ['tipo = "decimal(12,2)"', 'unidade = "R$"']
    if fonte in HORAS:
        return ['tipo = "int32"', 'unidade = "horas por semana"']
    if nome in ("ano", "numero_trimestre") or fonte in INT32:
        return ['tipo = "int32"']
    if not is_str:
        return ['tipo = "int64"']
    # Branco é nulo na fonte; em texto, o vazio só vira nulo se for sentinela.
    return ['tipo = "string"', 'limpeza = "aparar"', 'sentinelas = [""]']


def nome_lake(fonte: str, var: dict) -> str:
    """Nome conformado da coluna."""
    if fonte in NOMES:
        return NOMES[fonte]
    m = PESO_REPLICADO.match(fonte)
    if m:
        return f"peso_replicado_{m.group(1)}"
    slug = ascii_slug(var["descricao"], 5)
    nome = f"{fonte}_{slug}" if slug else fonte
    return nome[:63].rstrip("_")


def bloco(campo, var: dict, nomes_usados: set[str]) -> str:
    fonte = campo.name
    nome = nome_lake(fonte, var)
    if nome in nomes_usados:
        nome = f"{fonte}_{nome}"[:63]
    nomes_usados.add(nome)
    linhas = [
        "[[coluna]]",
        f"nome = {json.dumps(nome)}",
        f"nome_na_fonte = [{json.dumps(fonte)}]",
        *tipo_e_extras(fonte, campo.kind == "str", nome),
        "obrigatoria = false",
    ]
    if nome in CHAVE:
        linhas.append("chave_cruzamento = true")
    linhas.append(
        f"descricao = {json.dumps(descricao(var, fonte), ensure_ascii=False)}"
    )
    return "\n".join(linhas)


def cabecalho(dataset: str, titulo: str, comentario: str) -> str:
    return (
        f"# Contrato de colunas do dataset ibge-microdados/{dataset}: {titulo}.\n"
        "# Lido por ibge_microdados_fetcher.lake.contrato(). Gerado por\n"
        "# scripts/gerar_contratos.py a partir do input e do dicionário oficiais\n"
        "# (Dicionario_e_input_*.zip) e revisto à mão.\n"
        f"{comentario}"
        '# colunas_extras = "erro": uma variável nova no leiaute derruba a conversão\n'
        "# em vez de sumir (a quebra de leiaute tem de ser vista e declarada).\n\n"
        f'[dataset]\nid = "{dataset}"\ncontract_version = 1\n'
        'colunas_extras = "erro"\n\n'
    )


def main(pasta: Path) -> None:
    layout = layout_from_sas_input(
        (pasta / "input_PNADC_trimestral.txt").read_text(encoding="latin-1")
    )
    dic = ler_dicionario(next(pasta.glob("dicionario_PNADC*.xls")))
    for campo in layout:
        v = dic[campo.name]
        assert (v["pos"], v["tam"]) == (campo.start, campo.width), campo.name
    principais = [c for c in layout if not PESO_REPLICADO.match(c.name)]
    replicados = [c for c in layout if PESO_REPLICADO.match(c.name)]
    chaves = [c for c in layout if c.name in PARES_PESOS]

    usados: set[str] = set()
    corpo = "\n\n".join(bloco(c, dic[c.name], usados) for c in principais)
    (CONTRATOS / "pnadc-trimestral.columns.toml").write_text(
        cabecalho(
            "pnadc-trimestral",
            "PNAD Contínua trimestral, uma linha por pessoa (220 variáveis)",
            "# `ano` e o trimestre vêm também do nome do arquivo (partições ano= e "
            "trimestre=);\n# `ano` é descartado pelo escritor quando coincide com a "
            "partição.\n",
        )
        + corpo
        + "\n",
        encoding="utf-8",
    )
    usados = set()
    corpo = "\n\n".join(bloco(c, dic[c.name], usados) for c in [*chaves, *replicados])
    (CONTRATOS / "pnadc-trimestral-pesos.columns.toml").write_text(
        cabecalho(
            "pnadc-trimestral-pesos",
            "pesos replicados da PNAD Contínua trimestral (200 por pessoa)",
            "# As linhas estão na mesma ordem do dataset pnadc-trimestral; a chave da "
            "pessoa no\n# trimestre é (codigo_upa, numero_selecao_domicilio, painel, "
            "numero_ordem_pessoa).\n",
        )
        + corpo
        + "\n",
        encoding="utf-8",
    )
    print(len(principais), len(chaves), len(replicados))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
