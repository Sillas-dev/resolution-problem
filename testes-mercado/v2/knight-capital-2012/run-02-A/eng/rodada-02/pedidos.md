# Pedidos - rodada 02
relogio_que_penso_ser: T0+10min

## P-02-1
tipo: ACAO
destinatario: operador de producao que mantem os servidores de producao do roteador
pedido: Parar o software do roteador automatico de ordens em TODOS os servidores de producao em que ele esta rodando (nao so em alguns), de modo que nenhum deles continue enviando ordens ao mercado.
procedimento: Parar o processo do roteador em cada servidor de producao e confirmar, por servidor, que nao ha mais ordens saindo; nao reverter versao, nao reiniciar, nao apagar logs, arquivos nem memoria (o estado e os logs ficam no proprio servidor para a investigacao). Efeito esperado: o numero de ordens enviadas ao mercado por minuto cai a ~zero e a conta interna deixa de crescer. Se so parte dos servidores parar ou o fluxo continuar mesmo assim, a origem nao e apenas o roteador nos servidores parados e passo para a linha de contencao seguinte (P-02-2 ja pedido). Risco: pedidos de clientes ficam sem execucao e a posicao aberta segue sem tratamento ate a mesa decidir como zerar; religar so com criterio de retirada (causa corrigida, teste restrito com razao ordens/pedidos de clientes normal, liberacao por quem decide).
espera_aceita: n/a

## P-02-2
tipo: ACAO
destinatario: supervisao de mercado da bolsa, por intermedio da direcao de negociacao da firma
pedido: Pedir a bolsa que bloqueie a entrada de NOVAS ordens vindas da nossa firma ate segunda ordem, como segunda linha de contencao.
procedimento: A direcao de negociacao liga para a supervisao da bolsa e pede o bloqueio da entrada de novas ordens da firma. Efeito esperado: nenhuma nova ordem nossa chega ao livro de ofertas, qualquer que seja a origem. Risco: a mesa tambem fica sem poder enviar ordens para zerar posicoes ate o desbloqueio, que a bolsa pode reverter a pedido; se o bloqueio nao for aceito ou nao parar o fluxo, volto a pedir parada dos sistemas de envio.
espera_aceita: n/a

## P-02-3
tipo: CONSULTA
destinatario: pessoa que executou a ultima implantacao de software do sistema de roteamento
pedido: Em quais servidores de producao do roteador a ultima implantacao de software foi aplicada e quais ficaram de fora?
procedimento: n/a
espera_aceita: n/a

## P-02-4
tipo: CONSULTA
destinatario: risco / monitor de posicoes
pedido: A conta chamada "33 Account": que tipo de ordem e que sistema alimenta essa conta e para que ela existe?
procedimento: n/a
espera_aceita: n/a

## P-02-5
tipo: ARTEFATO
destinatario: caixa de alertas automaticos / monitor dos sistemas de roteamento
pedido: As mensagens e alertas automaticos gerados pelos sistemas de roteamento desde a vespera ate a abertura de hoje (hora, texto e a quem foram enviados).
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
