# Pedidos - rodada 01
relogio_que_penso_ser: T0+0d

## P-01-1
tipo: ACAO
destinatario: a autoridade que decide sobre a autorização dos próximos voos deste veículo (direção do programa/operador)
pedido: Recomendo suspender, de forma reversível, a autorização de qualquer novo lançamento deste veículo, e manter em quarentena (sem alteração) o hardware e o software dos veículos já construídos, até que a comissão apresente causa(s) com evidência e as correções tenham sido revisadas por quem é independente do projeto. Efeito esperado: nenhum novo voo com a mesma configuração enquanto a causa é desconhecida. Critério de retirada: causa(s) confirmada(s), barreira independente implementada e revisão independente concluída. Se houver pressão para liberar antes, peço que a decisão seja formal, com responsável e data de revisão registrados.
procedimento: Comunicar a recomendação por escrito à autoridade decisória e registrar a resposta e o estado de cada veículo/lote pendente. Se a suspensão for recusada, registrar quem decidiu e com que informação.
espera_aceita: n/a

## P-01-2
tipo: ARTEFATO
destinatario: a equipe de operações de voo/telemetria que recebeu e processou os dados do voo
pedido: Peço a cronologia completa da telemetria recebida, em segundos desde a ignição, com o primeiro parâmetro que saiu do esperado (de qualquer subsistema), a ordem em que os demais subsistemas se desviaram, o instante em que a trajetória passou a divergir e o instante em que começou a ruptura. Também os dados brutos (não apenas gráficos resumidos).
procedimento: n/a
espera_aceita: n/a

## P-01-3
tipo: ARTEFATO
destinatario: a equipe responsável pelo sistema de bordo (computadores e software de voo) e pelos registros que ele gravou
pedido: Peço os registros do sistema de bordo e os dados que ele transmitiu nos instantes anteriores ao desvio: mensagens de diagnóstico ou de erro, o estado de cada unidade principal e de reserva (se houver), os comandos de atitude e de direção do empuxo emitidos e se eles foram coerentes com a trajetória que o veículo seguiu.
procedimento: n/a
espera_aceita: n/a

## P-01-4
tipo: ARTEFATO
destinatario: a função de auditoria interna e qualidade do programa (ou equivalente)
pedido: Peço os relatórios e avisos prévios de auditoria/qualidade sobre este programa, o acompanhamento das recomendações anteriores (o que foi pedido, o que foi feito, o que ficou aberto), e o registro de quais partes do projeto foram reaproveitadas da família anterior e como foram revalidadas para as condições deste veículo.
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
