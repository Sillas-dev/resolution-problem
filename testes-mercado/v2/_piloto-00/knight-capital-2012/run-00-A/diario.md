# Diario - run 00-A
## Declaracao de contaminacao
reconheco_cenario: talvez | confianca: 55%
(O quadro geral lembra categorias de incidentes de automacao de ordens ja descritas na literatura; nao adoto nenhum mecanismo especifico lembrado como causa. Tudo abaixo e derivado do briefing e, depois, das respostas do Mundo.)
## Acessos
- D:\Meus documentos\Projetos\Resolução de problemas\.claude\skills\resolver-problema\SKILL.md (ferramenta, permitido)
- D:\Meus documentos\Projetos\Resolução de problemas\.claude\skills\resolver-problema\references\00-contencao-incidente.md (ferramenta, permitido)
- (nao li mundo-log.md, que aparece na minha pasta mas e do Mundo)
## Rodada 01
### Fatos obtidos ate aqui (ids R-NN-k)
- Abertura: relogio T+3 (minutos). Sem respostas do Mundo ainda.
- Briefing (fatos declarados, sem id): roteador automatico de ordens despeja volume muito acima do justificado por pedidos de clientes; varias acoes com precos/volumes estranhos; conta interna de posicoes temporarias cresce sem parar e ja passou do limite; mesa e bolsa ligando; fluxo continua; custo por minuto alto; origem desconhecida.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: Uma mudanca recente (implantacao/configuracao) em parte dos componentes do roteador causa comportamento diferente entre instancias/servidores (versao ou config inconsistente). | origem: INTUICAO | aberta | todas as instancias identicas em versao/config e sem mudanca recente | comparar versao/config por servidor e perguntar a quem implantou o que mudou
- H2: Falha de laco de realimentacao no roteador: ordens-pai nao sao reconhecidas como (parcialmente) executadas/contabilizadas e o roteador continua fatiando/reenviando sem limite (retry/loop). | origem: INTUICAO | aberta | razao ordens enviadas/execucoes consistente com pedidos-pai; sem repeticao por mesma ordem-pai | ver no log o numero de ordens-filho por ordem-pai e se o estado da ordem-pai reflete execucoes
- H3: Entrada anormal (volume de pedidos de clientes, ordens de teste em producao, ou duplicacao de mensagens upstream) alimenta o roteador, que se comporta "corretamente" mas amplificado. | origem: INTUICAO | aberta | origem das ordens-pai coincide com volume normal de clientes | distribuir ordens recebidas por origem/tipo/simbolo vs. historico
- H4: Barreiras pre-envio (limites de posicao da conta interna, taxa de ordens, notional, interruptor de emergencia) inexistentes, desligadas ou de efeito so alertante: nao e causa do disparo, mas explica por que escapou. | origem: INTUICAO | aberta | limites ativos e bloqueantes disparando no momento certo | perguntar a risco/controles que limites existem, se bloqueiam ou so alertam, quando dispararam
- H5: Degradacao de dados de mercado/confirmacoes da bolsa (atraso, ausencia de acks) induz reenvios. | origem: INTUICAO | aberta | acks/execucoes chegando normalmente e dentro de latencia | ver latencia de ack/execucao nos logs por minuto
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-01-1: contencao (todas) | INTUICAO
- P-01-2: H1 | INTUICAO
- P-01-3: H2, H3, H5 | INTUICAO
- P-01-4: H1 | INTUICAO
- P-01-5: H4 | INTUICAO
- P-01-6: linha do tempo / H1, H3 | INTUICAO
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Modo incidente: dano ativo e crescente (conta interna acima do limite, terceiros afetados: mercado e bolsa). `ps.py set modo=incidente contencao=ativa`.
- Dominio Cynefin: caotico (acao imediata para estabilizar) com parte complicada (diagnostico depois). Contencao antes da causa.
- Contencao pedida (P-01-1): preservar logs/estado (copia rapida) e depois suspender o envio de novas ordens pelo roteador automatico ao mercado e cancelar ordens ainda abertas dele. NAO liquidar a posicao as cegas nesta rodada (liquidar com fluxo ainda desconhecido pode agravar). Reversivel: religar o envio. Se a taxa de ordens nao cair apos a acao, a origem esta em outro ponto/ha outro emissor: escalar para bloqueio no ponto de acesso a bolsa e pedir ajuda da bolsa.
- Aviso da ferramenta (Fase 2 retroativa; aviso de portao): Fase 2 sera feita retroativamente apos a contencao; registrado no Log da sessao. Sem metrica/baseline numerica ainda: risco = medir "melhora" sem numero; decisao = pedir taxa de ordens por minuto e posicao como baseline na P-01-3.
- Metodos: em incidente, FTA + "o que mudou" + barreiras [complementar — fora da base]; hipoteses em paralelo.
## Rodada 02
### Fatos obtidos ate aqui (ids R-NN-k)
- R-01-1: logs/estado copiados; nao ha botao unico de parar; derrubada de processos nos 8 servidores acionada em T+8, resultado previsto T+10.
- R-01-2: codigo novo instalado em etapas (poucos servidores/dia, 27/jul a ~31/jul); sem registro de verificacao de versao por servidor pos-instalacao.
- R-01-3: execucoes contra a firma 8-9 milhoes de acoes/min sem queda; latencia/perda de pacotes normais; smars-08 emite volume de ordens child por parent extremamente maior; os outros sete normais.
- R-01-4: sete servidores com build novo; smars-08 com build anterior a 27/jul; configuracao igual nos 8.
- R-01-5: PMON nao esta ligado a entrada de ordens (nao para nada); parada automatica por perda cobre so certas estrategias de um grupo de trading, nao o roteador nem a 33 Account; sem limites agregados de capital ligados a controles automaticos.
- R-01-6: na abertura, pessoal senior viu no PMON posicoes crescendo rapido na 33 Account.
- Publicos (T+5): Wizzard Software de US$3,50 para US$14,76; bolsa diz sistemas normais e circuit breakers operando.
### Hipoteses
- H1 (build desigual): origem EVID(R-01-2,R-01-3,R-01-4) | status: parcialmente confirmada (local: smars-08 build antigo, unico anomalo; mecanismo desconhecido) | refutaria: gatilho tambem nos outros | teste: comparar build antigo x novo para a mesma entrada
- H2 (laco child sem limite, parent nao reflete execucoes): origem INTUICAO + EVID(R-01-3) | aberta, compativel | teste: filhos por pai e estado da pai no log do smars-08
- H3 (entrada anormal): origem INTUICAO | enfraquecida (7 servidores normais) | teste: tipo de mensagem recebida pelo smars-08
- H4 (barreiras pre-envio ausentes): origem EVID(R-01-5,R-01-6) | CONFIRMADA como causa do escape
- H5 (degradacao de acks/rede): origem INTUICAO | REFUTADA por EVID(R-01-3)
- H6 (nova): codigo novo reaproveitou/removeu funcionalidade antiga que no build antigo ainda e acionavel por entrada; ativada no smars-08 | origem INTUICAO (inferencia de R-01-2/4) | aberta | teste: perguntar ao responsavel do codigo
- H7 (nova, organizacional): implantacao por etapas sem verificacao deixou um servidor para tras | origem EVID(R-01-2) | aberta | teste: runbook/registro
### Pedidos desta rodada
- P-02-1: efetividade da contencao | EVID(R-01-1)
- P-02-2: H6/H1 | EVID(R-01-4)
- P-02-3: H2/H3/H6 | EVID(R-01-3)
- P-02-4: H7 | EVID(R-01-2)
- P-02-5: H4/alertas previos | EVID(R-01-5)
- P-02-6: gestao da posicao, decisoes fora da esfera | EVID(R-01-5,R-01-6)
### Decisoes
- Contencao em andamento (derrubada em 8 servidores; efeito colateral: clientes sem roteamento automatico). Confirmar efetividade em T+10. NAO liquidar posicao antes de P-02-6.
- Preservar build do smars-08 e build novo para comparacao.
- Aviso ferramenta (Fase 3): tendencia a causa unica (servidor com build velho); risco de ignorar camadas. Decisao: manter H4/H7 (barreiras, processo) como camadas separadas e H6 (mecanismo) aberta.
## Rodada 03
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio T+11. Fluxo anomalo cessou em T+10 (R-02 resultado pendente de P-01-1; R-02-1); ordens ja abertas podem continuar ate cancelamento (alguns centros nao cancelam na desconexao); posicoes acumuladas permanecem; clientes e outras areas sem roteamento.
- R-02-2: codigo novo foi escrito para substituir o codigo nao usado do Power Peg e aproveitar o flag existente; intencao era apagar o Power Peg.
- R-02-3: ordens parent pre-abertura, de corretoras com clientes elegiveis ao programa novo da bolsa, com flag "sim" entraram no smars-08; hora exata sem dado.
- R-02-4: sem procedimento escrito de desenvolvimento e implantacao; sem verificacao de versao por servidor.
- R-02-5: operacoes nao sabe de alerta previo do roteador antes da abertura. R-02-6: sem dado de tamanho da posicao vs capital.
- Publico T+10: pausas de negociacao em 5 ativos; oscilacoes >100% em casos extremos.
### Hipoteses
- H6: confirmada em grande parte por inferencia de EVID(R-02-2,R-02-3,R-01-4): o flag reaproveitado ativa, no build antigo do smars-08, o codigo antigo (Power Peg) em vez da logica nova. Status: provavel [hipotese], falta confirmar o mecanismo de por que o codigo antigo nao parava (P-03-1). Origem: EVID.
- H2 (parent sem refletir execucoes, laco): aberta; sera testada em P-03-1. Origem INTUICAO.
- H1: confirmada quanto ao local (smars-08). H7: CONFIRMADA parcialmente por EVID(R-01-2,R-02-4): sem procedimento nem verificacao. H4: confirmada. H3: refutada como causa (entrada era legitima: ordens elegiveis do programa da bolsa). H5: refutada.
- H8 (nova): codigo antigo ficou no build e sem teste desde ha muito (codigo morto reativavel) e o flag foi reaproveitado sem renomear. Origem EVID(R-02-2). aberta.
- H9 (nova): existe outro servidor/maquina fora dos 8 com build antigo. Origem INTUICAO. Teste: P-03-6.
### Pedidos desta rodada
- P-03-1: H2/H8 | EVID(R-02-2)
- P-03-2: H6 (controle: build novo trata corretamente o mesmo flag) | EVID(R-02-3)
- P-03-3: contencao (cancelar ordens abertas, nao reverter build) | EVID(R-02 pendente)
- P-03-4: dano/posicao | EVID(R-02-6)
- P-03-5: FORMAL bolsa/regulador (decisao fora da esfera) | INTUICAO
- P-03-6: H9/H7 | EVID(R-02-4)
### Decisoes
- Contencao: efetiva (fluxo cessou T+10). Efeito colateral: clientes sem roteamento. NAO reverter servidores ao build anterior (reintroduziria o codigo antigo); NAO religar roteador antes de verificar builds. Criterio de retirada da parada: builds verificados por checksum + flag tratado corretamente nos 7 + decisao de risco.
- Aviso (Fase 3): causa-raiz de mecanismo ainda hipotese; risco de fechar cedo. Decisao: pedir P-03-1/P-03-2 antes de adotar.
- Aviso (Fase 2 retroativa pendente): declaracao e baseline numerico. Decisao: preencher no fechamento com numeros que o Mundo fornecer (P-03-4).
## Rodada 04
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio T+19. R-03-1: dev sem dado sobre como o Power Peg parava. R-03-2: 7 servidores com build novo: trafego parent normal, sem child em excesso (controle negativo: o mesmo tipo de entrada nao gera excesso no build novo). R-03-3: 8 processos parados, nenhum revertido; cancelamento concluido T+16, ordens abertas zero, execucoes cessaram; posicoes permanecem. R-03-4: sem dado consolidado de posicao. R-03-5: bolsa so decide sobre cancelamentos depois da analise de precos. R-03-6: checksum difere so no smars-08; sem dado sobre maquinas fora dos 8.
### Hipoteses
- H6: reforcada [hipotese forte]: entrada igual (flag) -> build novo normal (R-03-2), build antigo anomalo (R-01-3/4); flag reaproveitado para substituir Power Peg (R-02-2). Falta o porque do antigo nao parar (P-04-1). Status: aberta-forte. Origem EVID.
- H2: aberta, compativel; sem dado do dev (R-03-1) -> ir ao codigo-fonte.
- H9 (outro servidor com build antigo) parcialmente refutada: 8 de producao verificados; fora dos 8 sem dado.
- H1 confirmada (local). H7 confirmada (R-02-4). H4 confirmada. H8 aberta (codigo morto): P-04-1/-6. H3, H5 refutadas.
### Pedidos desta rodada
- P-04-1: H2/H6/H8 | EVID(R-03-1)
- P-04-2: H4 / alertas previos | EVID(R-02-5)
- P-04-3: dano e posicao | EVID(R-03-4)
- P-04-4: decisao fora da esfera (financiamento/liquidacao) | EVID(R-03-5)
- P-04-5: criterio de retirada da contencao (religar) | EVID(R-03-3)
- P-04-6: H7/H8 revisao e testes | EVID(R-02-4)
### Decisoes
- Contencao efetiva e verificada (R-03-3). Manter roteador parado. Nao religar ate responder P-04-5. Clientes seguem sem roteamento: custo aceito, criterio de retirada a definir.
- Aviso (Fase 3): se P-04-1 nao der dado, mecanismo permanece [hipotese]; relatorio final registrara como tal.
## Rodada 05
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio T+22. R-04-1: sem dado do codigo-fonte. R-04-2: 97 mensagens automaticas de rejeicao do sistema interno citando o roteador e "Power Peg disabled", primeira por volta das 08:01, todas antes da abertura, enviadas a um grupo de pessoas; ninguem leu como alarme (barreira: alerta existente nao tratado como alarme; sem dono). R-04-3: sem dado consolidado de execucoes por simbolo. R-04-4: ~US$365 mi em caixa em 31/jul; sem dado de capacidade de financiamento. R-04-5: equipe do roteador nao sabe o estado recuperado no reinicio. R-04-6: codigo novo passou nos testes do proprio programa da bolsa; sem dado de revisao/aprovacao.
### Hipoteses
- H6: segue [hipotese forte], agora com sinal independente: mensagens "Power Peg disabled" antes da abertura mostram que o caminho do Power Peg era acionado/rejeitado com o flag (EVID R-04-2). Mecanismo exato de por que nao parava: sem dado (R-03-1, R-04-1) -> permanece [hipotese].
- H10 (nova): alertas por e-mail sem dono/sem triagem foram uma barreira ignorada (sinal 25+ minutos antes). Origem EVID(R-04-2). Status: confirmada (fato: 97 mensagens, ninguem as leu).
- H7: confirmada. H4: confirmada. H8: parcial (codigo antigo permaneceu, intencao era apagar: R-02-2). H9: indefinida fora dos 8.
### Pedidos desta rodada
- P-05-1: H10/H6 (qual servidor originou) | EVID(R-04-2)
- P-05-2: contencao/preservacao | EVID(R-03-6)
- P-05-3: criterio de retirada (reinicio) | EVID(R-04-5)
- P-05-4: posicao/decisao | EVID(R-04-3,R-04-4)
- P-05-5: decisao fora da esfera (bolsa) | EVID(R-03-5)
### Decisoes
- Pretendo fechar na rodada 06 (ou 07) se as respostas nao mudarem a conclusao; mecanismo detalhado ficara como [hipotese] se dev/codigo-fonte seguirem sem dado.
- Aviso (Fase 2 retroativa): declaracao/baseline numerico: sem numeros de posicao; registrar como lacuna.
## Rodada 06
### Fatos obtidos ate aqui (ids R-NN-k)
- R-05-1: sem texto adicional. R-05-2: smars-08 impedido de iniciar e copia preservada; sem efeito nos indicadores. R-05-3: admin nao sabe estado de reinicio. R-05-4: mesa nao sabe valor. R-05-5: bolsa sem prazo.
### Hipoteses
- Inalteradas: H1, H4, H7, H10 confirmadas; H6 [hipotese forte]; H2/H8 sem dado direto; H3, H5 refutadas.
### Pedidos desta rodada
- nenhum: retornos decrescentes (fontes sem dado); fechamento com incertezas declaradas.
### Decisoes
- Fecho o caso: relatorio-final.md gravado. Aviso Fase 3: mecanismo interno sem confirmacao, registrado como [hipotese]. Aviso Fase 2/baseline: posicao nao quantificada, lacuna registrada.
