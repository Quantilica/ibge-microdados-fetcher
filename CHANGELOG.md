# Changelog

Todas as alterações notáveis neste projeto serão documentadas neste arquivo.

O formato é baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/),
e este projeto adere ao [Versionamento Semântico](https://semver.org/lang/pt-BR/).

## [0.1.0] - 2026-12-25

### Adicionado
- Versão inicial do pacote `ibge-microdados-fetcher` (`quantilica ibge-microdados`): a PNAD Contínua trimestral, com o catálogo desenhado por grupos (o Censo 2022 e as demais pesquisas entram depois como outros grupos).
- Catálogo lido da listagem do FTP do IBGE (`discover.py`): um ZIP por trimestre, sem ano final no código (o primeiro ZIP de 2027 aparece sozinho), mais o dicionário e `input` (leiaute) e o `Deflatores.zip`. Grupos `pnadc-trimestral` e `pnadc-deflatores`.
- `list`, `check` e `sync` pelo SDK `FetcherApp`, com frescor por `HEAD` (`Last-Modified` e `ETag`): o trimestre republicado pelo IBGE (reponderação, correção) vira versão nova ao lado da anterior (`@carimbo`), e o que não mudou não é baixado de novo. O dicionário e o `input` vão para `_documentacao/pnadc-trimestral/`.
- Conversor do lake (`lake.py`, com `inventory()`) com cinco datasets tipados: `pnadc-trimestral` (220 variáveis, uma linha por pessoa e trimestre), `pnadc-trimestral-pesos` (a chave da pessoa e os 200 pesos replicados), `pnadc-deflatores` e, da ponderação anterior, `pnadc-trimestral-v1-ponderacao` e `pnadc-trimestral-v1-pesos`. Leitura de largura fixa pelo `input` oficial (`quantilica-analytics`), com versão de leiaute escolhida pela largura do registro; partição `ano=/trimestre=T1..T4` vinda do nome do ZIP. O conversor confere que o prefixo do ZIP é o da pasta onde ele está, e o inventário lista os documentos de `_documentacao/pnadc-trimestral` (PDFs e planilhas) como `nao_tabular`.
- Contratos de colunas (`contratos/*.columns.toml`) gerados do dicionário oficial por `scripts/gerar_contratos.py`: identificadores e códigos como texto, pesos como `float64`, rendimentos como `decimal(12,2)`, contagens como `int32`.
- Ponderação anterior à de 15/08/2025 (coleção `pnadc-trimestral-v1`, acervo fechado declarado em `catalog.ACERVOS_FECHADOS`, sem origem remota): os datasets `pnadc-trimestral-v1-ponderacao` (chave da pessoa, desenho da amostra e pesos amostrais) e `pnadc-trimestral-v1-pesos` (os 200 pesos replicados) permitem comparar com a série atual pela chave da pessoa. Contratos de colunas derivados dos atuais (`scripts/derivar_contratos_v1.py`).
- Regra de renomeação do acervo histórico (`renomeacoes.py`, entry point `quantilica.renomeacoes`): os 91 ZIPs de 2012-T1 a 2023-T3 (uma a três versões por trimestre) vão de `pnadc-trimestral/<ano>/pnadc_<AAAATT>@<carimbo>.zip` para `pnadc-trimestral-v1/pnadc-trimestral-v1_<AAAA>-T<n>@<carimbo>.zip`; os documentos de `documentacao/` vão para `_documentacao/pnadc-trimestral/` (e os `Deflatores@*.zip` viram versões de `pnadc-deflatores`). O carimbo de cada versão e o `.manifest.json` são preservados; nome que a regra não reconhece é erro. Testada com 107 nomes reais, sem colisão. `scripts/simular_migracao.py` mostra o plano (dado e manifesto) e monta uma vista de links com os nomes novos, sem tocar no acervo.
- Documentação por dataset (`docs/`), com a tabela de correspondência entre os nomes antigos e os novos na página do acervo, e testes (catálogo e virada de ano, sync com servidor falso, leiaute, conversão com recortes reais de 2012-T1 e 2023-T3, lake tipado, renomeação e o kit do fetcher).
- **Limite conhecido:** nomes descritivos só para identificação, demografia e variáveis derivadas (`VD*`); as demais perguntas do questionário levam o código da fonte e uma sigla da pergunta. Rótulos das categorias, PNAD anual, POF, PNS, PeNSE e Censo 2022 ficam para versões futuras.
