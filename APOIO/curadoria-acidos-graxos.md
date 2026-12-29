# Curadoria de ácidos graxos — decisões e pendências

Atualizado em 12/10/2026, por solicitação do autor.

## Critérios atuais de busca

1. Primeiro, localizar dados completos de ácidos graxos disponíveis para download, com valores por amostra/repetição e metadados que permitam identificar as unidades experimentais. Médias e desvios-padrão por tratamento não substituem a matriz original.
2. Os grupos devem ter sido definidos por experimento. Não basta comparar grupos observacionais, como espécies, regiões ou animais selvagens versus cultivados.
3. Depois avaliar o contexto: aquicultura, tecnologia do pescado, pesca ou outras áreas de recursos pesqueiros. Não restringir a busca inicialmente a dietas de aquicultura.
4. Conferir delineamento, UEs verdadeiras, subamostras, número de grupos, número de variáveis, unidades, faltantes e licença. Priorizar bases com mais UEs; a preferência anterior era pelo menos 30 linhas independentes. Quantidade de linhas não equivale a quantidade de UEs.
5. A busca começou com publicações dos últimos 15 anos e preferência por estudos que fizeram PCA. A orientação mais recente prioriza disponibilidade dos dados e grupos experimentais; registrar ano e análises, sem descartar uma base apenas porque os autores não fizeram PCA.
6. A seleção de candidatos não autoriza inclusão ou substituição automática no EAPADados, no livro ou na CatalyseR.

## Lembrança solicitada: pedir dados aos autores

**Tilápia com Azolla — Abou et al., 2013.**

Referência: Abou, Y.; Aina, M. P.; Fiogbé, E. D.; Micha, J.-C. Growth and fatty acid composition of Nile tilapia Oreochromis niloticus L. fed Azolla-diets, in tanks and in earthen ponds: A comparative study. Natural Science, 5(1), 77–83, 2013.

- DOI: https://doi.org/10.4236/ns.2013.51013
- Texto: https://file.scirp.org/Html/13-8301833_27669.htm
- Delineamento publicado: seis dietas (0–50% de Azolla), três UEs por dieta em cada um de dois sistemas; 18 tanques e 18 viveiros, total de 36 UEs. Sistema deve permanecer identificado na base.
- Ácidos graxos corporais e PCA publicados. Seis peixes de cada UE foram amostrados e homogeneizados.
- Contato publicado do autor correspondente, Youssouf Abou: y_abou@yahoo.com. Atualidade do endereço não confirmada.
- Solicitar a matriz completa de ácidos graxos por tanque/viveiro, identificação da UE, dieta, sistema, unidades, explicação do preparo e autorização para reutilização e distribuição didática no EAPADados/livro/planilha.
- Situação: não foi localizada matriz bruta pública. Nenhum contato enviado. Solicitação futura a ser feita pelo autor ou mediante sua autorização explícita.

## Candidato com depósito público a conferir

Happel, A.; Pike, J.; Rinchard, J.; Czesny, S. Testing Fatty Acid Based Diet Estimation Models using Diets Composed of Natural Prey Items. Mendeley Data, versão 2, 2021.

- Registro: https://data.mendeley.com/datasets/n6nmfpkpc5/2
- DOI: https://doi.org/10.17632/n6nmfpkpc5.2
- Registro descreve sete dietas experimentais fornecidas a juvenis de truta-do-lago, com misturas de larvas de quironomídeos, dáfnias e camarões.
- Planilha declarada: metadados e métodos, sobrevivência, ácidos graxos em massa e proporção; amostragens nas semanas 4, 8 e 12. Licença CC BY 4.0.
- Ainda conferir arquivo, identificação dos tanques, replicação real e completude. Tempos de coleta não devem ser contados como novas UEs. O depósito declara nMDS e LDA; não foi confirmada PCA.

### Verificação de acesso em 12/10/2026

- A página carregada no navegador mostrou `The Full Dataset.xlsx` (246 KB) e o link público https://data.mendeley.com/public-files/datasets/n6nmfpkpc5/files/1846eec3-d80f-4d33-b200-0e8a9d4f1bb5/file_downloaded . A transferência não foi concluída nesta sessão (HTTP 403 pelo cliente HTTP; tempo esgotado pelo navegador). Não declarar que a matriz foi inspecionada.

## Outros depósitos encontrados na busca ampliada

### Hardison, Schwieterman e Eliason, 2023 — Girella nigricans

- Artigo: https://doi.org/10.1098/rspb.2022.2505 . Dados: https://datadryad.org/dataset/doi:10.25349/D9Q905 .
- O README público descreve `Hardison2022_ventricle_FattyAcid.csv`, com 54 registros e 53 variáveis (incluindo ácidos graxos, somas, índices, metadados e desempenho cardíaco).
- Três dietas experimentais: herbívora, carnívora e onívora; ácidos graxos ventriculares em dois momentos de aclimatação térmica. O experimento geral foi repetido cinco vezes; isso não demonstra 54 UEs independentes.
- Conferir vínculo peixe–tanque–repetição. O dicionário da matriz de ácidos graxos não lista a coluna de repetição, embora outras tabelas a tenham. Download direto retornou HTTP 403 nesta sessão. Ainda não inspecionado localmente.

### Aryani et al., 2023 — temperaturas de aquecimento de óleo de Pangasius

- Artigo: https://f1000research.com/articles/12-1255/v2 . Dados: https://doi.org/10.6084/m9.figshare.24037500 . Licença declarada CC BY 4.0.
- Duas planilhas foram efetivamente baixadas e lidas em `APOIO/curadoria-acidos-graxos/fontes/`: `aryani2023_temperatura.xlsx` e `aryani2023_grupos.xlsx`.
- Temperatura: Sheet1, B5:T17; cabeçalho na linha 5 e 12 observações, quatro temperaturas (45, 60, 75 e 90 °C), três valores por temperatura e 18 colunas de ácidos graxos. Grupos/tamanhos: Sheet1, B5:V14; nove observações, três tamanhos e 20 ácidos graxos.
- A parte de aquecimento tem grupos definidos por intervenção; tamanho de peixe é classificação observacional. Não juntar as duas matrizes para aumentar n.
- A publicação e a planilha não esclarecem suficientemente se os três valores de cada temperatura são extrações independentes ou repetições analíticas. Não considerar 12 UEs confirmadas. Base pequena para a preferência atual, com nomenclatura química a auditar; manter como reserva, sem inclusão.

Nenhum destes novos candidatos foi aprovado para inclusão. Disponibilidade declarada, download concluído e replicação experimental confirmada são verificações distintas.

## Atualização: arquivos fornecidos e avaliados em 12/10/2026

O autor forneceu os dois ZIPs e `The Full Dataset.xlsx`; a avaliação local substitui as pendências de download acima. Parecer detalhado: [avaliacao-20261012/parecer.md](curadoria-acidos-graxos/avaliacao-20261012/parecer.md).

- Happel: melhor candidato; 27 ácidos completos, 185 peixes tratados, 30 iniciais e 21 amostras de dietas. São 21 aquários/UEs (7 × 3), repetidos nas semanas 4, 8 e 12. Baixa sobrevivência e um C20:3n-3 extremo em TL10884v exigem cautela. Porcentagens conferem com as massas.
- Hardison: 54 peixes × 33 ácidos completos. Falta chave formal de UE na matriz. Correspondência única por cinco campos com ABT sugere a repetição de todos os 54 registros; confirmar com autores. `row_id` não é chave compartilhada. Temperatura e ocasião confundidas.
- Aryani: matrizes pequenas (12 × 18 e 9 × 20), replicação incerta e divergências entre médias dos dados e artigo. Não priorizar.
- Nenhum demonstrou 30 UEs independentes; não houve inclusão ou substituição no ecossistema.

## Escolha do autor e avaliação exploratória de PCA

O autor escolheu prosseguir com Happel (truta-do-lago) e pediu avaliar separação de grupos e biplot. Resultado em [parecer-pca.md](curadoria-acidos-graxos/avaliacao-20261012/pca-truta/parecer-pca.md): PCAs separadas por semana, com 21 médias de aquários e 27 ácidos padronizados. Semana 12 tem a separação visual mais clara (PC1 + PC2 = 68,27%); semana 8 explica 70,38%, com mais proximidade entre grupos. O valor extremo TL10884v foi mantido; checagem sem ele pouco alterou a disposição global. Bom candidato didático, com três UEs por grupo, limitações de sobrevivência e natureza composicional. A escolha está registrada, mas não houve inclusão técnica no pacote.

## Inclusão autorizada e aplicada em 12/10/2026

Após avaliar o biplot, o autor autorizou explicitamente a substituição e aprovou a figura como referência visual. Objeto `truta_acidos_graxos` incluído no EAPADados (0.1.15) e na ClaRa (0.16.0), substituindo os objetos de cabritos. D18/L007 preservados; 21 aquários, sete dietas, semana 12, 27 ácidos e quatro metadados (31 colunas). O catálogo mantinha 60 entradas ao aplicar esta substituição. Originais de cabritos conservados como histórico, sem objeto ativo; original de trutas preservado com SHA256 e preparo em R.

Pendência expressa do autor para quando for desenvolvida a análise: **produzir em R um biplot semelhante ao aprovado**, sem alterar o conjunto para melhorar a separação. Referência e parâmetros em `ClaRa-dados/data-raw/D18_truta_dietas/FICHA.md` e na pasta da avaliação PCA. A inclusão já confirmou com `prcomp()` os mesmos 46,5339677% e 21,7363185%. O desenho definitivo em R permanece para esse trabalho futuro.
