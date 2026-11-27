# Pedidos - rodada 03
relogio_que_penso_ser: T0+12d

## P-03-1
tipo: TESTE
destinatario: a equipe de análise de trajetória e de simulação de voo
pedido: Comparar, com os dados de voo deste lançamento (velocidade horizontal medida por radar e telemetria) e com a trajetória típica do lançador anterior, como a variável BH evolui com o tempo em cada caso, e dizer se, e em que instante, BH ultrapassa o limite de 32.767 em cada trajetória.
procedimento: Refazer o cálculo da variável BH ao longo do tempo, pela mesma função de alinhamento que rodou nos SRI, alimentada (a) pelos dados reais da trajetória deste voo e (b) pela trajetória nominal do lançador anterior, e registrar para cada uma o instante em que BH passa de 32.767 (ou o máximo atingido). Controle positivo: o cálculo (a) deve reproduzir a exceção observada nos SRI no mesmo instante; controle negativo: (b) deve mostrar BH dentro da faixa durante todo o tempo em que a função rodava no lançador anterior. Se o controle positivo não reproduzir o instante, a premissa sobre BH está errada e devo voltar à hipótese.
espera_aceita: n/a

## P-03-2
tipo: CONSULTA
destinatario: a equipe que projetou o software do SRI (autoridade de projeto do requisito da função de alinhamento)
pedido: Por que a função de alinhamento continuava a rodar depois da ignição e do início do voo; qual requisito ou decisão a manteve, a que fase do lançamento ela serve, e se este novo veículo precisa dela depois da ignição.
procedimento: n/a
espera_aceita: n/a

## P-03-3
tipo: CONSULTA
destinatario: a equipe que projetou e verificou o software do SRI
pedido: Entre as variáveis internas convertidas de ponto flutuante de 64 bits para inteiro com sinal de 16 bits nessa função, quais tinham proteção contra erro de operando e quais não, e qual era a justificativa registrada para cada uma, em especial para BH.
procedimento: n/a
espera_aceita: n/a

## P-03-4
tipo: FORMAL
destinatario: a direção do programa, em nome da comissão (ordem formal de entrega de documentos)
pedido: Entrega formal, à comissão, das atas e registros das revisões de projeto e de qualificação que trataram do reuso do SRI e de seu software neste veículo, com os requisitos do SRI e a análise da trajetória prevista deste veículo frente à do lançador anterior, e com os nomes de quem aprovou.
procedimento: Ordem escrita da comissão à direção do programa, com prazo de resposta e pedido de confirmação de que o documento existe; se não existir, declaração formal de inexistência, assinada.
espera_aceita: T0+25d
FIM-PEDIDOS
