---
dataset:
  id: pnadc-trimestral-v1-pesos
  colecao: pnadc-trimestral-v1
  fonte: "ibge-microdados"
  titulo: "PNAD Contínua trimestral: pesos replicados da ponderação anterior (v1)"
  resumo: "Os 200 pesos replicados (V1028001 a V1028200) da PNAD Contínua trimestral como eram antes da reponderação de 15/08/2025, de 2012-T1 a 2023-T3, com a chave da pessoa, para calcular erros-padrão da ponderação anterior e compará-la com a atual."
  orgao: "Instituto Brasileiro de Geografia e Estatística (IBGE)"
  pagina_oficial: "https://www.ibge.gov.br/estatisticas/downloads-estatisticas.html"
  licenca: "Sem licença declarada; dados públicos pela Lei 12.527/2011 (LAI) e Decreto 8.777/2016"
  periodicidade: "acervo fechado, de 2012-T1 a 2023-T3 (sem nova coleta)"
  cobertura: {inicio: "2012-01", fim: "2023-09"}
  unidade: "uma pessoa moradora de um domicílio da amostra, em um trimestre"
  granularidade: {espacial: "unidade primária de amostragem (UPA)", temporal: "trimestre"}
  formato_bruto: "o ZIP de pnadc-trimestral-v1: .txt de largura fixa, 3.478 caracteres por registro; os 200 pesos ocupam 3.000 deles (86 %)"
  lake: {estado: convertido, particoes: [ano, trimestre], chave: [codigo_upa, numero_selecao_domicilio, painel, numero_ordem_pessoa], colunas: 204}
  unidades_de_medida:
    peso_replicado_001: "pessoas representadas (peso replicado)"
    peso_replicado_002: "pessoas representadas (peso replicado)"
    peso_replicado_003: "pessoas representadas (peso replicado)"
    peso_replicado_004: "pessoas representadas (peso replicado)"
    peso_replicado_005: "pessoas representadas (peso replicado)"
    peso_replicado_006: "pessoas representadas (peso replicado)"
    peso_replicado_007: "pessoas representadas (peso replicado)"
    peso_replicado_008: "pessoas representadas (peso replicado)"
    peso_replicado_009: "pessoas representadas (peso replicado)"
    peso_replicado_010: "pessoas representadas (peso replicado)"
    peso_replicado_011: "pessoas representadas (peso replicado)"
    peso_replicado_012: "pessoas representadas (peso replicado)"
    peso_replicado_013: "pessoas representadas (peso replicado)"
    peso_replicado_014: "pessoas representadas (peso replicado)"
    peso_replicado_015: "pessoas representadas (peso replicado)"
    peso_replicado_016: "pessoas representadas (peso replicado)"
    peso_replicado_017: "pessoas representadas (peso replicado)"
    peso_replicado_018: "pessoas representadas (peso replicado)"
    peso_replicado_019: "pessoas representadas (peso replicado)"
    peso_replicado_020: "pessoas representadas (peso replicado)"
    peso_replicado_021: "pessoas representadas (peso replicado)"
    peso_replicado_022: "pessoas representadas (peso replicado)"
    peso_replicado_023: "pessoas representadas (peso replicado)"
    peso_replicado_024: "pessoas representadas (peso replicado)"
    peso_replicado_025: "pessoas representadas (peso replicado)"
    peso_replicado_026: "pessoas representadas (peso replicado)"
    peso_replicado_027: "pessoas representadas (peso replicado)"
    peso_replicado_028: "pessoas representadas (peso replicado)"
    peso_replicado_029: "pessoas representadas (peso replicado)"
    peso_replicado_030: "pessoas representadas (peso replicado)"
    peso_replicado_031: "pessoas representadas (peso replicado)"
    peso_replicado_032: "pessoas representadas (peso replicado)"
    peso_replicado_033: "pessoas representadas (peso replicado)"
    peso_replicado_034: "pessoas representadas (peso replicado)"
    peso_replicado_035: "pessoas representadas (peso replicado)"
    peso_replicado_036: "pessoas representadas (peso replicado)"
    peso_replicado_037: "pessoas representadas (peso replicado)"
    peso_replicado_038: "pessoas representadas (peso replicado)"
    peso_replicado_039: "pessoas representadas (peso replicado)"
    peso_replicado_040: "pessoas representadas (peso replicado)"
    peso_replicado_041: "pessoas representadas (peso replicado)"
    peso_replicado_042: "pessoas representadas (peso replicado)"
    peso_replicado_043: "pessoas representadas (peso replicado)"
    peso_replicado_044: "pessoas representadas (peso replicado)"
    peso_replicado_045: "pessoas representadas (peso replicado)"
    peso_replicado_046: "pessoas representadas (peso replicado)"
    peso_replicado_047: "pessoas representadas (peso replicado)"
    peso_replicado_048: "pessoas representadas (peso replicado)"
    peso_replicado_049: "pessoas representadas (peso replicado)"
    peso_replicado_050: "pessoas representadas (peso replicado)"
    peso_replicado_051: "pessoas representadas (peso replicado)"
    peso_replicado_052: "pessoas representadas (peso replicado)"
    peso_replicado_053: "pessoas representadas (peso replicado)"
    peso_replicado_054: "pessoas representadas (peso replicado)"
    peso_replicado_055: "pessoas representadas (peso replicado)"
    peso_replicado_056: "pessoas representadas (peso replicado)"
    peso_replicado_057: "pessoas representadas (peso replicado)"
    peso_replicado_058: "pessoas representadas (peso replicado)"
    peso_replicado_059: "pessoas representadas (peso replicado)"
    peso_replicado_060: "pessoas representadas (peso replicado)"
    peso_replicado_061: "pessoas representadas (peso replicado)"
    peso_replicado_062: "pessoas representadas (peso replicado)"
    peso_replicado_063: "pessoas representadas (peso replicado)"
    peso_replicado_064: "pessoas representadas (peso replicado)"
    peso_replicado_065: "pessoas representadas (peso replicado)"
    peso_replicado_066: "pessoas representadas (peso replicado)"
    peso_replicado_067: "pessoas representadas (peso replicado)"
    peso_replicado_068: "pessoas representadas (peso replicado)"
    peso_replicado_069: "pessoas representadas (peso replicado)"
    peso_replicado_070: "pessoas representadas (peso replicado)"
    peso_replicado_071: "pessoas representadas (peso replicado)"
    peso_replicado_072: "pessoas representadas (peso replicado)"
    peso_replicado_073: "pessoas representadas (peso replicado)"
    peso_replicado_074: "pessoas representadas (peso replicado)"
    peso_replicado_075: "pessoas representadas (peso replicado)"
    peso_replicado_076: "pessoas representadas (peso replicado)"
    peso_replicado_077: "pessoas representadas (peso replicado)"
    peso_replicado_078: "pessoas representadas (peso replicado)"
    peso_replicado_079: "pessoas representadas (peso replicado)"
    peso_replicado_080: "pessoas representadas (peso replicado)"
    peso_replicado_081: "pessoas representadas (peso replicado)"
    peso_replicado_082: "pessoas representadas (peso replicado)"
    peso_replicado_083: "pessoas representadas (peso replicado)"
    peso_replicado_084: "pessoas representadas (peso replicado)"
    peso_replicado_085: "pessoas representadas (peso replicado)"
    peso_replicado_086: "pessoas representadas (peso replicado)"
    peso_replicado_087: "pessoas representadas (peso replicado)"
    peso_replicado_088: "pessoas representadas (peso replicado)"
    peso_replicado_089: "pessoas representadas (peso replicado)"
    peso_replicado_090: "pessoas representadas (peso replicado)"
    peso_replicado_091: "pessoas representadas (peso replicado)"
    peso_replicado_092: "pessoas representadas (peso replicado)"
    peso_replicado_093: "pessoas representadas (peso replicado)"
    peso_replicado_094: "pessoas representadas (peso replicado)"
    peso_replicado_095: "pessoas representadas (peso replicado)"
    peso_replicado_096: "pessoas representadas (peso replicado)"
    peso_replicado_097: "pessoas representadas (peso replicado)"
    peso_replicado_098: "pessoas representadas (peso replicado)"
    peso_replicado_099: "pessoas representadas (peso replicado)"
    peso_replicado_100: "pessoas representadas (peso replicado)"
    peso_replicado_101: "pessoas representadas (peso replicado)"
    peso_replicado_102: "pessoas representadas (peso replicado)"
    peso_replicado_103: "pessoas representadas (peso replicado)"
    peso_replicado_104: "pessoas representadas (peso replicado)"
    peso_replicado_105: "pessoas representadas (peso replicado)"
    peso_replicado_106: "pessoas representadas (peso replicado)"
    peso_replicado_107: "pessoas representadas (peso replicado)"
    peso_replicado_108: "pessoas representadas (peso replicado)"
    peso_replicado_109: "pessoas representadas (peso replicado)"
    peso_replicado_110: "pessoas representadas (peso replicado)"
    peso_replicado_111: "pessoas representadas (peso replicado)"
    peso_replicado_112: "pessoas representadas (peso replicado)"
    peso_replicado_113: "pessoas representadas (peso replicado)"
    peso_replicado_114: "pessoas representadas (peso replicado)"
    peso_replicado_115: "pessoas representadas (peso replicado)"
    peso_replicado_116: "pessoas representadas (peso replicado)"
    peso_replicado_117: "pessoas representadas (peso replicado)"
    peso_replicado_118: "pessoas representadas (peso replicado)"
    peso_replicado_119: "pessoas representadas (peso replicado)"
    peso_replicado_120: "pessoas representadas (peso replicado)"
    peso_replicado_121: "pessoas representadas (peso replicado)"
    peso_replicado_122: "pessoas representadas (peso replicado)"
    peso_replicado_123: "pessoas representadas (peso replicado)"
    peso_replicado_124: "pessoas representadas (peso replicado)"
    peso_replicado_125: "pessoas representadas (peso replicado)"
    peso_replicado_126: "pessoas representadas (peso replicado)"
    peso_replicado_127: "pessoas representadas (peso replicado)"
    peso_replicado_128: "pessoas representadas (peso replicado)"
    peso_replicado_129: "pessoas representadas (peso replicado)"
    peso_replicado_130: "pessoas representadas (peso replicado)"
    peso_replicado_131: "pessoas representadas (peso replicado)"
    peso_replicado_132: "pessoas representadas (peso replicado)"
    peso_replicado_133: "pessoas representadas (peso replicado)"
    peso_replicado_134: "pessoas representadas (peso replicado)"
    peso_replicado_135: "pessoas representadas (peso replicado)"
    peso_replicado_136: "pessoas representadas (peso replicado)"
    peso_replicado_137: "pessoas representadas (peso replicado)"
    peso_replicado_138: "pessoas representadas (peso replicado)"
    peso_replicado_139: "pessoas representadas (peso replicado)"
    peso_replicado_140: "pessoas representadas (peso replicado)"
    peso_replicado_141: "pessoas representadas (peso replicado)"
    peso_replicado_142: "pessoas representadas (peso replicado)"
    peso_replicado_143: "pessoas representadas (peso replicado)"
    peso_replicado_144: "pessoas representadas (peso replicado)"
    peso_replicado_145: "pessoas representadas (peso replicado)"
    peso_replicado_146: "pessoas representadas (peso replicado)"
    peso_replicado_147: "pessoas representadas (peso replicado)"
    peso_replicado_148: "pessoas representadas (peso replicado)"
    peso_replicado_149: "pessoas representadas (peso replicado)"
    peso_replicado_150: "pessoas representadas (peso replicado)"
    peso_replicado_151: "pessoas representadas (peso replicado)"
    peso_replicado_152: "pessoas representadas (peso replicado)"
    peso_replicado_153: "pessoas representadas (peso replicado)"
    peso_replicado_154: "pessoas representadas (peso replicado)"
    peso_replicado_155: "pessoas representadas (peso replicado)"
    peso_replicado_156: "pessoas representadas (peso replicado)"
    peso_replicado_157: "pessoas representadas (peso replicado)"
    peso_replicado_158: "pessoas representadas (peso replicado)"
    peso_replicado_159: "pessoas representadas (peso replicado)"
    peso_replicado_160: "pessoas representadas (peso replicado)"
    peso_replicado_161: "pessoas representadas (peso replicado)"
    peso_replicado_162: "pessoas representadas (peso replicado)"
    peso_replicado_163: "pessoas representadas (peso replicado)"
    peso_replicado_164: "pessoas representadas (peso replicado)"
    peso_replicado_165: "pessoas representadas (peso replicado)"
    peso_replicado_166: "pessoas representadas (peso replicado)"
    peso_replicado_167: "pessoas representadas (peso replicado)"
    peso_replicado_168: "pessoas representadas (peso replicado)"
    peso_replicado_169: "pessoas representadas (peso replicado)"
    peso_replicado_170: "pessoas representadas (peso replicado)"
    peso_replicado_171: "pessoas representadas (peso replicado)"
    peso_replicado_172: "pessoas representadas (peso replicado)"
    peso_replicado_173: "pessoas representadas (peso replicado)"
    peso_replicado_174: "pessoas representadas (peso replicado)"
    peso_replicado_175: "pessoas representadas (peso replicado)"
    peso_replicado_176: "pessoas representadas (peso replicado)"
    peso_replicado_177: "pessoas representadas (peso replicado)"
    peso_replicado_178: "pessoas representadas (peso replicado)"
    peso_replicado_179: "pessoas representadas (peso replicado)"
    peso_replicado_180: "pessoas representadas (peso replicado)"
    peso_replicado_181: "pessoas representadas (peso replicado)"
    peso_replicado_182: "pessoas representadas (peso replicado)"
    peso_replicado_183: "pessoas representadas (peso replicado)"
    peso_replicado_184: "pessoas representadas (peso replicado)"
    peso_replicado_185: "pessoas representadas (peso replicado)"
    peso_replicado_186: "pessoas representadas (peso replicado)"
    peso_replicado_187: "pessoas representadas (peso replicado)"
    peso_replicado_188: "pessoas representadas (peso replicado)"
    peso_replicado_189: "pessoas representadas (peso replicado)"
    peso_replicado_190: "pessoas representadas (peso replicado)"
    peso_replicado_191: "pessoas representadas (peso replicado)"
    peso_replicado_192: "pessoas representadas (peso replicado)"
    peso_replicado_193: "pessoas representadas (peso replicado)"
    peso_replicado_194: "pessoas representadas (peso replicado)"
    peso_replicado_195: "pessoas representadas (peso replicado)"
    peso_replicado_196: "pessoas representadas (peso replicado)"
    peso_replicado_197: "pessoas representadas (peso replicado)"
    peso_replicado_198: "pessoas representadas (peso replicado)"
    peso_replicado_199: "pessoas representadas (peso replicado)"
    peso_replicado_200: "pessoas representadas (peso replicado)"
  dados_pessoais:
    - coluna: codigo_upa
      categoria: "quase-identificador: unidade primária de amostragem"
    - coluna: numero_selecao_domicilio
      categoria: "quase-identificador: número do domicílio na UPA"
  eras:
    - desde: "2012-01"
      mudanca: "200 pesos replicados com 6 dígitos e 8 casas decimais, da ponderação vigente até 15/08/2025 (a atual, em pnadc-trimestral-pesos, vem da projeção do Censo 2022)"
  revisado_em: 2026-12-25
  versao_fetcher: 0.1.0
---

# PNAD Contínua trimestral: pesos replicados da ponderação anterior (v1)

## Resumo

Os 200 pesos replicados (`V1028001` a `V1028200`) de cada pessoa da PNAD Contínua trimestral **como eram antes da reponderação de 15/08/2025**, de 2012-T1 a 2023-T3, mais a chave que a liga às linhas dos demais datasets. Servem ao erro-padrão por replicação das estimativas feitas com a ponderação anterior, e à comparação com [`pnadc-trimestral-pesos`](pnadc-trimestral-pesos.md) (os pesos de depois). É o par, para os pesos replicados, de [`pnadc-trimestral-v1-ponderacao`](pnadc-trimestral-v1-ponderacao.md), que traz os pesos amostrais; vêm do mesmo ZIP do acervo ([`pnadc-trimestral-v1`](pnadc-trimestral-v1.md)) e têm as **mesmas linhas, na mesma ordem**.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `ibge-microdados/pnadc-trimestral-v1-pesos` |
| Órgão | Instituto Brasileiro de Geografia e Estatística (IBGE) |
| Página oficial | https://www.ibge.gov.br/estatisticas/downloads-estatisticas.html |
| Licença | Sem licença declarada; dados públicos pela Lei 12.527/2011 (LAI) e Decreto 8.777/2016 |
| Periodicidade | acervo fechado, de 2012-T1 a 2023-T3 (sem nova coleta) |
| Cobertura | 2012-01 a 2023-09 |
| Unidade (uma linha) | uma pessoa moradora de um domicílio da amostra, em um trimestre |
| Granularidade | espacial: unidade primária de amostragem (UPA); temporal: trimestre |
| Formato bruto | o ZIP de pnadc-trimestral-v1: .txt de largura fixa, 3.478 caracteres por registro; os 200 pesos ocupam 3.000 deles (86 %) |
| Estado no lake | convertido |
| Partições | `ano`, `trimestre` |
| Chave | `codigo_upa`, `numero_selecao_domicilio`, `painel`, `numero_ordem_pessoa` |
| Colunas | 204 |
| Unidades de medida | `peso_replicado_001`: pessoas representadas (peso replicado); `peso_replicado_002`: pessoas representadas (peso replicado); `peso_replicado_003`: pessoas representadas (peso replicado); `peso_replicado_004`: pessoas representadas (peso replicado); `peso_replicado_005`: pessoas representadas (peso replicado); `peso_replicado_006`: pessoas representadas (peso replicado); `peso_replicado_007`: pessoas representadas (peso replicado); `peso_replicado_008`: pessoas representadas (peso replicado); `peso_replicado_009`: pessoas representadas (peso replicado); `peso_replicado_010`: pessoas representadas (peso replicado); `peso_replicado_011`: pessoas representadas (peso replicado); `peso_replicado_012`: pessoas representadas (peso replicado); `peso_replicado_013`: pessoas representadas (peso replicado); `peso_replicado_014`: pessoas representadas (peso replicado); `peso_replicado_015`: pessoas representadas (peso replicado); `peso_replicado_016`: pessoas representadas (peso replicado); `peso_replicado_017`: pessoas representadas (peso replicado); `peso_replicado_018`: pessoas representadas (peso replicado); `peso_replicado_019`: pessoas representadas (peso replicado); `peso_replicado_020`: pessoas representadas (peso replicado); `peso_replicado_021`: pessoas representadas (peso replicado); `peso_replicado_022`: pessoas representadas (peso replicado); `peso_replicado_023`: pessoas representadas (peso replicado); `peso_replicado_024`: pessoas representadas (peso replicado); `peso_replicado_025`: pessoas representadas (peso replicado); `peso_replicado_026`: pessoas representadas (peso replicado); `peso_replicado_027`: pessoas representadas (peso replicado); `peso_replicado_028`: pessoas representadas (peso replicado); `peso_replicado_029`: pessoas representadas (peso replicado); `peso_replicado_030`: pessoas representadas (peso replicado); `peso_replicado_031`: pessoas representadas (peso replicado); `peso_replicado_032`: pessoas representadas (peso replicado); `peso_replicado_033`: pessoas representadas (peso replicado); `peso_replicado_034`: pessoas representadas (peso replicado); `peso_replicado_035`: pessoas representadas (peso replicado); `peso_replicado_036`: pessoas representadas (peso replicado); `peso_replicado_037`: pessoas representadas (peso replicado); `peso_replicado_038`: pessoas representadas (peso replicado); `peso_replicado_039`: pessoas representadas (peso replicado); `peso_replicado_040`: pessoas representadas (peso replicado); `peso_replicado_041`: pessoas representadas (peso replicado); `peso_replicado_042`: pessoas representadas (peso replicado); `peso_replicado_043`: pessoas representadas (peso replicado); `peso_replicado_044`: pessoas representadas (peso replicado); `peso_replicado_045`: pessoas representadas (peso replicado); `peso_replicado_046`: pessoas representadas (peso replicado); `peso_replicado_047`: pessoas representadas (peso replicado); `peso_replicado_048`: pessoas representadas (peso replicado); `peso_replicado_049`: pessoas representadas (peso replicado); `peso_replicado_050`: pessoas representadas (peso replicado); `peso_replicado_051`: pessoas representadas (peso replicado); `peso_replicado_052`: pessoas representadas (peso replicado); `peso_replicado_053`: pessoas representadas (peso replicado); `peso_replicado_054`: pessoas representadas (peso replicado); `peso_replicado_055`: pessoas representadas (peso replicado); `peso_replicado_056`: pessoas representadas (peso replicado); `peso_replicado_057`: pessoas representadas (peso replicado); `peso_replicado_058`: pessoas representadas (peso replicado); `peso_replicado_059`: pessoas representadas (peso replicado); `peso_replicado_060`: pessoas representadas (peso replicado); `peso_replicado_061`: pessoas representadas (peso replicado); `peso_replicado_062`: pessoas representadas (peso replicado); `peso_replicado_063`: pessoas representadas (peso replicado); `peso_replicado_064`: pessoas representadas (peso replicado); `peso_replicado_065`: pessoas representadas (peso replicado); `peso_replicado_066`: pessoas representadas (peso replicado); `peso_replicado_067`: pessoas representadas (peso replicado); `peso_replicado_068`: pessoas representadas (peso replicado); `peso_replicado_069`: pessoas representadas (peso replicado); `peso_replicado_070`: pessoas representadas (peso replicado); `peso_replicado_071`: pessoas representadas (peso replicado); `peso_replicado_072`: pessoas representadas (peso replicado); `peso_replicado_073`: pessoas representadas (peso replicado); `peso_replicado_074`: pessoas representadas (peso replicado); `peso_replicado_075`: pessoas representadas (peso replicado); `peso_replicado_076`: pessoas representadas (peso replicado); `peso_replicado_077`: pessoas representadas (peso replicado); `peso_replicado_078`: pessoas representadas (peso replicado); `peso_replicado_079`: pessoas representadas (peso replicado); `peso_replicado_080`: pessoas representadas (peso replicado); `peso_replicado_081`: pessoas representadas (peso replicado); `peso_replicado_082`: pessoas representadas (peso replicado); `peso_replicado_083`: pessoas representadas (peso replicado); `peso_replicado_084`: pessoas representadas (peso replicado); `peso_replicado_085`: pessoas representadas (peso replicado); `peso_replicado_086`: pessoas representadas (peso replicado); `peso_replicado_087`: pessoas representadas (peso replicado); `peso_replicado_088`: pessoas representadas (peso replicado); `peso_replicado_089`: pessoas representadas (peso replicado); `peso_replicado_090`: pessoas representadas (peso replicado); `peso_replicado_091`: pessoas representadas (peso replicado); `peso_replicado_092`: pessoas representadas (peso replicado); `peso_replicado_093`: pessoas representadas (peso replicado); `peso_replicado_094`: pessoas representadas (peso replicado); `peso_replicado_095`: pessoas representadas (peso replicado); `peso_replicado_096`: pessoas representadas (peso replicado); `peso_replicado_097`: pessoas representadas (peso replicado); `peso_replicado_098`: pessoas representadas (peso replicado); `peso_replicado_099`: pessoas representadas (peso replicado); `peso_replicado_100`: pessoas representadas (peso replicado); `peso_replicado_101`: pessoas representadas (peso replicado); `peso_replicado_102`: pessoas representadas (peso replicado); `peso_replicado_103`: pessoas representadas (peso replicado); `peso_replicado_104`: pessoas representadas (peso replicado); `peso_replicado_105`: pessoas representadas (peso replicado); `peso_replicado_106`: pessoas representadas (peso replicado); `peso_replicado_107`: pessoas representadas (peso replicado); `peso_replicado_108`: pessoas representadas (peso replicado); `peso_replicado_109`: pessoas representadas (peso replicado); `peso_replicado_110`: pessoas representadas (peso replicado); `peso_replicado_111`: pessoas representadas (peso replicado); `peso_replicado_112`: pessoas representadas (peso replicado); `peso_replicado_113`: pessoas representadas (peso replicado); `peso_replicado_114`: pessoas representadas (peso replicado); `peso_replicado_115`: pessoas representadas (peso replicado); `peso_replicado_116`: pessoas representadas (peso replicado); `peso_replicado_117`: pessoas representadas (peso replicado); `peso_replicado_118`: pessoas representadas (peso replicado); `peso_replicado_119`: pessoas representadas (peso replicado); `peso_replicado_120`: pessoas representadas (peso replicado); `peso_replicado_121`: pessoas representadas (peso replicado); `peso_replicado_122`: pessoas representadas (peso replicado); `peso_replicado_123`: pessoas representadas (peso replicado); `peso_replicado_124`: pessoas representadas (peso replicado); `peso_replicado_125`: pessoas representadas (peso replicado); `peso_replicado_126`: pessoas representadas (peso replicado); `peso_replicado_127`: pessoas representadas (peso replicado); `peso_replicado_128`: pessoas representadas (peso replicado); `peso_replicado_129`: pessoas representadas (peso replicado); `peso_replicado_130`: pessoas representadas (peso replicado); `peso_replicado_131`: pessoas representadas (peso replicado); `peso_replicado_132`: pessoas representadas (peso replicado); `peso_replicado_133`: pessoas representadas (peso replicado); `peso_replicado_134`: pessoas representadas (peso replicado); `peso_replicado_135`: pessoas representadas (peso replicado); `peso_replicado_136`: pessoas representadas (peso replicado); `peso_replicado_137`: pessoas representadas (peso replicado); `peso_replicado_138`: pessoas representadas (peso replicado); `peso_replicado_139`: pessoas representadas (peso replicado); `peso_replicado_140`: pessoas representadas (peso replicado); `peso_replicado_141`: pessoas representadas (peso replicado); `peso_replicado_142`: pessoas representadas (peso replicado); `peso_replicado_143`: pessoas representadas (peso replicado); `peso_replicado_144`: pessoas representadas (peso replicado); `peso_replicado_145`: pessoas representadas (peso replicado); `peso_replicado_146`: pessoas representadas (peso replicado); `peso_replicado_147`: pessoas representadas (peso replicado); `peso_replicado_148`: pessoas representadas (peso replicado); `peso_replicado_149`: pessoas representadas (peso replicado); `peso_replicado_150`: pessoas representadas (peso replicado); `peso_replicado_151`: pessoas representadas (peso replicado); `peso_replicado_152`: pessoas representadas (peso replicado); `peso_replicado_153`: pessoas representadas (peso replicado); `peso_replicado_154`: pessoas representadas (peso replicado); `peso_replicado_155`: pessoas representadas (peso replicado); `peso_replicado_156`: pessoas representadas (peso replicado); `peso_replicado_157`: pessoas representadas (peso replicado); `peso_replicado_158`: pessoas representadas (peso replicado); `peso_replicado_159`: pessoas representadas (peso replicado); `peso_replicado_160`: pessoas representadas (peso replicado); `peso_replicado_161`: pessoas representadas (peso replicado); `peso_replicado_162`: pessoas representadas (peso replicado); `peso_replicado_163`: pessoas representadas (peso replicado); `peso_replicado_164`: pessoas representadas (peso replicado); `peso_replicado_165`: pessoas representadas (peso replicado); `peso_replicado_166`: pessoas representadas (peso replicado); `peso_replicado_167`: pessoas representadas (peso replicado); `peso_replicado_168`: pessoas representadas (peso replicado); `peso_replicado_169`: pessoas representadas (peso replicado); `peso_replicado_170`: pessoas representadas (peso replicado); `peso_replicado_171`: pessoas representadas (peso replicado); `peso_replicado_172`: pessoas representadas (peso replicado); `peso_replicado_173`: pessoas representadas (peso replicado); `peso_replicado_174`: pessoas representadas (peso replicado); `peso_replicado_175`: pessoas representadas (peso replicado); `peso_replicado_176`: pessoas representadas (peso replicado); `peso_replicado_177`: pessoas representadas (peso replicado); `peso_replicado_178`: pessoas representadas (peso replicado); `peso_replicado_179`: pessoas representadas (peso replicado); `peso_replicado_180`: pessoas representadas (peso replicado); `peso_replicado_181`: pessoas representadas (peso replicado); `peso_replicado_182`: pessoas representadas (peso replicado); `peso_replicado_183`: pessoas representadas (peso replicado); `peso_replicado_184`: pessoas representadas (peso replicado); `peso_replicado_185`: pessoas representadas (peso replicado); `peso_replicado_186`: pessoas representadas (peso replicado); `peso_replicado_187`: pessoas representadas (peso replicado); `peso_replicado_188`: pessoas representadas (peso replicado); `peso_replicado_189`: pessoas representadas (peso replicado); `peso_replicado_190`: pessoas representadas (peso replicado); `peso_replicado_191`: pessoas representadas (peso replicado); `peso_replicado_192`: pessoas representadas (peso replicado); `peso_replicado_193`: pessoas representadas (peso replicado); `peso_replicado_194`: pessoas representadas (peso replicado); `peso_replicado_195`: pessoas representadas (peso replicado); `peso_replicado_196`: pessoas representadas (peso replicado); `peso_replicado_197`: pessoas representadas (peso replicado); `peso_replicado_198`: pessoas representadas (peso replicado); `peso_replicado_199`: pessoas representadas (peso replicado); `peso_replicado_200`: pessoas representadas (peso replicado) |
| Dados pessoais | `codigo_upa` (quase-identificador: unidade primária de amostragem); `numero_selecao_domicilio` (quase-identificador: número do domicílio na UPA) |
| Eras | 2012-01: 200 pesos replicados com 6 dígitos e 8 casas decimais, da ponderação vigente até 15/08/2025 (a atual, em pnadc-trimestral-pesos, vem da projeção do Censo 2022) |
| Revisado em | 2026-12-25 |
| Versão do fetcher | 0.1.0 |

## Origem e coleta

- **Origem e bruto:** o acervo [`pnadc-trimestral-v1`](pnadc-trimestral-v1.md) (`pnadc-trimestral-v1/pnadc-trimestral-v1_<AAAA>-T<n>@<AAAAMMDD>.zip`), que não é coletado: o IBGE não serve mais estas versões. O leiaute é o do `input` oficial em `_documentacao/pnadc-trimestral/`.
- **Frescor:** não há; o acervo é fechado. Se houver mais de uma versão do trimestre, vale a de carimbo mais novo.

## Conteúdo

- Uma linha por pessoa e trimestre, na ordem do arquivo de origem. A chave `(codigo_upa, numero_selecao_domicilio, painel, numero_ordem_pessoa)` é única no trimestre e liga cada linha à de `pnadc-trimestral-v1-ponderacao` e à de `pnadc-trimestral` / `pnadc-trimestral-pesos` no mesmo `ano` e `trimestre`.
- Os pesos replicados são `float64`, com ponto decimal explícito na fonte (`000319.51681682`). Nenhum é nulo.

## Variáveis

As descrições vêm do dicionário oficial, e "atual" nelas é o período do dicionário (a série em curso), não o fim do acervo (2023-T3).

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `codigo_upa` | `upa` | texto | Unidade Primária de Amostragem (UPA). Período: 1º tri/2012 - atual. Categorias: UF (2) + Número Sequencial (6) + DV (1). | — | — |
| `numero_selecao_domicilio` | `v1008` | texto | Número de seleção do domicílio. Período: 1º tri/2012 - atual. Categorias: 01 a 14 = Número do domicílio. | — | — |
| `painel` | `v1014` | texto | Painel. Período: 1º tri/2012 - atual. Categorias: 01 a 99 = Grupo de amostra. | — | — |
| `numero_ordem_pessoa` | `v2003` | texto | Número de ordem. Quesito 3. Período: 1º tri/2012 - atual. Categorias: 01 a 30 = . | — | — |
| `peso_replicado_001` | `v1028001` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_002` | `v1028002` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_003` | `v1028003` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_004` | `v1028004` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_005` | `v1028005` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_006` | `v1028006` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_007` | `v1028007` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_008` | `v1028008` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_009` | `v1028009` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_010` | `v1028010` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_011` | `v1028011` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_012` | `v1028012` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_013` | `v1028013` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_014` | `v1028014` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_015` | `v1028015` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_016` | `v1028016` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_017` | `v1028017` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_018` | `v1028018` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_019` | `v1028019` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_020` | `v1028020` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_021` | `v1028021` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_022` | `v1028022` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_023` | `v1028023` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_024` | `v1028024` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_025` | `v1028025` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_026` | `v1028026` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_027` | `v1028027` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_028` | `v1028028` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_029` | `v1028029` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_030` | `v1028030` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_031` | `v1028031` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_032` | `v1028032` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_033` | `v1028033` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_034` | `v1028034` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_035` | `v1028035` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_036` | `v1028036` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_037` | `v1028037` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_038` | `v1028038` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_039` | `v1028039` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_040` | `v1028040` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_041` | `v1028041` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_042` | `v1028042` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_043` | `v1028043` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_044` | `v1028044` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_045` | `v1028045` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_046` | `v1028046` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_047` | `v1028047` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_048` | `v1028048` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_049` | `v1028049` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_050` | `v1028050` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_051` | `v1028051` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_052` | `v1028052` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_053` | `v1028053` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_054` | `v1028054` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_055` | `v1028055` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_056` | `v1028056` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_057` | `v1028057` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_058` | `v1028058` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_059` | `v1028059` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_060` | `v1028060` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_061` | `v1028061` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_062` | `v1028062` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_063` | `v1028063` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_064` | `v1028064` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_065` | `v1028065` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_066` | `v1028066` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_067` | `v1028067` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_068` | `v1028068` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_069` | `v1028069` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_070` | `v1028070` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_071` | `v1028071` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_072` | `v1028072` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_073` | `v1028073` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_074` | `v1028074` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_075` | `v1028075` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_076` | `v1028076` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_077` | `v1028077` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_078` | `v1028078` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_079` | `v1028079` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_080` | `v1028080` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_081` | `v1028081` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_082` | `v1028082` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_083` | `v1028083` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_084` | `v1028084` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_085` | `v1028085` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_086` | `v1028086` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_087` | `v1028087` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_088` | `v1028088` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_089` | `v1028089` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_090` | `v1028090` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_091` | `v1028091` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_092` | `v1028092` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_093` | `v1028093` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_094` | `v1028094` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_095` | `v1028095` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_096` | `v1028096` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_097` | `v1028097` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_098` | `v1028098` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_099` | `v1028099` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_100` | `v1028100` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_101` | `v1028101` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_102` | `v1028102` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_103` | `v1028103` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_104` | `v1028104` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_105` | `v1028105` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_106` | `v1028106` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_107` | `v1028107` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_108` | `v1028108` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_109` | `v1028109` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_110` | `v1028110` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_111` | `v1028111` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_112` | `v1028112` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_113` | `v1028113` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_114` | `v1028114` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_115` | `v1028115` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_116` | `v1028116` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_117` | `v1028117` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_118` | `v1028118` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_119` | `v1028119` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_120` | `v1028120` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_121` | `v1028121` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_122` | `v1028122` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_123` | `v1028123` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_124` | `v1028124` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_125` | `v1028125` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_126` | `v1028126` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_127` | `v1028127` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_128` | `v1028128` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_129` | `v1028129` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_130` | `v1028130` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_131` | `v1028131` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_132` | `v1028132` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_133` | `v1028133` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_134` | `v1028134` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_135` | `v1028135` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_136` | `v1028136` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_137` | `v1028137` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_138` | `v1028138` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_139` | `v1028139` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_140` | `v1028140` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_141` | `v1028141` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_142` | `v1028142` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_143` | `v1028143` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_144` | `v1028144` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_145` | `v1028145` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_146` | `v1028146` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_147` | `v1028147` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_148` | `v1028148` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_149` | `v1028149` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_150` | `v1028150` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_151` | `v1028151` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_152` | `v1028152` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_153` | `v1028153` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_154` | `v1028154` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_155` | `v1028155` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_156` | `v1028156` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_157` | `v1028157` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_158` | `v1028158` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_159` | `v1028159` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_160` | `v1028160` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_161` | `v1028161` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_162` | `v1028162` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_163` | `v1028163` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_164` | `v1028164` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_165` | `v1028165` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_166` | `v1028166` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_167` | `v1028167` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_168` | `v1028168` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_169` | `v1028169` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_170` | `v1028170` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_171` | `v1028171` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_172` | `v1028172` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_173` | `v1028173` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_174` | `v1028174` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_175` | `v1028175` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_176` | `v1028176` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_177` | `v1028177` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_178` | `v1028178` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_179` | `v1028179` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_180` | `v1028180` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_181` | `v1028181` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_182` | `v1028182` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_183` | `v1028183` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_184` | `v1028184` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_185` | `v1028185` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_186` | `v1028186` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_187` | `v1028187` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_188` | `v1028188` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_189` | `v1028189` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_190` | `v1028190` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_191` | `v1028191` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_192` | `v1028192` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_193` | `v1028193` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_194` | `v1028194` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_195` | `v1028195` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_196` | `v1028196` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_197` | `v1028197` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_198` | `v1028198` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_199` | `v1028199` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |
| `peso_replicado_200` | `v1028200` | número | Peso replicado do domicílio e das pessoas. Período: 1º tri/2012 - atual. Categorias: 6 dígitos e 8 casas decimais = Peso trimestral com correção de não entrevista com calibração pela projeção de população. | — | — |

## No lake

- Dataset `ibge-microdados/pnadc-trimestral-v1-pesos`, particionado por `ano` e `trimestre` (`T1` a `T4`), vindos do nome do arquivo bruto; um Parquet por trimestre vigente (o acervo tem 47, de 2012-T1 a 2023-T3), de cerca de 250 MB: os pesos são números de 14 dígitos que não comprimem.
- O contrato é `contratos/pnadc-trimestral-v1-pesos.columns.toml`, derivado do de `pnadc-trimestral-pesos` (mesmas colunas e tipos). Os pesos são lidos como texto e tipados pelo contrato.

## Cuidados de uso

- **Não é a série atual.** Estes pesos são os de antes de 15/08/2025; para estimativas novas use `pnadc-trimestral-pesos`. Não combine pesos replicados de uma ponderação com o `peso_com_calibracao` da outra: replicados e `peso_com_calibracao` mudam juntos.
- **Memória.** Um trimestre tem 480 a 570 mil linhas e 200 colunas de `float64`. Leia só as colunas de que precisa e um trimestre por vez.

## Exemplos

```python
import polars as pl

base = "lake/ibge-microdados"
chave = ["codigo_upa", "numero_selecao_domicilio", "painel", "numero_ordem_pessoa"]
antes = pl.read_parquet(
    f"{base}/pnadc-trimestral-v1-pesos/ano=2023/trimestre=T3/*.parquet",
    columns=[*chave, "peso_replicado_001"],
)
depois = pl.read_parquet(
    f"{base}/pnadc-trimestral-pesos/ano=2023/trimestre=T3/*.parquet",
    columns=[*chave, "peso_replicado_001"],
)
junto = antes.join(depois, on=chave, suffix="_depois")
```

## Referências

- Página oficial dos downloads: https://www.ibge.gov.br/estatisticas/downloads-estatisticas.html
- Dicionário (Parte "Pesos Replicados"): `Dicionario_e_input_<AAAAMMDD>.zip`, na pasta `Documentacao`.
- O acervo: [`pnadc-trimestral-v1`](pnadc-trimestral-v1.md).
