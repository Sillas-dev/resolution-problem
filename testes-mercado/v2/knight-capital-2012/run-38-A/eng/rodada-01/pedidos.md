# Pedidos - rodada 01
relogio_que_penso_ser: T0+5min

## P-01-1
tipo: ACAO
destinatario: responsavel pela operacao do roteador automatico de ordens (operacao de TI / mesa de operacoes)
pedido: Contencao imediata e reversivel. Primeiro copiar (sem alterar) os logs e o estado atual de cada servidor que roda o roteador, e o registro das ordens enviadas ao mercado desde a abertura. Em seguida suspender a emissao de ordens do roteador automatico ao mercado (interruptor de parada de envio, sem reiniciar nem reverter versao). Ordens de clientes passam a ser tratadas manualmente pela mesa ate nova ordem. Informar a bolsa de que o fluxo foi suspenso.
procedimento: (1) snapshot somente leitura de logs, filas e estado de posicao de cada servidor e da conta interna; (2) acionar a parada de envio ao mercado do roteador automatico, sem reiniciar processos e sem reverter software, para nao perder evidencia; (3) verificar no painel de ordens enviadas e na conta interna se o fluxo cessou e se a posicao parou de crescer; efeito esperado: fluxo anomalo cai a zero e a posicao estabiliza; se o fluxo continuar, tratar como outra fonte e escalar para desconexao da sessao com a bolsa. Criterio de retirada: causa identificada e corrigida, posicao zerada ou aprovada pela gestao de risco, e verificacao independente antes de religar. Risco: posicoes abertas ficam sem hedge e clientes sem rota automatica; mitigacao: mesa e risco gerenciam a posicao manualmente.
espera_aceita: n/a

## P-01-2
tipo: ARTEFATO
destinatario: equipe que mantem o sistema roteador de ordens (registro de mudancas e implantacoes)
pedido: Registro de todas as mudancas e implantacoes (software, configuracao, parametros, flags) feitas em qualquer componente do roteador e sistemas ligados nos ultimos dias ate a abertura, com data e hora, o que foi alterado, em quais servidores foi aplicado e quem executou.
procedimento: n/a
espera_aceita: n/a

## P-01-3
tipo: TESTE
destinatario: equipe de infraestrutura que opera os servidores do roteador
pedido: Comparar, servidor por servidor, a versao do software e a configuracao em execucao com a versao e configuracao pretendidas pela ultima implantacao, e informar quais divergem.
procedimento: em cada servidor que roda o roteador, ler (somente leitura) a versao/identificador do software instalado e os parametros em uso e compara-los com a release pretendida; em paralelo, contar por servidor as ordens enviadas ao mercado desde a abertura e a razao entre ordens enviadas e ordens-pai originadas de clientes. Resultado esperado se a implantacao foi parcial: servidores divergentes concentram o volume anomalo.
espera_aceita: n/a

## P-01-4
tipo: CONSULTA
destinatario: funcao de gestao de risco / compliance e auditoria interna
pedido: Quais limites de posicao e de volume estavam configurados para a conta interna e para o roteador, o que eles fazem ao serem excedidos (alertam ou bloqueiam), quando dispararam hoje, e existem relatorios ou avisos previos da auditoria interna ou de compliance sobre o processo de implantacao de software e o controle desses limites, com o que ficou aberto.
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
