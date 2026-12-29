# Confere a instalação direta, com dependências já presentes, sem mudar a
# biblioteca usada pelo autor. Não certifica o download de dependências novas.
Sys.setlocale("LC_CTYPE", "Portuguese_Brazil.utf8")
Sys.setenv(LC_ALL = "Portuguese_Brazil.utf8", LANG = "Portuguese_Brazil.utf8")
Sys.setenv(PATH = paste(
  R.home("bin"), file.path(Sys.getenv("SystemRoot"), "System32"),
  Sys.getenv("SystemRoot"), sep = .Platform$path.sep
))
stopifnot(all(Sys.which(c("make", "gcc")) == ""))
biblioteca_teste <- file.path(tempdir(), "catalyser-sem-rtools")
dir.create(biblioteca_teste)
remotes::install_local(
  "D:/Claude/EAPA-Ecossistema/CATALYSER",
  lib = biblioteca_teste, dependencies = FALSE,
  build = FALSE, force = TRUE, upgrade = "never", type = "source"
)
.libPaths(c(biblioteca_teste, .libPaths()))
ns <- asNamespace("catalyser")
stopifnot(
  normalizePath(getNamespaceInfo(ns, "path")) ==
    normalizePath(file.path(biblioteca_teste, "catalyser")),
  exists("exploracao_tipos", envir = ns, inherits = FALSE)
)
cat("OK: instalação direta e namespace atual, sem make ou gcc no PATH\n")
