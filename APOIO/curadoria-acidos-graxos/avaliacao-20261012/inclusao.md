# Inclusão da truta-do-lago — 12/10/2026

Substituição autorizada pelo autor após a avaliação da PCA e do biplot.

- EAPADados 0.1.15: `truta_acidos_graxos` substitui `cabritos_fa_coltro`.
- ClaRa 0.16.0: D18 passa de `cabritos_acidos_graxos` para `truta_acidos_graxos`, preservando o código. A substituição manteve as 60 entradas então existentes, sem interferir em inclusões simultâneas de outros conjuntos.
- Base: semana 12, 60 peixes agregados por média em 21 aquários, sete dietas; 27 ácidos em porcentagem e quatro metadados, total de 31 colunas.
- Fontes originais preservadas e conferidas por SHA256. Dados de cabritos permanecem no arquivo histórico, sem objeto ativo. O preparo antigo do D18 foi desativado para não recolocar cabritos no catálogo.
- Ajuda dos dois objetos gerada pelo roxygen2, com dicionário completo, licença CC BY 4.0, fonte, adaptações e limitações.
- Inventário XLSX: 22 células autorizadas nas duas linhas de D18/L007. Conferência contra a cópia anterior confirmou preservação de valores e estilos das demais células, painéis e componentes do arquivo. Alterações anteriores do autor foram preservadas. JSON atualizado com histórico da substituição; totais globais em bytes continuam explicitamente históricos.

## Verificação

- Objetos idênticos nos dois pacotes, com 4.728 bytes cada.
- Médias em R conferidas contra a avaliação Python por aquário, tolerância 10⁻¹².
- `prcomp(scale. = TRUE)` reproduziu PC1 = 46,5339676646% e PC2 = 21,7363184608%.
- Testes específicos já existentes do catálogo: 421 passaram, sem falhas ou avisos.
- EAPADados: construção e R CMD check --no-manual, Status: OK.
- ClaRa: construção e R CMD check --no-manual, sem erros ou notas, com o aviso já conhecido de caracteres não ASCII no código das funções. Testes: 628 passaram, oito foram pulados por ausência do fornecedor opcional FSAdata. O check usou `_R_CHECK_FORCE_SUGGESTS_=false`; não valida esses oito conjuntos externos nesta máquina.
- Os checks foram feitos nos arquivos construídos desta inclusão, antes de alterações simultâneas e alheias em outros conjuntos. Nenhuma dessas alterações alheias foi revertida.

## Referência aprovada para análise futura

O autor quer um biplot semelhante em R quando for desenvolvida a análise. A figura e a receita permanecem em `pca-truta/biplot_semana12.png`, `pca-truta/parecer-pca.md` e `ClaRa-dados/data-raw/D18_truta_dietas/FICHA.md` (caminho a partir da raiz do ecossistema).

Preservar: médias das UEs, 27 ácidos no cálculo, oito setas bem representadas no plano para leitura, cores/formas por dieta e todas as amostras incluídas. A inclusão verificou os cálculos em R; o desenho definitivo em R ficou para o trabalho futuro solicitado pelo autor.

Nenhum commit, publicação remota ou instalação global dos pacotes foi feito nesta inclusão.
