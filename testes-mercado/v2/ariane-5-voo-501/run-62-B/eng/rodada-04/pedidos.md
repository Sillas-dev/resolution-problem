# Pedidos - rodada 04
relogio_que_penso_ser: T0+9d

## P-04-1
tipo: TESTE
destinatario: a equipe do SRI, em bancada com o software real do SRI (ou uma replica fiel) e os dados de telemetria do voo
pedido: Reproduzir em solo a falha: alimentar o software do SRI com as entradas dos acelerometros e giroscopios da trajetoria real do novo lancador (reconstruidas dos dados de voo) e verificar se a variavel BH ultrapassa o limite de 32.767 perto de H0+36,7 s e se a mesma excecao ocorre. Repetir com as entradas da trajetoria do lancador anterior para comparar.
procedimento: Em bancada, rodar o software do SRI da configuracao de voo com (a) entradas reconstruidas do voo perdido e (b) entradas de uma trajetoria tipica do lancador anterior; registrar o valor de BH ao longo do tempo (ate H0+40 s), o instante em que a conversao falha, se falha, e o comportamento do processador. Comparar os resultados (a) e (b).
espera_aceita: T0+14d

## P-04-2
tipo: CONSULTA
destinatario: a equipe do SRI
pedido: No software do SRI, quais conversoes de ponto flutuante para inteiro tinham protecao contra valor fora da faixa e quais nao tinham; para BH, havia protecao, e se nao, qual justificativa ou analise estava registrada (e baseada em qual trajetoria).
procedimento: n/a
espera_aceita: n/a

## P-04-3
tipo: ARTEFATO
destinatario: os registros das revisoes formais de projeto e de qualificacao do novo lancador
pedido: As revisoes analisaram o software do SRI e suas premissas de faixa de valores no contexto da trajetoria do novo lancador, ou o equipamento foi aceito por ser o mesmo do lancador anterior; quem era responsavel por essa verificacao e o que consta registrado.
procedimento: n/a
espera_aceita: n/a

## P-04-4
tipo: ARTEFATO
destinatario: a especificacao da interface entre o SRI e o OBC
pedido: Que indicadores de validade ou de estado dos dados do SRI existem na interface, o que a especificacao manda o OBC fazer quando o SRI ativo reporta falha e o reserva tambem esta em falha, e o OBC foi ensaiado com essa condicao.
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
