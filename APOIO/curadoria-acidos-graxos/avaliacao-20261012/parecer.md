# Avaliação dos três conjuntos de ácidos graxos

12/10/2026. Inspeção dos arquivos fornecidos pelo autor, preservando os originais. A avaliação verifica a matriz publicada, sua coerência numérica e o delineamento documentado. Não valida a identificação dos picos cromatográficos nem equivale à reprodução do ensaio de laboratório. Nenhum conjunto foi incluído no pacote ou substituiu outro.

## Parecer comparativo

| Conjunto | Matriz de ácidos graxos | Replicação | Parecer |
|---|---|---|---|
| Happel et al., truta-do-lago | 236 amostras: 21 de dietas, 30 iniciais, 185 peixes tratados; 27 ácidos | 7 dietas × 3 aquários = 21 UEs, avaliadas em três tempos | Melhor candidato; base documentada e coerente. Ressalvas de sobrevivência, subamostragem e valor extremo. |
| Hardison et al., Girella nigricans | 54 peixes × 33 ácidos; 3 dietas × 2 momentos, 9 peixes por combinação | Peixes dentro de tanques/repetições; vínculo com repetição recuperável de maneira provisória | Segundo candidato; dados completos, contexto fisiológico mais complexo e identidade das UEs a confirmar. |
| Aryani et al., Pangasius | Temperaturas: 12 observações × 18 ácidos. Tamanhos: 9 × 20 | Não está esclarecido se as triplicatas são UEs independentes | Não priorizar: poucas observações e divergências com o artigo. |

Nenhum dos três demonstrou pelo menos 30 UEs independentes. Isso não impede uma PCA exploratória, mas impede anunciar o número de peixes ou de datas como número de réplicas do tratamento.

## 1. Happel et al. — truta-do-lago

Fonte: `C:/Users/evaldoms/Downloads/The Full Dataset.xlsx`. Abas `MetaData` (A1:C5), `Survival Data` (A1:K45), `FAS as mg` (A1:AN237) e `FAS as percentage` (A1:AL237). Registro: https://data.mendeley.com/datasets/n6nmfpkpc5/2 . Licença do depósito: CC BY 4.0.

### Pontos favoráveis

- Os métodos informam sorteio das sete dietas entre 21 aquários, com três aquários por dieta. Há identificação do aquário em todas as 185 observações pós-tratamento.
- As 236 linhas se dividem em 21 análises de dietas, 30 peixes iniciais e 185 peixes após o início do experimento: 63 na semana 4, 62 na semana 8 e 60 na semana 12. São conjuntos com funções diferentes; não representam 236 réplicas experimentais.
- Os 27 ácidos graxos não têm células faltantes, valores negativos, colunas constantes ou perfis exatamente duplicados entre os peixes. Os identificadores `Sample Name` são únicos no arquivo inteiro.
- As porcentagens somam 100 por amostra, com desvio máximo de 1,14 × 10⁻¹³, compatível com precisão computacional. A conversão massa → porcentagem confere com erro máximo de 2,14 × 10⁻¹⁴ pontos percentuais. O conteúdo lipídico também confere com massa lipídica/massa da amostra.
- Ausência de aquário e abreviação de dieta nos 30 peixes iniciais é coerente com amostragem anterior aos tratamentos. Os campos não aplicáveis às dietas não devem ser tratados como falhas analíticas.

### Ressalvas

- A UE da dieta é o aquário. Há 21 UEs por ocasião, e não 63 UEs na semana 4. Os mesmos aquários aparecem nos três tempos: 63 combinações aquário–tempo continuam sendo observações repetidas de 21 UEs.
- As subamostras por aquário variam de 1 a 5 peixes. Isso está registrado na aba de sobrevivência e confere com a matriz. Uma média por aquário evita dar maior peso aos aquários com mais peixes coletados.
- A sobrevivência é baixa e desigual: os valores calculados pelos autores para a semana 12 variam de 1,69% a 52,54%. Os perfis finais descrevem sobreviventes. Essa seleção biológica limita interpretações causais simplificadas e a generalização nutricional.
- Em `TL10884v`, aquário 39, semana 12, C20:3n-3 = 4,9005%. A mediana entre os 185 peixes tratados é 0,07275%; o segundo maior valor é 0,35134%. É um sinal de conferência com os autores/cromatograma, não prova de erro e não autoriza exclusão automática. Não confundir os sufixos das amostras com novas réplicas analíticas sem documentação.
- A coluna `Fish/Vial` vale 1 para todos os peixes tratados; não é identificador individual. Usar `Sample Name`.
- A aba de massas representa quantidades na amostra analisada. Para comparar concentrações, explicitar a normalização pela massa do tecido; não interpretar automaticamente mg por amostra como mg/g.
- Há 66 zeros entre os 215 perfis de peixes (incluindo os iniciais). Verificar seu significado antes de transformação logarítmica.

### Adequação à PCA

É o melhor candidato dos três para nutrição e ensino. Para um exemplo simples de comparação entre dietas, usar um tempo definido previamente e médias por aquário: 21 linhas, sete grupos e 27 variáveis disponíveis. A PCA é calculável com mais variáveis que linhas, mas o posto máximo após centralização é 20; a estabilidade das cargas requer prudência. Seleção de ácidos deve ter justificativa biológica, sem escolher apenas os que separam os grupos.

Uma PCA por peixe também é possível como descrição da variação individual, mantendo aquário e tempo identificados. Ela não transforma 185 peixes em 185 réplicas independentes da dieta. Para trajetórias, preservar a dependência entre ocasiões.

Uma checagem exploratória com os 27 ácidos, porcentagens e padronização por desvio-padrão deu PC1/PC2 de 37,21/25,29%, 49,09/21,29% e 46,53/21,74% nas médias por aquário das semanas 4, 8 e 12. Retirar provisoriamente apenas o valor sinalizado pela retirada de sua amostra mudou a semana 12 para 49,07/21,10%. Isso foi somente uma verificação de sensibilidade; não foi criada uma base corrigida nem adotada uma exclusão.

## 2. Hardison et al. — Girella nigricans

Fonte: `doi_10_25349_D9Q905__v20241004.zip`, extraído nesta pasta em `hardison/`. Arquivo focal: `Hardison2022_ventricle_FattyAcid.csv`. Dados: https://datadryad.org/dataset/doi:10.25349/D9Q905 . Artigo: https://doi.org/10.1098/rspb.2022.2505 .

### Pontos favoráveis

- Matriz organizada, com 54 identificadores locais únicos e 33 ácidos graxos, medidos em pmol/mg de tecido ventricular. São nove peixes por combinação de dieta (carnívora, herbívora, onívora) e ocasião (dias 0 e 14).
- Nenhum faltante, negativo, perfil duplicado ou variável constante na matriz dos ácidos. As 53 colunas totais incluem metadados, somas, índices e variáveis cardíacas, não 53 ácidos graxos.
- A soma dos ácidos confere com `total_fa` até diferenças de arredondamento de no máximo 0,4 pmol/mg, em totais entre 17.162,1 e 49.497,7. A soma dos saturados confere com SFA; a razão ômega-3/ômega-6 também confere.
- Faltantes aparecem em `fhmax_20` e `fhmax_12`, não nos ácidos. Não excluir perfis completos por causa de campos cardíacos indisponíveis ou não aplicáveis.
- O artigo informa que valores não detectados foram registrados como zero. Há 33 zeros: 31 em C26:0 e dois em C24:0.

### Ressalvas

- Falta `replicate_number` na tabela dos ácidos. O artigo descreve cinco execuções do experimento, com peixes mantidos em tanques coletivos; não se deve tratar os 54 peixes como 54 UEs da dieta.
- Todos os 54 registros tiveram correspondência única na tabela `Hardison2022_ABT_data.csv` usando simultaneamente dieta, ocasião, `peak_fhmax`, `t_peak` e `t_arr`, com tolerância de 0,011 nas medidas. Isso permite propor um vínculo com a repetição, a confirmar pelos autores. Não é uma chave formal fornecida no depósito.
- **Não juntar as tabelas por `row_id`**: o README informa que o identificador é local a cada matriz. Somente um dos 54 pares encontrados por medidas possui o mesmo `row_id` nas duas tabelas.
- O vínculo provisório cobre cinco repetições no dia 0 e quatro no dia 14; a distribuição dos nove peixes por repetição é desigual, e a dieta herbívora no dia 14 não tem peixe da repetição 1. A quinta execução terminou antes do dia 14, conforme o artigo. Confirmar tanque por dieta/repetição antes de construir uma base de médias de UEs.
- Temperatura e ocasião coincidem perfeitamente: dia 0 = 12 °C; dia 14 = 20 °C. Os dados não permitem atribuir separadamente a mudança à temperatura ou ao tempo de exposição à dieta.
- C26:0 não foi detectado em 31/54 amostras. Sua padronização pode dar destaque desproporcional à detecção de um ácido raro. Documentar critérios de inclusão de variáveis.
- SFA, MUFA, PUFA, HUFA, ômegas, total e índices derivam dos ácidos. Não incluí-los todos junto com os componentes na mesma PCA para evitar representar repetidamente a mesma informação.

### Adequação à PCA

Boa base para exploração de perfis e fisiologia, com matriz analítica completa. É menos simples que a de trutas para um primeiro exemplo de nutrição: combina dieta, aclimatação, ocasião e agrupamento experimental. Pode usar perfis individuais em PCA descritiva, mas a comparação de tratamentos precisa preservar a estrutura das UEs. Com os arquivos atuais, não comprova 30 UEs independentes.

## 3. Aryani et al. — óleo de Pangasius

Fonte: `24037500.zip`, extraído em `aryani/`. Dados: https://doi.org/10.6084/m9.figshare.24037500 . Artigo: https://f1000research.com/articles/12-1255/v2 . Licença declarada: CC BY 4.0.

- Há cinco planilhas: três de biometria, uma de ácidos por tamanho de peixe e uma de ácidos por temperatura. As linhas de biometria não são novos perfis de ácidos graxos.
- `Table 4...xlsx`, Sheet1 B5:V14: nove observações e 20 ácidos, três classes de tamanho, três valores por classe. São grupos observacionais por tamanho; não satisfazem sozinhos o critério de grupos definidos por intervenção.
- `Table 5...xlsx`, Sheet1 B5:T17: 12 observações e 18 ácidos, quatro temperaturas (45, 60, 75 e 90 °C), três valores por temperatura. Esta parte tem intervenção experimental, mas não identifica lotes, amostras ou extrações independentes. A natureza da triplicata permanece incerta.
- Nenhuma célula numérica faltante, negativa, constante ou perfil exatamente duplicado nessas duas matrizes. Os rótulos dos grupos aparecem apenas na primeira linha de cada triplicata; exigem preenchimento dos identificadores numa cópia preparada.
- As somas dos ácidos variam de 78,96 a 88,24% na matriz de tamanhos e de 78,73 a 83,32% na matriz de temperaturas. A soma inferior a 100 não prova erro, porque o artigo expressa os resultados em massa/massa de óleo, mas exige esclarecer a fração não representada antes de chamar a matriz de perfil relativo completo ou renormalizá-la.
- Há divergências concretas com a Tabela 2 do artigo: C11:0 do grupo B tem valores 1,96; 1,94; 1,92, média 1,94%, enquanto o artigo apresenta 1,96%. C18:3n6 do grupo A tem 1,10; 1,01; 1,12, média 1,0767%, enquanto o artigo apresenta 0,10%. São problemas de reconciliação, sem base para decidir qual fonte é correta.
- A nomenclatura `C18:2n9t`, apresentada no artigo como linolelaídico, requer esclarecimento químico. As identificações e os teores elevados de ácidos trans também merecem confirmação dos métodos/picos pelos autores. Não corrigir nomes ou concentrações por suposição.

Parecer: não priorizar para inclusão ou exemplo principal. Uma PCA pode ser calculada, mas poucas observações, replicação incerta e divergências de publicação limitam sua interpretação e seu valor como referência nutricional.

## Encaminhamento

Priorizar Happel, com aquário explícito e escolha prévia de ocasião. Manter Hardison como segunda opção e pedir a chave formal peixe–repetição–tanque. Manter Aryani em reserva até esclarecer triplicatas e divergências. Continuar a busca se pelo menos 30 UEs independentes for um requisito indispensável. A lembrança de Abou et al. (2013), tilápia com Azolla, permanece no registro de curadoria para solicitar a matriz por tanque/viveiro aos autores.
