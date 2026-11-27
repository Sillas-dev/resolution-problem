# Pedidos - rodada 03
relogio_que_penso_ser: T0+15,5d

## P-03-1
tipo: TESTE
destinatario: fisica medica com a equipe tecnica, com o equipamento fora de uso clinico
pedido: Repetir o ensaio sem paciente com mais fidelidade ao relato da operadora, partindo do outro valor do campo de modo.
procedimento: Com fantoma e detector de dose, preencher uma prescricao tipica com o campo de modo no valor original usado pela operadora, depois subir o cursor ate esse campo, trocar para o valor "e", apertar Return rapidamente varias vezes ate a linha de comando, apertar B imediatamente, com um operador experiente digitando na velocidade habitual. Repetir pelo menos 20 vezes. Registrar em cada repeticao as mensagens, se o feixe desligou, a dose indicada no console e a dose medida no detector.
espera_aceita: n/a

## P-03-2
tipo: CONSULTA
destinatario: a operadora que estava no console
pedido: Qual era o valor do campo de modo antes de voce trocar para "e"?
procedimento: n/a
espera_aceita: n/a

## P-03-3
tipo: CONSULTA
destinatario: a operadora que estava no console
pedido: Quanto tempo levou, em segundos, desde o inicio da correcao do campo de modo ate voce apertar B?
procedimento: n/a
espera_aceita: n/a

## P-03-4
tipo: CONSULTA
destinatario: a equipe tecnica que mantem este equipamento
pedido: Que protecoes independentes do programa de controle existem neste equipamento para limitar a dose entregue ao paciente?
procedimento: n/a
espera_aceita: n/a

## P-03-5
tipo: CONSULTA
destinatario: os demais operadores deste equipamento
pedido: Voces ja corrigiram retroativamente um campo ja preenchido no console antes de ligar o feixe, e alguma vez isso gerou mensagem de erro?
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
