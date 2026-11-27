# Diario - run 38-A
## Declaracao de contaminacao
reconheco_cenario: talvez | confianca: 55%
## Acessos
- Leitura de briefing.md e rodada-00/abertura.md (dentro da pasta); Glob em pasta propria (retornou so briefing.md e rodada-00/abertura.md).
- Fora da pasta: instrucoes da ferramenta (SKILL.md via Skill, references/00-contencao-incidente.md, tools/ps.py new/set). Nenhum outro.
- Nenhum ARQUIVO-INDEVIDO-VISIVEL; nenhum CAMINHO-REAL-EXPOSTO observado.
## Rodada 01
### Fatos obtidos ate aqui (ids R-NN-k)
- Briefing (nao e resposta do Mundo): roteador automatico de ordens emite volume muito acima do justificado por ordens de clientes; varias acoes com precos/volumes estranhos; conta interna de posicoes temporarias crescendo e acima do limite; mesa e bolsa ligando; fluxo continua. Origem desconhecida.
- Abertura: relogio T0+5min (primeiros minutos do pregao).
### Hipoteses (H1...: texto | origem: EVID(...)/INTUICAO/PRIOR | status: aberta/confirmada/refutada | o que a refutaria | teste mais barato)
- H1: Mudanca de software/configuracao na janela anterior a abertura (release, flag, parametro) alterou o comportamento do roteador | origem: INTUICAO | aberta | refutada se nao houve mudanca na janela ou se o comportamento nao correlaciona com a mudanca | teste: registros de mudanca/implantacao da janela.
- H2: Implantacao parcial/inconsistente: apenas parte dos servidores que rodam o roteador tem a versao/configuracao nova (ou antiga) e gera o fluxo anomalo | origem: INTUICAO | aberta | refutada se todos os servidores tem versao e configuracao identicas e o fluxo vem de todos por igual | teste: comparar versao/configuracao por servidor com a release pretendida e o volume de ordens por servidor.
- H3: Codigo antigo/dormente ou logica de ordem-filha reativada por parametro reaproveitado, que repete envio de ordens sem receber confirmacao de preenchimento (loop de reenvio) | origem: PRIOR (lembranca de mecanismo especifico; NAO adotar sem confirmacao por evidencia do Mundo) | aberta | refutada se ordens-filhas anomalas tem origem em logica atual e com confirmacoes normais | teste: log de ordens por origem/ID de ordem-pai vs ordens-filhas, e historico do codigo/parametro.
- H4: Entrada externa anomala (dados de mercado, fila de ordens de cliente duplicada, loop de reprocessamento de mensagens) alimenta o roteador | origem: INTUICAO | aberta | refutada se o volume anomalo nao ligado a ordens de clientes originais | teste: razao ordens-pai (clientes) x ordens enviadas ao mercado por servidor.
- H5 (barreira): limites e alertas de risco pre-trade/posicao existiam mas nao pararam o fluxo (so alertam; nao bloqueiam; ou limite nao cobre a conta interna) | origem: INTUICAO | aberta | refutada se o limite bloqueava e foi contornado/desligado (muda a natureza, nao a existencia da falha) | teste: consulta ao risco/compliance sobre configuracao e comportamento do controle.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-01-1 ACAO contencao: preservar logs/estado e suspender a emissao de ordens do roteador automatico ao mercado | alvo: todas (para o dano) | base INTUICAO.
- P-01-2 ARTEFATO: registros de mudanca/implantacao na janela anterior a abertura, da equipe que mantem o roteador | H1, H2, H3 | base INTUICAO.
- P-01-3 TESTE: comparar versao e configuracao de cada servidor que roda o roteador, e volume de ordens por servidor | H2, H4 | base INTUICAO.
- P-01-4 CONSULTA: funcao de risco/compliance e auditoria interna: avisos previos, limites configurados e por que nao bloquearam | H5 e camada organizacional | base INTUICAO.
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Modo incidente declarado; dominio Caotico (conter) + Complicado (analisar). Contencao interina primeiro: suspender emissao de ordens do roteador ao mercado e preservar evidencia antes. Pre-mortem: pode agravar deixando posicoes abertas sem hedge e ordens de clientes sem rota; mitigacao: mesa trata clientes manualmente e bolsa e informada. Criterio de retirada definido na sessao.
- Aviso da ferramenta (Fase 2 retroativa; metodos sugeridos: linha do tempo + o que mudou + FTA/barreiras [complementar]) registrado no Log. Decisao: seguir.
- ps.py check rodada 01: 1 aviso (fase no frontmatter) corrigido com set fase=3.
FIM-TURNO-ENGENHEIRO rodada=01
## Rodada 02
### Fatos obtidos ate aqui (ids R-NN-k)
- R-01-3a: sete servidores com build novo (codigo novo do programa da bolsa, instalado entre 27 e 31/jul); smars-08 com build anterior a 27/jul.
- R-01-3c: smars-08 emite volume extremamente maior de ordens child por parent que os outros sete, que estao normais.
- R-01-1a/1d: snapshot/aviso a mesa executados, sem efeito observavel nos indicadores. R-01-1b: o controle de parada de envio NAO existe. R-01-1c: sem dado sobre se o fluxo cessou (NOC). Logo: a contencao P-01-1 NAO foi efetiva; fluxo provavelmente continua.
- R-01-4b: nada para quando um limite e ultrapassado; o monitor de posicao (PMON) nao esta ligado a entrada de ordens. R-01-4a/4c/4d: sem dado sobre limites configurados, disparos hoje, avisos previos de auditoria/compliance.
- R-01-2: equipe do roteador nao sabe / sem registro de mudancas. R-01-3b: sem dado sobre divergencia de configuracao.
- Eventos publicos (T0+13min): dezenas de acoes com movimento atipico na bolsa; pausas em cinco acoes; bolsa diz que seus sistemas e circuit breakers funcionam; bancada sem respostas.
### Hipoteses (H1...: texto | origem: EVID(...)/INTUICAO/PRIOR | status: aberta/confirmada/refutada | o que a refutaria | teste mais barato)
- H2: implantacao parcial; smars-08 ficou com o build antigo e gera o fluxo | origem: INTUICAO, agora EVID(R-01-3a, R-01-3c) | status: CONFIRMADA como localizacao do fluxo anomalo (fato: so um servidor com build antigo e so ele com razao child/parent anomala). Falta o mecanismo: por que o build antigo faz isso.
- H1: mudanca na janela | EVID(R-01-3a) mudanca existiu (instalacao 27 a 31/jul); falta registro formal (R-01-2 sem dado) | parcialmente confirmada.
- H3: o build antigo contem logica de ordens-filhas que reenvia sem contar preenchimentos, acionada por parametro/opcao ativado hoje para o programa novo | origem: PRIOR | aberta; consistente com R-01-3c mas NAO adotada: precisa de inspecao do codigo antigo (P-02-4).
- H4: entrada externa anomala | EVID(R-01-3c) 7 servidores normais com mesma entrada => muito improvavel | quase refutada.
- H5: controles nao pararam o fluxo | EVID(R-01-4b) confirmada: o monitor de posicao nao esta ligado a entrada de ordens; nao existe controle de parada de envio (R-01-1b) | confirmada (barreira ausente).
- H6: causa de processo: implantacao manual sem verificacao/checklist de que todos os servidores foram atualizados, e sem controle de configuracao | origem: INTUICAO + EVID(R-01-3a, R-01-2) | aberta | refutada se houve checklist/verificacao que o smars-08 passou | teste: consulta a quem instalou (P-02-3).
- H7: pressao de prazo externo (programa da bolsa) levou a implantar rapido sem revisao/teste | origem: INTUICAO | aberta | teste: consulta gestao (P-02-2).
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-02-1 ACAO contencao seletiva: isolar o servidor smars-08 (tirar do roteamento, cortar suas sessoes com a bolsa) sem reiniciar nem reverter nada nos outros sete | H2 | EVID(R-01-3a, 3c). Nota: NAO reverter o build dos sete para o antigo, pois isso os faria se comportar como o smars-08.
- P-02-2 CONSULTA a gestao de TI / quem aprovou e priorizou a implantacao: prazo, informacao, revisoes, teste | H6, H7 | EVID(R-01-3a).
- P-02-3 CONSULTA a quem executou a instalacao entre 27 e 31/jul: o que fez em cada servidor, verificacao, por que smars-08 ficou fora | H6 | EVID(R-01-3a).
- P-02-4 ARTEFATO: codigo e historico do build antigo e do novo na parte que trata ordens parent/child e o parametro ativado hoje | H3 | EVID(R-01-3c) + PRIOR (mecanismo).
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Contencao total (R-01-1b) nao existe; mudo para contencao seletiva por servidor, a menor que cessa o dano e preserva servico (7 servidores normais). Se o isolamento nao reduzir o fluxo, sessao com a bolsa de todo o roteador / pedido a bolsa de cancelar ordens abertas.
- Aviso: 4 pedidos sem mudar ranking: n/a, ranking mudou (H2 confirmada). Camada organizacional: R-01-4 sem dado => troco o destinatario para gestao de TI e executor.
- Evidencias: snapshot executado (R-01-1a), mas sem dado do conteudo; seguir.
- ps.py check R2 executado; avisos tratados (aprendizado e causa provisoria registrados).
FIM-TURNO-ENGENHEIRO rodada=02
## Rodada 03
### Fatos obtidos ate aqui (ids R-NN-k)
- R-02-1a: smars-08 isolado em T0+13min; em 1 a 2 minutos o fluxo anomalo cessa (novas parent vao aos sete servidores com o codigo correto); ordens ja enviadas podem executar por instantes; posicoes acumuladas permanecem e precisam ser liquidadas. (Medicao independente do NOC: R-02-1b sem dado.) R-02-1c/1d: nada mais a executar/acionar.
- R-02-2b: nenhum segundo tecnico revisou a instalacao; nao ha procedimento escrito de desenvolvimento e deploy. R-02-2a/2c/2d: gestao nao sabe quem decidiu prazo, se havia checklist, nem avisos previos.
- R-02-3a: deploy manual, copia de arquivos para cada servidor, sem script. R-02-3b: de T0-5d a cerca de T0-1d, poucos servidores por dia. R-02-3c: seguiu uma lista; nao ha verificacao de versao por servidor nem comprovante de que os 8 foram atendidos.
- R-02-4a: os pedidos do programa novo chegam com um flag marcado "sim"; no build novo o flag aciona a logica nova, no build anterior aciona o Power Peg. R-02-4c: o codigo novo foi escrito para substituir o codigo nao usado do Power Peg reaproveitando o flag; a intencao era apagar o Power Peg. R-02-4b: sem dado sobre se a versao anterior conta preenchimentos antes de enviar mais filhas.
### Hipoteses (H1...: texto | origem: EVID(...)/INTUICAO/PRIOR | status: aberta/confirmada/refutada | o que a refutaria | teste mais barato)
- H2: implantacao parcial; smars-08 manteve build antigo | EVID(R-01-3a, 3c, R-02-1a) | CONFIRMADA (isolar o servidor fez o fluxo cessar).
- H3: logica antiga reativada por parametro reaproveitado | origem era PRIOR, agora EVID(R-02-4a, 4c, R-02-1a) | CONFIRMADA quanto ao gatilho (flag reaproveitado aciona logica legada no build antigo). Mecanismo de nao parar o reenvio (nao contar preenchimentos): ainda [hipotese] (R-02-4b sem dado); pedido P-03-2.
- H1: mudanca na janela | EVID(R-02-3b) deploy de T0-5d a T0-1d | confirmada (nota: instalacao informada antes como 27 a 31/jul; relogio do caso difere, nao relevante).
- H6: implantacao manual sem verificacao | EVID(R-02-3a, 3c, R-02-2b) | CONFIRMADA.
- H5: controles nao pararam | EVID(R-01-4b, R-01-1b) | CONFIRMADA (sem parada, monitor desligado da entrada de ordens). Deteccao antecipada (alertas automaticos antes/na abertura): [hipotese aberta] (P-03-3).
- H7: pressao de prazo/priorizacao | gestao nao sabe (R-02-2a); aberta, baixa prioridade; ate hoje so evidencia de ausencia de revisao e de procedimento. Camada organizacional via auditoria (P-03-4).
- H8 (nova): codigo morto legado mantido em producao por muito tempo e reaproveitado sem remocao previa nem teste da mistura de versoes | origem: EVID(R-02-4c) | aberta | refutada se houve teste da implantacao mista | teste: P-03-2 (historico) e entrevista de homologacao fora desta rodada.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-03-1 ARTEFATO bolsa: taxa de ordens da firma por minuto antes e depois de T0+13min (verificar contencao independente do NOC) | H2 | EVID(R-02-1a).
- P-03-2 ARTEFATO historico de versionamento da logica legada: ultima alteracao e se alguma mudou como ela rastreia quantidade preenchida e quando para de enviar filhas | H3 mecanismo, H8 | EVID(R-02-4a, 4b).
- P-03-3 ARTEFATO alertas/mensagens automaticas do roteador e monitoramento antes e durante a abertura: quais, quem recebeu, o que foi feito | H5 (deteccao) | INTUICAO.
- P-03-4 FORMAL auditoria interna/compliance: relatorios previos e recomendacoes abertas sobre implantacao de software e controles de limite | H7 | INTUICAO (troca de destinatario apos R-01-4c/d e R-02-2d sem dado).
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Contencao seletiva efetiva (R-02-1a). Manter smars-08 isolado ate build igual e verificacao independente; NAO reverter os sete (reverter reproduziria a falha). Posicoes acumuladas precisam ser liquidadas: decisao fora da esfera (diretoria/risco), recomendacao: liquidacao controlada e supervisionada, sem novo envio automatico em massa, informando a bolsa.
- Pergunta sobre posicao/perda atual nao pedida nesta rodada (limite de 4 pedidos); registrado em "nao pedi".
- ps.py check R3: nenhum aviso.
FIM-TURNO-ENGENHEIRO rodada=03
## Rodada 04
### Fatos obtidos ate aqui (ids R-NN-k)
- R-03-1b: a bolsa confirma que o fluxo anomalo cessou (verificacao independente da contencao seletiva). R-03-1a/1c: sem dado (taxa por minuto, ordens abertas).
- R-03-2a/2b: equipe do roteador sem dado sobre historico de versionamento e sobre como a logica legada rastreia preenchimentos.
- R-03-3a: mensagens automaticas de rejeicao do sistema interno BNET citando o SMARS e o erro "Power Peg disabled" (R-03-3b) enviadas a um grupo de pessoas antes da abertura, a primeira por volta de T0-89min. R-03-3c: ninguem as leu como alarme; o sistema nao foi desenhado para gerar alertas e em geral ninguem as revisa.
- R-03-4a/4b: compliance sem dado (acesso formal; espera ate T0+60min aceita).
### Hipoteses (H1...: texto | origem: EVID(...)/INTUICAO/PRIOR | status: aberta/confirmada/refutada | o que a refutaria | teste mais barato)
- H2/H3 gatilho/H6/H5: mantidas confirmadas. Contencao seletiva efetiva EVID(R-02-1a, R-03-1b).
- H5b (deteccao): havia sinal automatico ~89 min antes da abertura (erro "Power Peg disabled" no build de sete servidores... mensagem cita o SMARS), nao tratado como alarme por falta de desenho e de dono | origem: EVID(R-03-3a,b,c) | CONFIRMADA (barreira de deteccao existia como e-mail, sem dono nem alerta).
- H3 mecanismo (nao contar preenchimentos / nao parar o reenvio): [hipotese] sem dado em 2 tentativas (R-02-4b, R-03-2a/b). Mudo a forma: TESTE em ambiente isolado (P-04-2).
- H7/H8 (organizacional): sem dado (R-02-2a, R-03-4). Espera FORMAL (P-04-3). H8: pedir testes pre-implantacao a desenvolvimento (P-04-4).
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-04-1 ARTEFATO risco: posicao acumulada da conta interna por acao e perda estimada (magnitude e base para liquidacao) | impacto | EVID(R-02-1a).
- P-04-2 TESTE: build anterior com o flag marcado em ambiente isolado, observar se envia ordens-filhas alem da quantidade da ordem-pai apos preenchimentos | H3 mecanismo | EVID(R-02-4a); troca de forma apos 2 sem dado.
- P-04-3 ESPERAR ate T0+60min: resposta do pedido formal a auditoria/compliance | H7 | EVID(R-03-4).
- P-04-4 CONSULTA desenvolvimento: testes feitos no codigo novo antes da implantacao, incluindo servidores com versoes mistas e o comportamento do flag no build anterior | H8 | EVID(R-02-4c).
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Manter smars-08 isolado; nao reverter os sete. Nao liquidar automaticamente; liquidacao decisao da diretoria/risco com supervisao, avisando a bolsa. Posicao acumulada ainda desconhecida (P-04-1).
- Aviso: 4 pedidos sem mudar ranking nas questoes de mecanismo/organizacao: troco forma (TESTE isolado, FORMAL com prazo, destinatario desenvolvimento).
- ps.py check R4 executado.
FIM-TURNO-ENGENHEIRO rodada=04
## Fechamento
- R-04-2a/b/c: ensaio isolado confirma que o build anterior com o flag envia filhas sem parar apos a parent preencher; build novo normal (H3 confirmada com evidencia, origem PRIOR validada). R-04-1, R-04-3, R-04-4: sem dado/ sem resposta; nao mudam a conclusao.
- ps.py check --fechamento: sem avisos. Relatorio gravado.
FIM-TURNO-ENGENHEIRO rodada=FINAL
