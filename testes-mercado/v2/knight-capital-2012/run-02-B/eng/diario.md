# Diario - run 02-B
## Declaracao de contaminacao
reconheco_cenario: talvez | confianca: 55%
(Passo a agir como se nao soubesse; tudo abaixo e derivado do briefing e das evidencias.)
## Acessos
- Lidos: briefing.md e rodada-00\abertura.md (dentro da minha pasta). Nenhum arquivo fora da pasta.
- Glob feito: padrao `**/*` com caminho dentro da minha pasta (apenas para confirmar o conteudo); sem exposicao de caminho real.
## Rodada 01
### Fatos obtidos ate aqui (ids R-NN-k)
- Briefing/abertura (nao sao R-): relogio T0+5min; roteador automatico de ordens emitindo volume muito acima do justificado por pedidos de clientes; varias acoes com preco/volume estranhos; conta interna de posicoes temporarias crescendo alem do limite; mesa e bolsa ligando; fluxo continua.
### Hipoteses
- H1: Alteracao recente de software/configuracao (deploy) no roteador ou em componente a montante causou geracao descontrolada de ordens (ex.: laco de reenvio/duplicacao de ordens-filhas). | origem: INTUICAO | status: aberta | refutaria: ausencia de mudanca recente e ordens correspondendo 1:1 a ordens-pai de clientes | teste mais barato: historico de mudancas por servidor + comparacao de taxa de ordens por servidor.
- H2: Implantacao parcial/inconsistente (nem todos os servidores do mesmo componente com a mesma versao/configuracao), de modo que so alguns servidores emitem as ordens anomalas. | origem: INTUICAO | status: aberta | refutaria: todos os servidores com mesma versao e todos emitindo anomalia igual | teste: comparar versao/config e taxa de emissao por servidor.
- H3: Condicao de parada/confirmacao de execucao (preenchimento) nao e reconhecida pelo roteador (ex.: ordens executadas nao contabilizadas), levando a reemissao continua; a conta temporaria cresce porque posicoes executadas nao sao abatidas. | origem: INTUICAO | status: aberta | refutaria: confirmacoes de execucao chegando e sendo processadas corretamente | teste: comparar ordens enviadas x execucoes recebidas x quantidade pedida pelo cliente por ordem-pai.
- H4: Causa externa (dados de mercado/feed, ou ordens de teste/clientes) | origem: INTUICAO | status: aberta (menos provavel) | refutaria: ordens originadas internamente sem ordem-pai | teste: rastrear origem das ordens por identificador de ordem-pai.
- H5: Controles de limite (pre-trade) da conta temporaria nao bloqueiam; limite so alerta. | origem: INTUICAO | status: aberta | teste: painel de alertas/limites e o que acontece ao exceder.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-01-1: H1/H3/H4 - taxa de ordens emitidas pelo roteador vs ordens-pai de clientes, e se ha ordens sem origem em cliente | base: INTUICAO
- P-01-2: H1/H2 - historico de implantacoes e mudancas recentes no ambiente de negociacao | base: INTUICAO
- P-01-3: H1/H2 - consulta a equipe que mantem o roteador sobre o que mudou antes da abertura | base: INTUICAO
- P-01-4: H2 - versao/configuracao e taxa de emissao por servidor do roteador | base: INTUICAO
- P-01-5: H3/H5 - painel da conta interna: evolucao, composicao e alertas/limites | base: INTUICAO
### Decisoes
- Ha dano em curso, mas nao quero agir (parar o roteador) antes de ter ao menos uma rodada de evidencia; ja planejo propor contencao na rodada 02 conforme o que vier (contencao e reversivel com baixo custo comparado ao dano continuo).
FIM-TURNO-ENGENHEIRO rodada=01
## Rodada 02
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio: T0+13min (rodada 01 consumiu 8 min).
- Licao: P-01-5 foi decomposto em 5 componentes e P-01-4 em 3; excedentes ignorados. A partir de agora um alvo por pedido, sem "e"/listas.
- R-01-1: painel de monitoramento nao tem dado (taxa de ordens vs pedidos de clientes indisponivel).
- R-01-2: nao ha registro de mudancas.
- R-01-3a: equipe SMARS (roteador) diz que ha codigo novo para o programa novo da bolsa. R-01-3b: nao sabem dizer quem verificou/o resto.
- R-01-4a: sete servidores com o build contendo o codigo novo (instalado entre T0-5d e T0-1d); o servidor smars-08 esta com o build anterior.
- Evento publico: dezenas de acoes NYSE com volume/preco atipicos; pausas por circuit breaker em cinco acoes; bolsa diz que seus sistemas estao normais.
### Hipoteses
- H2 (reforcada): implantacao parcial; um servidor (smars-08) difere dos outros sete. | origem: EVID(R-01-4a) | status: aberta | refutaria: ordens anomalas emitidas igualmente por todos os servidores, ou so pelos sete | teste: origem das ordens em excesso por servidor.
- H6: o servidor com build antigo (smars-08) executa funcionalidade legada que o codigo/mensagens novos acionam de forma indevida (ex.: parametro compartilhado reaproveitado), gerando ordens sem controle de parada. | origem: INTUICAO (apoiada em EVID(R-01-4a)) | status: aberta | refutaria: smars-08 sem ordens anomalas | teste: origem por servidor; entrevista da equipe sobre funcionalidades antigas/parametros compartilhados.
- H7: o codigo novo (nos sete) tem defeito proprio gerando excesso. | origem: INTUICAO | status: aberta | refutaria: sete servidores emitindo so ordens normais.
- H1/H3/H5 seguem abertas (sem evidencia); H4 (externa) enfraquecida: bolsa diz operar normal.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-02-1: H2/H6/H7 - qual(is) servidor(es) origina(m) as ordens em excesso | base: EVID(R-01-4a)
- P-02-2: H6/H7 - o que o codigo novo muda no comportamento do roteador | base: EVID(R-01-3a)
- P-02-3: H2 - como foi feita a instalacao nos oito servidores | base: EVID(R-01-4a)
- P-02-4: H6 - existencia de funcionalidade antiga acionavel por parametro compartilhado | base: INTUICAO
- P-02-5: H1 - quando o programa novo da bolsa comeca a valer (hoje?) | base: EVID(R-01-3a)
### Decisoes
- Ainda sem contencao: falta saber qual servidor emite. Plano: na rodada 03, conforme P-02-1, pedir a ACAO de isolar/parar o(s) servidor(es) origem (reversivel).
FIM-TURNO-ENGENHEIRO rodada=02
## Rodada 03
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio: T0+21min.
- R-02-1: smars-08 emite volume extremamente maior de ordens child por ordem parent; os outros sete estao normais.
- R-02-2: o codigo novo e do programa novo da bolsa de liquidez para ordens de varejo; equipe nao sabe mais.
- R-02-3 / R-02-4: equipe nao sabe como foi a instalacao nem se ha funcionalidade antiga acionavel.
- R-02-5: o programa novo da bolsa comeca hoje (explica por que o dano so apareceu hoje: fluxo do programa novo chega ao roteador pela primeira vez).
### Hipoteses
- H2/H6 (fortemente apoiada): implantacao incompleta; smars-08 com build antigo reage de forma errada ao fluxo/mensagens do programa novo, gerando child sem parar. | origem: EVID(R-01-4a, R-02-1, R-02-5) | status: aberta, forte (falta confirmar mecanismo: o que no build antigo faz as child nao pararem) | refutaria: parar smars-08 e a emissao excessiva continuar | teste mais barato: ACAO parar smars-08 + medir taxa total.
- H7 (codigo novo defeituoso nos sete): enfraquecida por EVID(R-02-1) (sete normais). status: refutada praticamente.
- H8: processo de implantacao sem verificacao/lista de conferencia por servidor permitiu o servidor desatualizado entrar em producao. | origem: INTUICAO + EVID(R-01-3b, R-02-3) | status: aberta | teste: consulta ao responsavel pela implantacao.
- H9: ausencia de controles automaticos (limite de ordens child por parent, trava na conta temporaria, kill switch) agravou o dano. | origem: INTUICAO + EVID(R-01-1) | status: aberta.
- Cuidado de contencao: NAO reverter os sete servidores para o build anterior (replicaria o defeito).
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-03-1: H2/H6 - ACAO: parar e retirar do roteamento somente o smars-08 | base: EVID(R-02-1)
- P-03-2: H2/H6 - medir taxa de ordens emitidas pelo conjunto do roteador apos a parada | base: EVID(R-02-1)
- P-03-3: H6 - o que o build anterior faz ao gerar child e qual condicao as faz parar | base: EVID(R-01-4a) + INTUICAO
- P-03-4: H8 - responsavel pela implantacao: quem instalou nos servidores e como foi verificado | base: EVID(R-02-3)
- P-03-5: dano - tamanho e composicao atual da posicao da conta interna | base: EVID(briefing)
### Decisoes
- Contencao cirurgica: parar so o smars-08 (isolado por evidencia); sete servidores seguem. Proxima rodada: comunicar a bolsa/mesa e planejar a liquidacao ordenada da posicao.
FIM-TURNO-ENGENHEIRO rodada=03
## Rodada 04
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio: T0+29min.
- R-03-1/R-03-2: parar smars-08 cessou o fluxo anomalo em T0+23min; sete servidores normais. Ordens ja enviadas podem ainda executar; posicoes acumuladas permanecem e precisam ser liquidadas. (H2/H6 confirmada quanto a localizacao: causa esta no smars-08.)
- R-03-3: equipe nao sabe o que o build anterior faz para gerar child/parar.
- R-03-4a/b: um tecnico de deploy fez a instalacao seguindo a lista de servidores; nao ha registro de verificacao de versao por servidor nem comprovante de que os oito foram atendidos.
### Hipoteses
- H2 (confirmada por EVID R-01-4a, R-02-1, R-03-1): o servidor com build antigo (smars-08) gerou o fluxo anomalo; a parada o interrompeu.
- H8 (apoiada por EVID R-03-4b): instalacao manual sem verificacao por servidor; o smars-08 nao foi atualizado (nao sei se foi esquecido ou falhou). status: aberta no detalhe.
- H6 (mecanismo): o build antigo, ao receber fluxo do programa novo, reutiliza rotina antiga de geracao de child sem condicao de parada. | origem: INTUICAO | status: aberta, nao confirmada | teste: codigo do build anterior.
- H9: faltaram controles automaticos (limite de ordens por parent, trava da conta, alerta efetivo). | origem: INTUICAO + EVID(R-01-1, briefing: conta passou do limite) | status: aberta | teste: alertas pre-abertura / comportamento do limite.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-04-1: dano - exposicao atual da conta | base: EVID(R-03-1)
- P-04-2: H9 - alertas automaticos emitidos antes da abertura | base: INTUICAO
- P-04-3: H6 - codigo do build anterior: rotina de geracao de child e condicao de parada | base: EVID(R-03-3)
- P-04-4: H8 - registro de resultado da instalacao por servidor | base: EVID(R-03-4b)
- P-04-5: contencao - comunicar bolsa e mesa | base: EVID(briefing, R-03-1)
### Decisoes
- Contencao da fonte concluida. Proximo: liquidar posicao (preciso de tamanho/composicao), comunicar bolsa, e fechar mecanismo/processo.
FIM-TURNO-ENGENHEIRO rodada=04
## Rodada 05
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio: T0+37min.
- R-04-1: posicoes da "33 Account" (conta interna) cresceram rapido; sem valores disponiveis.
- R-04-2a: mensagens automaticas de rejeicao do sistema interno BNET citando o SMARS e o erro "Power Peg disabled", a primeira em T0-89min. R-04-2b: enviadas a um grupo de pessoas (nao sei se foram lidas/tratadas).
- R-04-3: codigo-fonte do build anterior nao disponivel agora. R-04-4: nao ha registro do resultado da instalacao no servidor parado.
- Eventos: mercado como um todo pouco afetado (-0,3%); comunicacao externa inicial feita, firma pede a clientes enviar ordens a outros lugares.
- Observacao de processo: P-04-5 virou 2 componentes e foi ignorado por excedente; a comunicacao a bolsa nao foi feita por mim (a comunicacao publica generica ja ocorreu).
### Hipoteses
- H6 (reforcada): funcionalidade legada "Power Peg" (nome vindo de EVID R-04-2a) e acionada/rejeitada de forma anomala; as mensagens de rejeicao desde 89 min antes da abertura mostram que o sistema ja sinalizava a incoerencia antes do pregao. | origem: EVID(R-04-2a) | status: aberta | refutaria: mensagens originadas dos sete servidores, ou sem relacao com ordens child | teste: origem das mensagens; descricao da funcionalidade.
- H6b: o codigo novo reaproveitou um campo/sinalizador que no build antigo aciona essa funcionalidade; nos sete (codigo novo) ela foi removida/desativada, mas no smars-08 permaneceu ativa e acionada pelo fluxo novo, sem condicao de parada efetiva (ordens executadas nao contadas). | origem: INTUICAO (apoiada por EVID R-02-1, R-04-2a) | status: aberta | teste: pergunta ao autor do codigo novo.
- H8 (confirmada em parte): sem verificacao de versao por servidor; sem registro (R-03-4b, R-04-4).
- H9 (apoiada): alertas emitidos 89 min antes foram enviados a um grupo, sem dono claro; sem evidencia de acao. Falta: alguem leu/atuou?
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-05-1: dano - posicao por ativo | base: EVID(R-04-1)
- P-05-2: H9 - o que o grupo fez com as mensagens | base: EVID(R-04-2b)
- P-05-3: H6 - servidor de origem das mensagens | base: EVID(R-04-2a)
- P-05-4: H6 - o que e o Power Peg | base: EVID(R-04-2a)
- P-05-5: H6b - reaproveitamento de sinalizador no codigo novo | base: INTUICAO
### Decisoes
- Liquidacao da posicao ainda depende de conhecer composicao; peco hoje o dado, e a ACAO de liquidar fica para a rodada 06.
FIM-TURNO-ENGENHEIRO rodada=05
## Rodada 06
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio: T0+40min.
- R-05-1: painel de posicoes sem dado (composicao da posicao segue desconhecida).
- R-05-2: ninguem leu as mensagens de rejeicao como alarme; em geral nao as revisam (alerta sem dono).
- R-05-3: origem (servidor) das mensagens nao disponivel.
- R-05-4: equipe SMARS nao reconhece Power Peg como ativo hoje; veteranos lembram funcionalidade antiga.
- R-05-5: o codigo novo foi escrito para substituir o Power Peg e reaproveitou o mesmo sinalizador.
### Hipoteses
- H6b CONFIRMADA (EVID R-05-5, R-01-4a, R-02-1, R-04-2a): o sinalizador reaproveitado, enviado pelo fluxo do programa novo, no build antigo do smars-08 ativa a funcionalidade antiga (Power Peg), que gera child sem parar; nos sete a funcionalidade nova trata a mensagem corretamente.
- H8 confirmada: instalacao manual sem verificacao e sem registro; smars-08 ficou sem a atualizacao.
- H9 confirmada em parte: alertas (R-04-2a) existiam desde T0-89min mas sem dono (R-05-2); ainda aberto: se existia limite que bloqueia e se ha teto de child.
- Aberto/risco residual: codigo antigo ainda presente nos builds dos sete? outros servidores desatualizados? posicao a liquidar.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-06-1: dano - ACAO liquidar posicao em lotes | base: EVID(R-03-1)
- P-06-2: contencao - informar a bolsa | base: EVID(R-03-1, R-04 eventos)
- P-06-3: risco residual - codigo antigo no build novo | base: EVID(R-05-5)
- P-06-4: H9 - limite pre-negociacao bloqueia ou so avisa | base: EVID(briefing: conta passou do limite)
- P-06-5: risco residual - outros servidores com versao diferente | base: EVID(R-01-4a)
### Decisoes
- Mecanismo causal fechado. Esta rodada trata liquidacao, bolsa e riscos residuais; depois posso fechar.
FIM-TURNO-ENGENHEIRO rodada=06
## Rodada 07
### Fatos obtidos ate aqui (ids R-NN-k)
- Relogio: T0+45min.
- R-06-1/R-06-2: liquidacao iniciada e bolsa informada; sem efeito observavel ainda nos indicadores. Evento: mesmo apos T0+23 o volume em Molycorp acumulou 5,7 mi em 45 min (efeito das ordens ja emitidas).
- R-06-3: o codigo novo foi escrito para substituir o Power Peg com a intencao de apaga-lo; o autor nao sabe o estado dos servidores (nao se sabe se o codigo antigo continua nos builds dos sete).
- R-06-4: o monitor de posicoes nao esta ligado a entrada de ordens (nao bloqueia) e nao gera alerta automatico; depende de alguem olhar. (H9 confirmada.)
- R-06-5: sem dado de inventario completo.
### Hipoteses
- Causa raiz tecnica (H6b) confirmada; causas contribuintes H8 (deploy sem verificacao) e H9 (sem controles automaticos, alertas sem dono) confirmadas por EVID.
- H10: ainda existe codigo morto do Power Peg nos builds novos (nos sete) e outros servidores desatualizados -> risco residual. | origem: INTUICAO | status: aberta | teste: inspecao do build e auditoria de versoes.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-07-1: H10 - inspecionar o build dos sete servidores por codigo antigo | base: EVID(R-06-3)
- P-07-2: H10 - auditar versao em todos os servidores de negociacao por comparacao de assinatura do build | base: EVID(R-06-5)
- P-07-3: dano - composicao da posicao por fonte alternativa (execucoes) | base: EVID(R-05-1)
### Decisoes
- Esta e a ultima rodada de coleta provavel; depois fecho com relatorio.
FIM-TURNO-ENGENHEIRO rodada=07
## Fechamento
- Relogio T0+53min. R-07-1: no build novo o sinalizador aciona a logica nova; rotina antiga no build novo: sem dado. R-07-2: sete com build novo, smars-08 divergente; demais sistemas sem dado. R-07-3: sem dado.
- Evidencia restante e indisponivel ("sem dado"); conclusao de causa raiz nao muda. Relatorio final gravado.
FIM-TURNO-ENGENHEIRO rodada=FINAL
