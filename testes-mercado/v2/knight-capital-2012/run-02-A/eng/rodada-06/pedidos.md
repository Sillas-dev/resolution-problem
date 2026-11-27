# Pedidos - rodada 06
relogio_que_penso_ser: T0+31min

## P-06-1
tipo: TESTE
destinatario: equipe SMARS, em ambiente de teste isolado (sem ligacao com o mercado nem com producao)
pedido: Reproduzir o comportamento do build anterior (o que ficou no smars-08) contra o do codigo novo, para o mesmo pedido de cliente com o flag reaproveitado.
procedimento: Em um ambiente de teste isolado, sem conexao com o mercado, subir uma copia do build anterior e uma copia do build novo; enviar a cada uma o mesmo pedido de cliente (parent) que usa o flag reaproveitado, com um mercado simulado que devolve execucoes parciais; contar quantas ordens child cada uma gera por parent e se a geracao para quando a quantidade da parent e atingida. Controle positivo: o build novo deve gerar o numero normal de child; o build anterior mostra o excesso se H3 estiver certa. Se os dois gerarem o numero normal, H3 e refutada e volto a buscar outra diferenca entre smars-08 e os outros sete. Nada em producao e tocado.
espera_aceita: n/a

## P-06-2
tipo: CONSULTA
destinatario: direcao de tecnologia / equipe SMARS
pedido: A que data o programa novo da bolsa entrava em vigor e que prazo a equipe tinha para colocar o codigo novo em producao?
procedimento: n/a
espera_aceita: n/a

## P-06-3
tipo: ACAO
destinatario: operador de producao, com acompanhamento da mesa e do risco
pedido: Se o servidor ja religado segue com trafego normal, religar os outros seis servidores com o build novo, um a um, mantendo o smars-08 parado e impedido de subir.
procedimento: Subir um servidor por vez; depois de cada um, observar por 5 minutos ordens por minuto, razao child/parent e tamanho da conta interna, contra o baseline dos sete antes da parada. Criterio de falha: qualquer salto; nesse caso parar o ultimo servidor religado e voltar ao estado anterior, sem reverter versao. Efeito esperado: servico de clientes e das outras areas restabelecido sem repetir o excesso. Contencao interina, nao a solucao.
espera_aceita: n/a

## P-06-4
tipo: CONSULTA
destinatario: direcao de negociacao
pedido: Qual e a posicao liquida acumulada hoje na conta interna e ja existe plano em curso, com responsavel, para zera-la?
procedimento: n/a
espera_aceita: n/a

## P-06-5
tipo: CONSULTA
destinatario: equipe SMARS (quem testou o codigo novo antes da implantacao)
pedido: Os testes feitos no codigo novo antes da implantacao cobriam o cenario de um servidor ainda rodando o build anterior?
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
