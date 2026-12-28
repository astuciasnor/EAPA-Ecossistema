# Avaliação de estoques e séries temporais

**Situação:** ideia, de 24/12/2026. Começa depois da V1 da Trilha, em colaboração
com quem trabalha com avaliação de estoques.

## Planejamento

- Monitoramento: série única, séries paralelas e série com covariável. **Pronto,**
  veio da Trilha.
  **Voltou à Trilha em 28/12/2026 (0.3.56):** a versão que vale é a de lá, em
  `TRILHA/inst/app/modules/mod_monitoramento.R`. A daqui fica como estava na saída.
- A planejar: amostragem de desembarques, com registro do esforço de pesca, e
  amostragem de comprimentos e idades.

## Análises

- Séries temporais: visualizar e suavizar, decomposição e autocorrelação
  (**prontas,** vieram da Trilha); previsão, com treino e teste (a fazer).
- Estoques: mortalidade, rendimento por recruta, captura por unidade de esforço
  (CPUE) padronizada e outros modelos da pesca.

A curva de Von Bertalanffy continua na Trilha.

## O que está em `da-trilha/`

Telas que funcionavam na Trilha 0.3.27 e saíram na 0.3.28:

| Pasta | Conteúdo |
|---|---|
| `modules/` | `mod_monitoramento.R` (planejamento) e `mod_series_temporais.R` (análise) |
| `tests/` | os testes das duas telas; rodavam a partir de `inst/app` da Trilha |
| `www/` | as figuras do Monitoramento |
| `docs/`, `skill/` | as revisões e o padrão aprovado da tela |

**O que voltou à Trilha em 28/12/2026 (0.3.56):** `mod_monitoramento.R`, as figuras, os
testes, as revisões e a skill, com correções. `mod_series_temporais.R` não voltou: a
Trilha terá só uma análise simples de tendência. Previsão, ARIMA e estoques continuam
deste projeto. Nada foi apagado daqui.

A tela do Monitoramento ainda usa os arquivos `planejamento-observacional.css` e
`.js` da Trilha. As linhas que as ligavam ao
`app.R` e ao guia de escolha estão no histórico da Trilha, no commit da 0.3.28.
