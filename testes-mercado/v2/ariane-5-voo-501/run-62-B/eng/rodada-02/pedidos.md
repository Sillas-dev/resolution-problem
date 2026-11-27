# Pedidos - rodada 02
relogio_que_penso_ser: T0+2d

## P-02-1
tipo: ARTEFATO
destinatario: os dados de telemetria do SRI e dos sistemas que consomem a saida dele, tratados pela equipe de telemetria
pedido: Mostre o que o SRI enviou ao sistema de controle do veiculo (valores e indicadores de estado/diagnostico) em todo o voo, em especial a partir de cerca de 10 s antes de H0+36 s ate o fim: houve algum valor sem sentido fisico ou indicacao de erro, em que instante, e o que o sistema de controle fez com isso, na ordem dos eventos.
procedimento: n/a
espera_aceita: n/a

## P-02-2
tipo: ARTEFATO
destinatario: o projeto e os registros de telemetria da configuracao redundante do SRI
pedido: Quantas unidades do SRI havia a bordo, se eram identicas (hardware e software) ou diferentes, e o que cada uma registrou/indicou ao longo do voo, com os instantes de qualquer falha ou mudanca de unidade ativa.
procedimento: n/a
espera_aceita: n/a

## P-02-3
tipo: CONSULTA
destinatario: a equipe que mantem o software do SRI
pedido: Quais premissas de projeto o software do SRI assume sobre a faixa de valores das grandezas que processa e para quais dessas grandezas foram feitas protecoes, e o que o software faz, e envia ao sistema de controle, quando uma operacao interna falha ou uma grandeza sai da faixa assumida?
procedimento: n/a
espera_aceita: n/a

## P-02-4
tipo: CONSULTA
destinatario: a equipe de dinamica de voo e trajetoria do novo veiculo
pedido: Comparando a fase inicial de voo do novo veiculo com a do lancador anterior, como evoluem no tempo, nos primeiros dezenas de segundos, as grandezas que o SRI calcula (ordem de grandeza e tendencia), e alguma delas e significativamente maior ou diferente no novo veiculo?
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
