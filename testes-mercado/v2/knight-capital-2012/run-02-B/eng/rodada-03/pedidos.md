# Pedidos - rodada 03
relogio_que_penso_ser: T0+21min

## P-03-1
tipo: ACAO
destinatario: operacoes de TI / operador do roteador
pedido: Parar o smars-08 e retira-lo do roteamento imediatamente, deixando os outros sete servidores como estao (sem reverter nem reiniciar nenhum deles).
procedimento: Cancelar o envio de novas ordens a partir do smars-08, tirar o servidor do balanceamento/roteamento de ordens-pai e parar seus processos de roteamento; nao mexer na versao nem na configuracao dos outros sete.
espera_aceita: n/a

## P-03-2
tipo: TESTE
destinatario: logs/metricas dos servidores do roteador
pedido: Depois da parada, medir a taxa de ordens por minuto emitida pelo conjunto do roteador e comparar com o nivel normal.
procedimento: Ler a taxa de ordens emitidas por minuto por servidor logo apos a parada, durante alguns minutos, e comparar com a taxa dos sete servidores antes da parada e com o volume de ordens-pai de clientes.
espera_aceita: n/a

## P-03-3
tipo: CONSULTA
destinatario: desenvolvedor do roteador que conhece o build anterior
pedido: No build anterior (o que roda no servidor parado), como o roteador gera as ordens child a partir de uma ordem parent e qual condicao faz parar de gerar?
procedimento: n/a
espera_aceita: n/a

## P-03-4
tipo: CONSULTA
destinatario: responsavel pela implantacao do codigo novo nos servidores
pedido: Quem instalou o codigo novo nos servidores do roteador e como foi verificado que cada servidor ficou com a versao correta?
procedimento: n/a
espera_aceita: n/a

## P-03-5
tipo: ARTEFATO
destinatario: painel de risco da conta interna de posicoes temporarias
pedido: Qual e o tamanho atual da posicao da conta (valor e quantidade) e como ela se distribui entre os ativos?
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
