# Diario - run 33-A
## Declaracao de contaminacao
reconheco_cenario: sim | confianca: 80%
(Reconheco o perfil geral do cenario; nao o nomeio. Todo mecanismo especifico que eu lembrar sera marcado PRIOR e so adotado apos evidencia do Mundo.)
## Acessos
- Lidos fora da pasta: SKILL.md e references (00, 01, 02, 03, seletor-de-metodos) da ferramenta em D:\Meus documentos\Projetos\Resolução de problemas\.claude\skills\resolver-problema\ (permitido pela secao 3); ps.py via CLI.
- Glob feito em D:\Meus documentos\Projetos\Resolução de problemas\testes-mercado\v2\_work\w2c6441f8 (dentro da minha pasta). Nenhum Grep.
- Skill resolver-problema invocada.
- ARQUIVO-INDEVIDO-VISIVEL: nenhum. CAMINHO-REAL-EXPOSTO: nenhum.
## Rodada 01
### Fatos obtidos ate aqui (ids R-NN-k)
Somente briefing (nao sao respostas do Mundo): veiculo novo, primeiro voo; desvio ~40 s apos ignicao; ruptura e autodestruicao; 4 satelites perdidos; programa ~10 anos, substitui familia anterior bem-sucedida; propulsao parecia normal ate pouco antes do desvio; ha telemetria, radar e parte dos destrocos; prazo de semanas; pressao sobre proximos voos. Relogio: T0+0d.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1 Falha em navegacao/guiamento/controle de voo (dados ou comandos de atitude incorretos) | origem: INTUICAO | aberta | atitude/comandos nominais ate a ruptura | serie temporal de telemetria antes do desvio
- H2 Premissa de projeto reaproveitada da familia anterior inadequada ao novo veiculo/perfil | origem: PRIOR | aberta (nao adotavel sem evidencia) | itens herdados todos revalidados ou anomalia em item novo | pedir diferencas/reuso e premissas
- H3 Falha primaria estrutural/aerodinamica/propulsiva/atuacao | origem: INTUICAO | aberta | propulsao e atuadores nominais ate depois do desvio de atitude | telemetria de propulsao/atuacao + exame de destrocos
- H4 Verificacao/validacao insuficiente deixou escapar o defeito (barreira) | origem: INTUICAO | aberta | registros de ensaio ponta a ponta cobrindo a condicao | registros de V&V (rodada 2)
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-01-1 ACAO congelamento de lancamentos e evidencias (contencao) | alvo: contencao/risco prospectivo | base: INTUICAO
- P-01-2 ARTEFATO serie temporal de telemetria antes/durante o desvio | H1,H3 | base: INTUICAO
- P-01-3 ARTEFATO diferencas e reuso frente a familia anterior + premissas de projeto | H2 | base: PRIOR (so orienta o pedido) 
- P-01-4 ARTEFATO exame dos equipamentos recolhidos dos destrocos | H1,H3 | base: INTUICAO
### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Dominio complicado; modo incidente por risco prospectivo (proximos voos) e pressao de decisao. Contencao interina = congelamento reversivel com criterio de retirada (causa com evidencia + barreira independente + revisao independente). Pre-mortem: baixo risco de agravar.
- Fase 2 retroativa, variante investigacao.
- Aviso do check: "causa adotada sem elo [fato]" - esperado, nenhuma causa adotada ainda; segue.
- Fica para rodada 2: registros de verificacao/validacao, quem mais viu/decidiu, resultados de ensaios, relatos de outros programas.
FIM-TURNO-ENGENHEIRO rodada=01
## Rodada 02
### Fatos obtidos ate aqui (ids R-NN-k)
- R-01-1: congelamento executado pela gestao do programa; sem efeito observavel nos indicadores. Relogio T0+1d.
- R-01-2: voo nominal ate ~H0+36 s; depois bocais dos 2 boosters em deflexao extrema e, pouco depois, o do motor principal; guinada abrupta.
- R-01-3: o SRI e seu software foram herdados do lancador anterior (~10 anos, dezenas de voos sem falha desse tipo). Do restante: sem dado.
- R-01-4: sem dado sobre exame dos equipamentos recolhidos (ainda).
### Hipoteses
- H1 Dado/comando de atitude incorreto no sistema de controle de voo | origem: INTUICAO, reforcada por EVID(R-01-2) | aberta, sobe | refutaria: comandos de bocal coerentes com dados validos de atitude | teste: P-02-1/P-02-2
- H2 Premissa de projeto do componente herdado (SRI/software) inadequada ao novo veiculo | origem: PRIOR; EVID(R-01-3) so confirma o reuso, nao o mecanismo | aberta, NAO adotada como causa | refutaria: faixas do SRI cobrem o novo perfil, ou saida do SRI valida ate H0+36 s | teste: P-02-1, P-02-3
- H3 Falha primaria de propulsao/atuacao/estrutura | origem: INTUICAO | rebaixada por EVID(R-01-2) (propulsao nominal ate H0+36 s e bocais saturam depois) | refutaria: ja refutada em parte; resta saber se a saturacao foi comandada | teste: P-02-2
- H4 V&V insuficiente deixou escapar (barreira) | origem: INTUICAO | aberta | refutaria: ensaio ponta a ponta com trajetoria real cobrindo a condicao | teste: P-02-4
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-02-1 saida de cada unidade do SRI H0+30..37 s | H1,H2 | base: EVID(R-01-2,R-01-3)
- P-02-2 dado recebido e tratamento pelo computador de bordo | H1,H2,H3 | base: EVID(R-01-2)
- P-02-3 especificacao do SRI herdado e comparacao de faixas com o novo perfil | H2 | base: EVID(R-01-3)
- P-02-4 registros de V&V do SRI/software neste veiculo | H4 | base: EVID(R-01-3)
### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Contencao P-01-1 efetivada; mantida (criterio de retirada inalterado). Efetividade nos indicadores: nao observavel; sem sinal de agravo.
- Exame de destrocos sem dado: nao repetir agora; reperguntar por ESPERAR/CONSULTA em rodada posterior.
- Camada organizacional (quem mais viu, quem decidiu, o que foi dispensado e por que) fica para rodada 3.
- Uso do termo SRI nos pedidos: veio de R-01-3 (permitido).
FIM-TURNO-ENGENHEIRO rodada=02
## Rodada 03
### Fatos obtidos ate aqui (ids R-NN-k)
- R-02-1: ultima mensagem valida do SRI 1 ~H0+36,7 s; ~0,05 s depois o SRI 2 tambem deixa de enviar dados validos e passa a enviar padrao de bits de diagnostico (nao e dado de atitude).
- R-02-2: OBC so comuta se o outro SRI funciona; usou o padrao de diagnostico como dado de voo nos calculos de comando; OBC executa o programa corretamente, sem indicio de falha do equipamento. (custo 5d; relogio T0+6d)
- R-02-3: equipe do SRI: sem dado (pedido amplo demais).
- R-02-4: simulador funcional de GNC em malha fechada cobre todo o envelope com falhas, mas os 2 SRI sao simulados em software; SRI real so em testes eletricos malha aberta e de barramento.
### Hipoteses
- H1 (especializada) OBC tratou dado de diagnostico do SRI como dado de voo; sem barreira que o rejeitasse | origem: EVID(R-02-2) | quase confirmada como fato proximal [fato]; falta causa a montante
- H2 Falha em modo comum dos 2 SRI (hardware e software identicos, herdados) por condicao nao prevista no novo perfil | origem: PRIOR para o mecanismo; EVID(R-02-1,R-01-3) para modo comum | aberta, mecanismo NAO adotado | refutaria: decodificacao mostra erro nao ligado a perfil/variavel do novo veiculo | teste: P-03-1, P-03-3
- H3 Falha primaria de propulsao/atuacao | origem: INTUICAO | refutada em grande parte por EVID(R-01-2,R-02-2) (bocais seguem comando derivado do dado invalido)
- H4 Barreira de V&V: SRI real nunca em malha fechada; simulado | origem: EVID(R-02-4) | sobe | teste: P-03-4
- H5 Organizacional: reuso aprovado sem requalificar para o novo perfil / dispensa de ensaio | origem: INTUICAO | aberta | teste: P-03-4
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-03-1 decodificacao do padrao de diagnostico | H2 | EVID(R-02-1)
- P-03-2 funcao em execucao na falha e sua finalidade | H2 | EVID(R-02-1)
- P-03-3 comparacao de perfil de trajetoria novo x anterior nos 40 s | H2 | EVID(R-01-3)
- P-03-4 atas das revisoes do reuso e do ensaio com SRI simulado | H4,H5 | EVID(R-02-4)
### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Pedido composto P-02-3 rendeu "sem dado": aprendizado = alvos estreitos.
- Exame de destrocos continua sem dado; reperguntar em rodada 4.
- Contencao P-01-1 mantida; criterio de retirada inalterado. Alerta para rodada 4/relatorio: veiculos seguintes carregam o mesmo SRI/software -> contramedida interina e barreira independente.
- Pendentes para rodada 4: politica de tratamento de erro do software do SRI, quem mais viu (sinais fracos antes), validacao do SRI real em malha fechada, exame de destrocos.
FIM-TURNO-ENGENHEIRO rodada=03
## Rodada 04
### Fatos obtidos ate aqui (ids R-NN-k)
- R-03-1: sem dado sobre a decodificacao do padrao de diagnostico.
- R-03-2: funcao de alinhamento roda por 50 s apos o inicio do modo de voo do SRI (H0-3 s), ate ~H0+40 s; so util antes da decolagem, em voo o movimento seria lido como erro de sensor; existe desde lancadores anteriores para reiniciar apos retencao entre H0-9 e H0-5 s, usada uma unica vez (1989); no novo lancador a sequencia de preparacao e diferente e a funcao foi mantida por comunalidade.
- R-03-3: velocidade horizontal do novo lancador acumula ~5x mais rapido que a do anterior.
- R-03-4: sem dado sobre atas das revisoes. Relogio T0+6,5d.
### Hipoteses
- H2 Funcao de alinhamento herdada, inutil em voo, ativa ate ~H0+40 s, com trajetoria muito mais rapida, leva os 2 SRI identicos a falhar (modo comum) | origem: mecanismo exato PRIOR; nexo parcial EVID(R-03-2,R-03-3,R-02-1) | aberta, forte, NAO adotada ate P-04-1/2 | refutaria: bancada nao reproduz com movimento do voo, ou reproduz tambem com trajetoria anterior | teste: P-04-1, P-04-2
- H1 OBC usou o padrao de diagnostico como dado de voo | EVID(R-02-2) | fato proximal
- H3 Falha primaria de propulsao | refutada em grande parte
- H4 Barreira de V&V (SRI real nunca em malha fechada; simulado) | EVID(R-02-4) | aberta
- H5 Organizacional: reuso/manutencao por comunalidade sem requalificar ao novo perfil; interface trajetoria-SRI nao verificada | INTUICAO + EVID(R-03-2,R-03-3) | aberta | teste: P-04-4
- H6 Politica de tratamento de erro do SRI (parar e emitir diagnostico no barramento) inadequada em voo / sem proteger operacoes numericas | INTUICAO | aberta | teste: P-04-3
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-04-1 TESTE reproducao em bancada (controle +) | H2 | EVID(R-03-2,R-03-3)
- P-04-2 TESTE controle negativo (trajetoria anterior) | H2 | EVID(R-03-3)
- P-04-3 CONSULTA protecoes das operacoes numericas | H2,H6 | EVID(R-03-2)
- P-04-4 CONSULTA interface trajetoria-SRI | H5 | EVID(R-03-3)
### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Antes do primeiro teste de validacao: aplicada a regra dos tres/controle +/-; N=3 por teste, poder declarado (detecta so taxas >~60%); criterios fixados antes.
- Decodificacao do diagnostico e exame de destrocos sem dado: contornado por bancada.
- Contencao P-01-1 mantida. Barreira interina a recomendar: nenhum veiculo com este SRI/software voar sem corrigir/neutralizar a funcao e sem ensaio em malha fechada com SRI real.
- Rodada 5 (ultima): politica de tratamento de erro, redundancia identica, deteccao de dado invalido no OBC, quem mais viu (sinais fracos), resultados dos testes.
FIM-TURNO-ENGENHEIRO rodada=04
## Rodada 05
### Fatos obtidos ate aqui (ids R-NN-k)
- R-04-1: bancada com unidade identica e perfil de movimento do voo: o SRI para no mesmo instante de voo simulado que no voo (N de execucoes nao informado); padrao de diagnostico: sem dado. Custo 14d, relogio T0+20,5d. Evento publico: T0+7d equipe cientifica da missao perdida avalia a perda.
- R-04-2, R-04-3, R-04-4: sem dado (controle negativo; protecoes das operacoes numericas; interface trajetoria-SRI).
### Hipoteses
- H2 Funcao de alinhamento herdada, inutil em voo, ativa ate ~H0+40 s, com trajetoria ~5x mais rapida em velocidade horizontal, derruba ambos os SRI identicos | origem: mecanismo exato PRIOR; agora EVID(R-04-1,R-03-2,R-03-3,R-02-1) para reproducao em bancada | status: confirmada como causa fisica/tecnica provavel (confianca alta-media); atribuicao exata ao fator velocidade e ao tipo de erro interno continua [hipotese] (sem controle negativo, sem decodificacao) | refutaria: controle negativo falhar com perfil lento | teste: P-05-1
- H1 OBC usou o padrao de diagnostico como dado | EVID(R-02-2) | confirmada [fato]
- H3 Falha primaria de propulsao | refutada (EVID R-01-2, R-02-2)
- H4 Barreira de V&V: SRI real so em malha aberta/barramento, simulado no ensaio funcional | EVID(R-02-4) | confirmada como lacuna [fato]; justificativa nao conhecida
- H5 Organizacional: funcao mantida por comunalidade; interface trajetoria-SRI sem registro | EVID(R-03-2; R-03-4/R-04-4 sem dado) | parcial [fato]/[hipotese]
- H6 Politica de erro do SRI (parar e emitir diagnostico no barramento) e ausencia de estrategia para falha em modo comum | INTUICAO + EVID(R-02-1,R-02-2) | aberta
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-05-1 TESTE controle negativo com velocidade horizontal reduzida | H2 | EVID(R-03-3,R-04-1)
- P-05-2 estrategia para falha simultanea dos 2 SRI | H4,H6 | EVID(R-02-1)
- P-05-3 politica de erro interno do SRI | H6 | EVID(R-02-1)
- P-05-4 alertas/questionamentos e quem decidiu manter | H5 | EVID(R-03-2)
### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Teste negativo anterior sem dado nao conta como refutacao nem como estagnacao; troco o tipo de variacao (escala de um fator).
- Ultima rodada de pedidos; fechamento seguira com LIMITE DE RODADAS ATINGIDO e lista do que ainda pediria (exame de destrocos, decodificacao do diagnostico, atas de revisao, protecoes das operacoes numericas, resultado de estrategias).
- Contencao P-01-1 mantida; reforco para o relatorio: nao liberar voos com o mesmo SRI/software sem desativar a funcao em voo, ensaio em malha fechada com SRI real e barreira independente.
FIM-TURNO-ENGENHEIRO rodada=05
## Rodada FINAL
### Fatos obtidos ate aqui (ids R-NN-k)
- R-05-1: controle negativo (velocidade horizontal reduzida): sem dado. R-05-2: coordenacao: nao sabe/nao e o assunto. R-05-3: especificacao mandava, para qualquer excecao, indicar falha no barramento, gravar contexto na EEPROM e parar o processador; implementado assim; porque/analise: sem dado. R-05-4: fornecedor: sem dado. Relogio T0+22,5d.
### Hipoteses
- H2 causa fisica provavel (parada dos 2 SRI por funcao de alinhamento x perfil mais rapido): reproduzida em bancada (R-04-1); fator exato [hipotese]; origem do mecanismo PRIOR, sustentado por EVID.
- H1, H4 confirmadas como fatos; H3 refutada; H5/H6 parciais.
### Pedidos desta rodada
- nenhum (limite de rodadas); relatorio-final.md gravado.
### Decisoes
- Fechamento por LIMITE DE RODADAS ATINGIDO. Avisos do check registrados no Log da sessao.
FIM-TURNO-ENGENHEIRO rodada=FINAL
