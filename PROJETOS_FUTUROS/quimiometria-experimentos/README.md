# Quimiometria e planejamento de experimentos

**Situação:** ideia, de 24/12/2026. Começa depois da V1 da Trilha.

**Para quem:** quem trabalha com dados espectroscópicos e com otimização de
processos.

## Planejamento

- Experimentos: fatoriais fracionados e planejamento de superfície de resposta
  (composto central, Box-Behnken).
- Calibração: quantas amostras, que faixa cobrir, réplicas, e a separação entre
  calibração e validação antes da análise.

## Análises

- Pré-tratamento de espectros (suavização, derivadas, correção de espalhamento).
- PCA exploratória e amostras anômalas.
- Regressão PLS: número de componentes, validação cruzada e validação externa.
- Superfície de resposta: ajuste, falta de ajuste e ponto ótimo.

Pacotes do CRAN a avaliar: `pls`, `prospectr`, `mdatools`, `rsm`, `FrF2`.

## Fronteira com a Trilha

O modelo de superfície de resposta entra na regressão múltipla da Trilha. O
planejamento dele, e tudo o mais desta lista, fica aqui.
