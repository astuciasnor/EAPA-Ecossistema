from pathlib import Path
import shutil, hashlib, json, re

root=Path('D:/Claude/EAPA-Ecossistema')
source=Path('C:/Users/evaldoms/Downloads/The Full Dataset.xlsx')
sha=hashlib.sha256(source.read_bytes()).hexdigest()
eapa=root/'EAPADados';clara=root/'ClaRa-dados'
record=clara/'data-raw/D18_truta_dietas';(record/'fonte').mkdir(parents=True,exist_ok=True)
raw=eapa/'data-raw/truta_acidos_graxos';raw.mkdir(parents=True,exist_ok=True)
for dest in [raw/'The Full Dataset.xlsx',record/'fonte/The Full Dataset.xlsx']:
    shutil.copy2(source,dest)
    (dest.parent/'SHA256.txt').write_text(sha+'  The Full Dataset.xlsx\n',encoding='utf-8')
orig=['C12:0','C14:0','C15:0','C16:0','C16:1n-9','C16:1n-7','C17:0','C17:1','C18:0','C18:1n-9','C18:1n-7','C18:2n-6','C18:3n-3','C18:4n-3','C20:0','C20:1','C20:2n-6','C20:3n-6','C20:4n-6','C20:3n-3','C20:4n-3','C20:5n-3','C22:0','C22:4n-6','C22:5n-6','C22:5n-3','C22:6n-3']
names=[x.lower().replace(':','_').replace('-','')+'_pct' for x in orig]
recipe='''# Semana final do ensaio. Cada aquário recebeu uma única dieta sorteada.
# Os peixes são subamostras; a média de cada aquário dá uma linha por UE.
arquivo <- file.path(pasta_fonte, "The Full Dataset.xlsx")
hash <- digest::digest(file = arquivo, algo = "sha256")
stopifnot(identical(hash, "HASH"))
brutos <- as.data.frame(readxl::read_excel(arquivo, sheet = "FAS as percentage"))
names(brutos) <- trimws(names(brutos))
semana <- suppressWarnings(as.numeric(brutos$Week))
peixes <- brutos[!is.na(semana) & semana == 12, ]
acidos_originais <- c(ORIG)
nomes_acidos <- c(NAMES)
stopifnot(nrow(peixes) == 60L, !anyDuplicated(peixes[["Sample Name"]]),
          !anyNA(peixes[acidos_originais]),
          all(as.matrix(peixes[acidos_originais]) >= 0))
aquarios <- sort(unique(as.integer(peixes$Aquarium)))
medias <- do.call(rbind, lapply(aquarios, function(id) {
  amostras <- peixes[peixes$Aquarium == id, ]
  stopifnot(length(unique(amostras[["Diet Abbv."]])) == 1L)
  colMeans(amostras[acidos_originais])
}))
colnames(medias) <- nomes_acidos
siglas <- c("B", "D", "S", "B:D", "B:S", "S:D", "B:S:D")
rotulos <- c("quironomideos", "dafnias", "camaroes", "quironomideos_dafnias",
             "quironomideos_camaroes", "dafnias_camaroes", "tres_presas")
dieta_aquario <- vapply(aquarios, function(id) {
  unique(peixes[["Diet Abbv."]][peixes$Aquarium == id])
}, character(1))
truta_acidos_graxos <- data.frame(
  id_aquario = as.character(aquarios),
  dieta = factor(dieta_aquario, levels = siglas, labels = rotulos),
  semana = rep(12L, length(aquarios)),
  n_peixes = vapply(aquarios, function(id) sum(peixes$Aquarium == id), integer(1)),
  medias, check.names = FALSE
)
# O valor extremo TL10884v continua incluído na média do aquário 39.
stopifnot(identical(dim(truta_acidos_graxos), c(21L, 31L)),
          !anyNA(truta_acidos_graxos),
          identical(as.integer(table(truta_acidos_graxos$dieta)), rep(3L, 7)),
          sum(truta_acidos_graxos$n_peixes) == 60L,
          max(abs(rowSums(truta_acidos_graxos[nomes_acidos]) - 100)) < 1e-10)
save(truta_acidos_graxos, file = "data/truta_acidos_graxos.rda", compress = "xz")
'''.replace('HASH',sha).replace('ORIG',', '.join(json.dumps(x) for x in orig)).replace('NAMES',', '.join(json.dumps(x) for x in names))
(eapa/'data-raw/truta_acidos_graxos.R').write_text('pasta_fonte <- "data-raw/truta_acidos_graxos"\n'+recipe,encoding='utf-8')
clara_recipe='pasta_fonte <- "data-raw/D18_truta_dietas/fonte"\n'+recipe+'''
# D18 mantém seu código e passa a apontar para o novo objeto autorizado.
load("data/catalogo_dados.rda")
antes <- nrow(catalogo_dados)
stopifnot(antes >= 18L, sum(catalogo_dados$codigo == "D18") == 1L,
          catalogo_dados$nome[catalogo_dados$codigo == "D18"] %in%
            c("cabritos_acidos_graxos", "truta_acidos_graxos"))
novo <- as.data.frame(jsonlite::fromJSON("data-raw/D18_truta_dietas/metadados.json"),
                      stringsAsFactors = FALSE)
stopifnot(setequal(names(novo), names(catalogo_dados)))
novo$linhas <- as.integer(novo$linhas)
novo$colunas <- as.integer(novo$colunas)
for (coluna in names(novo)[vapply(novo, is.character, logical(1))]) {
  novo[[coluna]] <- iconv(novo[[coluna]], from = "UTF-8", to = "latin1")
  stopifnot(!anyNA(novo[[coluna]]))
}
catalogo_dados[catalogo_dados$codigo == "D18", ] <- novo[names(catalogo_dados)]
stopifnot(nrow(catalogo_dados) == antes, !anyDuplicated(catalogo_dados$nome))
save(catalogo_dados, file = "data/catalogo_dados.rda", compress = "xz")
'''
(record/'preparar.R').write_text(clara_recipe,encoding='utf-8')

metadata=dict(codigo='D18',registro='D18_truta_dietas',nome='truta_acidos_graxos',nome_eapadados='truta_acidos_graxos',rotulo='Truta-do-lago: dietas e ácidos graxos',titulo='D18 - Truta-do-lago: dietas e ácidos graxos',natureza='real',origem='Mendeley Data; Happel et al. (2021), versão 2',unidade_amostral='aquário (UE); média dos peixes da semana 12',linhas=21,colunas=31,analises='PCA; Agrupamento hierárquico; Exploração de dietas',analise_principal='PCA',palavras_chave='truta; aquicultura; nutrição; ácidos graxos; dietas',verbo_clara='',licenca='CC BY 4.0; autoria e adaptação identificadas',referencia='Happel, A.; Pike, J.; Rinchard, J.; Czesny, S. (2021). Testing Fatty Acid Based Diet Estimation Models using Diets Composed of Natural Prey Items. Mendeley Data V2. DOI 10.17632/n6nmfpkpc5.2',situacao='Inclusão aprovada em 12/10/2026; fonte e médias conferidas; sobrevivência baixa/desigual e extremo mantido',fonte_dados='clara')
(record/'metadados.json').write_text(json.dumps(metadata,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

items=[('id_aquario','Identificador original do aquário, como texto; unidade experimental.'),('dieta','Fator com sete dietas; nomes e composições descritos nos detalhes.'),('semana','Semana 12, final do ensaio; inteiro constante para identificar o recorte.'),('n_peixes','Número de peixes analisados no aquário, de 1 a 4; subamostras, não UEs adicionais.')]
for old,new in zip(orig,names):
    extra={'C20:5n-3':' (EPA)','C22:5n-3':' (DPA n-3)','C22:6n-3':' (DHA)'}.get(old,'')
    items.append((new,f'Média de {old}{extra}, em porcentagem dos ácidos graxos quantificados no corpo inteiro dos peixes.'))
doc="""#' Truta-do-lago: ácidos graxos sob sete dietas experimentais
#'
#' Perfis de ácidos graxos de juvenis de Salvelinus namaycush, na semana 12
#' de um ensaio alimentar. Cada linha representa a média de um aquário,
#' a unidade experimental que recebeu a dieta; peixes são subamostras.
#'
#' @format Um data.frame com 21 linhas e 31 colunas:
#' \\describe{
"""
for name,description in items:doc+=f"#'   \\item{{{name}}}{{{description}}}\n"
doc+='''#' }
#'
#' @details
#' Sete dietas foram sorteadas entre 21 aquários, três por dieta. As dietas
#' são quironomideos (B), dafnias (D), camaroes (S), quironomideos_dafnias
#' (B:D), quironomideos_camaroes (B:S), dafnias_camaroes (S:D) e tres_presas
#' (B:S:D). As misturas de duas presas têm proporção 1:1 e a de três, 1:1:1,
#' em massa seca. B designa larvas de Chironomus spp.; D, Daphnia spp.;
#' S, Palaemonetes spp. As presas foram moídas e peletizadas.
#'
#' A fonte contém 236 perfis: 21 amostras de dietas, 30 peixes iniciais e 185
#' peixes tratados. Esta adaptação seleciona os 60 peixes da semana 12 e
#' calcula as médias aritméticas dos 27 ácidos por aquário. Não houve
#' exclusão de amostras, imputação ou renormalização. O valor extremo de
#' C20:3n-3 em TL10884v foi mantido na média do aquário 39.
#'
#' A sobrevivência foi baixa e desigual; os perfis finais descrevem os
#' sobreviventes. Há somente três UEs por dieta. A análise de porcentagens
#' requer atenção à natureza composicional. Para PCA, selecionar somente
#' os 27 ácidos (colunas terminadas em _pct), nunca semana, n_peixes ou ID.
#' Uma PCA padronizada deste recorte representa 46,53 e 21,74 por cento
#' da variância nos dois primeiros componentes, respectivamente.
#'
#' @source
#' Happel, A.; Pike, J.; Rinchard, J.; Czesny, S. (2021). Testing Fatty Acid
#' Based Diet Estimation Models using Diets Composed of Natural Prey Items.
#' Mendeley Data, versão 2. DOI: 10.17632/n6nmfpkpc5.2.
#' https://data.mendeley.com/datasets/n6nmfpkpc5/2
#' Dados sob CC BY 4.0: https://creativecommons.org/licenses/by/4.0/ .
#' Adaptação didática EAPA: recorte da semana 12, médias por aquário,
#' tradução das dietas e padronização dos nomes de variáveis.
#'
#' @examples
#' data(truta_acidos_graxos)
#' acidos <- grep("_pct$", names(truta_acidos_graxos), value = TRUE)
#' pca <- prcomp(truta_acidos_graxos[acidos], scale. = TRUE)
#' summary(pca)
#'
#' @docType data
#' @keywords datasets
"truta_acidos_graxos"
'''
(eapa/'R/data_truta_acidos_graxos.R').write_text(doc,encoding='utf-8')
(clara/'R/dados_truta_acidos_graxos.R').write_text(doc,encoding='utf-8')
ficha='''# D18 — Truta-do-lago: dietas e ácidos graxos

Substituição de `cabritos_acidos_graxos`/`cabritos_fa_coltro` aprovada pelo autor em 12/10/2026. Objeto atual nos dois pacotes: `truta_acidos_graxos`. O catálogo da ClaRa permanece com 60 entradas.

## Fonte e adaptação

Happel, Austin; Pike, Jeremy; Rinchard, Jacques; Czesny, Sergiusz (2021). *Testing Fatty Acid Based Diet Estimation Models using Diets Composed of Natural Prey Items*. Mendeley Data, V2. DOI: https://doi.org/10.17632/n6nmfpkpc5.2 . Licença CC BY 4.0. Arquivo original `fonte/The Full Dataset.xlsx`, sem alterações, com hash em `fonte/SHA256.txt`.

Sete dietas com quironomídeos, dáfnias e camarões: presas isoladas, misturas 1:1 e mistura 1:1:1 em massa seca. Cada dieta foi sorteada para três aquários. Recorte didático: semana 12; 60 peixes agregados por média aritmética nos 21 aquários. 31 colunas: ID, dieta, semana, número de peixes e 27 ácidos em porcentagem. Não misturar os tempos como novas UEs nem incluir metadados na PCA.

O preparo R confere o hash e as dimensões, preserva todos os peixes da semana 12 e verifica as somas de porcentagens. Não há imputação, correção de extremos ou seleção de ácidos pela separação dos grupos. `n_peixes` informa subamostragem desigual, não novas réplicas. Dicionário completo na ajuda `?truta_acidos_graxos`.

Limitações: três UEs por dieta, sobrevivência baixa/desigual, porcentagens composicionais e valor extremo TL10884v mantido na média do aquário 39. A base não comprova diferença estatística entre os sete tratamentos. Fonte aberta não substitui validação dos cromatogramas.

## Biplot aprovado e próximo trabalho

O autor aprovou visualmente o biplot exploratório da semana 12 e pediu tentar reproduzi-lo em R quando for feita a análise. Referência: `APOIO/curadoria-acidos-graxos/avaliacao-20261012/pca-truta/biplot_semana12.png`, na raiz do ecossistema; detalhes em `parecer-pca.md` na mesma pasta.

Receita da referência: PCA dos 27 ácidos em porcentagem, com centralização e escala por desvio-padrão; 21 médias de aquários; cores e formas por dieta, nenhuma amostra excluída. PC1 = 46,5339677%, PC2 = 21,7363185%. Exibir oito setas com maior cos² no plano sem retirar as demais variáveis do cálculo. Escores divididos pelo DP de cada PC; setas de correlação multiplicadas por 1,7; não usar elipses com três UEs por grupo. Sinais dos eixos são arbitrários. Paleta Ocean ampliada para sete dietas; rótulos EPA, DPA n-3 e DHA.

O gráfico definitivo em R fica para o trabalho de análise, conforme solicitado. A inclusão dos dados usa R e sua PCA foi conferida com `prcomp()`.
'''
(record/'FICHA.md').write_text(ficha,encoding='utf-8')
(raw/'LEIA-ME.md').write_text(ficha.replace('fonte/',''),encoding='utf-8')
# Preserve the old source folder as historical evidence, but stop reactivation.
old=clara/'data-raw/D18_cabritos_dietas'
(old/'preparar.R').write_text('stop("D18 foi substituído por truta_acidos_graxos. Execute data-raw/D18_truta_dietas/preparar.R.", call. = FALSE)\n',encoding='utf-8')
oldf=old/'FICHA.md';text=oldf.read_text(encoding='utf-8');oldf.write_text('> Histórico: substituído por D18_truta_dietas em 12/10/2026. Não reativar no catálogo.\n\n'+text,encoding='utf-8')
# The shared legacy preparation must not recreate the removed dataset.
p=eapa/'data-raw/preparar_dados.R';s=p.read_text(encoding='utf-8')
s=re.sub(r'# cabritos_fa_coltro -[^\n]*\n.*?usethis::use_data\(cabritos_fa_coltro, overwrite = TRUE\)', '# truta_acidos_graxos - semana 12, médias por aquário (Happel et al. 2021)\nsource("data-raw/truta_acidos_graxos.R")',s,flags=re.S)
p.write_text(s,encoding='utf-8')
for package,version in [(eapa,'0.1.15'),(clara,'0.16.0')]:
    p=package/'DESCRIPTION';s=p.read_text(encoding='utf-8');s=re.sub(r'^Version: .*$', 'Version: '+version,s,flags=re.M)
    s=s.replace("'dados_cabritos_acidos_graxos.R'","'dados_truta_acidos_graxos.R'")
    p.write_text(s,encoding='utf-8')
news=clara/'NEWS.md';news.write_text('# clara 0.16.0\n\n- D18: `truta_acidos_graxos` (Happel et al., Mendeley Data V2, CC BY 4.0) substitui `cabritos_acidos_graxos`, por decisão do autor. Semana 12, 21 aquários, sete dietas e 27 ácidos; 31 colunas. Fontes originais e preparo em R preservados. Catálogo mantém 60 conjuntos. Biplot exploratório aprovado como referência para futura reprodução em R.\n\n'+news.read_text(encoding='utf-8'),encoding='utf-8')
p=clara/'data-raw/CANDIDATOS_SUBSTITUICAO.md';s=p.read_text(encoding='utf-8');s=s.replace('D17 (salmouras) e D18 (nutrição de cabritos), herdados do\nEAPADados, também podem entrar na avaliação temática. Nenhum foi removido.', 'D17 (salmouras), herdado do EAPADados, permanece na avaliação temática.\nD18 foi substituído por `truta_acidos_graxos` em 12/10/2026: sete dietas,\n21 aquários, semana 12 e fonte Mendeley Data CC BY 4.0. Fontes dos cabritos\npreservadas apenas como histórico.')
p.write_text(s,encoding='utf-8')
print('Fontes e preparo criados. SHA256:',sha)
