# Pedidos - rodada 03
relogio_que_penso_ser: T0+1,5d

## P-03-1
tipo: ARTEFATO
destinatario: a equipe que mantém o computador de bordo e o software de voo
pedido: Os registros do barramento de dados do computador de bordo: as mensagens recebidas do SRI e dos demais equipamentos, as respostas e comandos enviados aos atuadores dos bocais, e qualquer mensagem de erro ou exceção do software, de H0+30 s até o fim do voo.
procedimento: n/a
espera_aceita: n/a

## P-03-2
tipo: TESTE
destinatario: a equipe da comissão que analisa os equipamentos recolhidos nos destroços
pedido: Ler e examinar as memórias e os registros das unidades recolhidas do SRI e do computador de bordo, para saber o que cada uma calculou, recebeu e enviou no fim do voo e se havia indicação de erro.
procedimento: Com o hardware recolhido congelado e em cópia forense (sem alterar o original), extrair as memórias e registros de cada unidade recolhida do SRI e do computador de bordo e comparar os valores e instantes extraídos com a cronologia de H0+30 a H0+39 s da telemetria. Declarar quantas unidades foram lidas e quantas não puderam ser lidas e por quê. Sem pessoas expostas, em bancada.
espera_aceita: n/a

## P-03-3
tipo: TESTE
destinatario: a equipe do SRI, em ambiente de simulação em solo
pedido: Reproduzir em solo o software do SRI com as entradas da trajetória real deste voo (radar e telemetria) e, como controle, com a trajetória de referência do lançador anterior, e comparar as saídas e os diagnósticos de cada uma.
procedimento: Executar o mesmo software do SRI (a versão que voou) em bancada ou simulação, uma vez com a trajetória real deste voo e outra com a trajetória típica do lançador anterior, mesmas condições, registrando saídas, estados de erro e o instante em que qualquer valor sai do esperado; N de execuções declarado (pelo menos 3 por caso); critério ANTES: se o caso do voo mostra desvio/erro e o controle não, a diferença de trajetória é a candidata; se ambos nominais ou ambos com erro, a hipótese de inadequação à trajetória não se sustenta e a causa está em outra parte.
espera_aceita: n/a

## P-03-4
tipo: FORMAL
destinatario: a direção do programa, para os arquivos de qualificação, ensaios e revisões
pedido: Solicitação formal dos registros de qualificação e dos ensaios de integração do SRI e do seu software neste veículo, com as atas das revisões de projeto e a decisão documentada de reaproveitamento do lançador anterior. Se não existirem, pede-se declaração formal dizendo que não existem.
procedimento: n/a
espera_aceita: T0+4d
FIM-PEDIDOS
