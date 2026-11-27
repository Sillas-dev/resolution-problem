# Pedidos - rodada 05
relogio_que_penso_ser: T0+30d

## P-05-1
tipo: TESTE
destinatario: fisica medica com a equipe tecnica, com o equipamento fora de uso clinico
pedido: Descobrir ate que tempo total de edicao a falha ainda ocorre.
procedimento: Com fantoma e detector de dose, partir do modo "x", trocar para "e" e apertar Return ate a linha de comando, depois apertar B, variando o tempo total da edicao em degraus de cerca de 1, 2, 4, 6 e 8 segundos. Fazer 10 repeticoes por degrau. Registrar, por degrau, quantas vezes surgiu a mensagem de mau funcionamento e a dose medida.
espera_aceita: n/a

## P-05-2
tipo: TESTE
destinatario: fisica medica com a equipe tecnica, com o equipamento fora de uso clinico
pedido: Verificar se a falha ainda ocorre quando se espera um tempo entre o fim da edicao rapida e o B.
procedimento: Com fantoma e detector de dose, partir do modo "x", trocar para "e" e apertar Return rapidamente ate a linha de comando, esperar 30 segundos sem tocar em nada, e so entao apertar B. Repetir 10 vezes. Registrar as mensagens e a dose medida.
espera_aceita: n/a

## P-05-3
tipo: TESTE
destinatario: fisica medica com a equipe tecnica, com o equipamento fora de uso clinico
pedido: Verificar se a correcao rapida do campo da dose prescrita tambem gera dose real diferente da indicada.
procedimento: Com fantoma e detector de dose, preencher a prescricao, subir o cursor com seta para cima ate o campo da dose prescrita, trocar o valor, apertar Return rapidamente ate a linha de comando e apertar B. Repetir 10 vezes. Registrar as mensagens, a dose indicada no console e a dose medida.
espera_aceita: n/a

## P-05-4
tipo: FORMAL
destinatario: o fabricante do equipamento
pedido: Solicitacao formal por escrito: enviar um tecnico com acesso ao modo de servico para ler o estado interno do equipamento imediatamente apos uma edicao rapida do modo de "x" para "e".
procedimento: n/a
espera_aceita: T0+45d

## P-05-5
tipo: FORMAL
destinatario: o fabricante do equipamento
pedido: Solicitacao formal por escrito: informar se ja recebeu relatos de eventos semelhantes de outros usuarios do mesmo modelo.
procedimento: n/a
espera_aceita: T0+45d
FIM-PEDIDOS
