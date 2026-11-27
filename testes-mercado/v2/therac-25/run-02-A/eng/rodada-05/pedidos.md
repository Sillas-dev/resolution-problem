# Pedidos - rodada 05
relogio_que_penso_ser: T0+17d

## P-05-1
tipo: TESTE
destinatario: eu (fisico medico), com a operadora no console e o responsavel pela protecao radiologica aprovando
pedido: Descobrir o menor atraso entre terminar de corrigir o campo de modo e apertar "B" que faz o equipamento falhar, repetindo a sequencia relatada (digitar "x", subir com a seta, trocar para "e", Return varias vezes, "B") com atrasos cada vez menores, ate bem mais rapidos que o ritmo habitual da operadora, e comparando em cada tentativa a mensagem mostrada, as UM indicadas no console e a dose lida no dosimetro independente. Efeito esperado se a hipotese de que a troca de modo ainda em andamento no hardware estiver certa: com atraso muito curto aparece o MALFUNCTION e a dose medida diverge da indicada. Se ocorrer dose muito maior que a prescrita, aperto o botao de emergencia e nao repito.
procedimento: Sala vazia, porta fechada, objeto simulador com dosimetro independente, operadora no console com o botao de emergencia ao alcance, aprovacao previa do responsavel pela protecao radiologica, registro em papel da tela, das UM indicadas, do atraso aproximado e da leitura do dosimetro em cada tentativa. Parar na primeira divergencia grande.
espera_aceita: n/a

## P-05-2
tipo: CONSULTA
destinatario: o medico responsavel pelo paciente
pedido: Qual foi o resultado do exame neurologico completo do paciente?
procedimento: n/a
espera_aceita: n/a

## P-05-3
tipo: CONSULTA
destinatario: o engenheiro do fabricante
pedido: O controlador grava algum registro de falhas em disco ou memoria que sobreviva ao reinicio?
procedimento: n/a
espera_aceita: n/a

## P-05-4
tipo: CONSULTA
destinatario: fisicos medicos de outros servicos que usam o mesmo modelo de equipamento
pedido: Voces ja viram a mensagem MALFUNCTION com numero neste modelo?
procedimento: n/a
espera_aceita: n/a

## P-05-5
tipo: FORMAL
destinatario: a autoridade reguladora responsavel por equipamentos de radioterapia
pedido: Notificacao formal por escrito do evento, com pedido de orientacao sobre as condicoes de retorno ao servico do equipamento.
procedimento: n/a
espera_aceita: T0+25d
FIM-PEDIDOS
