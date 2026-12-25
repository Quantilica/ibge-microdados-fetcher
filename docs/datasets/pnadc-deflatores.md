---
dataset:
  id: pnadc-deflatores
  fonte: "ibge-microdados"
  titulo: "PNAD Contínua: deflatores do rendimento"
  resumo: "Deflatores do rendimento habitual e efetivo da PNAD Contínua, por trimestre móvel e UF, para levar o rendimento nominal a reais constantes."
  orgao: "Instituto Brasileiro de Geografia e Estatística (IBGE)"
  pagina_oficial: "https://www.ibge.gov.br/estatisticas/downloads-estatisticas.html"
  licenca: "Sem licença declarada; dados públicos pela Lei 12.527/2011 (LAI) e Decreto 8.777/2016"
  periodicidade: "trimestral (a planilha é cumulativa e cresce a cada divulgação)"
  cobertura: {inicio: "2012-01", fim: em-curso}
  unidade: "um deflator (habitual e efetivo) de uma UF em um trimestre móvel"
  granularidade: {espacial: "UF", temporal: "trimestre móvel"}
  formato_bruto: "ZIP com uma planilha .xls (Ano, trim, UF, Habitual, Efetivo)"
  lake: {estado: convertido, particoes: [], chave: [ano, trimestre_movel, codigo_uf], colunas: 5}
  unidades_de_medida: {deflator_habitual: "fator multiplicativo (sem unidade)", deflator_efetivo: "fator multiplicativo (sem unidade)"}
  dados_pessoais: nenhum
  eras:
    - desde: "2012-01"
      mudanca: "a planilha traz a série inteira a cada divulgação (o nome do .xls dentro do ZIP muda: deflator_PNADC_<ano>_trimestral_<meses>.xls); o ZIP novo substitui o Parquet inteiro"
  revisado_em: 2026-12-25
  versao_fetcher: 0.1.0
---

# PNAD Contínua: deflatores do rendimento

## Resumo

Os deflatores que o IBGE publica para o rendimento da PNAD Contínua trimestral, por trimestre móvel (os três meses de referência, como `01-02-03`) e UF: um para o rendimento **habitual** e outro para o **efetivo**. Multiplicam o rendimento nominal de `pnadc-trimestral` para levá-lo a reais do trimestre-base da série (o último publicado, de deflator 1,0). Junta-se a `pnadc-trimestral` por `codigo_uf` e pelo trimestre móvel do `ano` e `trimestre`.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `ibge-microdados/pnadc-deflatores` |
| Órgão | Instituto Brasileiro de Geografia e Estatística (IBGE) |
| Página oficial | https://www.ibge.gov.br/estatisticas/downloads-estatisticas.html |
| Licença | Sem licença declarada; dados públicos pela Lei 12.527/2011 (LAI) e Decreto 8.777/2016 |
| Periodicidade | trimestral (a planilha é cumulativa e cresce a cada divulgação) |
| Cobertura | 2012-01 a em-curso |
| Unidade (uma linha) | um deflator (habitual e efetivo) de uma UF em um trimestre móvel |
| Granularidade | espacial: UF; temporal: trimestre móvel |
| Formato bruto | ZIP com uma planilha .xls (Ano, trim, UF, Habitual, Efetivo) |
| Estado no lake | convertido |
| Partições | — |
| Chave | `ano`, `trimestre_movel`, `codigo_uf` |
| Colunas | 5 |
| Unidades de medida | `deflator_habitual`: fator multiplicativo (sem unidade); `deflator_efetivo`: fator multiplicativo (sem unidade) |
| Dados pessoais | nenhum |
| Eras | 2012-01: a planilha traz a série inteira a cada divulgação (o nome do .xls dentro do ZIP muda: deflator_PNADC_<ano>_trimestral_<meses>.xls); o ZIP novo substitui o Parquet inteiro |
| Revisado em | 2026-12-25 |
| Versão do fetcher | 0.1.0 |

## Origem e coleta

- **Origem:** `https://ftp.ibge.gov.br/Trabalho_e_Rendimento/Pesquisa_Nacional_por_Amostra_de_Domicilios_continua/Trimestral/Microdados/Documentacao/Deflatores.zip`, de nome fixo (255 KB, atualizado em 18/11/2026 junto com o 2026-T3).
- **No bruto:** `pnadc-deflatores/pnadc-deflatores@<AAAAMMDD>.zip`; o carimbo `@AAAAMMDD` é o `Last-Modified` da fonte. Uma versão nova vira um arquivo novo ao lado, e nada se apaga.
- **Frescor.** `HEAD` com `Last-Modified` e `ETag` (política `HEAD_OR_MANIFEST`).

## Conteúdo

- Uma linha por UF e trimestre móvel desde 2012 (3.753 linhas na versão de 22/11/2024 do bruto local, até o trimestre móvel `07-08-09` de 2023).
- `trimestre_movel` é texto com os três meses (`12-01-02` atravessa o ano; o `ano` é o do primeiro mês). `codigo_uf` é texto de dois dígitos, como na PNAD Contínua.
- Os deflatores são `float64`: são razões, não quantias.

## Variáveis

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `ano` | `Ano` | inteiro | Ano do trimestre móvel (o ano do primeiro dos três meses). | — | — |
| `trimestre_movel` | `trim` | texto | Trimestre móvel de referência, como os três meses separados por hífen (`01-02-03` é janeiro a março; `12-01-02` cruza o ano). | — | — |
| `codigo_uf` | `UF` | texto | Código IBGE da Unidade da Federação (2 dígitos), como na PNAD Contínua. | — | — |
| `deflator_habitual` | `Habitual` | número | Deflator do rendimento habitual: multiplica o rendimento nominal para levá-lo a reais do trimestre-base da série (1,0 no último trimestre móvel publicado). | — | — |
| `deflator_efetivo` | `Efetivo` | número | Deflator do rendimento efetivo: multiplica o rendimento nominal para levá-lo a reais do trimestre-base da série. | — | — |

## No lake

- Dataset `ibge-microdados/pnadc-deflatores`, sem partição; um Parquet (`pnadc-deflatores.parquet`) por ZIP vigente: como a planilha é cumulativa, o ZIP novo o substitui.
- O contrato é `contratos/pnadc-deflatores.columns.toml`. A planilha `.xls` é lida pelo motor `calamine` (`fastexcel`), com as células como texto, e tipada pelo contrato.

## Cuidados de uso

- **Trimestre móvel.** O deflator é do trimestre móvel (três meses consecutivos), não do trimestre civil: o trimestre civil T3 corresponde a `07-08-09`.
- **Base móvel.** O trimestre-base é o último publicado: a cada divulgação os deflatores antigos mudam de escala. Não misture planilhas de versões diferentes.

## Exemplos

```python
import polars as pl

d = pl.read_parquet("lake/ibge-microdados/pnadc-deflatores/*.parquet")
d.filter(pl.col("codigo_uf") == "35", pl.col("trimestre_movel") == "07-08-09")
```

## Referências

- Nota técnica do deflator: `PNADcIBGE_Deflator_Trimestral.pdf`, na pasta `Documentacao`.
- Página oficial dos downloads: https://www.ibge.gov.br/estatisticas/downloads-estatisticas.html
