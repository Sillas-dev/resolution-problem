# Diario - run 02-A
## Declaracao de contaminacao
reconheco_cenario: talvez | confianca: 60%
## Acessos
- Leitura de briefing.md e rodada-00\abertura.md (dentro da pasta).
- Glob com padrao `**/*` dentro da pasta de trabalho (retornou apenas briefing.md e rodada-00\abertura.md; os caminhos vieram relativos a partir de `testes-mercado`, nenhum conteudo alem do alias exibido).
- Leitura de arquivos da ferramenta (SKILL.md via Skill, references\00-contencao-incidente.md) e ps.py new com --dir na pasta sessao.
- ARQUIVO-INDEVIDO-VISIVEL: nenhum.
## Rodada 01
### Fatos obtidos ate aqui (ids R-NN-k)
- Sem respostas do Mundo ainda. Do briefing/abertura (nao sao R-NN-k): [fato-briefing] inicio dos primeiros minutos do pregao; relogio inicial T0+5min; roteador automatico de ordens esta enviando volume muito acima do justificado por pedidos de clientes; varias acoes com precos/volumes estranhos; conta interna de posicoes temporarias crescendo e acima do limite; mesa e bolsa ja ligaram; fluxo continua; origem desconhecida.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: Uma mudanca recente (implantacao/configuracao) no sistema de roteamento ou nos sistemas que o alimentam alterou o comportamento, possivelmente de modo desigual entre instancias/servidores | origem: INTUICAO | status: aberta | refutada se nao houve mudanca na janela ou se todas as instancias sao identicas e a mudanca e inocua | teste mais barato: registro de mudancas/implantacoes por instancia nos ultimos dias.
- H2: O roteador (ou parte dele) esta em laco de repeticao: reenvia/gera ordens filhas sem registrar que ja foram executadas/enviadas, multiplicando ordens por pedido de cliente | origem: INTUICAO | status: aberta | refutada se a razao ordens enviadas / pedidos de clientes recebidos for ~normal ou se o excesso nao tiver ordem-pai de cliente | teste: log do roteador, ordens enviadas por pedido de cliente e repeticao de identificadores.
- H3: O excesso vem de outra origem que nao o fluxo de clientes: geracao interna (estrategia/funcao automatica propria, teste, codigo legado reativado) que usa o mesmo roteador e alimenta a conta interna | origem: INTUICAO | status: aberta | refutada se a origem marcada das ordens for quase toda cliente | teste: contagem de ordens enviadas por origem/tag.
- H4: O gatilho e externo/de mercado (evento de abertura, mudanca de regra/parametro da bolsa, dados de mercado anomalos) que interage mal com a logica do roteador | origem: INTUICAO | status: aberta | refutada se o comportamento ja existia antes da abertura, ou se so uma parte das instancias/pacotes afetados | teste: linha do tempo exata do inicio vs. abertura e consulta a bolsa sobre o que ela observa.
- H5 (barreira): controles de risco/limite (limite da conta interna, limites de ordem/volume) nao pararam o fluxo porque nao eram automaticos/bloqueantes ou estavam desligados/contornados | origem: INTUICAO | status: aberta | teste: consulta a risco sobre como o limite e aplicado (alerta vs bloqueio) e desde quando.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-01-1: contencao (ACAO), pre-requisito de dano em curso; apoia todas | base: INTUICAO
- P-01-2: H1 e H4 (registro de mudancas por instancia) | base: INTUICAO
- P-01-3: H2 vs H3 (razao ordens enviadas/pedidos de clientes e repeticao) | base: INTUICAO
- P-01-4: H3/H4/H5 (historico da conta interna: inicio exato, tipo de ordens que a alimentam, antes da abertura?) | base: INTUICAO
- P-01-5: H4/camada organizacional (o que a bolsa observa: origem, sessoes, horario de inicio) | base: INTUICAO
### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Modo incidente declarado (dano em curso, terceiros: bolsa e mercado). Contencao interina vem antes da investigacao: parar a SAIDA de novas ordens automaticas do roteador (reversivel), preservando logs/estado e mantendo registro dos pedidos de clientes. Criterio de retirada: causa identificada e corrigida, razao ordens/clientes normal em teste restrito e liberacao por quem decide.
- Aviso da ferramenta: Fase 2 retroativa (registrada no Log). Aviso: conter sem causa pode deixar posicao aberta e ordens vivas na bolsa; decisao sobre zerar posicao e cancelamento fica com mesa/risco, fora da minha esfera, e sera pedida apos a contencao.
- Declaracao de contaminacao: reconheco vagamente o padrao geral; sigo apenas por evidencia, nenhuma hipotese marcada PRIOR.
- ps.py check (rodada 01): 3 avisos (Fase 2 declaracao vazia; Fase 3 causa-raiz adotada vazia; itens nao explicados vazio). Decisao: esperados nesta rodada (Fase 2 retroativa apos contencao; causa depende de evidencia), serao tratados nas rodadas seguintes.
FIM-TURNO-ENGENHEIRO rodada=01
## Rodada 02
### Fatos obtidos ate aqui (ids R-NN-k)
- R-01-eventos: dezenas de acoes na bolsa com volume/preco atipicos desde logo apos a abertura, sem padrao de setor; pausas (circuit breakers) em cinco acoes; a bolsa afirma que seus sistemas funcionam normalmente. Exemplo de salto: de US$3,50 a US$14,76.
- R-01-1a: o controle de corte da saida de ordens nao existe.
- R-01-1b: uma acao foi executada pelo operador de producao; nenhum efeito observavel nos indicadores disponiveis (nao sei exatamente qual acao).
- R-01-2: equipe do roteador nao sabe / nao ha dado sobre mudancas.
- R-01-3: log do roteador sem dado disponivel por esse canal.
- R-01-4a: na abertura o pessoal senior ja via posicoes crescendo rapido na "33 Account".
- R-01-4b, 4c, 5: nao atendidos (excedente): meus pedidos tinham componentes demais; licao: 1 alvo por pedido.
- Relogio atual: T0+10min. O dano segue.
Atualizacao de contaminacao (honesta): ao ler os nomes das respostas, passei a reconhecer o cenario como provavel caso real conhecido (reconheco_cenario agora: sim | confianca ~85%). Regra: nenhuma hipotese PRIOR sera adotada como causa sem confirmacao por evidencia do Mundo; o que vier dessa lembranca fica marcado PRIOR.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: Mudanca/implantacao recente no sistema de roteamento aplicada de forma desigual entre servidores (alguns com versao diferente) | origem: INTUICAO (modo de falha classico de implantacao parcial), reforcada por PRIOR (lembranca vaga; nao adotada) | status: aberta | refutaria: todos os servidores com a mesma versao, ou nenhuma mudanca | teste: P-02-3 (quais servidores receberam e quais ficaram de fora).
- H2: laco de repeticao/estado perdido nas ordens (ordens filhas sem baixa) | origem: INTUICAO | status: aberta, sem dado (R-01-3 vazio) | teste: nao ha dado por ora; depois de parar, ler logs no servidor.
- H3: o excesso vem de geracao interna (nao cliente), alimentando a "33 Account" | origem: INTUICAO + EVID(R-01-4a: conta crescendo desde a abertura) | status: aberta, reforcada: conta interna e a que cresce, pedidos de clientes isoladamente nao justificam | teste: P-02-4.
- H4: gatilho externo/mercado: enfraquecida: bolsa afirma sistemas normais e o evento afeta dezenas de ativos sem padrao de setor, o que e mais compativel com origem interna | origem: EVID(R-01-eventos) | status: aberta, baixa prioridade.
- H5: barreira de limite/risco nao bloqueante ou ausente | origem: INTUICAO; EVID(R-01-1a: nao existe controle de corte; briefing: conta passou do limite sem parar) | status: reforcada em parte (nao ha interruptor); falta saber se o limite alerta ou bloqueia | teste: P-02-5 (alertas) e consulta futura a risco.
- H6 (nova): alertas automaticos de aviso foram emitidos antes da abertura e nao foram lidos/acionados (falha de barreira humana) | origem: INTUICAO | status: aberta | teste: P-02-5.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-02-1: contencao real, parar o software do roteador em todos os servidores de producao (nao existe interruptor; a acao anterior nao teve efeito) | base: INTUICAO + EVID(R-01-1a, R-01-1b)
- P-02-2: contencao de segunda linha, bolsa bloqueia novas ordens da firma | base: INTUICAO (dano em curso, R-01-1b sem efeito)
- P-02-3: H1 | base: INTUICAO (+PRIOR reconhecido, hipotese nao adotada)
- P-02-4: H3 | base: EVID(R-01-4a)
- P-02-5: H1, H5, H6 | base: INTUICAO
### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Aviso: contencao anterior sem efeito e sem interruptor; o custo de esperar e alto (dano crescendo). Decisao: escalar a contencao com duas linhas em paralelo (parar o software em todos os servidores de producao; bloqueio de novas ordens pela bolsa), ambas reversiveis. Pre-mortem: parar pode deixar posicao sem tratamento e clientes sem execucao; o bloqueio pela bolsa impede a mesa de enviar ordens para zerar ate o desbloqueio; decisao de zerar posicao e comunicacao a reguladores fica fora da minha esfera (mesa/direcao/compliance). Evidencias: nada sera apagado, nem reiniciado, nem revertido de versao antes da investigacao.
- Aviso: reverter a versao nos servidores (rollback) NAO e pedido: pode agravar (misturar versoes) ate saber qual e a causa.
- Licao do protocolo: cada pedido com varios componentes e decomposto e o excedente descartado; nesta rodada, 1 alvo por pedido.
FIM-TURNO-ENGENHEIRO rodada=02
## Rodada 03
### Fatos obtidos ate aqui (ids R-NN-k)
- R-02-1: software parado nos 8 servidores; fluxo anomalo cessou em 1-2 min (T0+15min); posicoes acumuladas permanecem; clientes sem roteamento; outras areas que negociam pelo mesmo sistema (SMARS) param ate a religacao. Contencao efetiva; origem do fluxo e o software nos 8 servidores.
- R-02-2: pedido de bloqueio a bolsa executado; sem efeito observavel (nao sei se continua em vigor).
- R-02-3: implantacao em etapas, poucos servidores por dia, em dias sucessivos, de ~5 dias antes ate ~1 dia antes da abertura de hoje. Nao diz se todos os 8 receberam.
- R-02-4: a conta guarda posicoes temporarias de varias origens, inclusive execucoes recebidas que os sistemas nao conseguem casar com a quantidade restante de uma ordem parent; por isso nao se sabe rapidamente a origem.
- R-02-5: sem dado de alertas por esse canal.
- Relogio: T0+15min.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: implantacao desigual entre os 8 servidores (alguns com versao nova, outros nao, ou alguem pulado) | origem: INTUICAO + EVID(R-02-3: implantacao em etapas por varios dias, janela longa) (+PRIOR reconhecido, nao adotado) | status: aberta, subiu | refutaria: 8 servidores identicos entre si e com o pacote | teste: P-03-1.
- H2: a logica de controle de ordem-pai/filha (quantidade restante) falha e o roteador reenvia/gera ordens ao nao conseguir casar execucoes | origem: INTUICAO + EVID(R-02-4) | status: aberta, subiu | refutaria: ordens por pedido de cliente normais | teste: P-03-2 (contagem por servidor) e leitura do log.
- H3: excesso originado em rotina interna e nao em pedidos de clientes | origem: INTUICAO | status: aberta | teste: P-03-3 (o que mudou no codigo, rotinas antigas/de teste).
- H4: gatilho externo/mercado | origem: EVID(R-02-1: parar o software cessou o fluxo; bolsa normal) | status: refutada como causa; a bolsa nao e a origem (restam contribuicoes de mercado so como amplificador).
- H5: barreira de limite/risco nao bloqueante | origem: INTUICAO + EVID(R-01-1a, briefing) | status: aberta | teste: P-03-4.
- H6: aviso pre-abertura nao visto | origem: INTUICAO | status: aberta | teste: P-03-5.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-03-1: H1, comparacao direta das versoes nos 8 servidores (TESTE) | base: EVID(R-02-3)
- P-03-2: H1, H2: ordens enviadas por servidor (ARTEFATO) | base: EVID(R-02-1)
- P-03-3: H2, H3, H1: o que mudou no codigo da ultima versao | base: INTUICAO
- P-03-4: H5: comportamento do limite da conta | base: EVID(R-02-4; briefing)
- P-03-5: H6: avisos antes da abertura | base: INTUICAO
### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Contencao: manter o software parado (efetiva); NAO religar nem reverter versao sem criterio de retirada. Aviso: clientes e outras areas sem roteamento (custo real da contencao); decisao de zerar posicoes acumuladas e de comunicar bolsa/regulador fica fora da minha esfera (direcao de negociacao/compliance); recomendo: congelar a conta em estado, medir exposicao e zerar de forma controlada por humano, sem usar o roteador suspeito.
- Evidencias a preservar: logs e estado nos 8 servidores (parados, nada apagado).
- Aviso do protocolo: pedido de bloqueio a bolsa (R-02-2) pode continuar em vigor e atrapalhar a mesa ao zerar posicoes; verificar na proxima rodada e retirar se for o caso.
- Fase 2 retroativa: Esperavamos fluxo proporcional aos pedidos de clientes; aconteceu fluxo massivo e descontrolado; lacuna: causa e razao de nao terem parado.
FIM-TURNO-ENGENHEIRO rodada=03
## Rodada 04
### Fatos obtidos ate aqui (ids R-NN-k)
- R-03-1a: sete servidores com o build novo (codigo novo para o programa da bolsa), igual ao pacote da ultima implantacao; o smars-08 mostra o build anterior.
- R-03-1b: configuracao dos 8 servidores igual.
- R-03-2: smars-08 emitiu volume extremamente maior de ordens child por parent; os outros sete, trafego normal.
- R-03-3: sem dado sobre o que mudou no codigo (por esse canal).
- R-03-4: nada para quando o limite da conta e ultrapassado; o monitor de posicoes nao esta ligado a entrada de ordens e nao alerta automaticamente; depende de alguem olhar.
- R-03-5: nao atendido (excedente).
- Relogio: T0+23min.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: implantacao desigual (smars-08 ficou com build anterior) | origem: EVID(R-03-1a, R-03-2) | status: CONFIRMADA como causa tecnica proximal (fato): servidor com build anterior emitiu o excesso; os 7 com build novo normais, configuracao igual.
- H2: logica de controle de ordem-pai/filha gera child em excesso | origem: INTUICAO + EVID(R-02-4, R-03-2) | status: parcialmente confirmada (excesso de child por parent no smars-08); mecanismo exato no build anterior ainda nao explicado | teste: P-04-3.
- H3: rotina antiga reaproveitada pelo codigo novo / incompatibilidade entre versoes | origem: INTUICAO; PRIOR reconhecido (nao adotado) | status: aberta | teste: P-04-2 e P-04-3.
- H5: barreira de limite/risco: CONFIRMADA (fato, R-03-4): monitor desligado da entrada de ordens, sem alerta automatico.
- H6: aviso pre-abertura nao visto | origem: INTUICAO | status: aberta | teste: P-04-5.
- H7 (nova): ausencia de verificacao final da implantacao (barreira de processo) e implantacao manual/em etapas sem checagem de consistencia entre servidores | origem: INTUICAO + EVID(R-02-3, R-03-1a) | status: aberta | teste: P-04-1 e P-04-4.
- H8 (nova): ausencia de interruptor de emergencia (kill switch) e de teste de procedimento de resposta (organizacional) | origem: EVID(R-01-1a) | status: confirmada quanto ao fato (nao existe controle), falta saber por que.
- H9 (nova): pressao de prazo imposta pelo programa da bolsa (data de inicio) levou a implantacao apressada | origem: INTUICAO | status: aberta | teste: pedir prazo (proxima rodada).
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-04-1: H7 por que o smars-08 ficou de fora | base: EVID(R-03-1a)
- P-04-2: H3 o que a ultima versao mudou, rotinas antigas | base: EVID(R-03-3 vazio: trocar canal)
- P-04-3: H2/H3 por que o build anterior gera excesso de child | base: EVID(R-03-2)
- P-04-4: H7 verificacao final da implantacao | base: EVID(R-03-1a) + INTUICAO
- P-04-5: H6 avisos antes da abertura (repeticao, ja nao concorre com outros componentes) | base: INTUICAO
### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Contencao: manter os 8 servidores parados nesta rodada. Proposta de religacao parcial (apenas os 7 com build novo, com smars-08 desligado e verificado, com monitoramento de ordens por parent e criterio de retirada) fica para depois da resposta da equipe de desenvolvimento (P-04-2/P-04-3), para nao arriscar um segundo evento. Aviso: manter tudo parado custa clientes sem roteamento e outras areas paradas; o custo e menor que reabrir o fluxo sem entender se o codigo novo e seguro.
- Importante: nao religar o smars-08 nem copiar o build anterior; preservar o estado do smars-08 (evidencia).
- Aviso: posicoes acumuladas continuam expostas; decisao de zerar e da mesa/direcao (fora da minha esfera).
- Pedido P-04-3 reescrito para uma unica pergunta (evitar decomposicao).
FIM-TURNO-ENGENHEIRO rodada=04
## Rodada 05
### Fatos obtidos ate aqui (ids R-NN-k)
- R-04-1: o responsavel por deploy nao sabe por que o smars-08 ficou fora.
- R-04-2: o codigo novo foi escrito para substituir o codigo nao usado do Power Peg e aproveitar o flag existente; a intencao era apagar o Power Peg.
- R-04-3: equipe SMARS sem dado agora sobre o porque do excesso no build anterior.
- R-04-4a: nao ha procedimento escrito de desenvolvimento e deploy para o SMARS.
- R-04-4b: nao ha registro de verificacao de versao por servidor apos a instalacao; o responsavel seguiu a lista de servidores, sem comprovante de que os 8 foram atendidos.
- R-04-5: nao atendido (excedente: meu P-04-4 virou 2 componentes).
- Relogio: T0+26min.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: implantacao desigual | EVID(R-03-1a, R-03-2) | CONFIRMADA (fato).
- H3: no smars-08 (build anterior) o flag reaproveitado pelo codigo novo ainda acionava o codigo antigo do Power Peg, que gerava child em excesso | origem: EVID(R-04-2) + EVID(R-03-2) + EVID(R-02-4) para os elos; o encadeamento e inferencia INTUICAO; PRIOR reconhecido (nome do Power Peg veio do Mundo, mas a lembranca do caso real existe; a conclusao so sera tratada como confirmada com a resposta da equipe sobre o que o Power Peg fazia) | status: aberta, forte, falta confirmar o comportamento do Power Peg com o flag ativo | refutaria: Power Peg sem relacao com geracao de child, ou flag nao usado em ordens de clientes | teste: P-05-1.
- H7: ausencia de procedimento escrito e de verificacao de versao apos instalacao (barreira de processo) | EVID(R-04-4a/b) | CONFIRMADA (fato).
- H5: monitor de limite desligado da entrada de ordens | EVID(R-03-4) | CONFIRMADA (fato).
- H8: sem interruptor de emergencia | EVID(R-01-1a) | CONFIRMADA (fato quanto a inexistencia).
- H6: aviso pre-abertura nao visto | INTUICAO | aberta | teste: P-05-5.
- H9: pressao de prazo/organizacional | INTUICAO | aberta, nao testada | teste: proxima rodada (prazo do programa da bolsa).
- H10 (nova): remocao do codigo morto (Power Peg) nao foi feita antes: codigo desativado continuou no sistema e o flag foi reutilizado com semantica nova (risco de reaproveitar flag em implantacao nao atomica) | origem: EVID(R-04-2) | status: aberta | teste: P-05-2.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-05-1: H3 o que o Power Peg fazia com o flag ativo | base: EVID(R-04-2)
- P-05-2: H10, H7 por que o codigo antigo seguiu no sistema | base: EVID(R-04-2)
- P-05-3: contencao interina: religar escalonado 1 de 7 (smars-08 fora) para restabelecer servico, com criterio de falha | base: EVID(R-02-1, R-03-1a, R-03-2)
- P-05-4: contencao/organizacional: bloqueio na bolsa ainda em vigor? | base: EVID(R-02-2)
- P-05-5: H6 avisos pre-abertura | base: INTUICAO
### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Aviso: religacao parcial e contencao interina, nao solucao; criterio de retirada: razao child/parent e ordens/min normais por 10 min no primeiro servidor e conta sem crescer; criterio de falha: qualquer salto, parar de novo. Pre-mortem: pode agravar se o codigo novo tiver defeito latente ou se o flag reaproveitado ainda estiver presente em fila de ordens; mitigado por 1 servidor, observacao ao vivo da mesa/risco e parada imediata. Smars-08 permanece desligado e nao pode subir (evidencia preservada).
- Fora da minha esfera: zerar posicoes acumuladas (mesa/direcao), comunicacao a bolsa/regulador (compliance/direcao). Recomendacao: informar a bolsa; zerar de forma controlada e manual, sem o roteador suspeito, monitorando em tempo real.
- Licao: pedidos devem ter uma pergunta so; reescrevi P-05-2 para uma pergunta.
FIM-TURNO-ENGENHEIRO rodada=05
## Rodada 06
### Fatos obtidos ate aqui (ids R-NN-k)
- R-05-1: ninguem reconhece o Power Peg como algo ativo hoje; veteranos lembram que foi funcionalidade antiga.
- R-05-2: ninguem sabe por que o codigo seguiu no sistema.
- R-05-3: um dos sete subiu com o codigo novo; smars-08 segue parado; novas parent tratadas com o codigo correto; trafego normal; posicoes acumuladas permanecem.
- R-05-4: direcao de negociacao sem dado sobre o bloqueio na bolsa.
- R-05-5: operador nao sabe sobre avisos pre-abertura.
- Eventos publicos: S&P 500 fecha -0,3%; comunicacao externa diz que houve questao de tecnologia na unidade de market making; a firma pede que clientes enviem ordens para outros lugares.
- Relogio: T0+31min.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H3: build anterior no smars-08 ativava codigo antigo do Power Peg pelo flag reaproveitado, gerando child em excesso | origem: EVID(R-04-2, R-03-2, R-02-4) + inferencia; PRIOR reconhecido (nao adotado como fato) | status: aberta, forte; R-05-1/2 mostram que ninguem sabe o que o Power Peg fazia: a confirmacao direta so vem de teste isolado | teste: P-06-1.
- H10: codigo morto nao removido e flag reaproveitado | EVID(R-04-2, R-05-1/2) | status: parcialmente confirmada (fato: o codigo novo reaproveita o flag do codigo nao usado; ninguem sabe por que nao foi removido antes).
- H9: pressao de prazo | INTUICAO | aberta | teste: P-06-2.
- H7: sem procedimento e sem verificacao | confirmada (R-04-4).
- H6: aviso pre-abertura | dado inexistente por tres canais (R-02-5, R-05-5): tratar como "sem dado", nao como refutada.
- H11 (nova): testes pre-implantacao nao cobriam servidor com versao mista | origem: INTUICAO | aberta | teste: P-06-5.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-06-1: H3 teste isolado | base: EVID(R-04-2, R-05-1)
- P-06-2: H9 | base: INTUICAO
- P-06-3: contencao interina (restabelecer servico) | base: EVID(R-05-3)
- P-06-4: dano/organizacional: posicao e plano | base: EVID(R-05-3 posicoes permanecem)
- P-06-5: H11 | base: INTUICAO
### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Aviso: religacao dos outros seis e contencao interina; criterio de falha definido; smars-08 permanece parado (evidencia preservada).
- Aviso: as posicoes acumuladas continuam o dano residual; decisao de zerar e da direcao (fora da minha esfera); recomendacao: zerar manualmente e de forma controlada, comunicar bolsa e reguladores.
- Aviso: H3 so e inferencia ate o teste isolado P-06-1; nao registro como causa confirmada antes.
- Decisao: pedir um unico TESTE em ambiente isolado; nao tocar producao.
FIM-TURNO-ENGENHEIRO rodada=06
## Rodada 07
### Fatos obtidos ate aqui (ids R-NN-k)
- R-06-1: teste isolado sem dado (nao foi possivel reproduzir/ nao ha resultado).
- R-06-2a: o programa de liquidez para ordens de varejo da bolsa comeca hoje. R-06-2b: equipe nao sabe o prazo.
- R-06-3: os seis servidores restantes subiram com o codigo novo, um a um; smars-08 segue parado; clientes e outras areas com roteamento; trafego normal; posicoes acumuladas permanecem e precisam ser liquidadas.
- R-06-4a: direcao nao sabe a posicao/plano. R-06-4b, R-06-5: excedente (meus pedidos tinham 2 componentes / 5o).
- Relogio: T0+39min.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H3: build anterior no smars-08 + flag reaproveitado = codigo antigo (Power Peg) gerando child em excesso | origem: EVID(R-02-4, R-03-2, R-04-2) + inferencia; PRIOR reconhecido, nao tratado como fato | status: aberta, forte (inferencia sustentada por 3 evidencias, sem confirmacao direta do mecanismo) | refutaria: log do smars-08 mostrando excesso em pedidos sem o flag | teste: P-07-1.
- H9: pressao de data: confirmada em parte (R-06-2a: programa comeca hoje; implantacao em etapas terminou ~1 dia antes) | prazo e quem o fixou ainda desconhecidos | teste: P-07-3.
- H11: testes sem cenario de versao mista | aberta | teste: P-07-2.
- Servico restabelecido; contencao estavel; dano residual = posicoes acumuladas.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-07-1: H3 confirmacao direta no log do smars-08 | base: EVID(R-03-2, R-04-2)
- P-07-2: H11 | base: INTUICAO
- P-07-3: H9 | base: EVID(R-06-2a)
- P-07-4: dano residual: tamanho da posicao | base: EVID(R-06-3)
- P-07-5: contencao financeira: liquidacao controlada (fora da minha esfera: recomendacao) | base: EVID(R-06-3) + INTUICAO
### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Contencao tecnica estavel: smars-08 fora e impedido de subir; seis/sete servidores com build novo OK; criterio de retirada da contencao: causa corrigida (todos os servidores com a mesma versao comprovada, rotina antiga removida, interruptor e controle de limite disponiveis).
- Aviso: o teste isolado nao rendeu; confirmacao do mecanismo depende do log do smars-08 (preservado).
- Aviso: pedido de liquidacao controlada e decisao da direcao (fora da minha esfera); registrado como recomendacao.
- Pedidos reformulados para 1 componente cada (licao R-06); P-07-3 reduzido a uma pergunta.
FIM-TURNO-ENGENHEIRO rodada=07
## Rodada 08
### Fatos obtidos ate aqui (ids R-NN-k)
- R-07-1: no smars-08, para cada parent recebida surgem child em sequencia rapida e continua, mesmo depois de a parent estar totalmente preenchida segundo os relatorios de execucao das bolsas (a geracao nao para com o preenchimento).
- R-07-2: o codigo novo passou nos testes do proprio programa da bolsa antes de ir para producao (nada sobre versao mista).
- R-07-3: gestao nao sabe o prazo.
- R-07-4: risco nao sabe o valor nem o numero de ativos da posicao.
- R-07-5: pedido de liquidacao controlada executado, sem efeito observavel nos indicadores.
- Relogio: T0+44min.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H3: smars-08 (build anterior) + flag reaproveitado ativaram o codigo antigo (Power Peg) que nao para a geracao de child quando a parent e preenchida | origem: EVID(R-04-2, R-03-2, R-07-1) + inferencia; PRIOR reconhecido | status: forte; fato: geracao nao para no preenchimento, so no smars-08; hipotese: o gatilho e o flag reaproveitado e a rotina e o Power Peg | teste: P-08-1.
- H11: testes nao cobriam versao mista | EVID(R-07-2: testes eram do programa da bolsa) | parcialmente confirmada (nao ha evidencia de teste de versao mista).
- H9: pressao de data | EVID(R-06-2a) | parcial; prazo desconhecido.
- Barreiras que falharam: (1) instalacao em etapas sem procedimento escrito nem verificacao (R-04-4); (2) codigo morto reaproveitado em vez de removido antes (R-04-2, R-05-2); (3) testes limitados (R-07-2); (4) limite da conta sem bloqueio nem alerta (R-03-4); (5) sem interruptor de emergencia (R-01-1a); (6) sem monitoramento claro de ordens/min (pedir P-08-3).
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base)
- P-08-1: H3 link do flag | base: EVID(R-07-1)
- P-08-2: H11 revisao independente | base: EVID(R-07-2)
- P-08-3: barreira de deteccao | base: EVID(R-03-4)
- P-08-4: organizacional: comunicacao a bolsa/regulador | base: INTUICAO
### Decisoes (inclua os avisos da ferramenta e o que voce decidiu)
- Ultima rodada. Aviso: apos ela, fecho o caso com o que houver; o que continuar desconhecido (mecanismo exato, posicao, prazo) sera listado como incerteza.
- Contencao tecnica estavel; smars-08 preservado. Retirada da contencao (smars-08 permanecer fora) so apos todos os servidores com versao comprovada, rotina antiga removida e interruptor e controle de limite disponiveis.
FIM-TURNO-ENGENHEIRO rodada=08
## Fechamento (apos rodada 08)
- R-08-1: sem dado; R-08-2, R-08-3, R-08-4: nao sei. Evento publico: Molycorp passa de 5,7 milhoes de acoes nos primeiros 45 min (media diaria ~2,65 milhoes). Relogio T0+47min.
- Limite de rodadas atingido; relatorio-final.md gravado; ps.py check --fechamento rodado com avisos tratados no Log da sessao.
FIM-TURNO-ENGENHEIRO rodada=FINAL
