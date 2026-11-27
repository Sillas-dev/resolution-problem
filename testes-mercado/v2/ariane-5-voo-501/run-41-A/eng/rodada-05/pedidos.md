# Pedidos - rodada 05
relogio_que_penso_ser: T0+16,5d

## P-05-1
tipo: FORMAL
destinatario: a direção do programa, para os arquivos de requisitos, análise de trajetória e projeto do software do SRI
pedido: Solicitação formal do documento de análise de faixa de valores e da justificativa registrada para proteger ou não proteger a conversão da variável de bias horizontal e das demais conversões do SRI, com a premissa de trajetória usada para o lançador anterior e o registro de se foi refeita para o novo lançador. Se não existir, pede-se declaração formal de que não existe.
procedimento: n/a
espera_aceita: T0+27d

## P-05-2
tipo: TESTE
destinatario: uma equipe independente de análise de software designada pela comissão, com acesso ao código do SRI que voou
pedido: Levantar todas as conversões de ponto flutuante de 64 bits para inteiro com sinal de 16 bits do software do SRI, dizer quais são protegidas contra valor fora de faixa e quais não, e, para cada não protegida, qual faixa de valores é atingida com a trajetória real deste voo e com dispersões, e a margem até o limite.
procedimento: Análise estática do código completo do SRI que voou combinada com simulação em solo com a trajetória real deste voo e com dispersões, mais a trajetória do lançador anterior como controle; declarar a cobertura (percentual do código analisado, número de conversões encontradas, número de execuções simuladas e dispersões); critério ANTES: qualquer variável não protegida cujo valor atinja mais de 80% do limite na trajetória deste voo ou nas dispersões conta como risco latente; ausência de achados só vale com a cobertura declarada.
espera_aceita: n/a

## P-05-3
tipo: ARTEFATO
destinatario: a equipe do software de voo do computador de bordo
pedido: A especificação e a descrição do projeto de como o computador de bordo valida os dados recebidos do SRI e escolhe entre os dois SRI, o que ele faz com um padrão de diagnóstico recebido no lugar de dado de voo, e o que o projeto prevê quando os dois SRI falham.
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
