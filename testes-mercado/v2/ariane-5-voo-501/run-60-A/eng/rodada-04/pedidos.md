# Pedidos - rodada 04
relogio_que_penso_ser: T0+22d

## P-04-1
tipo: CONSULTA
destinatario: a equipe que projetou o SRI e a equipe do software de voo do OBC (interface entre eles)
pedido: O que o SRI era especificado a fazer ao detectar uma exceção interna (continuar, parar, enviar diagnóstico), o que o OBC era especificado a fazer ao receber essa indicação do SRI ativo (passar ao outro SRI, tratar o diagnóstico como falha, outra ação), e se os dois SRI eram idênticos em hardware e software.
procedimento: n/a
espera_aceita: n/a

## P-04-2
tipo: ARTEFATO
destinatario: a equipe de telemetria em conjunto com a equipe do software de voo, a partir dos registros do barramento entre os SRI e o OBC e do que sobreviveu nas memórias dos SRI
pedido: A sequência de eventos na mesma base de tempo: o instante em que cada SRI registrou a exceção, o instante em que o OBC passou a usar a saída do outro SRI ou o padrão de diagnóstico, o instante em que o comando aos bocais passou a ser extremo, e o instante em que BH cruza o limite na reprodução da simulação (R-03-1a).
procedimento: n/a
espera_aceita: n/a

## P-04-3
tipo: TESTE
destinatario: a equipe de simulação de sistema
pedido: Reproduzir a cadeia completa em malha fechada para confirmar que a exceção do SRI explica o desvio, e que a proteção de BH o remove.
procedimento: Executar o simulador de malha fechada com o software de voo do OBC e a função de alinhamento do SRI (o software real do SRI, não um modelo), alimentado com a trajetória deste voo. Caso A (controle positivo): software como voou; resultado esperado: exceção do SRI a ~H0+36,7 s, o OBC usando o diagnóstico como dado, deflexão extrema dos bocais e ângulo de ataque > 20 graus em tempo semelhante ao medido (R-01-2a). Caso B (contrafactual): o mesmo cenário com a conversão de BH protegida contra a faixa; resultado esperado: sem exceção e trajetória nominal. Caso C (controle negativo): trajetória do lançador anterior com o software como voou; resultado esperado: sem exceção. Declarar N de execuções por caso (repetir com dispersões da trajetória) e a diferença de tempo entre simulação e telemetria. Se A não reproduzir o desvio, a cadeia causal está incompleta e eu volto à hipótese; se B ainda falhar, existe outra causa.
espera_aceita: n/a

## P-04-4
tipo: CONSULTA
destinatario: a direção do programa e os responsáveis pela especificação do SRI para este veículo
pedido: Quem concordou em não incluir os dados da trajetória do novo lançador nos requisitos e na especificação do SRI, quando, com que justificativa e com que informação sobre o risco, e se pesaram a comunalidade com o equipamento anterior, o prazo e o custo.
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
