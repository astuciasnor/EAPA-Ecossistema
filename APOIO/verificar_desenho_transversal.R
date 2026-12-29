# Conferência visual do desenho sem depender de respostas observadas.
# Rodar da pasta-mãe com Rscript; as prévias ficam fora da aplicação.
Sys.setlocale("LC_CTYPE", "Portuguese_Brazil.utf8")
source("catalyser/inst/app/modules/mod_planejamento_observacional.R", encoding = "UTF-8")
pasta <- "APOIO/revisao-planejamento-transversal-alinhado"
dir.create(pasta, recursive = TRUE, showWarnings = FALSE)
salvar <- function(nome, grupos, n, pools, fator, respostas) {
  resumo <- data.frame(Grupo = grupos, UAs = n, `Itens por UA` = pools,
    `Itens previstos` = n * pools, check.names = FALSE)
  grafico <- desenhar_plano_transversal(resumo, fator, respostas)
  ggplot2::ggsave(file.path(pasta, paste0(nome, ".png")), grafico,
    width = 12, height = max(7.5, 4 + length(grupos) * 0.65), dpi = 150, bg = "white")
}
salvar("amostras_agua", c("Estuário interno", "Estuário externo", "Costa"),
  c(4, 12, 7), c(1, 3, 5), "ambiente", c("salinidade", "turbidez", "nitrogenio"))
salvar("item_unico", "Local de referência", 1, 1, "local", character())
salvar("pool_grande", c("Área A", "Área B"), c(12, 8), c(50, 50), "área",
  c("oxigenio", "temperatura", "turbidez", "condutividade"))
salvar("dois_fatores", c("Área A · Seca", "Área A · Chuvosa", "Área B · Seca", "Área B · Chuvosa"),
  c(5, 8, 4, 6), c(1, 2, 3, 3), "área × estação", "concentracao")
cat("Prévias do desenho transversal conferidas.\n")
