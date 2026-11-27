# Pedidos - rodada 04
relogio_que_penso_ser: T0+16d

## P-04-1
tipo: TESTE
destinatario: fisica medica com a equipe tecnica, com o equipamento fora de uso clinico
pedido: Repetir o ensaio que reproduziu a falha, mas digitando lentamente, para comparar com a digitacao rapida.
procedimento: Com fantoma e detector de dose, preencher a prescricao com o campo de modo em "x", subir o cursor ate esse campo, trocar para "e", apertar Return com pelo menos 10 segundos entre cada tecla ate a linha de comando, e apertar B. Repetir 10 vezes. Registrar em cada repeticao as mensagens, se o feixe desligou, a dose indicada no console e a dose medida no detector.
espera_aceita: n/a

## P-04-2
tipo: TESTE
destinatario: fisica medica com a equipe tecnica, com o equipamento fora de uso clinico
pedido: Verificar o estado fisico real dos componentes do feixe depois da edicao rapida, antes de apertar B, e comparar com o que o console mostra.
procedimento: Repetir a edicao rapida de "x" para "e" ate a linha de comando, sem apertar B. Em seguida ler, por um painel de diagnostico ou pela leitura direta dos componentes, as posicoes dos elementos que moldam o feixe e a corrente de feixe programada. Comparar com o que seria esperado para cada um dos dois modos e com o que o console exibe. Repetir 5 vezes.
espera_aceita: n/a

## P-04-3
tipo: TESTE
destinatario: fisica medica com a equipe tecnica, com o equipamento fora de uso clinico
pedido: Verificar se a correcao retroativa rapida de outro campo (nao o de modo) tambem produz dose real diferente da indicada.
procedimento: Com fantoma e detector de dose, preencher a prescricao, subir o cursor ate o campo de energia, alterar o valor, apertar Return rapidamente ate a linha de comando e apertar B. Repetir 10 vezes. Registrar as mensagens, a dose indicada no console e a dose medida.
espera_aceita: n/a

## P-04-4
tipo: FORMAL
destinatario: o fabricante do equipamento
pedido: Solicitacao formal por escrito: informar quais protecoes independentes do programa de controle (por exemplo, de hardware) limitam a dose entregue ao paciente.
procedimento: n/a
espera_aceita: T0+30d

## P-04-5
tipo: FORMAL
destinatario: a autoridade reguladora de equipamentos medicos e de radiacao
pedido: Notificacao formal por escrito do evento com sobredose, informando que a falha foi reproduzida, para que outros usuarios do mesmo modelo sejam avisados.
procedimento: n/a
espera_aceita: T0+30d
FIM-PEDIDOS
