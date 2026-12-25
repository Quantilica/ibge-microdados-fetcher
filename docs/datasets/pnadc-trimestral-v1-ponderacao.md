---
dataset:
  id: pnadc-trimestral-v1-ponderacao
  colecao: pnadc-trimestral-v1
  fonte: "ibge-microdados"
  titulo: "PNAD Contínua trimestral: ponderação anterior (v1), chave, desenho e pesos amostrais"
  resumo: "A chave da pessoa, o desenho da amostra (estrato e pós-estratos) e os pesos amostrais (V1027, V1028, V1029, V1033) da PNAD Contínua trimestral como eram antes da reponderação de 15/08/2025, de 2012-T1 a 2023-T3, para comparar com a ponderação atual pela chave da pessoa."
  orgao: "Instituto Brasileiro de Geografia e Estatística (IBGE)"
  pagina_oficial: "https://www.ibge.gov.br/estatisticas/downloads-estatisticas.html"
  licenca: "Sem licença declarada; dados públicos pela Lei 12.527/2011 (LAI) e Decreto 8.777/2016"
  periodicidade: "acervo fechado, de 2012-T1 a 2023-T3 (sem nova coleta)"
  cobertura: {inicio: "2012-01", fim: "2023-09"}
  unidade: "uma pessoa moradora de um domicílio da amostra, em um trimestre"
  granularidade: {espacial: "UF e unidade primária de amostragem (UPA)", temporal: "trimestre"}
  formato_bruto: "o ZIP de pnadc-trimestral-v1: .txt de largura fixa, 3.478 caracteres por registro; aqui entram 12 dos 420 campos"
  lake: {estado: convertido, particoes: [ano, trimestre], chave: [codigo_upa, numero_selecao_domicilio, painel, numero_ordem_pessoa], colunas: 12}
  unidades_de_medida:
    peso_sem_calibracao: "pessoas representadas (peso)"
    peso_com_calibracao: "pessoas representadas (peso)"
    projecao_populacao_niveis_geograficos: "pessoas (projeção da população)"
    projecao_populacao_sexo_idade: "pessoas (projeção da população)"
  dados_pessoais:
    - coluna: codigo_upa
      categoria: "quase-identificador: unidade primária de amostragem (os dois primeiros dígitos são a UF)"
    - coluna: codigo_estrato
      categoria: "quase-identificador: estrato de amostragem"
    - coluna: numero_selecao_domicilio
      categoria: "quase-identificador: número do domicílio na UPA"
  eras:
    - desde: "2012-01"
      mudanca: "pesos da ponderação vigente até 15/08/2025 (a atual, em pnadc-trimestral, vem da projeção do Censo 2022, nota técnica 02/2025)"
  revisado_em: 2026-12-25
  versao_fetcher: 0.1.0
---

# PNAD Contínua trimestral: ponderação anterior (v1), chave, desenho e pesos amostrais

## Resumo

**Esta é a ponderação anterior à reponderação que o IBGE fez em 15/08/2025** (projeção da população do Censo 2022, nota técnica 02/2025). Traz, para cada pessoa da PNAD Contínua trimestral de **2012-T1 a 2023-T3**, a chave que a identifica, o desenho da amostra (UF, estrato e pós-estratos) e os pesos amostrais como eram antes: `peso_sem_calibracao` (`V1027`), `peso_com_calibracao` (`V1028`, o das estimativas oficiais) e as projeções de população `V1029` e `V1033`. Serve a reproduzir resultados feitos com a ponderação antiga e a medir o efeito da reponderação, juntando esta tabela à série atual ([`pnadc-trimestral`](pnadc-trimestral.md)) pela chave da pessoa. Os 200 pesos replicados da mesma ponderação estão em [`pnadc-trimestral-v1-pesos`](pnadc-trimestral-v1-pesos.md). Não é a série atual: para estimativas novas use `pnadc-trimestral`.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `ibge-microdados/pnadc-trimestral-v1-ponderacao` |
| Órgão | Instituto Brasileiro de Geografia e Estatística (IBGE) |
| Página oficial | https://www.ibge.gov.br/estatisticas/downloads-estatisticas.html |
| Licença | Sem licença declarada; dados públicos pela Lei 12.527/2011 (LAI) e Decreto 8.777/2016 |
| Periodicidade | acervo fechado, de 2012-T1 a 2023-T3 (sem nova coleta) |
| Cobertura | 2012-01 a 2023-09 |
| Unidade (uma linha) | uma pessoa moradora de um domicílio da amostra, em um trimestre |
| Granularidade | espacial: UF e unidade primária de amostragem (UPA); temporal: trimestre |
| Formato bruto | o ZIP de pnadc-trimestral-v1: .txt de largura fixa, 3.478 caracteres por registro; aqui entram 12 dos 420 campos |
| Estado no lake | convertido |
| Partições | `ano`, `trimestre` |
| Chave | `codigo_upa`, `numero_selecao_domicilio`, `painel`, `numero_ordem_pessoa` |
| Colunas | 12 |
| Unidades de medida | `peso_sem_calibracao`: pessoas representadas (peso); `peso_com_calibracao`: pessoas representadas (peso); `projecao_populacao_niveis_geograficos`: pessoas (projeção da população); `projecao_populacao_sexo_idade`: pessoas (projeção da população) |
| Dados pessoais | `codigo_upa` (quase-identificador: unidade primária de amostragem (os dois primeiros dígitos são a UF)); `codigo_estrato` (quase-identificador: estrato de amostragem); `numero_selecao_domicilio` (quase-identificador: número do domicílio na UPA) |
| Eras | 2012-01: pesos da ponderação vigente até 15/08/2025 (a atual, em pnadc-trimestral, vem da projeção do Censo 2022, nota técnica 02/2025) |
| Revisado em | 2026-12-25 |
| Versão do fetcher | 0.1.0 |

## Origem e coleta

- **Origem e bruto:** o acervo [`pnadc-trimestral-v1`](pnadc-trimestral-v1.md): os ZIPs trimestrais de antes da reponderação (47 trimestres, de 2012-T1 a 2023-T3), que o IBGE não serve mais e o `sync` não baixa. Se um trimestre tem mais de uma versão no acervo, vale a de carimbo mais novo (a última antes da reponderação).
- **Relação com `Projecoes_Anteriores/` do IBGE.** O servidor do IBGE guarda em `Microdados/Projecoes_Anteriores/` (`Projecao_2013`, `Projecao_2018`, `Projecao_2021`) as projeções que serviram às ponderações anteriores. Em `Projecao_2013` e `Projecao_2018` cada trimestre é um `.txt` de cerca de 0,8 MB com só `UPA`, o domínio de projeção, `V1029`, `V1027` e `V1028` (layout em `Input_posest_trimestral.txt`); em `Projecao_2021`, um ZIP de cerca de 190 MB por trimestre. **O acervo local é outra coisa: é o microdado inteiro** (420 campos por pessoa, com as variáveis do questionário e os 200 pesos replicados), com o peso antigo. Na primeira linha de 2012-T1, `V1027` e `V1029` do acervo coincidem com os de `Projecao_2018` (e não com os de `Projecao_2013`), mas `V1028` difere (145,34 contra 148,21: o peso do microdado também é calibrado por sexo e idade, e o do arquivo de projeção não); é uma conferência de uma linha, não um mapa de qual projeção vale para cada versão do acervo.
- **Frescor:** não há; o acervo é fechado.

## Conteúdo

- Uma linha por pessoa e trimestre (479.873 em 2023-T3; 566.873 em 2012-T1), na ordem do arquivo de origem. As colunas são 12 das 220 de `pnadc-trimestral`, com o mesmo nome e tipo; `ano` é a partição.
- **Chave que junta antes e depois.** `ano`, `trimestre` e `(codigo_upa, numero_selecao_domicilio, painel, numero_ordem_pessoa)`: a UPA, o número do domicílio, o painel e o número de ordem da pessoa. Dentro de um trimestre a chave é **única** (conferido em 2012-T1 e 2023-T3: 566.873 e 479.873 chaves distintas em 566.873 e 479.873 linhas) e é a mesma nos dois lados.
- `peso_com_calibracao` é `float64` com ponto decimal explícito na fonte (`000319.51681682`); as projeções são `int64`; o desenho é texto.

## Variáveis

As descrições vêm do dicionário oficial, e "atual" nelas é o período do dicionário (a série em curso), não o fim do acervo (2023-T3).

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `codigo_uf` | `uf` | texto | Unidade da Federação. Período: 1º tri/2012 - atual. 27 categorias (ver o dicionário oficial). | — | — |
| `codigo_upa` | `upa` | texto | Unidade Primária de Amostragem (UPA). Período: 1º tri/2012 - atual. Categorias: UF (2) + Número Sequencial (6) + DV (1). | — | — |
| `codigo_estrato` | `estrato` | texto | Variável ESTRATO da PNAD Contínua. Período: 1º tri/2012 - atual. Categorias: As 2 primeiras posições representam o código da Unidade da Federação. | — | — |
| `numero_selecao_domicilio` | `v1008` | texto | Número de seleção do domicílio. Período: 1º tri/2012 - atual. Categorias: 01 a 14 = Número do domicílio. | — | — |
| `painel` | `v1014` | texto | Painel. Período: 1º tri/2012 - atual. Categorias: 01 a 99 = Grupo de amostra. | — | — |
| `peso_sem_calibracao` | `v1027` | número | Peso do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista sem calibração pela projeção de população. | — | — |
| `peso_com_calibracao` | `v1028` | número | Peso do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `projecao_populacao_niveis_geograficos` | `v1029` | inteiro | Projeção da população por níveis geográficos. Período: 1º tri/2012 - atual. Categorias: Projeção da população do trimestre por níveis geográficos (referência: mês do meio). | — | — |
| `projecao_populacao_sexo_idade` | `v1033` | inteiro | Projeção da população por sexo e idade. Período: 1º tri/2012 - atual. Categorias: Projeção da população do trimestre por sexo e idade (referência: mês do meio). | — | — |
| `dominio_projecao_geografico` | `posest` | texto | Domínios de projeção geográficos. Período: 1º tri/2012 - atual. Categorias: As 2 primeiras posições representam o código da Unidade da Federação e a última, o tipo de área. UF(2) + V1023(1). | — | — |
| `dominio_projecao_sexo_idade` | `posest_sxi` | texto | Domínios de projeção por sexo e idade. Período: 1º tri/2012 - atual. Categorias: A primeira posição representa o sexo (1- Homens; 2-Mulheres) e as 2 últimas representam os grupos etários. Sexo(1) + Idade(2). | — | — |
| `numero_ordem_pessoa` | `v2003` | texto | Número de ordem. Quesito 3. Período: 1º tri/2012 - atual. Categorias: 01 a 30 = . | — | — |

## No lake

- Dataset `ibge-microdados/pnadc-trimestral-v1-ponderacao`, particionado por `ano` e `trimestre` (`T1` a `T4`), vindos do nome do arquivo bruto; um Parquet de cerca de 3 MB por trimestre.
- O contrato é `contratos/pnadc-trimestral-v1-ponderacao.columns.toml`, derivado do de `pnadc-trimestral` por `scripts/derivar_contratos_v1.py` (mesmas colunas, mesmos tipos). Uma variável nova no leiaute faz a conversão falhar (`colunas_extras = "erro"`).
- O acervo vem do mesmo ZIP que alimenta [`pnadc-trimestral-v1-pesos`](pnadc-trimestral-v1-pesos.md); a conversão confere que as linhas lidas são as do arquivo.

## Cuidados de uso

- **Não misture ponderações numa série.** Uma série de estimativas tem de usar a ponderação de um lado só; trimestres de 2023-T4 em diante não têm versão anterior à reponderação no acervo.
- **O que a reponderação muda** (conferido em 2023-T3, comparando o ZIP do acervo, de 22/11/2024, com o que o IBGE serve hoje, de 15/08/2025): dos 420 campos do registro, só `V1028`, `V1029`, `V1033` e os 200 pesos replicados mudam; `V1027` (peso sem calibração), UF, estrato, pós-estratos e as demais variáveis são idênticos, linha a linha e na mesma ordem. Para 2023-T3, `peso_com_calibracao` soma **215,77 milhões** antes e **211,21 milhões** depois (−2,1 %); por UF a razão depois/antes vai de 0,88 a 1,06 (mediana 0,97).
- **Peso de uma pessoa não é peso de outra.** A razão depois/antes por pessoa em 2023-T3 vai de 0,69 a 1,37 (5º e 95º percentis: 0,88 e 1,08; mediana 0,99). Compare agregados, não pessoas isoladas.
- **Dados pessoais.** Há quase-identificadores (UPA, estrato, domicílio), como na série atual; o fetcher espelha o que o IBGE publica.

## Exemplos

Peso antes e depois, por pessoa (2023-T3), e a soma dos dois lados:

```python
import polars as pl

base = "lake/ibge-microdados"
chave = ["codigo_upa", "numero_selecao_domicilio", "painel", "numero_ordem_pessoa"]

antes = pl.scan_parquet(
    f"{base}/pnadc-trimestral-v1-ponderacao/ano=2023/trimestre=T3/*.parquet"
).select(*chave, pl.col("peso_com_calibracao").alias("peso_antes"))
depois = pl.scan_parquet(
    f"{base}/pnadc-trimestral/ano=2023/trimestre=T3/*.parquet"
).select(*chave, pl.col("peso_com_calibracao").alias("peso_depois"))

junto = antes.join(depois, on=chave, how="full", coalesce=True).collect()
casam = junto.filter(
    pl.col("peso_antes").is_not_null() & pl.col("peso_depois").is_not_null()
)
print(len(junto), len(casam))  # 479873 479873: toda chave existe dos dois lados
print(junto.select(pl.col("peso_antes").sum(), pl.col("peso_depois").sum()))
```

Em SQL (DuckDB), a mesma junção:

```sql
SELECT a.peso_com_calibracao AS peso_antes, d.peso_com_calibracao AS peso_depois
FROM read_parquet('lake/ibge-microdados/pnadc-trimestral-v1-ponderacao/ano=2023/trimestre=T3/*.parquet') a
JOIN read_parquet('lake/ibge-microdados/pnadc-trimestral/ano=2023/trimestre=T3/*.parquet') d
  USING (codigo_upa, numero_selecao_domicilio, painel, numero_ordem_pessoa);
```

## Referências

- Página oficial dos downloads: https://www.ibge.gov.br/estatisticas/downloads-estatisticas.html
- Nota técnica 02/2025 do IBGE (reponderação pela projeção do Censo 2022) e histórico de atualizações: `atualizacoes_divulgacao_trimestral_<AAAAMMDD>.txt`, na pasta de microdados.
- O acervo: [`pnadc-trimestral-v1`](pnadc-trimestral-v1.md); a série atual: [`pnadc-trimestral`](pnadc-trimestral.md).
