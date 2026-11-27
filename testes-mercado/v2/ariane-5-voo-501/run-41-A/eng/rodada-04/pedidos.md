# Pedidos - rodada 04
relogio_que_penso_ser: T0+11,5d

## P-04-1
tipo: TESTE
destinatario: a equipe do computador de bordo e do software de voo, em ambiente de simulação em solo
pedido: Verificar se a falha que os dois SRI registraram, ocorrida a cerca de H0+36,7 s, explica as deflexões extremas dos bocais observadas na telemetria a cerca de H0+36 s: injetar essa falha no software de voo e medir o que o computador de bordo comanda aos atuadores dos bocais, e o que ele faz com as mensagens que recebe do SRI depois da exceção.
procedimento: Em simulação em solo com o software de voo que voou, repetir o voo com a trajetória real e injetar nos dois SRI simulados a parada por exceção ao instante H0+36,7 s, registrando as mensagens do SRI ao computador, a atitude que o computador usa e os comandos aos bocais; controle: a mesma simulação sem a falha injetada, e uma terceira com a falha injetada em apenas um dos dois SRI. Pelo menos 3 execuções por caso. Critério ANTES: se a falha nos dois SRI produz deflexão extrema compatível com a telemetria (instante e amplitude) e os controles não, o elo fica confirmado; se não produz, a causa da deflexão está em outro elemento e a hipótese é refutada.
espera_aceita: n/a

## P-04-2
tipo: CONSULTA
destinatario: a equipe do software do SRI (quem projetou e mantém a função de alinhamento)
pedido: Por que a função de alinhamento continua rodando depois da decolagem, qual requisito ou premissa de operação a exige, para qual lançador e situação foi escrita, e se essa premissa valia para o novo lançador.
procedimento: n/a
espera_aceita: n/a

## P-04-3
tipo: ARTEFATO
destinatario: a equipe do software do SRI
pedido: A documentação do tratamento de exceção do SRI: o que o projeto prevê que o equipamento faça quando ocorre uma exceção desse tipo, quais conversões de variáveis internas foram protegidas contra valor fora de faixa e quais não, e a justificativa registrada para cada decisão de não proteger.
procedimento: n/a
espera_aceita: n/a

## P-04-4
tipo: ARTEFATO
destinatario: a equipe de requisitos e de análise de trajetória do programa
pedido: A análise de faixa de valores da variável interna de bias horizontal para o lançador anterior e a premissa de trajetória usada, e o registro de se essa análise foi refeita, revalidada ou comparada com a trajetória do novo lançador, e por quem.
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
