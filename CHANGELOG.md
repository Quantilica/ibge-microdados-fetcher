# Changelog

Todas as alterações notáveis neste projeto serão documentadas neste arquivo.

O formato é baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/),
e este projeto adere ao [Versionamento Semântico](https://semver.org/lang/pt-BR/).

## [Não lançado]

### Adicionado
- Regra de renomeação do acervo histórico da PNAD Contínua trimestral (`renomeacoes.py`, entry point `quantilica.renomeacoes`): os 91 ZIPs de 2012-T1 a 2023-T3 (anteriores à reponderação de 15/08/2025, uma a três versões por trimestre) vão de `pnadc-trimestral/<ano>/pnadc_<AAAATT>@<carimbo>.zip` para `pnadc-trimestral-v1/pnadc-trimestral-v1_<AAAA>-T<n>@<carimbo>.zip`; os documentos de `documentacao/` vão para `_documentacao/pnadc-trimestral/` (e os `Deflatores@*.zip` viram versões de `pnadc-deflatores`). O carimbo de cada versão e o `.manifest.json` são preservados; nome que a regra não reconhece é erro. Testada com os nomes reais (107 arquivos de dado, sem colisão).
- Datasets `pnadc-trimestral-v1-ponderacao` (chave da pessoa, desenho da amostra e pesos amostrais) e `pnadc-trimestral-v1-pesos` (os 200 pesos replicados), da coleção `pnadc-trimestral-v1`: a ponderação anterior à de 15/08/2025, para comparar com a atual pela chave da pessoa. Contratos de colunas tipados derivados dos atuais (`scripts/derivar_contratos_v1.py`) e páginas de documentação.
- `scripts/simular_migracao.py`: plano de renomeação (dado e manifesto) e vista de links com os nomes novos, sem tocar no acervo, e a tabela de correspondência entre os nomes antigos e os novos na página do acervo.
- O inventário do conversor lista os documentos de `_documentacao/pnadc-trimestral` (PDFs e planilhas) como `nao_tabular`.

### Alterado
- A leitura do leiaute (`leiautes_do_bruto`) só considera o ZIP do dicionário e do `input`; os outros documentos da pasta `_documentacao/pnadc-trimestral` não a afetam. A conversão da série atual (`pnadc-trimestral`, `pnadc-trimestral-pesos`, `pnadc-deflatores`) não muda.
- O conversor confere que o prefixo do ZIP é o da pasta onde ele está.
- `catalog.ACERVOS_FECHADOS` declara a pasta `pnadc-trimestral-v1` (acervo sem origem remota): não é grupo de coleta, mas é coleção do conversor (`lake.COLECOES`).

### Corrigido
- `docs/datasets/pnadc-trimestral.md` dava 215,8 milhões como a soma de `peso_com_calibracao` em 2023-T3; esse é o valor da ponderação anterior. Com o ZIP atual do IBGE (15/08/2025) a soma é de 211,2 milhões (conferido num `sync` real de 2023-T3).

## [0.1.0] - 2026-12-25

### Adicionado
- Versão inicial do pacote `ibge-microdados-fetcher` (`quantilica ibge-microdados`), escopo R1: a PNAD Contínua trimestral, com o catálogo desenhado por grupos (o Censo 2022 e as demais pesquisas entram como outros grupos).
- Catálogo lido da listagem do FTP do IBGE (`discover.py`): um ZIP por trimestre, sem ano final no código (o primeiro ZIP de 2027 aparece sozinho), mais o dicionário e `input` (leiaute) e o `Deflatores.zip`. Grupos `pnadc-trimestral` e `pnadc-deflatores`.
- `list`, `check` e `sync` pelo SDK `FetcherApp`, com frescor por `HEAD` (`Last-Modified` e `ETag`): o trimestre republicado pelo IBGE (reponderação, correção) vira versão nova ao lado da anterior (`@carimbo`), e o que não mudou não é baixado de novo. O dicionário e o `input` vão para `_documentacao/pnadc-trimestral/`.
- Conversor do lake (`lake.py`, com `inventory()`) com três datasets tipados: `pnadc-trimestral` (220 variáveis, uma linha por pessoa e trimestre), `pnadc-trimestral-pesos` (a chave da pessoa e os 200 pesos replicados) e `pnadc-deflatores`. Leitura de largura fixa pelo `input` oficial (`quantilica-analytics`), com versão de leiaute escolhida pela largura do registro; partição `ano=/trimestre=T1..T4` vinda do nome do ZIP.
- Contratos de colunas (`contratos/*.columns.toml`) gerados do dicionário oficial por `scripts/gerar_contratos.py`: identificadores e códigos como texto, pesos como `float64`, rendimentos como `decimal(12,2)`, contagens como `int32`.
- Documentação por dataset (`docs/`) e testes (catálogo e virada de ano, sync com servidor falso, leiaute, conversão com recortes reais de 2012-T1 e 2023-T3, lake tipado e o kit do fetcher).
- **Limite conhecido:** nomes descritivos só para identificação, demografia e variáveis derivadas (`VD*`); as demais perguntas do questionário levam o código da fonte e uma sigla da pergunta. Rótulos das categorias, PNAD anual, POF, PNS, PeNSE e Censo 2022 ficam para a R2.
