# Pedidos - rodada 02
relogio_que_penso_ser: T0+2d

## P-02-1
tipo: ARTEFATO
destinatario: a equipe que mantém o software de voo do computador de bordo e guarda seus registros internos (não a equipe de telemetria)
pedido: Para cada unidade do SRI que havia a bordo (quantas eram e se eram idênticas), o que cada uma enviou ao computador de bordo do início do voo até H0+36 s, o que o computador de bordo comandou aos bocais nesses instantes, e se alguma unidade registrou erro, falha ou estado anômalo, em que instante e o que o computador de bordo fez ao recebê-lo.
procedimento: n/a
espera_aceita: n/a

## P-02-2
tipo: TESTE
destinatario: o guardião dos destroços e a equipe técnica que a comissão designar para inspecionar os equipamentos recolhidos
pedido: Inspecionar os SRI recolhidos dos destroços (ou, se danificados, a memória e os registros que tenham sobrevivido) e ler o último estado, os valores internos e as mensagens de erro gravados antes da perda, comparando o que cada unidade gravou com o que o computador de bordo recebeu.
procedimento: Com a custódia preservada (P-01-1), duas pessoas leem os registros das unidades recolhidas em bancada, sem reprocessar nem sobrescrever; copiam o conteúdo antes de qualquer teste; comparam, por instante, o gravado em cada unidade com os dados recebidos pelo computador de bordo (P-02-1). Resultado esperado: o último valor e o estado de erro de cada unidade e o instante. Se a unidade estiver destruída, registrar isso. Poder: depende do estado da memória; se vazia ou ilegível, a ausência de dado não refuta nada.
espera_aceita: n/a

## P-02-3
tipo: ARTEFATO
destinatario: a gestão do programa e o comitê que conduziu as revisões de projeto antes do voo
pedido: As atas e registros das revisões de projeto e de qualificação em que se decidiu reusar o SRI e seu software neste novo veículo, com o que foi comparado entre os requisitos e a trajetória do veículo anterior e deste, quem aprovou e com que informação.
procedimento: n/a
espera_aceita: n/a

## P-02-4
tipo: ARTEFATO
destinatario: a equipe que integra e ensaia o veículo completo antes do voo
pedido: Quais ensaios e simulações do sistema completo (de bordo e de solo, incluindo a trajetória prevista) incluíram a unidade real do SRI e seu software, com que dados de entrada, e se o SRI foi alguma vez exercitado com a trajetória deste veículo; se não, quem decidiu não fazê-lo e por quê.
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
