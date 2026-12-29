# Truta-do-lago — avaliação exploratória para PCA e biplot

12/10/2026. Fonte: `C:/Users/evaldoms/Downloads/The Full Dataset.xlsx`, aba `FAS as percentage`, A1:AL237. Foram separados os peixes iniciais e as amostras de dietas. Nenhuma observação pós-tratamento foi excluída da análise principal.

## Procedimento

PCA calculada separadamente nas semanas 4, 8 e 12, com os mesmos 27 ácidos graxos em porcentagem, médias aritméticas dos peixes de cada aquário e padronização de cada ácido por seu desvio-padrão entre aquários. Cada análise tem 21 linhas (7 dietas × 3 aquários). A matriz foi decomposta por SVD, equivalente à PCA da matriz de correlações.

Os grupos foram usados para colorir os pontos e descrever a separação, não para calcular os componentes. A comparação entre ocasiões é exploratória. A escolha posterior de uma ocasião para ilustração didática não deve ser apresentada como decisão anterior à análise.

| Semana | Peixes | Aquários | PC1 | PC2 | PC1 + PC2 | Silhueta no plano dos escores PC1/PC2 |
|---|---:|---:|---:|---:|---:|---:|
| 4 | 63 | 21 | 37,21% | 25,29% | 62,50% | 0,174 |
| 8 | 62 | 21 | 49,09% | 21,29% | 70,38% | 0,419 |
| 12 | 60 | 21 | 46,53% | 21,74% | 68,27% | 0,576 |

A silhueta compara proximidade dentro da dieta com a dieta vizinha nos escores originais. É uma descrição complementar, sem teste de significância ou limiar de aprovação. No espaço completo dos 27 ácidos padronizados, as silhuetas são 0,097, 0,180 e 0,372, respectivamente. A separação projetada no plano não representa igualmente todos os 27 ácidos.

## Leitura dos resultados

A semana 12 oferece a melhor separação visual das dietas. Os aquários alimentados somente com quironomídeos, dáfnias ou camarões ocupam regiões distintas. As misturas se distribuem entre essas regiões, em posições biologicamente interpretáveis. B:S e B:S:D estão entre os grupos próximos; não se deve afirmar separação perfeita ou discriminação validada dos sete tratamentos. Um dos aquários da dieta de camarões difere mais dos outros dois, especialmente no segundo componente.

A semana 8 representa ligeiramente mais variância no plano, mas apresenta proximidade/sobreposição maior entre alguns grupos, especialmente B e B:S. A semana 4 tem a separação menos clara. Variância explicada alta, isoladamente, não mede separação entre dietas.

O plano da semana 12 representa muito bem vários ácidos de interesse nutricional: as correlações ao quadrado somadas nos dois eixos são 0,972 para EPA, 0,964 para DPA n-3 e 0,929 para DHA. Portanto, há variáveis relevantes com setas bem representadas. As tabelas `variaveis_semana*.csv` documentam todos os 27 ácidos.

## Biplot

`biplot_semana12.png` e `.pdf` mostram todas as 21 UEs e oito setas escolhidas pela qualidade de representação no plano, somente para legibilidade. A PCA continua usando os 27 ácidos. Não há elipses de confiança com apenas três UEs por dieta.

Nos biplots, os escores foram divididos pelo desvio-padrão de cada componente e as setas representam correlações com os PCs multiplicadas por 1,7. Essa escala foi declarada nas figuras. Distâncias no desenho usam os escores assim reescalados; a silhueta acima foi calculada nos escores originais, antes dessa reescala. Os sinais dos componentes são arbitrários e foram orientados de forma determinística pelo maior carregamento.

Os biplots de ocasiões diferentes resultam de PCAs separadas. A inversão aparente do lado de um grupo entre semanas não é trajetória biológica num sistema comum de eixos.

## Sensibilidade ao valor extremo

Foi repetida a análise da semana 12, somente para conferência, sem a amostra TL10884v (C20:3n-3 = 4,9005%). Permaneceram os 21 aquários; a média do aquário 39 foi recalculada com seus demais peixes. PC1/PC2 mudaram de 46,53/21,74% para 49,07/21,10%. A correlação entre as configurações bidimensionais, após alinhamento ortogonal de Procrustes, foi 0,99885. Esse diagnóstico mostra pouca alteração global da ordenação; não valida o valor extremo nem constitui estabilidade por reamostragem. Nenhuma exclusão foi incorporada à base principal.

## Parecer

Bom candidato para um biplot didático de nutrição com a amostragem final (semana 12). Há separação visual útil e ácidos nutricionalmente relevantes bem representados. Há somente três UEs por grupo e 21 no total, menos que a preferência anterior de 30; a estrutura não sustenta promessa de cargas estáveis ou classificação futura. A sobrevivência baixa/desigual permanece uma limitação biológica. As porcentagens têm estrutura composicional: uma PCA padronizada é uma exploração convencional, e uma análise científica definitiva deve considerar a interpretação relativa, zeros e eventual abordagem por log-razões.

Fonte preservada. Saídas e CSVs pertencem somente à avaliação exploratória; nenhum conjunto foi inserido no EAPADados.
