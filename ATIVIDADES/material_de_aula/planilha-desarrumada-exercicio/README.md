# Planilha desarrumada: treino de importar e preparar

**Não apagar. Faz parte das aulas.** Criada na sessão 22 da Trilha (28/12/2026).

`Coleta-desarrumada.xlsx` e `Coleta-desarrumada.csv` são a mesma planilha **fictícia** de medidas de peixes, com os erros que
aparecem nas planilhas de campo. O CSV usa ponto e vírgula e vírgula decimal, como o Excel brasileiro grava.

## Como usar

Entregue um dos arquivos aos alunos. Cada um o importa em **Preparar Dados > Importar Dados**, no campo do arquivo,
como faria com a própria planilha, e resolve os pontos que a tela aponta.

## Gabarito

| O que está errado | Onde se resolve |
|---|---|
| Título e linhas vazias acima dos nomes, que estão na linha 5 | A Trilha reconhece sozinha |
| Traço e NA escritos, e uma coluna vazia no fim | A Trilha reconhece sozinha |
| Linha "Total" no fim | Excel: apagar e importar de novo |
| Data 31/02/2026, que não existe | Excel, ou Recodificar categorias: 28/02/2026 |
| Duas colunas "Peso (g)": peixe inteiro e eviscerado | Renomear variáveis |
| Números com vírgula guardados como texto | Definir tipos |
| 3 peixes digitados duas vezes | Limpeza: Remover duplicatas, pelo número do peixe |
| Espécie com espaço, maiúscula e hífen variando | Limpeza: Padronizar texto |
| Peso 0, que quer dizer "não medido" | Limpeza: Marcar valor como ausente |
| Três leituras de idade lado a lado | Empilhar, se a análise pedir |

Linhas: 52 com o total, 51 sem ele, 48 sem as repetidas e 45 sem os peixes sem peso. No fim são três espécies:
16 Corvina, 15 Pescada Amarela e 14 Pescada Gó.

## Onde mais ela está

Os testes automáticos da Trilha usam uma cópia, em `TRILHA/inst/app/tests/dados/`, que também não se apaga. As
duas são geradas por `TRILHA/tools/gerar_planilha_desarrumada.R`.
