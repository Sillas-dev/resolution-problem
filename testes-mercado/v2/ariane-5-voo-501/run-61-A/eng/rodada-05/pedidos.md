# Pedidos - rodada 05
relogio_que_penso_ser: T0+31d

## P-05-1
tipo: ACAO
destinatario: a gestão do programa, com o fornecedor do SRI
pedido: Recomendo estender a contenção: levantar todos os outros veículos, lotes ou programas que usam o mesmo SRI ou o mesmo software, manter em quarentena sem alteração os que estão em solo, e avisar por escrito os operadores desses outros usuários de que o software tem uma limitação de faixa que a trajetória deste novo veículo ultrapassou. Efeito esperado: nenhum outro voo com o mesmo software em trajetória com acúmulo rápido de velocidade horizontal sem verificação. Se houver recusa, registrar quem decidiu e com que informação. Critério de retirada: correção do software com análise de faixa de todas as variáveis contra as trajetórias de cada usuário e revisão independente.
procedimento: Comunicar por escrito e registrar a resposta, a lista de usuários e o estado de cada veículo/lote.
espera_aceita: n/a

## P-05-2
tipo: TESTE
destinatario: a equipe de dinâmica de voo e controle do veículo
pedido: Peço o cálculo, na simulação de controle de voo, do que o sistema de bordo comandaria aos bocais quando a atitude e a velocidade são alimentadas pelo padrão de bits de diagnóstico do SRI ativo (como se fosse dado de voo) a partir de H0+36,7 s, e a comparação com a deflexão extrema dos bocais e a guinada medidas em voo (instante de saturação de cada bocal e sentido da guinada).
procedimento: Alimentar a malha de controle com o padrão de bits recebido (reconstruído dos equipamentos recolhidos e do barramento) em vez do dado de atitude, com as condições de voo de H0+36 s; registrar o comando de cada bocal ao longo do tempo e comparar com os instantes e sentidos medidos. Controle negativo: mesma simulação com os dados nominais (esperado: sem saturação). Critério antes: a cadeia é confirmada se o comando simulado satura os bocais nos instantes e no sentido medidos em ±0,5 s; incompleta se o comando simulado for nominal ou de sentido oposto.
espera_aceita: n/a

## P-05-3
tipo: FORMAL
destinatario: o comitê de coordenação entre os parceiros do projeto (níveis contratuais), por solicitação formal da comissão
pedido: Solicitação formal da comissão: os registros das decisões tomadas entre os parceiros sobre a proteção de variáveis do software do SRI, sobre o não uso da trajetória do novo veículo nos requisitos e sobre o reaproveitamento do alinhamento em voo: quem participou, que informação tinha, se alguém registrou ressalva, e se qualquer revisão independente do software do SRI ou da análise de falhas foi feita, por quem e com que resultado.
procedimento: n/a
espera_aceita: T0+38d

## P-05-4
tipo: CONSULTA
destinatario: a equipe responsável pelos procedimentos de contagem e lançamento do novo veículo
pedido: Pergunto: o novo veículo mantém a possibilidade de reter a contagem entre cerca de H0-9 s e H0-5 s e reiniciá-la sem novo alinhamento, e se o procedimento de reinício depende de o alinhamento do SRI continuar rodando após o início do modo de voo.
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
