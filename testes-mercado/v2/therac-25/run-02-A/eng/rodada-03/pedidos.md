# Pedidos - rodada 03
relogio_que_penso_ser: T0+2,5d

## P-03-1
tipo: FORMAL
destinatario: o fabricante do equipamento
pedido: Solicitacao formal por escrito: informar se ja recebeu outros relatos de eventos semelhantes (mesma mensagem MALFUNCTION com numero, dose indicada muito abaixo da prescrita, queixa do paciente) com este modelo, e o que significa o codigo 54.
procedimento: n/a
espera_aceita: T0+4d

## P-03-2
tipo: TESTE
destinatario: eu (fisico medico), com a propria operadora do evento no console e o responsavel pela protecao radiologica aprovando
pedido: Repetir dez vezes, com a propria operadora executando no ritmo habitual dela, a sequencia relatada (digitar "x" no campo de modo, subir com a seta, trocar para "e", Return varias vezes, "B"), usando no simulador exatamente a prescricao do paciente do evento, e comparar em cada repeticao a mensagem mostrada, as UM indicadas no console e a dose lida no dosimetro independente. Efeito esperado se a hipotese estiver certa: em pelo menos uma repeticao aparece o MALFUNCTION e a dose medida diverge da indicada. Se ocorrer dose muito maior que a prescrita, aperto o botao de emergencia e nao repito.
procedimento: Sala vazia, porta fechada, objeto simulador com dosimetro independente, operadora no console com o botao de emergencia ao alcance, aprovacao previa do responsavel pela protecao radiologica, registro em papel da tela, das UM indicadas e da leitura do dosimetro em cada repeticao. Parar na primeira divergencia grande.
espera_aceita: n/a

## P-03-3
tipo: ACAO
destinatario: o medico que examinou o paciente
pedido: Convocar o paciente para reavaliacao hoje, com exame neurologico completo e acompanhamento diario da dor, da pele e das queixas, e informa-lo de que a causa esta sob investigacao. Efeito esperado: detectar precocemente lesao por excesso de dose e dar tratamento. Se surgirem sinais neurologicos, encaminho para atendimento urgente e registro essa informacao como evidencia a favor de dose real muito maior que a indicada.
procedimento: Reavaliacao clinica e comunicacao ao paciente, feitas pelo medico responsavel, com registro por escrito dos achados.
espera_aceita: n/a

## P-03-4
tipo: CONSULTA
destinatario: fisicos medicos de outros servicos que usam o mesmo modelo de equipamento
pedido: Voces ja viram esta mensagem MALFUNCTION com numero sem explicacao no manual, ou algum evento de dose indicada muito baixa com queixa do paciente neste modelo?
procedimento: n/a
espera_aceita: n/a

## P-03-5
tipo: ARTEFATO
destinatario: o registro interno de falhas e contadores gravado pelo controlador do equipamento (alem da tela)
pedido: Existe algum registro interno do controlador, em disco ou memoria, de falhas, mensagens, contadores de dose e historico de tratamentos que sobreviva ao reinicio? O que ele mostra para a sessao do evento?
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
