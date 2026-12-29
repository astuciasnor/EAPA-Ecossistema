Sys.setlocale("LC_ALL", "Portuguese_Brazil.utf8")
source("catalyser/inst/app/modules/mod_planejamento_observacional.R", encoding = "UTF-8")
sitios <- data.frame(sitio = c("I1", "I2", "I3", "C1", "C2", "C3"), condicao = rep(c("Impacto", "Referência"), each = 3))
campanhas <- data.frame(campanha = c(paste0("A", 1:6), paste0("D", 1:6)), periodo = rep(c("Antes", "Depois"), each = 6))
for (tipo in c("baci", "ba", "ci")) {
  s <- if (tipo == "ba") sitios[1:3, ] else sitios
  c <- if (tipo == "ci") campanhas[7:12, ] else campanhas
  p <- desenhar_plano_impacto(s, c, 3, tipo)
  ggplot2::ggsave(paste0("APOIO/revisao-planejamento-impacto/previa_", tipo, ".png"), p, width = 11, height = 7.5, dpi = 120)
}
p <- desenhar_plano_impacto(sitios[c(1, 4), ], campanhas[c(1, 7), ], 1, "baci")
ggplot2::ggsave("APOIO/revisao-planejamento-impacto/previa_minima.png", p, width = 10, height = 6.1, dpi = 120)
cat('OK: renderizados BACI, BA, CI e plano minimo.\n')
quit(save = 'no', status = 0, runLast = FALSE)
