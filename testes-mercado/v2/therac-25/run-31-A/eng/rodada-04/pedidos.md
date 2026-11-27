# Pedidos - rodada 04
relogio_que_penso_ser: T0+3,5d

## P-04-1
tipo: FORMAL
destinatario: fabricante do equipamento (suporte tecnico / seguranca de produto)
pedido: Pedido formal por escrito: informar se ha relatos de outros usuarios do mesmo modelo e da mesma versao de software com eventos semelhantes (dose indicada incoerente com a dose medida, ou falha ligada a correcao do campo de modo no console). Anexamos o resultado do nosso ensaio: em parte das tentativas a leitura independente chegou a cerca de 800 rads e saturou contra 180 prescritos, com MALFUNCTION 54.
procedimento: n/a
espera_aceita: T0+5d

## P-04-2
tipo: TESTE
destinatario: fisica medica com a operadora do incidente, em sala vazia, com o instrumento de medicao independente
pedido: Repetir o ensaio da rodada 2 (mesma prescricao, mesma sequencia de erro e correcao do modo) no ritmo habitual rapido da operadora do incidente, desta vez com N=20 tentativas, anotando em cada uma o tempo entre a correcao do modo e o inicio do feixe, e quantas falharam (mensagem do console, UM indicadas, leitura independente).
procedimento: Sala vazia, instrumento independente como antes, aprovacao do fisico medico; sem repetir apos leitura saturada sem verificar o instrumento. Poder: com N=20 sem falha excluo so taxa acima de cerca de 15%.
espera_aceita: n/a

## P-04-3
tipo: CONSULTA
destinatario: engenharia clinica / documentacao tecnica do equipamento
pedido: Que protecao independente do software de controle (por hardware ou outro monitor separado) existe neste equipamento para limitar a dose ou verificar a coerencia entre o modo selecionado e o estado do equipamento durante a emissao do feixe?
procedimento: n/a
espera_aceita: n/a

## P-04-4
tipo: CONSULTA
destinatario: coordenacao do servico de radioterapia
pedido: O que diz o procedimento escrito do servico sobre o que o operador deve fazer ao aparecer uma mensagem de falha antes de retomar o tratamento?
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
