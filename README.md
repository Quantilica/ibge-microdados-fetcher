# ibge-microdados-fetcher

[![CI](https://github.com/Quantilica/ibge-microdados-fetcher/actions/workflows/test.yml/badge.svg)](https://github.com/Quantilica/ibge-microdados-fetcher/actions/workflows/test.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)

Coletor e conversor Lake Hive para dados abertos de **Instituto Brasileiro de Geografia e Estatística (microdados)** (`ibge-microdados`), parte do ecossistema [Quantilica](https://quantilica.com).

## Instalação

### Via CLI Quantilica (recomendado)

```bash
quantilica install ibge-microdados
```

Para instalar com suporte à conversão Parquet Lake:

```bash
quantilica install ibge-microdados --extra analysis
```

### Como biblioteca Python

```bash
uv add ibge-microdados-fetcher --index https://index.quantilica.com/simple/
```

Com o extra de análise analítica:

```bash
uv add 'ibge-microdados-fetcher[analysis]' --index https://index.quantilica.com/simple/
```

### Verificar a procedência

Os wheels e sdists das releases têm atestação de build (SLSA, assinada pelo workflow de release deste repositório). Para conferir um arquivo baixado:

```bash
gh attestation verify <arquivo>.whl --repo Quantilica/ibge-microdados-fetcher
```

## Uso via CLI

```bash
# Listar o catálogo (lido da listagem do FTP do IBGE: sem ano final no código)
quantilica ibge-microdados list

# Verificar novos trimestres e republicações (Last-Modified/ETag)
quantilica ibge-microdados check

# Sincronizar para o diretório local bruto (a PNAD trimestral tem de 130 a 229 MB por trimestre)
quantilica ibge-microdados sync -o /data/ibge-microdados

# Só os deflatores
quantilica ibge-microdados sync pnadc-deflatores -o /data/ibge-microdados

# Converter o bruto para o Universal Hive Parquet Lake
quantilica ibge-microdados convert -i /data/ibge-microdados -o /data/lake
```

## Grupos e datasets

O catálogo é organizado por grupos de pesquisa. A versão atual traz a **PNAD Contínua trimestral**:

| Grupo | Datasets no lake | O que é |
|---|---|---|
| `pnadc-trimestral` | `pnadc-trimestral`, `pnadc-trimestral-pesos` | ZIP trimestral de microdados (largura fixa) e o dicionário e `input` (leiaute); o mesmo ZIP vira 220 variáveis e 200 pesos replicados |
| `pnadc-deflatores` | `pnadc-deflatores` | deflatores do rendimento (planilha `.xls`) |

O Censo 2022 (amostra), a PNAD anual, a POF, a PNS e a PeNSE entram depois como outros grupos do mesmo catálogo.

### Ponderação anterior (acervo fechado)

O IBGE reponderou quase toda a PNAD Contínua trimestral em 15/08/2025 (projeção do Censo 2022). O acervo das versões **anteriores** (2012-T1 a 2023-T3, recuperado de uma cópia antiga) fica na pasta `pnadc-trimestral-v1/` do bruto, que o `sync` não toca, e vira dois datasets à parte, para comparar os pesos de antes e de depois por pessoa:

| Coleção do bruto | Datasets no lake | O que é |
|---|---|---|
| `pnadc-trimestral-v1` | `pnadc-trimestral-v1-ponderacao`, `pnadc-trimestral-v1-pesos` | a chave da pessoa, o desenho da amostra e os pesos amostrais (`V1027`, `V1028`, `V1029`, `V1033`) da ponderação anterior; e os 200 pesos replicados dela |

A chave `(codigo_upa, numero_selecao_domicilio, painel, numero_ordem_pessoa)` mais `ano` e `trimestre` junta cada pessoa de `pnadc-trimestral-v1-*` à de `pnadc-trimestral` e `pnadc-trimestral-pesos`. A pasta própria é o que impede o acervo de ser engolido (ou de engolir) a série atual: o lake só enxerga a versão vigente de cada arquivo. Veja [`docs/datasets/pnadc-trimestral-v1.md`](docs/datasets/pnadc-trimestral-v1.md). Quem já tem o acervo no desenho antigo (`pnadc-trimestral/<ano>/pnadc_<AAAATT>@<carimbo>.zip`) o leva para essa pasta pela regra de renomeação do pacote (`quantilica.renomeacoes`); a tabela de correspondência está na página do acervo.

## Estrutura do pacote

O pacote nasce com o kit do fetcher: a casca da CLI (`cli.py`), o `convert` do plugin e os testes de molde (`tests/test_kit.py`) vêm de `quantilica-core` (`quantilica.core.standalone`, `quantilica.core.lazy_convert` e `quantilica.core.testing`) e não são copiados para o repositório. O que é da fonte fica aqui: `catalog.py` (grupos) e `discover.py` (a descoberta dos trimestres na listagem do servidor), `plugin.py` (`FetcherInfo`, política de frescor), `storage.py` (nome dos arquivos brutos), `leiaute.py` (o `input` oficial e suas versões), `lake.py` (o conversor) e `contratos/<dataset_id>.columns.toml` (o contrato de colunas tipado de cada dataset). `scripts/gerar_contratos.py` regenera os contratos de colunas a partir do dicionário oficial, e `scripts/derivar_contratos_v1.py` deriva deles os contratos da ponderação anterior. `renomeacoes.py` é a regra de renomeação do bruto (entry point `quantilica.renomeacoes`) que leva o acervo histórico para a convenção, e `scripts/simular_migracao.py` a simula, sem tocar no acervo.

## Dados e documentação

A pasta [`docs/`](docs/README.md) documenta a fonte e cada dataset (`docs/datasets/<dataset_id>.md`, com o esquema de referência do lake). O `<dataset_id>` é o mesmo nome do grupo do catálogo (ou da coleção), da pasta dos arquivos baixados e da pasta no lake. O teste de documentação do kit (`tests/test_kit.py`, via `assert_fetcher_docs`) verifica as páginas e os identificadores.

Os arquivos baixados ficam em `<saida>/<dataset_id>/<dataset_id>_<token>[_<slug>]@<carimbo>.<ext>` (por exemplo, `pnadc-trimestral/pnadc-trimestral_2026-T3@20261118.zip`). O `DataRepository` de `storage.py` herda essa convenção de `quantilica.core.storage.ConventionalDataRepository`: o prefixo do arquivo é sempre a pasta, o trimestre é `T3` (sem zero) e o id da entrada é o nome sem o carimbo e sem a extensão. O dicionário e o `input` vão para `_documentacao/pnadc-trimestral/`. O teste `tests/test_catalog.py` confere isso para cada entrada do catálogo.

## Licença

Distribuído sob licença MIT. Consulte [LICENSE](LICENSE) para mais detalhes.
