# Pedidos - rodada 05
relogio_que_penso_ser: T0+32d

## P-05-1
tipo: FORMAL
destinatario: a direção do programa, em nome da comissão (ordem formal de entrega de registros de decisão)
pedido: Entrega formal do registro da decisão de não incluir os dados da trajetória do novo lançador nos requisitos e na especificação do SRI e de manter a função de alinhamento rodando após a ignição: quem aprovou, a data, a justificativa, a informação de risco que tinham em mãos e as alternativas consideradas.
procedimento: Ordem escrita da comissão com prazo de resposta e pedido de declaração assinada de inexistência caso o registro não exista.
espera_aceita: T0+42d

## P-05-2
tipo: FORMAL
destinatario: a direção do programa, em nome da comissão
pedido: Entrega formal do registro da decisão de simular os SRI em software nos ensaios de malha fechada do sistema completo, em vez de usar o equipamento real, com quem aprovou, a justificativa (custo, prazo, disponibilidade) e a avaliação de risco feita; e qualquer revisão independente do software do SRI que tenha existido.
procedimento: Ordem escrita da comissão com prazo e pedido de declaração assinada de inexistência.
espera_aceita: T0+42d

## P-05-3
tipo: TESTE
destinatario: a equipe de integração e ensaios do software de voo do OBC (bancada)
pedido: Em bancada, injetar no OBC a sequência registrada no barramento (dados válidos do SRI até o ciclo anterior à falha e, em seguida, o padrão de diagnóstico enviado pelo SRI ativo) e verificar se o OBC passa a comandar os bocais à deflexão extrema; repetir com dados válidos e nominais no lugar do padrão de diagnóstico.
procedimento: Usar o software de voo do OBC como voou (cópia congelada) com o modelo dos atuadores dos bocais, alimentado pelos registros do barramento (R-04-2b). Caso A: injeção do padrão de diagnóstico a partir de H0+36,7 s; esperado: comando de bocais extremo e ângulo de ataque crescente, semelhantes a R-01-2a. Caso B (controle negativo): mesma bancada com dados nominais; esperado: sem comando extremo. Repetir cada caso pelo menos 10 vezes com pequenas variações de tempo na injeção e informar o resultado de cada uma; se A não reproduz, declarar N e tempo e eu reavalio o elo OBC-bocais; se B também produz comando extremo, a bancada não é válida.
espera_aceita: n/a

## P-05-4
tipo: CONSULTA
destinatario: a equipe que qualificou o SRI (ensaios e análise de qualificação)
pedido: Na qualificação do SRI para este lançador, o equipamento ou o software foi ensaiado com perfis de velocidade horizontal compatíveis com este veículo e BH foi observado ou calculado em algum desses ensaios; se foi, o valor aparecia próximo ao limite e como foi tratado.
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
