# Microdados do IBGE (`ibge-microdados`)

O `ibge-microdados-fetcher` coleta os **microdados** do IBGE e os converte para o lake em Parquet. A versão atual traz a **PNAD Contínua trimestral**; o Censo 2022 (amostra) e as demais pesquisas entram depois como outros grupos do mesmo catálogo.

## O que esta versão traz e o que fica para depois

| Dataset | O que é | Origem | Período | Página |
|---|---|---|---|---|
| `pnadc-trimestral` | Uma linha por pessoa e trimestre, com 220 variáveis | `PNADC_<TT><AAAA>[_<AAAAMMDD>].zip` | 2012-T1 em diante | [pnadc-trimestral](datasets/pnadc-trimestral.md) |
| `pnadc-trimestral-pesos` | Os 200 pesos replicados, na mesma ordem | o mesmo ZIP | 2012-T1 em diante | [pnadc-trimestral-pesos](datasets/pnadc-trimestral-pesos.md) |
| `pnadc-deflatores` | Deflatores do rendimento por trimestre móvel e UF | `Deflatores.zip` | 2012 em diante | [pnadc-deflatores](datasets/pnadc-deflatores.md) |
| `pnadc-trimestral-v1-ponderacao` | A chave da pessoa, o desenho da amostra e os pesos amostrais **antes da reponderação de 15/08/2025** | acervo `pnadc-trimestral-v1/` (não é coletado) | 2012-T1 a 2023-T3 | [pnadc-trimestral-v1-ponderacao](datasets/pnadc-trimestral-v1-ponderacao.md) |
| `pnadc-trimestral-v1-pesos` | Os 200 pesos replicados da ponderação anterior | o mesmo acervo | 2012-T1 a 2023-T3 | [pnadc-trimestral-v1-pesos](datasets/pnadc-trimestral-v1-pesos.md) |

**Coleção `pnadc-trimestral`.** O ZIP baixado (`pnadc-trimestral/pnadc-trimestral_<AAAA>-T<n>@<AAAAMMDD>.zip`, 130 a 229 MB) alimenta o dataset principal e o dataset de pesos. O dicionário e o `input` (leiaute) vão para `_documentacao/pnadc-trimestral/` e são lidos na conversão. `quantilica ibge-microdados convert --dataset pnadc-trimestral` converte só as 220 variáveis; `--dataset pnadc-trimestral-pesos`, só os pesos.

**Coleção `pnadc-trimestral-v1` (acervo fechado).** O IBGE reponderou a série em 15/08/2025; as versões anteriores, recuperadas de uma cópia antiga, ficam em `pnadc-trimestral-v1/` (página do acervo: [pnadc-trimestral-v1](datasets/pnadc-trimestral-v1.md)) e alimentam os dois datasets `pnadc-trimestral-v1-*`, para comparar os pesos de antes e de depois pela chave da pessoa. A correspondência entre os nomes antigos dos arquivos e os da convenção está na página do acervo.

**Fica para versões futuras:**

- PNAD Contínua anual por visita (o leiaute muda por ano: 435 a 545 variáveis);
- POF 2017-18 (`Dados_20230713.zip`), PNS 2013 e 2019, PeNSE 2024;
- Censo 2022, amostra (um ZIP por UF, publicado em 14/09/2026), no mesmo repositório, como outro grupo;
- os rótulos das categorias (só existem no `.xls` do dicionário; a descrição da coluna as resume) e os documentos em PDF e `.xls` (estrutura de ocupação e atividade, definição das variáveis derivadas);
- nomes descritivos para todas as perguntas do questionário (a versão atual nomeia identificação, demografia e derivadas; as demais levam o código da fonte).

O Censo Agropecuário não tem microdados públicos e não faz parte deste fetcher.

## Como a fonte publica

- **Servidor:** `https://ftp.ibge.gov.br/Trabalho_e_Rendimento/Pesquisa_Nacional_por_Amostra_de_Domicilios_continua/Trimestral/Microdados/`, índice Apache (autoindex): uma pasta por ano (`2012/` a `2026/`), a pasta `Documentacao/` e o histórico de atualizações. Em 25/12/2026: 59 ZIPs de trimestre (2012-T1 a 2026-T3), de 130 a 229 MB (~12,1 GB no total).
- **HTTP:** `HEAD` responde 200 com `Last-Modified`, `ETag` (formato `tamanho-mtime`, em hexadecimal) e `Content-Length`; `Range` devolve 206; sem `Transfer-Encoding: chunked`; o `Content-Type` do ZIP é `application/zip`.
- **Nomes e republicação.** Até 2024, `PNADC_TTAAAA_AAAAMMDD.zip` (a data é a da geração); de 2025 em diante, `PNADC_TTAAAA.zip`. O IBGE reponderou quase todos os trimestres em 15/08/2025 (Censo 2022) e corrigiu alguns em 10/12/2025 e 24/03/2026 (variável V3006A): o trimestre antigo muda de `Last-Modified` e, até 2024, de nome (o nome velho vira 404). O fetcher guarda cada versão com o carimbo do `Last-Modified`.
- **Formato:** `.txt` de largura fixa, 3.478 caracteres por registro, CRLF, 420 variáveis; número com ponto decimal explícito, branco é nulo; o leiaute é o `input` SAS (`@0001 Ano $4.`), único para todos os trimestres.
- **Dados pessoais:** não há nome nem documento; há quase-identificadores (UPA, estrato, domicílio) e a data de nascimento completa. O fetcher espelha o que a fonte publica.

## Quebras que valem para mais de um conjunto

- **Reponderação de 15/08/2025 (Censo 2022):** os pesos de todos os trimestres mudam (`pnadc-trimestral` e `pnadc-trimestral-pesos`); os rendimentos deflacionados com versões antigas dos deflatores não batem.
- **Leiaute:** o `input` tem uma versão por ZIP de documentação (`Dicionario_e_input_<AAAAMMDD>.zip`); a conversão escolhe a versão mais recente cuja largura de registro (3.478) bate com a do arquivo de dados e para se nenhuma bater.
