---
dataset:
  id: pnadc-trimestral-v1
  fonte: "ibge-microdados"
  titulo: "PNAD Contínua trimestral: acervo da ponderação anterior (v1)"
  resumo: "Os ZIPs trimestrais da PNAD Contínua de 2012-T1 a 2023-T3 como o IBGE os publicava antes da reponderação de 15/08/2025, preservados no bruto; alimentam os datasets pnadc-trimestral-v1-ponderacao e pnadc-trimestral-v1-pesos."
  orgao: "Instituto Brasileiro de Geografia e Estatística (IBGE)"
  pagina_oficial: "https://www.ibge.gov.br/estatisticas/downloads-estatisticas.html"
  licenca: "Sem licença declarada; dados públicos pela Lei 12.527/2011 (LAI) e Decreto 8.777/2016"
  periodicidade: "acervo fechado: o IBGE não serve mais estas versões e o fetcher não as coleta"
  cobertura: {inicio: "2012-01", fim: "2023-09"}
  unidade: "um ZIP por trimestre e versão (uma ou mais versões por trimestre)"
  granularidade: {espacial: "nacional (o arquivo traz a UF e a UPA de cada pessoa)", temporal: "trimestre"}
  formato_bruto: "ZIP com um .txt de largura fixa (3.478 caracteres por registro, 420 campos, CRLF), o mesmo leiaute da série atual"
  lake: {estado: so-bruto, particoes: [], chave: [], colunas: null}
  dados_pessoais: nenhum
  eras:
    - desde: "2012-01"
      mudanca: "ponderação vigente até 15/08/2025; o acervo guarda as versões publicadas de 2022 a 2024"
    - desde: "2025-08"
      mudanca: "o IBGE repondera quase todos os trimestres pela projeção do Censo 2022 (nota técnica 02/2025): a série atual, em pnadc-trimestral, tem esses pesos"
  revisado_em: 2026-12-25
  versao_fetcher: 0.1.0
---

# PNAD Contínua trimestral: acervo da ponderação anterior (v1)

## Resumo

Os microdados da PNAD Contínua trimestral **como eram antes da reponderação de 15/08/2025**, de 2012-T1 a 2023-T3: 47 trimestres, 91 ZIPs (de uma a três versões por trimestre, com carimbos de 2022 a 2024). Recuperados de uma cópia antiga, ficam na pasta `pnadc-trimestral-v1/` do bruto e **não são a série atual**: o lake os publica à parte, só com os pesos e o desenho da amostra, em [`pnadc-trimestral-v1-ponderacao`](pnadc-trimestral-v1-ponderacao.md) e [`pnadc-trimestral-v1-pesos`](pnadc-trimestral-v1-pesos.md), para comparar a ponderação de antes com a de depois (a série atual está em [`pnadc-trimestral`](pnadc-trimestral.md)).

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `ibge-microdados/pnadc-trimestral-v1` |
| Órgão | Instituto Brasileiro de Geografia e Estatística (IBGE) |
| Página oficial | https://www.ibge.gov.br/estatisticas/downloads-estatisticas.html |
| Licença | Sem licença declarada; dados públicos pela Lei 12.527/2011 (LAI) e Decreto 8.777/2016 |
| Periodicidade | acervo fechado: o IBGE não serve mais estas versões e o fetcher não as coleta |
| Cobertura | 2012-01 a 2023-09 |
| Unidade (uma linha) | um ZIP por trimestre e versão (uma ou mais versões por trimestre) |
| Granularidade | espacial: nacional (o arquivo traz a UF e a UPA de cada pessoa); temporal: trimestre |
| Formato bruto | ZIP com um .txt de largura fixa (3.478 caracteres por registro, 420 campos, CRLF), o mesmo leiaute da série atual |
| Estado no lake | so-bruto |
| Partições | — |
| Chave | — |
| Colunas | — |
| Unidades de medida | — |
| Dados pessoais | nenhum |
| Eras | 2012-01: ponderação vigente até 15/08/2025; o acervo guarda as versões publicadas de 2022 a 2024; 2025-08: o IBGE repondera quase todos os trimestres pela projeção do Censo 2022 (nota técnica 02/2025): a série atual, em pnadc-trimestral, tem esses pesos |
| Revisado em | 2026-12-25 |
| Versão do fetcher | 0.1.0 |

## Origem e coleta

- **Origem:** o `ftp.ibge.gov.br` (pasta de microdados trimestrais), nas versões que o servidor publicava até 14/08/2025. O IBGE troca o arquivo no mesmo lugar (e, até 2024, o nome com a data da geração): estas versões **não estão mais no servidor**, e o `sync` do fetcher não as baixa. Sobraram de uma coleta antiga, e o fetcher só as renomeia para a convenção.
- **No bruto:** `pnadc-trimestral-v1/pnadc-trimestral-v1_<AAAA>-T<n>@<AAAAMMDD>.zip`, com o `.manifest.json` ao lado (`producer: acervo-historico`). O carimbo é o da versão original (`@20220224`, `@20220916`, `@20230410`...), mantido na renomeação. A regra que leva o acervo do desenho antigo (`pnadc-trimestral/<ano>/pnadc_<AAAATT>@<carimbo>.zip`) para este está em `renomeacoes.py` (a tabela de correspondência está na seção seguinte).
- **Frescor:** não há; é um acervo fechado.

## Por que uma pasta própria

O lake e o build só enxergam a versão **vigente** de cada arquivo (a de carimbo mais novo): uma versão antiga na pasta `pnadc-trimestral/` nunca chegaria ao conversor e, antes de o `sync` baixar o trimestre reponderado, seria publicada **no lugar** da série atual. O sufixo `-v1` é o da gramática de identificadores para quebra de metodologia: `v1` é a ponderação anterior a 15/08/2025; a série atual segue sem sufixo. Dentro desta pasta as versões do mesmo trimestre continuam versões: o conversor usa a mais recente de cada trimestre e as outras ficam no bruto (`superado` no inventário).

## Correspondência com os nomes antigos

O acervo no desenho antigo (91 ZIPs de 47 trimestres e 16 documentos, cada um com o seu `.manifest.json`) é levado para a convenção do identificador de dataset pela regra `quantilica.renomeacoes` do pacote:

| Antes (`ibge-microdados/pnadc-trimestral/...`) | Depois | `dataset_id` do manifesto |
|---|---|---|
| `2012/pnadc_201201@20220224.zip` | `pnadc-trimestral-v1/pnadc-trimestral-v1_2012-T1@20220224.zip` | `pnadc-trimestral-v1` |
| `documentacao/Deflatores@20241122.zip` | `pnadc-deflatores/pnadc-deflatores@20241122.zip` | `pnadc-deflatores` |
| `documentacao/Dicionario_e_input_20221031@20221031.zip` | `_documentacao/pnadc-trimestral/pnadc-trimestral_dicionario-e-input@20221031.zip` | `pnadc-trimestral` |
| `documentacao/Chaves_PNADC@20200302.pdf` | `_documentacao/pnadc-trimestral/pnadc-trimestral_chaves@20200302.pdf` | `pnadc-trimestral` |

O carimbo de cada versão é mantido; duas versões do mesmo trimestre seguem como duas versões. A regra recusa (`ValueError`) qualquer nome sob `pnadc-trimestral/` que não reconheça, em vez de ignorá-lo, e é idempotente: o que já está na convenção não muda. Os `Deflatores` do acervo viram versões anteriores de `pnadc-deflatores`, e os ZIPs do dicionário e do `input` viram versões do leiaute (a conversão usa a mais recente de largura compatível). Enquanto o acervo está no desenho antigo, o conversor o recusa com erro explícito, em vez de ignorá-lo.

Para conferir o resultado sem mexer no acervo, `scripts/simular_migracao.py --acervo <raiz do bruto> --saida <pasta>` grava o plano (`plano.tsv`, dado e manifesto de cada arquivo) e uma vista de links simbólicos com os nomes novos, que serve de entrada do `convert`.

## Conteúdo

- 91 ZIPs de 47 trimestres: 42 trimestres com duas versões, 4 com uma (2022-T4 e 2023-T1 a T3) e 1 com três (2019-T2). As versões do mesmo trimestre têm `sha256` diferentes, salvo o par de 2022-T3 (conteúdo idêntico, carimbos de 17/11/2022 e 17/11/2023). Em 2012-T1, as duas versões (24/02/2022 e 16/09/2022) têm o mesmo `V1028` nos 200 mil primeiros registros; o que mudou entre as versões antigas (correções de variáveis do IBGE) não foi conferido campo a campo.
- O leiaute é o da série atual (420 campos, 3.478 caracteres por registro), conferido nos 91 ZIPs.
- A pasta não leva `_documentacao` própria: o dicionário, o `input` e os demais documentos do acervo vão para `_documentacao/pnadc-trimestral/`.

## Variáveis

Não se aplica: o ZIP não gera tabela própria no lake. As variáveis dos datasets derivados estão em [`pnadc-trimestral-v1-ponderacao`](pnadc-trimestral-v1-ponderacao.md) e [`pnadc-trimestral-v1-pesos`](pnadc-trimestral-v1-pesos.md); as da série completa, em [`pnadc-trimestral`](pnadc-trimestral.md).

## No lake

O dataset é só bruto (`so-bruto`): o conversor lê cada ZIP vigente desta pasta e grava os dois datasets `pnadc-trimestral-v1-*`, particionados por `ano` e `trimestre`. As colunas que não são peso nem desenho da amostra (as outras 208 das 220 variáveis) ficam só no bruto.

## Cuidados de uso

- **Não é a série atual.** Use `pnadc-trimestral` para estimativas; o acervo existe para reproduzir resultados feitos com a ponderação anterior e para medir o efeito da reponderação.
- **Versões do mesmo trimestre.** O lake guarda a de carimbo mais novo de cada trimestre; as anteriores ficam no bruto.
- **Até 2023-T3.** Os trimestres publicados depois (2023-T4 em diante) não têm versão anterior à reponderação neste acervo.

## Exemplos

```bash
quantilica ibge-microdados convert -i ./data -o ./lake \
    --dataset pnadc-trimestral-v1-ponderacao --dataset pnadc-trimestral-v1-pesos
```

## Referências

- Página oficial dos downloads: https://www.ibge.gov.br/estatisticas/downloads-estatisticas.html
- Histórico de atualizações do IBGE: `atualizacoes_divulgacao_trimestral_<AAAAMMDD>.txt`, na pasta de microdados.
- A ponderação em si: [`pnadc-trimestral-v1-ponderacao`](pnadc-trimestral-v1-ponderacao.md).
