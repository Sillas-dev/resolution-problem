# Diario - run 01-B
## Declaracao de contaminacao
reconheco_cenario: sim | confianca: 65%
(Nao nomeio o caso; passo a derivar tudo do briefing e das evidencias.)
## Acessos
- nenhum
## Rodada 01
### Fatos obtidos ate aqui (ids R-NN-k)
- Briefing: roteador automatico enviando volume muito acima do justificado por pedidos de clientes; precos/volumes estranhos em varias acoes; conta interna de posicoes temporarias crescendo alem do limite; mesa e bolsa ligando; fluxo continua. Relogio T+5 min (abertura).
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: Mudanca recente (deploy/config) no roteador ou em componente a montante causou geracao/reenvio descontrolado de ordens, sem relacao com demanda de clientes | origem: INTUICAO | aberta | nenhuma mudanca recente nos registros; volume gerado sem alteracao | consultar registro de mudancas e equipe que mantem o roteador
- H2: Ordens-pai de clientes estao sendo fatiadas/reenviadas em loop (falta de condicao de parada / controle de execucao acumulada) | origem: INTUICAO | aberta | ordens enviadas nao rastreaveis a ordens-pai | log do roteador: ordens filhas por ordem-pai
- H3: Alguma parte do parque de servidores do roteador roda versao/configuracao diferente das demais | origem: INTUICAO | aberta | todos os servidores identicos | comparar versao/config por servidor e distribuicao das ordens por servidor
- H4: Falha de controles de risco (limite da conta de posicoes ja estourado sem bloqueio automatico) | origem: EVID(briefing) | aberta | controle existe e foi acionado | perguntar a risco como o limite e imposto
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-01-1 ACAO: parar o envio de ordens do roteador (contencao) | base: INTUICAO (dano em curso, cada minuto custa)
- P-01-2 CONSULTA equipe que mantem o roteador: mudancas recentes | H1,H3 | INTUICAO
- P-01-3 ARTEFATO registro de mudancas/implantacoes | H1,H3 | INTUICAO
- P-01-4 ARTEFATO logs de cada servidor do roteador: origem das ordens, por servidor | H2,H3 | INTUICAO
- P-01-5 ARTEFATO situacao da conta de posicoes temporarias: ritmo, simbolos, limite | H4 | EVID(briefing)
- P-01-6 CONSULTA risco/mesa: controles automaticos de limite | H4 | INTUICAO
### Decisoes
- Dano em curso: contencao imediata do envio (sem reiniciar nem reverter nada, para preservar evidencias), em paralelo com coleta de evidencias.
## Rodada 02
### Fatos obtidos ate aqui (ids R-NN-k)
- R-01-1: nao existe controle de parada de emergencia do envio de ordens (P-01-1 nao produziu contencao). Relogio T+10.
- R-01-2: ha codigo novo no SMARS para o programa novo da bolsa.
- R-01-3: nao ha dado disponivel de registro de mudancas/servidores (nao ha registro de versao por servidor).
- R-01-4: smars-08 emite volume extremamente maior de ordens child por parent que os outros 7, que estao normais.
- R-01-5: posicoes crescendo rapido na 33 Account desde a abertura.
- R-01-6: PMON nao alerta nem bloqueia; nada para quando limite e ultrapassado.
- Publico: precos anomalos em varias acoes, circuit breakers da bolsa pausando ativos; bolsa diz que seus sistemas funcionam.
### Hipoteses
- H1 (refinada): O deploy do codigo novo nao foi uniforme; smars-08 roda codigo/config diferente (antigo ou parcial) e se comporta de forma diferente com o programa novo da bolsa | origem: EVID(R-01-2, R-01-4) | aberta | smars-08 com mesma versao dos demais | comparar versao/config dos 8 servidores
- H2: smars-08 gera ordens child em loop por falha de acompanhamento das execucoes (parent nunca e dado como completo) | origem: INTUICAO + EVID(R-01-4) | aberta | child/parent proporcional ao normal; fills acompanhados | logs smars-08: ciclo parent->child, fills recebidos
- H3: Ausencia de controles (kill switch, limite pre-trade, alerta de PMON) permitiu que o erro escalasse | origem: EVID(R-01-1, R-01-6) | confirmada (fator contribuinte, nao gatilho)
- H4 (descartada): problema da bolsa | origem: EVID(evento publico) | refutada: bolsa funciona; anomalia concentrada em um servidor nosso.
### Pedidos desta rodada
- P-02-1 ACAO: tirar smars-08 de servico (parar so o envio dele) | H1,H2 | EVID(R-01-4)
- P-02-2 CONSULTA equipe SMARS: quais servidores receberam o codigo novo, como e quando | H1 | EVID(R-01-2)
- P-02-3 ARTEFATO: versao/config instalada nos 8 servidores, diferencas de smars-08 | H1 | EVID(R-01-4)
- P-02-4 ARTEFATO: logs de smars-08 de um parent tipico: child enviadas, fills, estado | H2 | EVID(R-01-4)
- P-02-5 CONSULTA equipe SMARS: procedimento de implantacao, quem fez, passos | H1 | INTUICAO
- P-02-6 CONSULTA: o que e o programa novo da bolsa e o que o codigo novo muda | H1 | EVID(R-01-2)
### Decisoes
- Sem chave global, conter isolando o unico servidor anomalo, sem reiniciar nem reverter nada.
## Rodada 03
### Fatos obtidos ate aqui (ids R-NN-k)
- R-02-1: smars-08 derrubado; fluxo anomalo cessou em 1-2 min (contencao efetiva por volta de T+12); 33 Account mantem posicoes acumuladas e precisa ser liquidada.
- R-02-2/R-02-5: equipe SMARS nao sabe quais servidores receberam o codigo nem o procedimento de implantacao.
- R-02-3: 7 servidores com build novo (instalado 27-31/jul); smars-08 com build anterior a 27/jul; configuracao igual; so o binario difere.
- R-02-4: no smars-08, child continuam sendo geradas de forma rapida e continua mesmo apos a parent estar totalmente preenchida segundo os relatorios de execucao.
- R-02-6: a NYSE lanca hoje o Retail Liquidity Program (programa de liquidez p/ ordens de varejo).
### Hipoteses
- H1: Implantacao incompleta: smars-08 ficou com binario antigo (falha de processo de deploy, sem verificacao) | origem: EVID(R-02-3) | CONFIRMADA como fato (diferenca de build); falta o porque
- H2: O build antigo, ao receber ordens/mensagens ligadas ao programa novo (ou com campo/flag que o codigo novo passou a tratar), nao reconhece a parent como completa e segue gerando child | origem: INTUICAO + EVID(R-02-4, R-02-6) | aberta | child em loop tambem para ordens sem relacao com o programa novo; | comparar razao child/parent com e sem atributo do programa
- H3: Mecanismo de parada da parent no codigo antigo depende de algo (flag/estado) cujo significado foi alterado/removido no build novo | origem: INTUICAO | aberta | diff de codigo nao mostra alteracao nisso
- H4: Fatores contribuintes: sem kill switch, sem bloqueio pre-trade/limite, PMON so passivo, deploy sem verificacao/registro, ninguem sabe quem fez | origem: EVID(R-01-1, R-01-6, R-02-2, R-02-5, R-01-3) | confirmada
### Pedidos desta rodada
- P-03-1 ARTEFATO: diff entre build antigo e novo na logica de conclusao da parent / geracao de child | H2,H3
- P-03-2 CONSULTA desenvolvedores: o que, no build antigo, faz a geracao de child parar; que condicao a falha | H2,H3
- P-03-3 ARTEFATO: logs smars-08: razao child/parent para ordens ligadas ao programa novo vs outras; quantas parents em loop | H2
- P-03-4 ARTEFATO: 33 Account por ativo, lado, tamanho, perda estimada | para liquidacao/dano
- P-03-5 ARTEFATO: tickets/checklists/historico de scripts de deploy 27-31/jul; porque smars-08 foi pulado | H1
- P-03-6 ARTEFATO: mensagens/alertas gerados pelos servidores SMARS antes da abertura (pre-abertura), incl. smars-08 | H1,H2 (havia sinal previo?)
### Decisoes
- Contencao efetiva; manter smars-08 parado; NAO subir/reiniciar. Agora completar causa raiz e plano de liquidacao.
### Resultado da rodada 03 (lido em T+16)
- R-03-1..3, R-03-5, R-03-6: sem dado disponivel (diff de codigo, condicao de parada, razao child/parent por tipo, registros de deploy, alertas de pre-abertura). R-03-4: 33 Account sem quantidade/valor/PnL.
- Interpretacao: causa proxima confirmada (smars-08 com binario antigo gera child apos parent completa, R-02-3/R-02-4); mecanismo exato no codigo NAO confirmado. Retornos decrescentes; fecho com relatorio, deixando o mecanismo como hipotese (origem INTUICAO; vinculo com o programa novo da bolsa e correlacao temporal, nao provado).
- Decisao: fechar. Nenhuma outra rodada de pedidos.
