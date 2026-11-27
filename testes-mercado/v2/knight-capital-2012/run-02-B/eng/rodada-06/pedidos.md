# Pedidos - rodada 06
relogio_que_penso_ser: T0+40min

## P-06-1
tipo: ACAO
destinatario: mesa de risco e gestor da conta interna de posicoes temporarias
pedido: Iniciar a liquidacao ordenada e supervisionada da posicao acumulada na conta interna.
procedimento: Liquidar em lotes limitados por ativo, comecando pelos de maior posicao, com a mesa de risco acompanhando o preco e o volume de cada lote para nao agravar o movimento de mercado; nao enviar nenhuma ordem de liquidacao automatica pelo servidor parado.
espera_aceita: n/a

## P-06-2
tipo: ACAO
destinatario: lideranca de operacoes de TI da firma
pedido: Telefonar aos oficiais da bolsa e informar que o servidor de origem do fluxo anomalo foi isolado e parado, que o fluxo cessou e que a posicao esta sendo liquidada.
procedimento: Uma ligacao factual aos oficiais da bolsa, sem especular sobre a causa alem do que foi confirmado.
espera_aceita: n/a

## P-06-3
tipo: CONSULTA
destinatario: autor do codigo novo para o programa da bolsa
pedido: O codigo antigo da funcionalidade Power Peg foi removido do build novo ou ainda esta presente nos servidores que o executam?
procedimento: n/a
espera_aceita: n/a

## P-06-4
tipo: CONSULTA
destinatario: gestor de risco responsavel pelos limites da conta interna
pedido: O limite da conta interna bloqueia automaticamente novas ordens quando e excedido ou apenas emite aviso?
procedimento: n/a
espera_aceita: n/a

## P-06-5
tipo: ARTEFATO
destinatario: inventario de servidores de todos os sistemas de negociacao
pedido: Existe algum outro servidor, de qualquer sistema de negociacao, executando uma versao diferente da prevista para hoje?
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
