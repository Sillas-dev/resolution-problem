# Pedidos - rodada 04
relogio_que_penso_ser: T0+19d

## P-04-1
tipo: ARTEFATO
destinatario: os documentos de especificacao, analise de projeto e atas de revisao do software do SRI
pedido: O registro de quais variaveis do software eram protegidas contra erro de conversao e quais nao eram, a justificativa dada para as nao protegidas, e as revisoes a que o software herdado foi submetido para uso no novo lancador.
procedimento: n/a
espera_aceita: n/a

## P-04-2
tipo: CONSULTA
destinatario: a equipe de projeto do SRI e a equipe de operacoes de lancamento
pedido: Por que a funcao de alinhamento ainda estava em execucao cerca de 40 s depois do inicio do modo de voo do SRI, isto e, depois da decolagem? Era necessaria para o voo, ou era mantida por requisito herdado (por exemplo, para permitir reinicio de contagem)?
procedimento: n/a
espera_aceita: n/a

## P-04-3
tipo: CONSULTA
destinatario: a gerencia tecnica do projeto do novo lancador e a equipe de revisao de projeto
pedido: Quem definiu e quem revisou os requisitos de trajetoria e de condicoes de uso entregues ao fornecedor do SRI para o novo lancador, e a diferenca entre a trajetoria nova e a do lancador anterior foi analisada em relacao ao software herdado?
procedimento: n/a
espera_aceita: n/a

## P-04-4
tipo: TESTE
destinatario: o laboratorio de simulacao do software de voo do computador de bordo (OBC)
pedido: Verificar se o padrao de bits de diagnostico emitido pelo SRI, quando interpretado como dado de atitude, leva o OBC a comandar deflexao extrema dos bocais como no voo.
procedimento: Na simulacao do OBC com o mesmo software que voou, injetar na entrada do SRI ativo, a partir de H0+36,7 s, a mensagem de diagnostico efetivamente registrada no barramento (R-02-1), mantendo o resto dos dados do voo; registrar os comandos de bocal gerados, o angulo de ataque resultante e comparar com a telemetria real (deflexao extrema dos bocais dos boosters e depois do motor principal; angulo de ataque >20 graus; desintegracao ~H0+39 s).
espera_aceita: n/a
FIM-PEDIDOS
