# EAPA — Ecossistema de Estatística Aplicada à Pesca e Aquicultura

## Nome novo da IDE: Trilha (decisão de 8/10/2026)

A **CatalyseR passa a se chamar Trilha**, e o pacote R, **`trilha`**: uma
trilha de análise, da pergunta ao relatório, com jeito de estúdio de
pesquisa, análise e escrita, sem "Studio" no nome. Na prosa e na interface,
"Trilha"; no código, `trilha`. Não usar "TrilhaR", "Trilha do R" nem "Trilha
Studio". Plano em `TRILHA/docs/PLANO_TRILHA.md`. "CatalyseR" e `catalyser`
neste arquivo valem como o nome antigo da mesma ferramenta.

**A IDE se desenvolve só na Trilha (desde 9/10/2026):**

| Pasta local | GitHub | Pacote | Situação |
|---|---|---|---|
| `TRILHA/` | `cluberufpa/trilha` (público) | `trilha` (1.0.x) | ativa: é aqui que se trabalha, e é daqui que os alunos instalam |
| `CATALYSER/` | `astuciasnor/catalyser` (arquivado) | `catalyser` 0.1.34 | **encerrada**: não recebe mais mudanças |

- Mudança nova nasce na `TRILHA/` (branch `main`) e vai para `cluberufpa/trilha`.
  Abra as sessões do Claude na pasta `TRILHA/`.
- A CatalyseR terminou na 0.1.34 (marca `v0.1.34-final`). O repositório está
  arquivado no GitHub, só para leitura; não copiar mudanças para ela.
- Mudança na ClaRa: no repositório `ClaRa/` (`cluberufpa/ClaRa`) e copiada
  para `TRILHA/inst/app/templates/clara/`.
- Sessão da fila da V1 (`TRILHA/docs/PLANO_V1.md`): antes de qualquer outra coisa, a
  sessão renomeia a si mesma para "Sessão N: Título" (`set_session_title`, `"self"`), e
  todo prompt de sessão começa com esse nome e essa ordem.
- Instalar a Trilha: `source("https://raw.githubusercontent.com/cluberufpa/trilha/main/instalar_trilha.R")`,
  abrir com `trilha::run_app()`.
- O EAPADados continua em `astuciasnor/EAPADados`.

Repositório-mãe (em `D:\Claude\EAPA-Ecossistema`) de **quatro subprojetos** que evoluíram
separadamente e estão sendo **entrosados**. A espinha do ecossistema é a IDE
**CatalyseR**. Use este arquivo como contexto permanente ao trabalhar em qualquer
um deles.

## Skill dos projetos de análise — convenção atual (19/09/2026)

Para criar, adaptar ou revisar projetos de análise do EAPACadernos, leia
[eapa-projetos-analise](skills/eapa-projetos-analise/SKILL.md).
O caminho atual da coleção é `EAPACadernos/`, no plural; a referência didática
é `EAPACadernos/linear-morfometria-barbo/`. A organização atual usa um
`R/analise.R` como fonte dos cálculos, funções de apresentação e dois QMDs que
executam o mesmo script: HTML completo e Word de artigo. Os relatórios usam
objetos em memória, não as cópias CSV/PNG de `saida/`.

Essa decisão substitui as descrições históricas abaixo de um único QMD,
sincronização de chunks e ausência de `saida/` para os novos projetos desta
família. A skill orienta adaptação por método, didática e validação; fica fora
das pastas dos alunos. Sua criação não migra o exportador nem a pasta ANOVA.

## Rota ClaRa do Projeto R exportado — um só QMD (outubro de 2026)

Na Trilha, a ANOVA de um fator (nos três métodos da tela: clássica com Tukey,
Welch com Games-Howell e automático, que sai escrito como
`variancias_iguais = TRUE` ou `FALSE` conforme o Levene da tela; a ClaRa
nunca escolhe o teste sozinha) e o teste t de duas amostras saem **sempre em
ClaRa**, e o mesmo vale para todas as análises do menu, uma por uma na lista
abaixo. Desde a sessão 21 (28/12/2026, Trilha 0.3.51) os moldes antigos não
existem mais, e o projeto com várias análises também sai em ClaRa. O gráfico de
linhas e os retratos da exploração, que não têm função na ClaRa, saem em R comum
(`modules/exportacao_r_comum.R`). Só os mapas não vão ao Projeto R. A **ClaRa** (`ClaRa/`, repositório próprio) é um dialeto
amigável de R: funções em português, uma por pergunta da pesquisa
(`comparar_medias()`, `grafico_medias()`, `escrever_resultados()`), com o R
comum visível sob demanda (`mostrar_codigo = TRUE`). Nessa rota, o projeto
exportado tem **um só QMD**, por decisão do professor:

- `R/analise.R`, em ClaRa (cerca de 170 linhas), é o **caderno de estudo**:
  receita de preparo, exploração, análise, diagnósticos e textos dinâmicos;
- `relatorios/relatorio.qmd` é o **relatório**, que vira Word, com os
  resultados do artigo ou da tese (tabela da ANOVA, resumo por grupo e figura
  principal). Os chunks repetem as chamadas da ClaRa do script e o documento
  roda sozinho;
- não há caderno HTML: com a ClaRa, ele só repetiria o script, e dois lugares
  para o mesmo resultado confundem alunos e professores;
- a base nasce da planilha numa só cadeia com pipe, até `base`; no lugar da
  fotografia `.rds`, o script traz um **carimbo** (linhas, contagem e média por
  grupo que a tela mostrou) e `stopifnot()` só no número de linhas;
- `dados/` guarda só a planilha, sem subpastas `brutos/` e `processados/`; a
  cópia da base para o Excel é gravada pelo script em `saida/tabelas/base.csv`,
  refeita a cada execução (nunca como abas dentro da planilha bruta);
- a ClaRa é o pacote `clara` (desde 9/10/2026, `cluberufpa/ClaRa`,
  público), que a Trilha declara em `Imports` (`clara (>= 0.14.0)`): o
  `analise.R` e o `relatorio.qmd` carregam `library(clara)`, e o projeto
  precisa só de pacotes do CRAN e da `clara` (instalada do GitHub até entrar
  no CRAN; o README do projeto diz a versão usada na exportação e como
  instalá-la). Desde a Fase 2 (9/10/2026) o projeto **não leva `R/clara/`
  nem `R/funcoes.R`**: em `R/` fica só o `analise.R`. Se a receita de
  preparo usar `moda()` ou `converter_datas()`, a definição delas vai no
  próprio roteiro e no relatório, antes da receita;
- as tabelas do relatório saem de `resultado |> exibir_teste()` e
  `resultado |> exibir_resumo(casas = casas, nota = textos$nota_tabela)`.
  Convenção de nomes: `exibir_*` recebe um resultado pronto e devolve a
  tabela; "mostrar" fica para o código (`mostrar_codigo = TRUE`);
- o teste `TRILHA/inst/app/tests/test_clara_projeto_render.R` gera o projeto
  de cada análise com rota ClaRa, roda o `analise.R` numa sessão limpa e
  renderiza o Word; é o critério que aprova uma análise nessa rota;
- **a chamada que a tela roda é a que o projeto escreve** (10/10/2026): a
  tela da ANOVA de um fator monta `comparar_medias(...)` com
  `exportacao_anova_clara_chamada()`, a mesma função que escreve a chamada
  no `analise.R` e no relatório, avalia o texto com o pacote `clara` e mostra
  as tabelas e figuras da ClaRa. No automático, a tela escolhe pelo Levene e
  a escolha vai escrita em `variancias_iguais`. Com dois grupos, a tela da
  ANOVA faz o teste t, e o projeto sai pela rota ClaRa do teste t;
- **teste t de duas amostras em ClaRa** (10/10/2026, ClaRa 0.11.0): a tela
  do teste t e o molde `TRILHA/inst/app/templates/teste_t_clara/` usam
  `exportacao_teste_t_clara_chamada()`, com a hipótese alternativa escrita
  (`alternativa = "bilateral"`, `"maior"` ou `"menor"`; a unilateral só
  existe com dois grupos). Uma amostra e pareado saem pela rota própria,
  descrita adiante;
- **regressão linear simples em ClaRa** (10/10/2026, ClaRa 0.12.0, Trilha
  0.2.3): com "Linear (reta)" e uma reta só, a tela da regressão e o molde
  `TRILHA/inst/app/templates/regressao_clara/` usam
  `exportacao_regressao_clara_chamada()`, que escreve
  `relacionar_variaveis(resposta, preditor, ..., avaliar_autocorrelacao)`; a
  figura principal é `grafico_reta()`, e o grupo da tela só colore os pontos
  (`colorir_por`). O carimbo da regressão traz as linhas e as médias da
  resposta e do preditor. As retas por grupo têm rota
  própria (item abaixo); potência e Von Bertalanffy têm rota própria, adiante;
- **Retas por grupo em ClaRa** (25/12/2026, ClaRa 0.30.0, Trilha 0.3.37): a mesma
  `relacionar_variaveis()`, com `grupos = ` e `rotulo_grupos = ` (análise
  `"regressao_grupos"`, classe `clara_retas`). Duas perguntas em ordem: as inclinações diferem (F da
  interação)? Se não, as alturas diferem (paralelas contra uma reta só)? A resposta
  está em `resultado$conclusao` (`"inclinacoes_diferentes"`, `"paralelas"`,
  `"uma_reta"`), e `textos$proximo_passo` liga à ANCOVA, que supõe retas paralelas.
  `resultado$modelo` é sempre o de uma reta por grupo. A tela é a da regressão linear,
  com a caixa "Ajustar uma reta por grupo" (desmarcada, o grupo só colore os pontos), e
  o molde, `templates/retas_clara/`, com a mesma `exportacao_regressao_clara_chamada()`.
- **Mann-Whitney em ClaRa** (10/10/2026, ClaRa 0.13.0): a tela do
  Mann-Whitney (agora com seletor de base, "Executar análise" e "Adicionar
  ao Projeto R") e o molde `TRILHA/inst/app/templates/medianas_clara/` usam
  `exportacao_medianas_clara_chamada()`, que escreve
  `comparar_medianas(..., alternativa = "bilateral" | "maior" | "menor")`;
  a figura principal é `grafico_medianas()`. O Kruskal-Wallis (11/10/2026,
  ClaRa 0.14.0) sai pelo mesmo molde, com `ajuste_p = "holm" | "bonferroni" | "bh"` no Dunn, que sempre roda.
- **DBC e DQL em ClaRa** (14/12/2026, ClaRa 0.17.0, Trilha 0.3.17): os
  delineamentos com controle local saem pela própria `comparar_medias()`,
  com `blocos = ` (DBC) ou `linhas = ` e `colunas = ` (DQL): ANOVA clássica
  com o controle no modelo, Tukey nas médias do modelo (`emmeans`; desde a
  ClaRa 0.21.3, justo também com parcela perdida, e `resultado$amostra$equilibrado`
  diz se faltou), CV, Levene nos resíduos
  e teste de não aditividade de Tukey (`resultado$nomes$analise` vale
  `"anova_blocos"`). Na Trilha, o molde `templates/experimento_clara/` e
  `exportacao_experimento_clara_chamada()` escrevem a chamada (tipo
  `anova_dois_fatores` com `parametros$delineamento` `"dbc"` ou `"dql"`). A
  tela ainda roda o motor `trilha_anova_experimento()` (Tipo II/emmeans);
  com dados completos os números batem. Com várias observações por célula
  do quadrado (ex.: `esgana_gata_ruido`, 36 peixes por sequência ×
  período), o motor não fala mais em "quadrado incompleto": avisa que são
  subamostras e manda resumir as células numa base derivada (Agrupar e
  sumarizar por linha, coluna e tratamento); desde a Trilha 0.3.22 a
  receita do Projeto R encadeia `group_by()` e `summarise()` num só pipe.
- **Fatorial em ClaRa** (14/12/2026, ClaRa 0.18.0, Trilha 0.3.18): o
  fatorial e o fatorial em blocos (`delineamento` `"fatorial"` ou
  `"fatorial_dbc"`) saem por `comparar_fatores(resposta, fator_a, fator_b,
  blocos = NULL)`: ANOVA Tipo II (`car::Anova`), médias e Tukey pelo
  `emmeans`; a interação decide entre o desdobramento (letras minúscula e
  maiúscula em `resultado$resumo$letra`) e os efeitos principais
  (`resultado$principais`). A figura principal é `grafico_interacao()`, e
  a tabela de médias é de dupla entrada com interação. Na Trilha, o molde
  `templates/fatorial_clara/` e `exportacao_fatorial_clara_chamada()`; o
  rótulo do segundo fator vem do campo "Nome do fator B (legenda)"
  (`parametros$rotulo_b`, desde a Trilha 0.3.23). Com isso, todas as ANOVAs
  da tela "ANOVA fatorial, DBC e DQL" exportam pela rota ClaRa.
- **A tela "ANOVA fatorial, DBC e DQL" roda a ClaRa** (15/12/2026, Trilha
  0.3.23, ClaRa 0.21.1), como a ANOVA de um fator: `experimento_clara_rodar()`
  avalia a chamada que o projeto escreve, e as abas mostram `exibir_teste()`,
  `exibir_resumo()`, `medir_efeito()`, `grafico_interacao()` (fatorial) ou
  `grafico_medias()`/`grafico_pares()` (DBC e DQL), os resíduos e a chamada
  com o R comum por baixo. O motor `trilha_anova_experimento()` ficou para
  a Comunicação sem ClaRa e o replay; na tela, só valida as colunas e, no
  DBC e no DQL, desenha o perfil dos blocos ou o croqui e avisa de blocos
  incompletos ou subamostras. As frases da ClaRa trazem `*p*` (itálico do
  Markdown); nas telas, `clara_frases_html()` as converte em `<em>`.
- **Estrutura da rota ClaRa na Trilha** (refatoração de 15/12/2026, Trilha
  0.3.24, ClaRa 0.21.2). Telas: `modules/clara_tela.R` é o núcleo comum
  (`clara_tela_rodar()`, `clara_tela_figura()`, `clara_tela_codigo()`,
  `clara_tela_tabela()`, `clara_tela_titulo()`, `clara_frases_html()`); cada
  tela só monta a chamada com a função do exportador. A **figura principal**
  segue a mesma regra da chamada: sai de uma função só nas três formas
  (`exportacao_grafico_medias_chamada()`, `exportacao_fatorial_clara_figura()`,
  `exportacao_ancova_clara_figura()`, `exportacao_regressao_clara_figura()`,
  `exportacao_medianas_clara_figura()`, `exportacao_wilcoxon_clara_figura()`,
  todas pelo construtor `exportacao_clara_figura()`), e os moldes recebem
  `{{FIGURA_PRINCIPAL}}`; todas as rotas ClaRa levam o mesmo
  `templates/clara_quarto.yml` (Trilha 0.3.25); o
  `test_clara_projeto_render.R` confere isso. No exportador, as rotas usam
  as peças comuns (`exportacao_clara_rotulo()`, `exportacao_clara_execucao_unica()`,
  `exportacao_clara_secoes()`, `exportacao_clara_readme_comum()`) e o
  registro dos moldes, `molde_clara()`. Rota nova = parâmetros, chamada,
  figura, textos e marcadores; o resto já existe.
- **ANCOVA em ClaRa** (14/12/2026, ClaRa 0.19.0, Trilha 0.3.19): a
  ANCOVA sai por `comparar_medias_ajustadas()` (função própria desde a ClaRa 0.45.0), com `covariavel = ` e
  `rotulo_covariavel = ` (`resultado$nomes$analise` vale `"ancova"`,
  classe `clara_ancova`): `lm(resposta ~ covariável + grupos)`, tabela Tipo
  II (`car::Anova`), inclinação comum com IC, médias ajustadas na média da
  covariável e Tukey pelo `emmeans`, e o paralelismo das retas entre os
  pressupostos (interação covariável × grupos). Sem controle local nem
  Welch. A figura principal é `grafico_retas_paralelas()`
  (`mostrar_retas_livres = TRUE` mostra o paralelismo); `grafico_medias()`
  recusa a ANCOVA. Na Trilha, a tela da ANCOVA foi reescrita no fluxo
  Executar → Registrar (seletor de base e "Adicionar ao Projeto R", tipo
  e `analise_id` `"ancova"`), e o molde `templates/ancova_clara/` usa
  `exportacao_ancova_clara_chamada()`.
- **Teste t de uma amostra e pareado em ClaRa** (14/12/2026, ClaRa 0.20.0,
  Trilha 0.3.21): também pela própria `comparar_medias()`, por escolha do
  professor, com `resposta = , referencia = ` (uma amostra) ou
  `antes = , depois = ` (pareado; `rotulo_antes`, `rotulo_depois`). A
  diferença do pareado é **depois menos antes**, e `"maior"` quer dizer
  depois maior que antes; na tela, a Variável 1 é antes e a 2 é depois (o
  caminho antigo fazia 1 menos 2). Análises `teste_t_uma_amostra` e
  `teste_t_pareado`, sem letras; o pressuposto é a normalidade (da
  resposta ou das diferenças), e `grafico_medias()` desenha as duas (a
  referência tracejada; as linhas de cada indivíduo). As três formas da
  tela do teste t rodam a ClaRa. O molde `templates/teste_t_sem_grupos_clara/`
  usa `exportacao_t_sem_grupos_clara_chamada()`.
- **Wilcoxon pareado em ClaRa** (15/12/2026, ClaRa 0.21.0, Trilha
  0.3.22): o mesmo desenho, em `comparar_medianas(antes = , depois = )`
  (`rotulo_antes`, `rotulo_depois`). A diferença é **depois menos antes**
  e `"maior"` quer dizer depois maior que antes. Análise
  `wilcoxon_pareado` (classe `clara_medianas`, sem letras): o deslocamento
  é a estimativa de Hodges-Lehmann das diferenças, com IC; o p é exato com
  menos de 50 pares e sem zeros nem empates em |d|; os pares iguais ficam
  fora dos postos e são contados em `resultado$amostra$iguais`. São
  precisos pelo menos 6 pares com diferença (com menos, o IC não existe).
  O pressuposto é a simetria das diferenças, pelo coeficiente de
  assimetria (acima de 1, sem o sinal, as frases avisam que o teste
  compara a distribuição, não só a mediana); o efeito é a bisserial dos
  postos. `grafico_medianas()` desenha os pares; `grafico_boxplot()` o
  recusa. Na Trilha, a tela do Wilcoxon foi reescrita no fluxo Executar →
  Registrar (tipo `wilcoxon_pareado`, `analise_id` `"np_wilcoxon_pareado"`;
  Variável 1 é antes, a 2 é depois), e o molde
  `templates/medianas_pareadas_clara/` usa
  `exportacao_wilcoxon_clara_chamada()`. O caminho antigo
  (`calcular_wilcoxon()`, Var1 − Var2) saiu da tela.
- **Regressão logística binária em ClaRa** (17/12/2026, ClaRa 0.22.1,
  Trilha 0.3.26): `prever_ocorrencia(resposta, preditor, evento = ,
  probabilidades = , nome_pontos = )` ajusta o `glm` binomial, com o
  **evento escrito** (a categoria que vale 1: texto, número ou
  `TRUE`/`FALSE`; a ClaRa nunca escolhe sozinha), o teste da razão de
  verossimilhança, a razão de chances com IC, AUC, R² de Nagelkerke e
  McFadden e os pontos da curva com IC (`nome_pontos = "L"` dá L50 e L95,
  como na maturação). Pressupostos: Hosmer-Lemeshow, Box-Tidwell e eventos
  por preditor; na tabela, B e EP saem com quatro casas fixas. A figura
  principal é `grafico_probabilidade()`. Na Trilha, a Logística Binária
  ganhou tela própria, `modules/mod_logistica.R`, no fluxo Executar →
  Registrar (seletor de base, tipo `regressao_logistica`, `analise_id`
  `"logistic_regression"`), e o `mod_regression.R` ficou só com a regressão
  linear. Com mais de duas categorias na resposta, a tela manda filtrar numa
  base derivada. O molde `templates/logistica_clara/` usa
  `exportacao_logistica_clara_chamada()`, e o carimbo conta cada categoria
  da resposta e dá a média do preditor em cada uma. Ficam para depois, a
  decidir com o artigo do professor: curvas por grupo (L50 por sexo) e
  vários preditores.
- **Qui-quadrado de independência em ClaRa** (24/12/2026, ClaRa 0.23.0,
  Trilha 0.3.27): `comparar_proporcoes(resposta, grupos, frequencia = NULL,
  teste = , evento = NULL)`, com o **teste escrito** (`"qui_quadrado"`,
  `"exato"` ou `"monte_carlo"`), sem a correção de Yates. A tela tem o
  "Automático, pela regra de Cochran", que escolhe como a ANOVA faz com o
  Levene (`qui_escolher_teste()`), guarda a escolha em `teste_usado`, e é ela
  que vai escrita no projeto. A categoria em destaque (`evento`) só muda
  textos e figura. A figura principal é `grafico_proporcoes()`, e o tamanho
  de efeito é o V de Cramér. A tela é `modules/mod_qui_quadrado.R` (tipo
  `qui_quadrado`, `analise_id` `"np_qui_quadrado"`), com três fontes: uma
  linha por observação, tabela já contada e tabela digitada; a digitada
  vira a planilha do projeto (`exportacao_tabela_digitada()`). O molde é
  `templates/proporcoes_clara/`, com `exportacao_proporcoes_clara_chamada()`,
  e o carimbo conta cada categoria por grupo. O `mod_nonparametric.R` ficou
  só com as medianas. A fila das próximas análises está em
  `TRILHA/docs/PLANO_V1.md`.
- **Uma proporção e aderência em ClaRa** (24/12/2026, ClaRa 0.24.0, Trilha
  0.3.29): a mesma `comparar_proporcoes()`, sem grupos, com `referencia = `. Um
  número, com o `evento`, é o binomial exato de uma proporção (`alternativa`
  escrita); um número por categoria (`c("Fêmea" = 1, "Macho" = 1)`) é a
  aderência, com `teste` `"qui_quadrado"`, `"exato"` (duas categorias) ou
  `"monte_carlo"`. O efeito é o h ou o w de Cohen, e `grafico_proporcoes()`
  desenha a referência. As duas telas são `modules/mod_proporcoes_referencia.R`
  (tipos `proporcao_uma` e `qui_quadrado_aderencia`), com as três fontes do
  qui-quadrado; na aderência, o automático segue a regra de Cochran e guarda a
  escolha em `teste_usado`. O molde é `templates/proporcoes_referencia_clara/`,
  com `exportacao_referencia_clara_chamada()`.
- **Duas proporções e McNemar em ClaRa** (24/12/2026, ClaRa 0.25.0, Trilha
  0.3.30): também `comparar_proporcoes()`. Com dois grupos e o `evento`, a
  análise continua `"proporcoes"` e ganha `resultado$diferenca` (primeiro grupo
  menos o segundo, IC de Newcombe) e a `alternativa`, `"maior"` querendo dizer
  maior no primeiro grupo. Com `antes = , depois = ` é o McNemar (análise
  `"mcnemar"`), com `teste` `"qui_quadrado"` (sem correção de continuidade) ou
  `"exato"`: a diferença é **depois menos antes** (IC de Bonett-Price) e o efeito
  é o g de Cohen. As duas telas são `modules/mod_proporcoes.R`, com as três
  fontes; no automático, a regra de Cochran nas duas proporções e, no McNemar,
  o qui-quadrado com pelo menos 25 pares discordantes. O molde é
  `templates/duas_proporcoes_clara/`, com `exportacao_duas_clara_chamada()`. O
  Friedman ficou sozinho em `modules/mod_friedman.R`.
- **Correlação em ClaRa** (24/12/2026, ClaRa 0.26.0, Trilha 0.3.31; função
  própria desde a ClaRa 0.40.0): `correlacionar(variavel_x = , variavel_y = ,
  metodo = "pearson" | "spearman")`, com a `alternativa` escrita (`"maior"` é correlação positiva). Análises
  `correlacao_pearson` e `correlacao_spearman`; o IC é sempre bilateral (Fisher
  no r; Bonett e Wright no ρ), e `resultado$coeficientes` traz o r e o ρ lado a
  lado. A figura principal é a função nova `grafico_dispersao()`:
  `grafico_reta()` desenha uma regressão, e a correlação não tem resposta nem
  reta. Não há Kendall nem método automático. A tela é
  `modules/mod_correlacao.R` (tipo e `analise_id` `"correlacao"`, parâmetros
  `variavel_1`, `variavel_2`, `metodo`, `hipotese`), e o molde,
  `templates/correlacao_clara/`, com `exportacao_correlacao_clara_chamada()`.
- **Descritiva e frequências em ClaRa** (24/12/2026, ClaRa 0.27.0, Trilha
  0.3.32): `descrever_variaveis(variaveis, grupos = NULL, medida = "media" |
  "mediana" | "frequencias", amplitude_classe = , acumulada = , rotulos = c(...))`,
  com uma ou mais variáveis e até dois grupos. Não há teste: `exibir_teste()` e
  `medir_efeito()` recusam, e a tabela sai de `exibir_resumo()`. A ClaRa avisa
  quando a média não resume bem uma medida assimétrica, mas não troca. As figuras
  são as que já existiam: `grafico_boxplot()` nas medidas e `grafico_proporcoes()`
  nas frequências. A tela é `modules/mod_descritiva.R` ("Explorar e Visualizar >
  Descritiva e frequências"; tipo e `analise_id` `"estatistica_descritiva"`), e o
  molde, `templates/descricao_clara/`, com `exportacao_descricao_clara_chamada()`.
  "Conhecer as Variáveis" continua sendo a exploração livre. Um registro antigo,
  com `metricas` e sem `medida`, segue no caminho antigo.
- **Curvas em ClaRa** (25/12/2026, ClaRa 0.29.0, Trilha 0.3.35):
  `modelar_curva(resposta, preditor, curva = "potencia" | "von_bertalanffy" |
  "logistica" | "exponencial" | "logaritmica" | "polinomial", grau = NULL,
  referencia = NULL, ...)`, com a curva escrita na chamada. A potência se ajusta
  pela reta dos logaritmos (`referencia = 3` testa a isometria; o ajuste traz o
  fator de correção para a média); o Von Bertalanffy, por `nls()`, com o ponto de
  partida automático e o IC de perfil, e uma mensagem que diz o que falta nos
  dados quando não converge; a logística segue o mesmo caminho e só descreve
  crescimento. A exponencial se ajusta na reta de ln(y); a logarítmica e a polinomial,
  por `lm()`. Na polinomial, o `grau` (2 ou 3) é obrigatório, `resultado$teste` é o do
  termo de maior grau e `resultado$vertice` só vai ao texto se o seu IC cabe na faixa
  medida. A figura é `grafico_dispersao()`; `medir_efeito()`
  recusa. A tela é `modules/mod_curva.R` (menu "Regressão Não Linear > Ajustar a
  curva"; tipo `curva`, `analise_id` `"curva_"` mais o nome
  da curva), e o molde, `templates/curva_clara/`, com
  `exportacao_curva_clara_chamada()`. Curva nova é uma entrada em cada lista:
  `R/clara_curvas.R`, `curva_telas` e `exportacao_curva_clara_tipos`, mais o
  painel no `app.R` (`curva_painel()`). "Comparar curvas"
  (`mod_model_discovery.R`) ordena a reta e as curvas pelo AICc na unidade da
  resposta (nas de ln(y), soma 2 × Σ ln y); nunca comparar o R² de ln(y) com o de y.
  Não vai para o Projeto R: vai a curva escolhida.

- **Friedman e medidas repetidas em ClaRa** (26/12/2026, ClaRa 0.31.0, Trilha
  0.3.38): `comparar_medianas(individuo = )` (análise `"friedman"`) e
  `comparar_medidas_repetidas(individuo = , esfericidade = )` (função própria desde a ClaRa 0.45.0; análise `"medidas_repetidas"`),
  no formato longo e com três ou mais condições; com duas, a ClaRa manda usar
  `antes` e `depois`. Quem não tem todas as medidas sai inteiro
  (`resultado$incompletos`). Friedman: pares pelos postos médios (Dunn para medidas
  repetidas, `ajuste_p`), letra no posto médio e W de Kendall. Medidas repetidas:
  `esfericidade = FALSE` corrige por Greenhouse-Geisser, `TRUE` não corrige; pares por
  t pareado com Bonferroni; η² parcial e generalizado. Não é o DBC: a conta do F é a
  mesma, mas lá as parcelas do bloco são unidades diferentes, com sorteio. As duas
  telas são `modules/mod_repetidas.R` (tipos `friedman` e `anova_medidas_repetidas`,
  com `bloco`/`condicao` e `sujeito`/`momento`); no automático, o Mauchly escolhe a
  correção e a escolha fica em `esfericidade_usada`. Os moldes são
  `templates/friedman_clara/` e `templates/repetidas_clara/`, com
  `exportacao_repetidas_clara_chamada()`.
- **ANOVA com subamostras em ClaRa** (26/12/2026, ClaRa 0.32.0, Trilha 0.3.39):
  `comparar_medias(unidade = , rotulo_unidade = )` (análise `"subamostras"`), quando cada
  unidade (tanque, praia, local) está num grupo só e tem várias subamostras. A conclusão,
  o Tukey, as letras e o η² vêm da ANOVA das **médias por unidade**; o modelo misto
  (`nlme::lme`) confere, e, se discordarem, relatam-se os dois. `resultado$caminhos` põe
  as duas contas ao lado da pseudorreplicação, que aparece na tela e no roteiro, nunca no
  Word. A correlação intraclasse sai em `medir_efeito()`. Sem Welch. A tela é
  `modules/mod_anova_mista.R` (tipo `anova_mista_subamostras`, `analise_id`
  `anova_mista`), e o molde, `templates/subamostras_clara/`, com
  `exportacao_subamostras_clara_chamada()`.
- **Parcelas subdivididas em ClaRa** (26/12/2026, ClaRa 0.33.0, Trilha 0.3.40):
  `comparar_fatores(parcela = , rotulo_parcela = )`, com ou sem `blocos` (análise
  `"parcelas_subdivididas"`). O `fator_a` é o da parcela, testado com o erro entre parcelas;
  o `fator_b` e a interação, com o erro entre subparcelas. A conclusão vem do `aov()` com
  `Error()`, e o modelo misto confere; se discordarem, relatam-se os dois. A parcela sem
  alguma subparcela sai inteira (`resultado$incompletas`). Tukey com o erro de cada
  comparação (`resultado$erros`). `resultado$caminhos` põe ao lado o fatorial de erro
  único, que aparece na tela e no roteiro, nunca no Word. A tela é
  `modules/mod_parcelas.R` (tipo e `analise_id` `parcelas_subdivididas`), e o molde,
  `templates/parcelas_clara/`, com `exportacao_parcelas_clara_chamada()`. Decisões em
  `TRILHA/docs/PARCELAS_SUBDIVIDIDAS.md`.
- **Variâncias em ClaRa** (26/12/2026, ClaRa 0.34.0, Trilha 0.3.41): função nova,
  `comparar_variancias(resposta, grupos = | dp_referencia = , normalidade = TRUE | FALSE)`
  (análises `"duas_variancias"` e `"uma_variancia"`). A referência é um desvio padrão. Com
  `normalidade = TRUE` concluem o F ou o qui-quadrado; com `FALSE`, o Levene centrado na
  mediana com o IC de Bonett, ou o método de Bonett. `resultado$caminhos` mostra os dois, e
  `textos$cv` compara a variação relativa quando as médias são muito diferentes. A figura é
  `grafico_boxplot()`, com a barra da média ± DP. A tela é `modules/mod_variancias.R` (tipos
  `qui_quadrado_variancia` e `teste_f_variancias`); no automático, o Shapiro-Wilk escolhe, e a
  escolha fica em `normalidade_usada`. O molde é `templates/variancias_clara/`, com
  `exportacao_variancias_clara_chamada()`. Quem quer comparar médias não começa por aqui.
  Decisões em `TRILHA/docs/VARIANCIAS.md`.
- **Contagens em ClaRa** (26/12/2026, ClaRa 0.35.0, Trilha 0.3.42): função
  `modelar_contagem()` (função própria desde a ClaRa 0.45.0), com `familia = "poisson" | "binomial_negativa"`, sempre escrita
  (análise `"contagem"`, classe `clara_contagem`). `esforco = ` recebe o valor medido (o *offset*;
  `rotulo_esforco = "hora"` dá "por hora"), e `ajustar_por = ` desconta uma variável, sem
  interação. O efeito é a razão de taxas; o teste é a razão de verossimilhança, com Tukey a partir
  de três categorias. `resultado$caminhos` põe as duas famílias lado a lado; a dispersão e os
  zeros são comparados com simulações do modelo. A figura é `grafico_medias()`, com categorias, ou
  `grafico_dispersao()`, com preditor numérico. CPUE, 0/1 e medidas são recusadas com a indicação
  do que usar. A tela é `modules/mod_regressao_contagem.R` (tipos `regressao_poisson` e
  `regressao_binomial_negativa`, `analise_id` `regressao_contagem`); no automático, o teste entre
  as duas famílias escolhe, e a escolha fica em `familia_usada`. O molde é
  `templates/contagem_clara/`, com `exportacao_contagem_clara_chamada()`. Decisões em
  `TRILHA/docs/CONTAGENS.md`.
- **PCA em ClaRa** (26/12/2026, ClaRa 0.36.0, Trilha 0.3.43): função nova,
  `explorar_semelhancas(variaveis = , metodo = "pca", padronizar = , componentes = )` (análise
  `"pca"`), só para os mapas; PCoA e NMDS entram por `metodo = `. As
  três escolhas vão sempre escritas. Não há teste. `resultado$retencao` compara a análise paralela
  com o autovalor maior que 1, e `resultado$caminhos`, a PCA com e sem padronizar. A figura
  principal é o mapa, `grafico_semelhancas(eixos = , setas = , colorir_por = )`; a variação
  explicada sai de `grafico_proporcoes()`, e as cargas, de `exibir_resumo()`. O grupo só dá cor.
  Só entram linhas completas. A tela é `modules/mod_pca.R` (tipo e `analise_id` `pca`); no
  automático, a análise paralela escolhe, e a escolha fica em `componentes_usadas`. O molde é
  `templates/pca_clara/`, com `exportacao_pca_clara_chamada()`. Decisões em
  `TRILHA/docs/PCA.md`.
- **Agrupamento hierárquico em ClaRa** (26/12/2026, ClaRa 0.37.0, Trilha 0.3.44; função própria
  desde a ClaRa 0.40.0): `formar_grupos()`, com `metodo = "hierarquico"` (análise `"hierarquico"`). `padronizar`,
  `distancia` (`"euclidiana"` ou `"manhattan"`), `ligacao` (`"ward"`, `"media"` ou `"completa"`) e
  `numero_grupos` vão sempre escritos; 1 deixa a árvore sem corte. O método sempre forma grupos:
  `resultado$sugestao` compara a silhueta com a de nuvens sem grupos, e o automático da tela pode não
  cortar (a escolha fica em `numero_grupos_usado`). `grupo_conhecido = ` só compara, pelo Rand
  ajustado, sem teste; nada de ANOVA nas variáveis que formaram os grupos. A figura é
  `grafico_dendrograma()`; `grafico_semelhancas()` dá o
  mapa da PCA com as cores dos grupos. A tela é `modules/mod_agrupamentos.R` (tipo e `analise_id` `hca`), e o
  molde, `templates/agrupamentos_clara/`, com `exportacao_hca_clara_chamada()`. Decisões em
  `TRILHA/docs/AGRUPAMENTOS.md`.
- **K-means em ClaRa** (27/12/2026, ClaRa 0.38.0, Trilha 0.3.45): a mesma
  `formar_grupos()`, com `metodo = "kmeans"` (análise `"kmeans"`). Só
  `padronizar` e `numero_grupos` vão escritos; `distancia` e `ligacao` são recusadas (o centro é uma
  média, que só combina com a euclidiana). São 50 começos com semente fixa, e `resultado$comecos`
  mostra o que um começo só daria. O número de grupos segue a regra do hierárquico; com 1, ninguém é
  dividido. O cotovelo só ajuda a ler. Os grupos são numerados pela primeira componente.
  `resultado$caminhos` compara com o Ward e com a outra escala. A figura principal é o mapa,
  `grafico_semelhancas()`, com o número de cada grupo no centro. A tela é a mesma
  `modules/mod_agrupamentos.R`, com `metodo = "kmeans"` (tipo e `analise_id` `kmeans`), e o molde,
  `templates/kmeans_clara/`, com a mesma `exportacao_hca_clara_chamada()`.
- **PCoA e NMDS em ClaRa** (27/12/2026, ClaRa 0.39.0, Trilha 0.3.46): a mesma `explorar_semelhancas()`,
  com `metodo = "pcoa"` (métrico) ou `"nmds"` (não métrico). `distancia`, `dimensoes`
  (2 ou 3) e, conforme a distância, `padronizar` (euclidiana, Manhattan) ou `transformar = "raiz" |
  "nenhuma"` (Bray-Curtis) vão escritos; a Jaccard usa só a presença. Bray-Curtis e Jaccard valem também
  no hierárquico, sem a Ward. A figura é `grafico_semelhancas(contorno = )`; o contorno é a volta dos
  pontos, e não uma elipse. `resultado$caminhos` compara os dois mapas. Stress perto de zero é aviso, e
  não elogio. A tela é `modules/mod_escalonamentos.R` (tipo e `analise_id` `escalonamento`), e o molde,
  `templates/escalonamentos_clara/`. A lista de variáveis e a distância são o bloco comum
  `modules/escolhas_distancia.R`; com `prefixo`, a chamada sai `starts_with("n_")`. Decisões em
  `TRILHA/docs/ESCALONAMENTOS.md`.
- **PERMANOVA em ClaRa** (27/12/2026, ClaRa 0.39.0, Trilha 0.3.46; função própria
  desde a ClaRa 0.40.0): `comparar_perfis(variaveis = , grupos = , unidade = NULL, distancia = , permutacoes = , semente = , ajuste_p = )`, análise
  `"permanova"`. A dispersão (`betadisper`) sai sempre junto, e `resultado$conclusao` lê as duas. Só se
  sorteia o que é independente: com `unidade`, entra a média das subamostras, e a pseudorreplicação
  aparece na tela e no roteiro, nunca no Word. Os pares trazem o menor p possível. Um fator só; dois
  fatores, blocos e medidas repetidas ficam para a 1.1. A tela é `modules/mod_permanova.R` (tipo e
  `analise_id` `permanova`), e o molde, `templates/permanova_clara/`. Decisões em
  `TRILHA/docs/PERMANOVA.md`.
- **Regressão linear múltipla em ClaRa** (27/12/2026, ClaRa 0.41.0, Trilha 0.3.48): função própria,
  `modelar_resposta(resposta = , preditores = c(...), referencia = c(coluna = "categoria"))`, análise
  `"regressao_multipla"`. Preditores numéricos e de categorias; a referência vai sempre escrita. Sem
  *stepwise*: `resultado$comparacao` só mostra o AIC sem cada preditor, e a tela não marca nenhum. A
  importância é o R² parcial; a colinearidade, o VIF (10 ou mais: não ler os coeficientes um a um).
  `resultado$caminhos` refaz cada coeficiente sozinho, com HC3 e sem a linha de maior distância de Cook.
  A figura é `grafico_dispersao()`, um painel por preditor numérico, com os outros na média. A tela é
  `modules/mod_regressao_multipla.R` (tipo e `analise_id` `regressao_multipla`), e o molde,
  `templates/multipla_clara/`, com `exportacao_multipla_clara_chamada()`. Decisões em
  `TRILHA/docs/REGRESSAO_MULTIPLA.md`.
- **Superfície de resposta em ClaRa** (27/12/2026, ClaRa 0.42.0, Trilha 0.3.49): função própria,
  `modelar_superficie(resposta = , preditores = c(a, b), avaliar_falta_de_ajuste = FALSE)`, análise
  `"superficie"`, só com dois preditores numéricos. Ajuste de -1 a 1, coeficientes nas duas escalas. Testes
  em ordem: a superfície, a segunda ordem, a interação, cada preditor inteiro. A falta de ajuste só com
  `TRUE`: só o pesquisador sabe se as repetições são unidades separadas. `resultado$conclusao` diz se o
  ponto se relata (`"maximo"`, `"minimo"`) ou por que não (`"sem_curva"`, `"sela"`, `"fora_da_regiao"`,
  `"impreciso"`). A figura é a função nova `grafico_contornos()`, em branco onde não há dados. A tela é
  `modules/mod_superficie.R` (tipo e `analise_id` `superficie`), e o molde, `templates/superficie_clara/`,
  com `exportacao_superficie_clara_chamada()`. Decisões em `TRILHA/docs/SUPERFICIE_DE_RESPOSTA.md`.
- **Doses (polinômios ortogonais) em ClaRa** (27/12/2026, ClaRa 0.43.0, Trilha 0.3.50): função própria,
  `modelar_doses(resposta = , doses = , blocos = NULL, unidade = NULL, grau = 0 a 3)`, análise `"doses"`. O
  efeito das doses se divide em linear, quadrático e cúbico, com o erro da ANOVA, e a falta de ajuste é
  testada. O `grau` vai sempre escrito; `$sugestao` diz o que os testes indicam, e no automático da tela a
  escolha fica em `grau_usado`. A dose de máxima ou de mínima só se relata com evidência da curva e intervalo
  dentro da faixa (`resultado$conclusao`). Sem letras do Tukey. A figura é `grafico_dispersao()`. Níveis que são
  tempos no mesmo animal são medidas repetidas. A tela é `modules/mod_doses.R` (tipo e `analise_id` `doses`),
  e o molde, `templates/doses_clara/`, com `exportacao_doses_clara_chamada()`. Decisões em
  `TRILHA/docs/POLINOMIOS_ORTOGONAIS.md`.
- **Projeto R com várias análises** (28/12/2026, Trilha 0.3.51): um `R/analise.R`, com as seções 1 a 3 para
  todas (ambiente, planilha, bases) e uma seção por análise, e um `relatorio.qmd`, com um subtítulo por análise. O
  montador é `modules/exportacao_varias.R`: gera cada análise pela rota dela e junta as seções, sem um segundo
  jogo de moldes. Ao mudar uma rota, não é preciso mudar o montador, mas os casos de
  `tests/casos_varias_analises.R` têm de passar. Cada base nasce uma vez, com carimbo; os objetos levam o nome da
  resposta (`resultado_massa`; no empate, `resultado_massa_anova`). Registro de versão antiga: a Comunicação pede
  para executar de novo, sem converter. Decisões em `TRILHA/docs/PROJETO_VARIAS_ANALISES.md`.
- **Importação e preparo** (28/12/2026, Trilha 0.3.52): `trocar_conjunto()`, em `app.R`, é o único lugar que muda o
  conjunto, e a tela avisa antes de apagar trabalho. `modules/importacao_conferencia.R` lê, sugere e lista o que
  conferir, sem mudar valores; toda mensagem diz o que fazer e onde. No preparo, a tela roda o código que o projeto
  escreve. Decisões em `TRILHA/docs/IMPORTAR_E_PREPARAR.md`.
- **Planejamentos e Laboratório** (28/12/2026, Trilha 0.3.53): `modules/planejamento_analises.R` é o único lugar que diz
  que análise cada delineamento indica, com o nome do menu; delineamento ou análise nova se acrescenta ali. A planilha
  de coleta tem de voltar pela importação sem ponto a corrigir (níveis sem hífen, datas e números com tipo). Decisões em
  `TRILHA/docs/PLANEJAR_E_LABORATORIO.md`.
- **Planejar superfície de resposta** (28/12/2026, Trilha 0.3.55): só o fatorial 3 × 3 com repetições, dois fatores
  numéricos, em `modules/planejamento_superficie.R` (tipo `superficie`). Na planilha os níveis são números. Composto
  central e Box-Behnken não entram. Decisões em `TRILHA/docs/SUPERFICIE_DE_RESPOSTA.md`.
- **Planejar um acompanhamento no tempo** (28/12/2026, Trilha 0.3.56): o Monitoramento voltou
  (`modules/mod_monitoramento.R`), para um ou poucos pontos em muitas ocasiões seguidas; várias unidades em poucas ocasiões é
  longitudinal. A unidade é o ponto, e mais datas não são mais locais. Decisões em `TRILHA/docs/PLANEJAR_E_LABORATORIO.md`.
- **Tendência no tempo em ClaRa** (28/12/2026, ClaRa 0.44.0, Trilha 0.3.57): função própria, `modelar_tendencia(resposta = ,
  data = , pontos = NULL, mudanca = "unidade" | "porcentagem")`, análise `"tendencia"`. Uma pergunta só: descontado o mês do
  ano, a resposta aumenta ou diminui, e quanto por ano? É `nlme::gls()` com autocorrelação entre coletas vizinhas e graus de
  liberdade corrigidos por ela. A conta é por mês; mês sem dado não é preenchido; menos de dois anos não roda. Com vários pontos,
  a pergunta é sobre a média deles. `resultado$caminhos` mostra o que daria ignorar a autocorrelação, na tela e no roteiro, nunca
  no Word. Sem previsão nem ARIMA. A figura é `grafico_dispersao()`. A tela é `modules/mod_tendencia.R` (tipo e `analise_id`
  `tendencia`), e o molde, `templates/tendencia_clara/`, com `exportacao_tendencia_clara_chamada()`. Decisões em
  `TRILHA/docs/TENDENCIA_NO_TEMPO.md`.
- **O que o aluno lê** (28/12/2026, Trilha 0.3.58): as três colunas das telas de análise são `colunas_analise()`, que se
  empilham com 900 px ou menos de tela; tela nova não escreve larguras próprias. Rótulos, abas e o cartão do Projeto R
  (`escolha_card_projeto()`) são iguais em todas. A Ajuda e o Sobre estão em `modules/mod_ajuda.R`, e caminho de menu se
  escreve `[[Menu > Tela]]`. `test_nomes_e_menus.R` falha se o nome CatalyseR voltar a uma tela ou se a Ajuda citar uma tela
  que não existe. `trilha_executar()` e o motor antigo saíram do pacote: estão em `tests/apoio_contas_r_comum.R`, só para
  conferir a ClaRa. As propostas de nome e de lugar no menu esperam o professor, em `TRILHA/docs/PLANO_V1.md`.
- **Balanço geral** (28/12/2026, ClaRa 0.45.0, Trilha 0.3.59), decidido com o professor: quatro funções próprias novas
  (`comparar_medias_ajustadas()`, `comparar_medidas_repetidas()`, `modelar_contagem()` e `grafico_semelhancas()`, que é a figura
  de todos os mapas, da PCA à PERMANOVA). O nome de um grupo pode ter hífen. A tendência pede três anos completos. O menu tem
  nomes novos, só com a primeira letra maiúscula. A planilha corrigida, com as mesmas colunas, pode manter o preparo
  (`corrigir_conjunto()`, em `app.R`); outro conjunto continua a passar por `trocar_conjunto()`. Título ao registrar sai do rótulo
  (`exportacao_clara_rotulo()` e `exportacao_clara_rotulo_de()`). Decisões em `TRILHA/docs/PLANO_V1.md`.
- **Escolher colunas e ordenar categorias** (29/12/2026, Trilha 0.3.61): as duas são a etapa `organizar` (`selecionar` e `ordens`). A ordem
  vira uma linha, `factor(levels = )`, na receita, e o exportador não escreve outra. Com dois grupos, a diferença é a primeira categoria menos
  a segunda. Etapa que desfaz a ordem deixa aviso na receita (`avisos`, em `replay_pipeline()`). Duas tabelas na mesma aba: uma derivada para
  cada. Tela ou figura nova usa `trat_niveis()`, e nunca `sort(unique())`, para listar categorias.
- **A V1 está marcada** (29/12/2026): Trilha 1.0.0 e ClaRa 0.46.0, com as marcas `v1.0.0` e `v0.46.0`. Nomes de funções, de argumentos e de
  telas não mudam durante a V1. Conserto de erro sai como 1.0.1; coisa nova, na 1.1. O `NEWS.md` das duas é escrito para o aluno.
- **O EAPADados não é mais dependência da Trilha** (0.3.51): os conjuntos de exemplo e os dos testes vêm da ClaRa
  (e do FSAdata e do MASS). O pacote continua no GitHub, para o livro e para os projetos antigos.

Isso é uma divergência deliberada da convenção de dois QMDs acima, válida só
para a rota ClaRa; não "corrigir" de volta. Se uma análise pedir mais
resultados no documento, a saída combinada é um apêndice no próprio Word.

## Estrutura de pastas

```
EAPA-Ecossistema/              (pasta-mãe — D:\Claude\EAPA-Ecossistema)
├── TRILHA/                    # IDE Shiny Trilha (pacote trilha) — FONTE DA VERDADE das análises
├── CATALYSER/                 # CatalyseR 0.1.34, encerrada e arquivada (ver tabela acima)
├── ClaRa/                     # dialeto amigável de R (cluberufpa/ClaRa)
├── eapa/                      # Livro Quarto (repo: astuciasnor/eapa + GitHub Pages)
├── EAPADados/                 # pacote R — DADOS de contexto
├── EAPACaderno/    # 4º subprojeto (set/2026) — projeto-modelo de análise em R, "a pé"
├── PROJETOS_FUTUROS/          # ideias de projetos no molde da Trilha (quimiometria; estoques e séries)
├── ATIVIDADES/                 # avaliação por aprendizagem ativa, dados externos e rubricas
└── APOIO/                      # documentação, curadoria de dados e ferramentas de apoio
```

> Não se guarda amostra do Projeto R exportado pela CatalyseR na raiz: quando for
> preciso inspecionar um, `APOIO/scripts/gerar-projeto-exemplo.R` gera `projeto-exemplo/`
> na hora (e a pasta pode ser apagada depois). Não confundir com
> `EAPACaderno/`, que é o caminho manual, sem IDE.

## Repositórios

- **Livro:** https://github.com/astuciasnor/eapa · Pages: https://astuciasnor.github.io/eapa/
- **EAPADados:** https://github.com/astuciasnor/EAPADados
- **EAPACaderno:** https://github.com/astuciasnor/EAPACaderno (repositório próprio desde set/2026)
- **Trilha:** https://github.com/cluberufpa/trilha (pacote `trilha`; onde se desenvolve)
- **CatalyseR:** https://github.com/astuciasnor/catalyser (pacote `catalyser`; encerrada na 0.1.34, arquivada)
- **ClaRa:** https://github.com/cluberufpa/ClaRa

## Princípio central

A **CatalyseR é a fonte da verdade das análises**. O menu da IDE é o catálogo de
análises do curso. O **livro** (pasta `eapa/`) documenta exatamente essas mesmas
análises. O **EAPADados** é um pacote de **dados de contexto** (pesca, bioecologia
pesqueira e geral, aquicultura, tecnologia do pescado), consumido pela IDE, pelos
projetos exportados e pelo livro. A CatalyseR também **gera um Projeto R (.zip com
.qmd)** para o aluno completar no RStudio — a ponte do "mouse ao código".

## Quarto subprojeto — Projeto-modelo de análise (`EAPACaderno/`)

Desde setembro de 2026 há um quarto subprojeto, de natureza diferente dos outros
três: um **projeto-modelo de análise de dados em R**, feito de propósito **como se a
CatalyseR não existisse**, em **literate programming** (decisão de set/2026): uma
planilha entra em `dados/brutos/`, **um documento faz tudo** e um Word sai. O
`relatorios/relatorio.qmd` é o projeto inteiro, com chunks nomeados na ordem da
análise: `instalar` (eval: false, uma vez), `pacotes`, `importar-e-conferir`,
`preparo` (grava a base tratada em `dados/processados/*.csv` para o Excel),
`explora-*`, `analise` (output: false), `diagnostico-*`, e só `tbl-*`, `fig-*` e o
texto entram no Word. **Par script + relatório (set/2026):** o código mora em
`R/analise.R`, comentado passo a passo, em trechos marcados `## ---- nome ----`;
o `.qmd` recebe só as linhas de código, e a primeira linha de cada chunk diz de
quais trechos ele vem (`# fonte: tratar, tratar-biometria, ...`). Trechos
consecutivos sem texto entre eles viram um chunk só. O código se edita no script,
nunca no `.qmd`: o chunk `atualizar` (eval: false) chama `atualizar_codigo()`, que
copia o código sem comentários para os chunks; o chunk `codigo-do-script` chama
`conferir_codigo()` no Render e para se o relatório estiver atrasado. Motivo: o
`.qmd` limpo pode ser rodado chunk a chunk (e linha a linha) no RStudio, coisa que
`knitr::read_chunk` não permite; o `.qmd` fica com ~580 linhas por isso. Funções
próprias em `R/funcoes.R` (resumir_grupo, tema_projeto, cores_tratamento, fmt,
formatar_p, flextable_ocean, e a seção 5 de manutenção: atualizar_codigo,
conferir_codigo), comentadas linha a linha; `here()` resolve os caminhos. Quatro pastas: `dados/`, `R/`, `imagens/` (vazia, para
fotos e esquemas que não vêm do código), `relatorios/`, mais o `.Rproj` e o README.
Não há scripts numerados, `rodar_tudo.R` nem `resultados/`:
figuras nascem em chunks `fig-*` (o Quarto numera e legenda). O mesmo `.qmd` gera
**dois documentos**: o Word para o leitor, com estrutura de artigo (Introdução,
Material e métodos, Resultados, Discussão, Conclusão, Referências via
`referencias.bib` + CSL ABNT), e o HTML "caderno do pesquisador", com o código
dobrado (`code-fold`, `code-tools`) e as seções de exploração/diagnóstico, que só
existem no HTML (`content-visible when-format="html"`). Typst foi testado e
descartado para a v1 (saída parecida com o Word; talvez na v2). Dois CSL prontos
(ABNT padrão, APA alternativo); a CatalyseR deve exportar os mesmos dois. **Padrão
didático das seções de Exploração e Diagnóstico** (só no HTML): um chunk por
verificação, com um parágrafo curto antes dizendo o que se procura e comentários
dentro do chunk dizendo "o que conferir" e "o que é sinal de problema"; o
diagnóstico enumera os pressupostos da análise (independência pelo delineamento,
homogeneidade, normalidade dos resíduos, valores influentes), cada um com seu
gráfico. **Esse é o padrão que a exportação da CatalyseR deve seguir** nos
componentes `pressupostos`/`diagnosticos` de cada análise (Etapa 4). **Não há renv,
targets, testes nem orquestração.** Ele responde a uma pergunta simples: *do que um
aluno ou pesquisador realmente precisa para organizar uma análise em R?* Resposta:
pastas com nomes claros, scripts na ordem e disciplina — não um sistema.

**Relação com os outros três:**

- **CatalyseR:** caminhos paralelos, não concorrentes. A IDE é o ambiente integrado;
  o modelo é o caminho a pé. Quem sai da CatalyseR deve reconhecer no modelo as
  mesmas etapas (importar → tratar → analisar → comunicar) feitas à mão. Nada do
  modelo depende da CatalyseR, e a CatalyseR não precisa saber que ele existe.
  **Atenção ao ponto de partida:** a CatalyseR pressupõe planilha já *tidy*
  (cabeçalho na 1ª linha, uma linha por observação, uma coluna por variável); o
  modelo começa de uma planilha de campo suja de propósito (título acima do
  cabeçalho, unidade no nome da coluna, vírgula decimal, `-` como vazio). O que o
  script 01 do modelo resolve com `skip = 3`, na IDE o usuário resolve no Excel
  antes de importar; o script 02 do modelo corresponde à Trilha de Preparo. Na
  Fase A (exportação seguindo a árvore do modelo), o `01_importar.R` exportado é
  mais simples que o do modelo, e isso é correto, não uma divergência a corrigir.
  **Fase A aplicada em set/2026** em `exportacao_comunicacao.R` (spec: seção
  "Árvore do Projeto R exportado" em `catalyser/MODULO_COMUNICACAO_RESULTADOS.md`).
  **Fase B decidida como "relatório orgânico"** (set/2026): no projeto exportado a
  análise mora dentro do `relatorio.qmd`, em três chunks por análise (base, análise
  passo a passo com `output: false`, apresentação com parâmetros por extenso). Em
  seguida o **modelo também virou literate** (um `relatorio.qmd` faz tudo), e os dois
  convergiram. **Fase C aplicada (set/2026):** importar e tratar viraram chunks do
  `relatorio.qmd` exportado (a trilha é o chunk `tratar`, a Seção 0 do relatório)
  e a pasta `R/` saiu. O projeto exportado é planilha + qmd + `metadados/` (+
  `imagens/` vazia), a mesma árvore do EAPACaderno. Não há `rodar_tudo.R` nem
  `resultados/` em nenhum dos dois. **Fase D aplicada (set/2026):** (1) a
  CatalyseR **não gera mais o Word** — só o Projeto R; o Word e o caderno HTML
  nascem no RStudio do pesquisador, no Render, para ele ver de onde as coisas
  saem; (2) o exportado é o **par script + relatório** do EAPACaderno:
  `R/analise.R` comentado (trechos `## ---- nome ----`; é onde se explica R),
  `relatorio.qmd` com o código limpo e `# fonte:` na primeira linha de cada
  chunk (a camada didática dele, em comentários `<!-- -->`, é sobre programação
  literária, não sobre R), `R/funcoes.R` com `atualizar_codigo()`/`conferir_codigo()`
  (template `inst/app/templates/funcoes.R`, igual à seção 5 do EAPACaderno) e
  `ocean.scss`. O exportador gera o script e as cascas e chama o mesmo
  `atualizar_codigo()`. Spec: seção "Fase D" em `MODULO_COMUNICACAO_RESULTADOS.md`.
- **Livro:** o modelo é candidato a capítulo (ou apêndice) de organização de
  projetos, e a estrutura dele é a que o livro recomenda. Se divergirem, **o modelo
  dita, porque ele roda**.
- **EAPADados:** o exemplo atual usa uma planilha fictícia (densidade de tilápia em
  tanques-rede), guardada dentro do projeto para ele ser autossuficiente. Caminho
  natural: a mesma planilha entrar no EAPADados e o script 01 ganhar uma linha
  comentada mostrando como carregá-la de lá. **A cópia local fica**: o modelo tem
  que funcionar só com CRAN.

**O que pode mudar:** alinhar a paleta ao Ocean Gradient; adotar `fmt()`/`formatar_p()`
e parentes do EAPADados se couberem em `R/funcoes.R` sem inchar; acrescentar
`referencias.bib` + `.csl` em `relatorios/`; trocar o exemplo por um conjunto do
EAPADados; um segundo exemplo (regressão, qui-quadrado) na mesma estrutura; um
`criar_projeto.R` que reproduza a pasta vazia.

**O que não muda:** o caráter. Antes de qualquer alteração, a pergunta é: *isso deixa o
projeto mais fácil ou mais difícil de explicar para uma pessoa em um minuto?* Se ficar
mais difícil, não entra. Nada de infraestrutura (renv, targets, pipelines, testes, CI),
nada de abstrair os scripts em funções genéricas, nada de reescrever o que funciona
para ficar "mais elegante", nada de importar a orquestração da CatalyseR. Comentários
em português, explicando o porquê, em tom de professor conversando.

**Validação de qualquer mudança:** reiniciar o R e clicar em Render em
`relatorios/relatorio.qmd` (Windows 11 + RStudio). Passou e continua legível por um
aluno = aprovado.

A pasta do modelo **não tem `CLAUDE.md` nem `.gitignore`** de propósito: o que o
pesquisador vê é só o projeto. **O `README.md` do modelo é o manual do
pesquisador** e o documento de referência das convenções (caminhos com `here()`;
o relatório executa e `funcoes.R` só define; um chunk por etapa, nomes na ordem da
análise; dados brutos intocáveis; chunks de trabalho com `output: false`, de
exploração com `include: false`, só `tbl-*`/`fig-*` e texto no Word; um chunk
`analisar-<nome>` por análise quando há mais de uma; nomes em minúsculas, `_` em
objetos e arquivos, `-` em chunks). O README que a CatalyseR gera no Projeto R
exportado deve derivar dele, na mesma voz. Não há dicionário de dados: o "de-para"
das colunas e o motivo de cada NA ficam como comentário no chunk `tratar`. Estilo
de código: base R + tidyverse leve, pipe nativo `|>`, 2 espaços, `pacote::funcao()`
dentro de `funcoes.R`, figuras com `tema_projeto()`/`cores_tratamento` (Ocean),
tabelas do Word com `flextable_ocean()`, números com `fmt()`/`formatar_p()`. Saída
oficial: **Word** (`relatorio.qmd` → `relatorio.docx`, com o mesmo
`custom-reference.docx` da CatalyseR).

## Avaliação por aprendizagem ativa (`ATIVIDADES/`)

Além dos subprojetos, o ecossistema tem um pilar pedagógico de **avaliação**: a
**avaliação dos alunos por aprendizagem ativa**, na pasta `ATIVIDADES/`. Aqui o aluno
percorre o ciclo completo sozinho — **importar → arrumar → analisar → relatório** — com
**dados reais do banco externo, distintos** dos exemplos do pacote e do livro, avaliado
por **rubrica**. Encaixe: CatalyseR = ferramenta; EAPADados/banco externo = dados; livro =
referência; `ATIVIDADES/` = avaliação (o "do dado ao relatório"). Crescer = copiar
`ATIVIDADES/_MOLDE_atividade.md` e registrar no índice de `ATIVIDADES/README.md` (o charter
do pilar). Regra: dado de atividade é real e **diferente** dos exemplos do pacote/livro.

## Concepção, diferenciais e reflexões (o "porquê" do projeto)

**A CatalyseR é a espinha do ecossistema — e o seu diferencial.** A IDE é a fonte da
verdade das análises; o menu é o catálogo do curso. O livro espelha a IDE, o
EAPADados a alimenta, e a IDE exporta um **Projeto R (.zip com .qmd)** para o aluno
completar no RStudio. É a ponte concreta do **"mouse ao código"**: cada clique gera o
R canônico.

O que torna este ecossistema raro (diferenciais a preservar):

1. **Trilha de preparo reprodutível.** TODO o tratamento de dados (limpeza, tipagem,
   filtros, cálculo, reescala, NA, dicotomização, padronização, classes, duplicatas,
   texto, arrumação largo/longo) vira uma **trilha única, ordenada, capturável e
   reordenável**. A ordem é **lógica** (reordenar re-deriva tudo), não cronológica —
   dá para "voltar do futuro ao passado" e o pipeline fica como se sempre tivesse
   sido planejado. Essa trilha vira ao mesmo tempo a **Seção 0 (Métodos)** do
   relatório e espelha a unidade "Antes da análise" do livro. Nem os *recipes* do
   tidymodels, nem o fluxo do JASP/jamovi fecham **preparo → relatório → livro**.
2. **Modelo base/ramos (estrela).** Uma base tratada compartilhada e, dela, ramos
   `base_<analise>` por análise (um salto) — preparo específico sem intercalar com a
   análise (guarda contra p-hacking).
3. **Comunicação de Resultados como PROJETO.** Um estúdio único que reúne
   Mouse → Código → Relatório e entrega um `.docx` (tema Ocean, narrativa em PT) e um
   Projeto R `.zip`.
4. **Filosofia Viewer-first + narrativa automática em português** (`relatar_*`,
   `exibir_*`, tabelas Ocean), com o console cru mostrado ao menos uma vez para o
   aluno não se perder fora do ecossistema.
5. **Entrosamento real:** uma definição canônica por análise da qual a IDE gera o
   código e o livro deriva os exemplos; o EAPADados fornece os dados.
6. **Postura científica honesta:** log cronológico opcional (anti-p-hacking),
   pressupostos explícitos, "planejar a coleta é escolher o teste".
7. **Contexto de pesca e aquicultura** em todos os exemplos.
8. **Programação literária no fim do caminho.** O projeto-modelo e o Projeto R
   exportado são um único documento Quarto que analisa e comunica: o mesmo `.qmd`
   gera o Word para o leitor e o caderno HTML com o código. É o encontro do aluno
   com a programação, mas de forma literária.

**Frase-síntese do ecossistema (set/2026, para o prefácio do livro):** o
tratamento de dados como trilha reprodutível; o planejamento experimental e
observacional antes do primeiro teste; as análises por cliques, com o motor do R
rodando por baixo dos panos; e, no fim, o encontro com a programação, mas
literária: o mesmo documento que analisa é o que comunica. O aluno começa no mouse
e termina lendo, e escrevendo, código com texto em volta. **A CatalyseR deve ser
vista como um convite à programação, e não o contrário.**

**Reflexão de escopo (a regra de ouro da v1):** entra só o que já é dominado e
frequente; **o resto o usuário faz no Excel**. Crescer = adicionar uma entrada num
registro (tratamentos, análises), sem tocar no resto. Enxuto, exequível, mas já um
portfólio sólido.

## Estrutura do livro — a unidade "Antes da análise"

A **Unidade II · "Antes da análise"** reúne tudo o que precede o primeiro teste: o
capítulo de **planejamento da pesquisa** (planejar a coleta é escolher o teste) e, na
sequência, o de **análise exploratória** — este reorientado: não é "descrever por
descrever", e sim **preparar as análises seguintes**. Cada resumo e gráfico é o
rascunho de um teste adiante (boxplot → *t*, dispersão → regressão, tabela cruzada →
qui-quadrado). A ordem interna é **planejar → explorar**.

Esse recorte espelha, no livro, a **etapa de preparo compartilhada** da CatalyseR
(importar → arrumar → filtrar → tipar → recodificar, com dicotomização 0/1 quando a
análise exige) — uma etapa que deve ser **explícita e comum a todos os módulos**.
Ponto de entrosamento a reforçar no texto: uma planilha Excel bem-arrumada (*tidy*,
cada linha uma observação, cada coluna uma variável) chega **pronta** a esse painel de
seleção/filtragem/tipagem, sem retrabalho.

## Preparo de dados na CatalyseR — a Trilha (features implementadas)

O preparo evoluiu de "ilhas" para uma **Trilha de Preparo** capturável (pipeline
reprodutível): `dados_analise` = *replay* das etapas sobre a base. A ordem é
**lógica** (reordenar re-deriva tudo), não cronológica. Specs canônicas:
`catalyser/EVOLUCAO_TRATAMENTO_DADOS.md` (a trilha, ordem lógica × cronológica,
modelo base/ramos em estrela, fases) e `catalyser/MODULO_COMUNICACAO_RESULTADOS.md`
(o relatório integrado que consome o preparo como Seção 0).

Menus de preparo (em **Preparando Dados**):

- **Calcular / Reescalar Variável** (`mod_calcular.R`): variável calculada (modo
  guiado + expressão livre) e reescala por prefixo SI (k, M, m, µ…), sempre criando
  coluna nova.
- **Trilha de Preparo** (`mod_tratar.R` + `registro_tratamentos.R`): pipeline com
  **desenho ao vivo em SVG** e **6 tratamentos** — dados faltantes (NA:
  remover/imputar média/mediana/moda/constante), dicotomizar 0/1 (limiar numérico
  ou níveis categóricos), padronizar (z-score/centralizar/normalizar 0–1), classes
  de tamanho (binning igual/quantis), remover duplicatas (distinct), padronizar
  texto (squish/caixa/título). Cada tratamento é uma entrada do registro (contrato
  `rotulo`/`validar`/`aplicar`/`codigo`); **crescer = adicionar uma entrada**.
- **Arrumar** (empilhar/separar/alargar) e **Contingência** (ramo do qui-quadrado).

Escopo v1 (jul/2026): esses tratamentos cobrem o **frequente**; **qualquer outra
transformação o usuário faz no Excel**. Box-Cox, joins, datas e group/summarise
ficam para a versão avançada.

Modelo **base/ramos**: a Trilha produz a **base** compartilhada (todas as análises
leem); ramos `base_<analise>` (topologia em estrela, um salto) são sub-preparos por
análise — Fase 3. **Fases 1 e 2 já implementadas** (trilha linear + replay como
`dados_analise` global; leem a `base_resolvida` para não aplicar a trilha duas vezes).

Dataset de treino: `catalyser/inst/app/dados/Treino-Transformacoes.xlsx` (abas
`biometria`, `desembarques_largo`, `guia`) — bagunçado de propósito (NA, duplicatas,
texto inconsistente, escalas diversas, formato largo, coluna composta) para exercitar
todos os tratamentos; a aba `guia` mapeia feature → coluna.

## Capítulo de mapas (cap. 15) — única figura pré-gerada

O capítulo **"Criação de Mapas em R"** (`eapa/capitulos/capitulo15`) é o **único** cujo
gráfico **não renderiza sozinho** no Quarto: os chunks de mapa ficam com `#| eval:
false` (mostram só o código) e o resultado entra como **imagem estática**. Motivo: o
`geobr` baixa os limites do IBGE na hora do render (internet + pacotes pesados —
`geobr`, `sf`, `ggspatial`), o que fragilizaria a build automática (GitHub Pages). O
`leaflet` ficou **fora do livro** (é interativo, só HTML) — vive apenas na CatalyseR.

**Fluxo obrigatório antes de renderizar o livro:** rodar, a partir da pasta `eapa/`,
`source("images/gerar_mapa_cap15.R")` para (re)gerar `images/mapa_aquicultura_2023.png`
(coroplético da produção aquícola por estado, 2023). Requer o dataset `aquicultura_br`
do EAPADados já instalado. O `read_state()` do geobr **precisa do argumento `year`**
(ex.: `year = 2020`) — sem ele, dá erro de "argumento de comprimento zero".

**Guia do menu Mapas:** o arquivo `APOIO/mapas.md` (na pasta de apoio) é a especificação
canônica do menu **Mapas**. Escopo **v1 (set/2026) = 3 mapas estáticos** (`ggplot`/PNG):
**Coroplético · Pontos/estações · Bolhas proporcionais**. Organizam-se por propósito:
**analisar quantidades** (coroplético, bolhas) e **apoiar a amostragem** de pontos de
coleta (pontos/estações — este com nível de publicação: rótulos, grade em graus,
escala/Norte e inset de localização). Daqui até set/2026 só se **melhoram esses 3** —
nada de novo tipo de mapa. **Parqueados** (fora do menu, arquivos preservados e
`source()` comentado no `app.R`): **Densidade/heatmap** (`mod_mapa_densidade`),
`leaflet` interativo e o **raster ambiental isolado** (`mod_mapa_raster`). Krigagem e
cartograma seguem no backlog. Datasets: `aquicultura_br` (coroplético, real — Peixe-BR),
`estacoes_ictiofauna` (pontos/bolhas); `ocorrencias_peixes` (densidade, parqueado) e
`sst_costa_norte` (raster, parqueado) — estes três são **exemplos sintéticos** (B-020).

## Meta: 1ª edição até setembro de 2026

Escopo de v1 deliberadamente **enxuto e exequível**: entram apenas análises que o autor
**já domina e que já estão na CatalyseR**. Fácil de transitar, mas já um portfólio sólido.

- **Livro EAPA — 1ª edição:** capítulos com as análises já consolidadas.
- **CatalyseR — v1:** as análises dominadas, disponíveis no menu.
- **EAPADados — v1:** datasets de contexto documentados por domínio.
- **Comunicação de resultados (.docx) — v1:** exportação de relatório Word com narrativa
  automática em português (p-valor, IC, pressupostos) e tabelas `flextable` no tema
  Ocean Gradient. Cobre os módulos: estatística descritiva, teste t (uma amostra,
  independentes, pareadas) e regressão linear simples (coeficientes, R², resíduos).
- **Projeto-modelo — v1:** `relatorios/relatorio.qmd` renderizando do zero, com um
  exemplo completo (DIC de densidade de tilápia: ANOVA + Tukey + tendência).

Regra de escopo: ao propor incluir uma análise, verifique se ela já existe na CatalyseR
e se é de baixo esforço de implementação. Se não, registre como ideia para versões futuras.

### Motor de exportação (já prototipado)

O relatório `.docx` é gerado por um pipeline: a IDE reúne, num diretório temporário, o
template `.qmd` + `custom-reference.docx` + dados (`.rda`) + scripts, substitui as
variáveis e roda `quarto render --to docx`. As peças-semente já existem (de prototipagem
anterior) e devem ser integradas — idealmente nascendo do EAPADados ou de um gerador
comum, para que o livro espelhe o mesmo código:
- `relatar_teste_t()` — frase-relatório em português (com *d* de Cohen e interpretação).
- `mostrar_teste_t()` / `flextable_ocean()` — tabela estruturada no tema Ocean Gradient.
- `custom-reference.docx` — template Quarto→Word (TNR 12, justificado, A4 ABNT, sumário,
  títulos numerados, número de página).

## Convenções de entrosamento

1. **Análises (a verdade) vivem na CatalyseR.** O código que a IDE exporta é a forma
   canônica de cada análise.
2. **O livro espelha a CatalyseR** — exemplos reproduzem as análises da IDE, idealmente
   derivando do mesmo gerador de código.
3. **EAPADados = dados.** Datasets em `EAPADados/data/` (`.rda`), documentados em
   `EAPADados/R/dados.R`. Acessados por `data(nome)` ou `EAPADados::nome`.
4. **Meta de entrosamento real:** uma definição canônica de cada análise da qual a IDE
   gera o código e o livro deriva os exemplos.
5. **Versionamento:** cada consumidor declara `EAPADados (>= x.y.z)` e fixa com `renv`.

## Identidade visual (Ocean Gradient)

| Token | NAVY | TEAL | SEAFOAM | AMBER | CORAL |
|-------|------|------|---------|-------|-------|
| Hex   | #0F3B5F | #2E7D8F | #62B6B7 | #E89B3C | #E76F51 |

Tipografia: Cambria (títulos) + Calibri (corpo). Logo CatalyseR sobre fundo #01031A.
Exemplos contextualizados à pesca (ex.: regressão peso × comprimento por sexo).

## Convenção de tabelas (livro)

Duas funções do `EAPADados` apresentam tabelas; a escolha depende de a tabela ser
**referenciada** (citada por número) ou não:

- **`flextable_cinza()`** — saída-padrão no corpo do texto, para **mimetizar uma
  saída de console, porém organizada**: fonte monoespaçada, fundo cinza,
  centralizada e **sem linhas de grade**. Usar **sem legenda** (rótulo de chunk
  neutro, sem `tbl-cap`). Ex.: `arrumar_teste_t(teste) |> flextable_cinza()`.
- **`flextable_ocean()`** — para tabelas **referenciadas/numeradas** (citadas com
  `@tbl-...`): tema Ocean de marca, com rótulo `tbl-` + `tbl-cap`. É também o tema
  das tabelas no relatório `.docx` exportado pela CatalyseR.

Regra prática: tabela só para "ver o resultado" → `flextable_cinza()`; tabela que
você cita por número no texto → `flextable_ocean()` com legenda.

Complemento: `arrumar_teste_t()` recebe o objeto do `t.test()` (classe `htest`) e
devolve um `data.frame` enxuto em português; `exibir_teste_t()` é o atalho de
uma chamada que faz `arrumar_teste_t() |> flextable_cinza()` de uma vez.

Cores: a `flextable_cinza()` usa **fundo verde acinzentado** (sage: corpo
`#E7EFEA`, cabeçalho `#C5D8CF`), cabeçalho em negrito e sem linhas de grade. O
tom verde é proposital — distingue, de relance, três coisas: **(a)** uma
exibição de resultado no Viewer (verde sage), **(b)** um bloco de código/saída
de console (fundo cinza), e **(c)** uma tabela referenciada no tema Ocean
(`flextable_ocean()`, com legenda numerada).

## Filosofia de saída: Viewer por padrão, console uma vez

Mudança de filosofia adotada para o livro e a IDE: a saída-padrão de um teste é
a **tabela arrumada no Viewer** (`exibir_*`), não o despejo cru do console. O
objetivo é um ambiente mais amigável e moderno — legível, em português,
alinhado ao "do mouse ao código" e ao que a CatalyseR entrega. O console
continua sendo usado, mas com menos frequência.

Duas regras para isso não virar faca de dois gumes:

1. **O console cru aparece pelo menos uma vez, de propósito** — no capítulo onde
   cada análise é introduzida, mostra-se a saída bruta (ex.: `t.test()`) e
   explica-se o que cada parte significa. A partir daí, padroniza-se com
   `exibir_*`. Assim o aluno não fica perdido quando topar o console puro fora
   do ecossistema (ajuda do R, outro pacote, script fora do RStudio).
2. **A camada reprodutível mora embaixo** — `arrumar_*` devolve um `data.frame`
   que imprime em qualquer lugar (terminal, `.R` fora do RStudio); `exibir_*`/
   `flextable_*` é só a camada de apresentação (HTML/Viewer/Quarto). Mantenha
   sempre a `arrumar_*` por baixo da `exibir_*`.

Escopo: construir a família `arrumar_`/`exibir_` **conforme cada análise é
consolidada** (hoje: teste *t*; depois: descritiva, regressão), respeitando o
escopo enxuto da v1. Não prometer cobertura total antes da hora.

## Stack

- **CatalyseR:** Shiny; menus de análise; exporta Projeto R (.zip) com `.qmd`.
- **Livro:** Quarto book (`_quarto.yml`); capítulos `.qmd` espelhando a IDE; GitHub Pages.
- **EAPADados:** pacote R de dados — `usethis`, `roxygen2`, `testthat`; `R CMD check`.

## Inventário de análises (atualizado em set/2026)

**Já na IDE (v1):**
- *Preparo:* importação, empilhar/separar/alargar (Arrumar), calcular/reescalar,
  Trilha de Preparo (6 tratamentos), tabela de contingência.
- *Planejamento:* amostragem AAS/AEP/AS; planejamentos experimentais.
- *Descrição/exploração:* estatística descritiva, tabela de frequência, histograma,
  boxplot, pizza, dispersão, linhas, barras.
- *Regressão:* descobrir o modelo, linear simples, logística; não linear
  (exponencial, potência, von Bertalanffy, polinomial, logarítmica, logística).
  Linear múltipla: em desenvolvimento.
- *Testes paramétricos:* teste t, ANOVA de um fator, ANOVA de dois fatores com
  interação e ANCOVA (car/emmeans/effectsize).
- *Não paramétricos:* qui-quadrado (independência), Mann-Whitney, Wilcoxon, Kruskal-Wallis.
- *Multivariada:* PCA, agrupamentos (HCA).
- *Mapas:* coroplético, pontos/estações, bolhas.
- *Probabilidades:* distribuição normal, binomial.
- *Séries temporais:* a análise antiga saiu da Trilha na 0.3.28 (código em
  `PROJETOS_FUTUROS/`); o planejamento Monitoramento voltou na 0.3.56, e a análise
  Tendência no tempo entrou na 0.3.57.
- *Comunicação de Resultados* (casca).

**Candidatos fáceis e frequentes (2–3 entram na v1):**
- **Correlação (Pearson/Spearman)** — r, p-valor, IC; ponte natural dispersão →
  regressão. (lacuna mais clara)
- **Teste de normalidade (Shapiro-Wilk) + QQ-plot** — checagem de pressuposto,
  central ao livro.
- **Qui-quadrado de aderência / proporção esperada** (ex.: razão sexual 1:1) —
  domínio pesqueiro, fácil.
- **Intervalo de confiança (média/proporção)** — inferência fundamental.
- **Teste de proporções (prop.test)** — frequente.

**Planejado — Laboratório de Conceitos** (repurpose de "Calculando Probabilidades"):
pilar pedagógico com visualizadores interativos — TLC, Lei dos Grandes
Números, cobertura do IC, distribuição sob H0/p-valor, curvas z/t/F/qui-quadrado
(+ as distribuições Normal/Binomial atuais). Spec: `catalyser/MODULO_LABORATORIO_CONCEITOS.md`.

**Backlog (versão avançada):** regressão linear múltipla (finalizar), homogeneidade de variâncias (Levene/Bartlett), matriz de
correlação/heatmap, Box-Cox, joins/datas.

## Plano de trabalho (rumo a set/2026)

1. **Inventário.** Listar as análises já prontas na CatalyseR e confrontar com os
   capítulos do livro — o que já está coberto, o que falta escrever.
2. **Congelar o escopo de v1** nessas análises dominadas; o resto vira backlog.
3. **Espelhar.** Garantir que cada análise da IDE tenha capítulo correspondente no livro.
4. **Escopar o EAPADados** como pacote de dados; documentar datasets por domínio.
5. **Apontar consumidores** ao pacote (`EAPADados::` / `data(...)`); remover duplicatas.
6. **Fixar versões** (`renv`) e marcar as v1 (o projeto-modelo fica fora do `renv`,
   de propósito).
7. **Projeto-modelo → livro.** Decidir se vira capítulo ou apêndice de organização
   de projetos; o texto do livro segue a estrutura do modelo.

## Diretrizes para o agente

- A CatalyseR manda nas análises; o livro segue; o EAPADados fornece dados.
- Respeite o escopo de v1: só o que já está dominado e na IDE.
- No `EAPACaderno/`, simplicidade manda: sem infraestrutura, sem
  abstrações, sem dependência da CatalyseR, sem arquivos de agente lá dentro.
- Comente em português; mantenha os exemplos contextualizados à pesca e aquicultura.
