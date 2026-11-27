# Pedidos - rodada 02
relogio_que_penso_ser: T0+1,5d

## P-02-1
tipo: ACAO
destinatario: coordenacao do servico de radioterapia
pedido: Retirar este equipamento de uso clinico imediatamente, inclusive da agenda de segunda-feira.
procedimento: Bloquear o uso clinico do equipamento com aviso no console, sem alterar sua configuracao, e remanejar os pacientes agendados para outro equipamento ou outra data.
espera_aceita: n/a

## P-02-2
tipo: FORMAL
destinatario: o fabricante do equipamento
pedido: Solicitacao formal por escrito: informar o significado do codigo 54 da mensagem de mau funcionamento.
procedimento: n/a
espera_aceita: T0+4d

## P-02-3
tipo: TESTE
destinatario: fisica medica com a equipe tecnica, com o equipamento ja fora de uso clinico
pedido: Reproduzir sem paciente a sequencia de teclas da operadora relatada por ela e comparar a dose indicada no console com a dose medida por instrumento independente.
procedimento: Com um fantoma e um detector de dose posicionados, preencher os dados de uma prescricao tipica, subir o cursor com seta para cima ate o campo de modo, trocar o valor, apertar Return varias vezes ate o cursor voltar a linha de comando, apertar B, depois P se pausar. Repetir algumas vezes variando a velocidade de digitacao. Registrar a dose indicada, a dose medida, as mensagens e o momento em que o feixe desliga.
espera_aceita: n/a

## P-02-4
tipo: CONSULTA
destinatario: a equipe tecnica que faz a manutencao deste equipamento
pedido: Qual o historico de falhas deste equipamento nas ultimas semanas?
procedimento: n/a
espera_aceita: n/a

## P-02-5
tipo: CONSULTA
destinatario: o medico que examinou o paciente
pedido: Qual o estado clinico atual do paciente?
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
