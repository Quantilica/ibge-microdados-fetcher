# Changelog

Todas as alterações notáveis neste projeto serão documentadas neste arquivo.

O formato é baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/),
e este projeto adere ao [Versionamento Semântico](https://semver.org/lang/pt-BR/).

## [0.1.0] - 2026-12-25

### Adicionado
- Versão inicial do pacote `ibge-microdados-fetcher` (`quantilica ibge-microdados`), escopo R1: a PNAD Contínua trimestral, com o catálogo desenhado por grupos (o Censo 2022 e as demais pesquisas entram como outros grupos).
- Catálogo lido da listagem do FTP do IBGE (`discover.py`): um ZIP por trimestre, sem ano final no código (o primeiro ZIP de 2027 aparece sozinho), mais o dicionário e `input` (leiaute) e o `Deflatores.zip`. Grupos `pnadc-trimestral` e `pnadc-deflatores`.
- `list`, `check` e `sync` pelo SDK `FetcherApp`, com frescor por `HEAD` (`Last-Modified` e `ETag`): o trimestre republicado pelo IBGE (reponderação, correção) vira versão nova ao lado da anterior (`@carimbo`), e o que não mudou não é baixado de novo. O dicionário e o `input` vão para `_documentacao/pnadc-trimestral/`.
- Conversor do lake (`lake.py`, com `inventory()`) com três datasets tipados: `pnadc-trimestral` (220 variáveis, uma linha por pessoa e trimestre), `pnadc-trimestral-pesos` (a chave da pessoa e os 200 pesos replicados) e `pnadc-deflatores`. Leitura de largura fixa pelo `input` oficial (`quantilica-analytics`), com versão de leiaute escolhida pela largura do registro; partição `ano=/trimestre=T1..T4` vinda do nome do ZIP.
- Contratos de colunas (`contratos/*.columns.toml`) gerados do dicionário oficial por `scripts/gerar_contratos.py`: identificadores e códigos como texto, pesos como `float64`, rendimentos como `decimal(12,2)`, contagens como `int32`.
- Documentação por dataset (`docs/`) e testes (catálogo e virada de ano, sync com servidor falso, leiaute, conversão com recortes reais de 2012-T1 e 2023-T3, lake tipado e o kit do fetcher).
- **Limite conhecido:** nomes descritivos só para identificação, demografia e variáveis derivadas (`VD*`); as demais perguntas do questionário levam o código da fonte e uma sigla da pergunta. Rótulos das categorias, PNAD anual, POF, PNS, PeNSE e Censo 2022 ficam para a R2.
