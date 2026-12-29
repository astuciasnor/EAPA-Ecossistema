---
name: redacao-eapa
description: Use ao escrever ou revisar qualquer texto do livro "Estatística Aplicada à Pesca e Aquicultura com R" (EAPA), como capítulos, prefácio e introdução, ou qualquer prosa técnica em PT-BR que precise soar natural, envolvente e conversacional. Codifica a voz do livro, a estrutura padrão de capítulo, o entrosamento com a Trilha e a ClaRa, a identidade visual Ocean Gradient e um checklist de revisão. Gatilhos - livro EAPA, capítulo, prefácio, introdução, redação técnica, "do mouse ao código", Trilha, ClaRa.
---

# Redação EAPA: escrever técnico com voz humana

Guia para redigir o livro **Estatística Aplicada à Pesca e Aquicultura com R**.
Objetivo: rigor técnico com linguagem **natural, envolvente e conversacional**
em PT-BR. Modelo de tom: `capitulos/capitulo01/intro.qmd`. Modelo de capítulo de
análise: `capitulos/capitulo09/anova_estudos_observacionais_experimentais.qmd`,
pela estrutura (o código dele ainda é o antigo até a sessão do Cap. 10). A ordem do
trabalho está em `eapa/PLANO_LIVRO.md`.

## Quando usar
Sempre que escrever ou revisar capítulo, prefácio ou introdução do livro EAPA, ou
qualquer prosa técnica que deva soar humana, não de manual.

## A voz (o mais importante)
- **Converse com uma pessoa.** Trate o leitor por "você". Tom caloroso, sem
  solenidade acadêmica.
- **Frases curtas e ritmo variado.** Leia em voz alta; se travar, reescreva.
- **Poucos travessões.** Ponto, vírgula ou dois-pontos quase sempre resolvem.
- **Mostre, não decrete.** Em vez de "é importante notar que...", conte a cena.
- **Jargão só com tradução** na primeira aparição.
- **Analogias do cotidiano** (cozinha, restaurante, feira, pesca) para criar
  intuição antes da fórmula.
- Curiosidade e humor leve são bem-vindos; condescendência, nunca.

## Os quatro pilares
1. **Do mouse ao código:** conduza o leitor da tela até o R, sem susto.
2. **Contexto da pesca e da aquicultura:** exemplos reais, com os amazônicos em destaque.
3. **Reprodutível:** código que roda, caminhos relativos, do dado ao relatório.
4. **Aberto:** recursos pensados para compartilhar e contribuir.

## Entrosamento (a regra de ouro)
- A análise "verdade" vive na **Trilha**; o **livro segue** os nomes de telas e
  de funções dela. Não use CatalyseR nem EAPADados.
- Caminho de menu se escreve **Menu › Tela**, com o nome exato da tela.
- Dados **sempre** da ClaRa: `carregar_dados("nome")`. Nada de `iris`/`mtcars`.
- Use as **funções da ClaRa**: a análise (`comparar_medias()`,
  `relacionar_variaveis()`...), a figura (`grafico_*()`), as tabelas
  (`exibir_teste()`, `exibir_resumo()`), o efeito (`medir_efeito()`) e as frases
  (`escrever_resultados()`).
- As escolhas vão escritas na chamada (`variancias_iguais = TRUE`,
  `alternativa = "bilateral"`), com os rótulos em português.
- **O R comum aparece uma vez por análise**, com a saída crua explicada
  (`t.test()`, `aov()`...). Depois, a ClaRa. Para o resto, `mostrar_codigo = TRUE`.
- A Trilha exporta o **Projeto R** (`R/analise.R` e `relatorios/relatorio.qmd`).
  O **Word nasce no RStudio**, no Render; a Trilha não gera `.docx`.

## Estrutura padrão de um capítulo
1. **Gancho:** `::: {.callout-note .destaque icon=false}` com `## <pergunta>`
   e uma cena real ("Já passou por isso?").
2. **Contexto + dados:** o problema, o conjunto da ClaRa e a unidade de observação.
3. **Por dentro da conta:** intuição e teoria com analogia, antes do "botão".
4. **Na Trilha, na ClaRa e no R comum:** o caminho no menu, a chamada, a figura e
   a tabela.
5. **Pressupostos e diagnósticos** (quando aplicável).
6. **Relato:** `> ` + `` `r textos$teste` ``, de `escrever_resultados()`.
7. **Da significância à decisão:** o que fazer na prática (custo, manejo).
8. **Fechamento:** callout "Resumo do capítulo" + "Para praticar" (2 a 3 itens).

## Forma (Quarto/Markdown)
- **Prosa em parágrafos.** Nada de listas onde cabe uma frase; títulos com
  parcimônia; negrito só para termos-chave; itálico para *t*, *p*, *F* e nomes
  científicos.
- **Tabelas de resultado:** `exibir_teste()` e `exibir_resumo()`. Tabelas em
  markdown com `tbl-colwidths` e alinhamento à esquerda (`:---`).
- **Figuras:** legenda que diz o que é cada ponto; rótulo `{#fig-...}` e
  referência com `@fig-...`; citar a fonte quando houver.
- **Equações:** `$...$` na linha e `$$...$$` em destaque; rótulos em português;
  no texto corrido, decimais com vírgula.
- **Números do texto:** saem do código sempre que der; os digitados se conferem
  contra a saída.
- **Acentuação PT correta**, sempre.

## Identidade visual Ocean Gradient
Paleta: NAVY `#0F3B5F`, TEAL `#2E7D8F`, SEAFOAM `#62B6B7`, AMBER `#E89B3C`,
CORAL `#E76F51`. Cabeçalho navy nas tabelas; capa e figuras coerentes.

## Anti-padrões (cara de IA: evitar)
- "Em suma", "vale ressaltar", "é importante notar", "no mundo de hoje".
- Lista em tudo; um título por parágrafo; negrito demais; travessão em toda frase.
- Parágrafos-bloco gigantes; tom de manual seco.
- Exemplos genéricos (iris, mtcars).
- Conclusão que só repete o que já foi dito.

## Checklist antes de fechar
- [ ] Abre com gancho real e específico (não genérico)?
- [ ] Usa dados e funções da ClaRa, e os nomes atuais das telas da Trilha?
- [ ] Faz a ponte "do mouse ao código"?
- [ ] Explica a intuição antes do código, e mostra o R comum uma vez?
- [ ] Tom conversacional, frases curtas e variadas, sem cara de IA?
- [ ] Tabelas e figuras no padrão Ocean, com legenda e fonte?
- [ ] Fecha com resumo + "Para praticar"?
- [ ] Acentuação e itálicos (*t*, *p*, espécies) corretos?
- [ ] O capítulo foi gerado em HTML e olhado na tela?
