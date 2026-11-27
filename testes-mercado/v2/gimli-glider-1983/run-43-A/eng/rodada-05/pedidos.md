# Pedidos - rodada 05
relogio_que_penso_ser: T0+23d

## P-05-1
tipo: ACAO
destinatario: diretoria de operações e chefia de manutenção (as 7 aeronaves do modelo)
pedido: Antes de qualquer aeronave voltar ou continuar em serviço, aplicar nas 7 o boletim do fabricante de verificação do sistema de indicação de combustível, retirar do serviço qualquer uma cujo disjuntor de canal esteja armado com etiqueta de inoperante, ou vice-versa, e passar a usar em todas as estações e tripulações um formulário de cálculo com a unidade impressa (volume em litros, massa por litro em kg/L, massa em kg) no lugar da ficha com o valor 1,78 sem unidade. Efeito esperado: eliminar o defeito conhecido e a ambiguidade de unidade. Se a medida tirar aeronaves demais do serviço ou o formulário novo gerar confusão nas estações, reportar. Critério de retirada: processadores verificados e conferência independente funcionando conforme P-05-4.
procedimento: Manutenção executa o boletim e registra o resultado por aeronave; operações emite o formulário e treina as estações em kg/L; relato ao investigador do estado de cada uma das 7.
espera_aceita: n/a

## P-05-2
tipo: CONSULTA
destinatario: pessoal de manutenção que atuou na aeronave em Montreal entre a chegada da etapa da manhã e a partida do voo
pedido: Alguém mexeu nos indicadores de combustível ou nos disjuntores do processador em Montreal? Quem armou de novo o disjuntor do canal 2 (que estava puxado e etiquetado), quando e por quê, e o que foi dito à tripulação seguinte?
procedimento: n/a
espera_aceita: n/a

## P-05-3
tipo: ARTEFATO
destinatario: segurança operacional da companhia (relatórios internos de segurança e das tripulações)
pedido: Os relatórios internos de segurança e as queixas de tripulações, abastecimento ou manutenção anteriores ao voo sobre confusão de unidades de combustível, a convivência de quilogramas e libras na frota e falhas ou indicadores de combustível em branco, e o que foi feito com cada um.
procedimento: n/a
espera_aceita: n/a

## P-05-4
tipo: TESTE
destinatario: operações e treinamento (ambiente de solo, sem aeronave em voo)
pedido: Verificar se a conferência nova realmente detecta um erro de unidade, com um controle positivo.
procedimento: Com 10 pares de tripulação e uma segunda pessoa independente, em solo, entregar o formulário novo com a unidade impressa e um caso de abastecimento em que, em 5 casos escolhidos ao acaso, o fator foi trocado de propósito por um fator de unidade errada (nos outros 5 o fator está certo). A segunda pessoa confere sem saber quais são os casos errados. Registrar quantos erros são detectados, quantos falsos alarmes ocorrem e quanto tempo leva. Critério definido antes: a barreira só vale se detectar 5 de 5 erros injetados e no máximo 1 falso alarme em 5. Com N de 5 erros, 5 de 5 só exclui falha acima de cerca de 45%; informar esse limite e repetir com mais casos se houver tempo. Repetir uma vez sob pressão de tempo.
espera_aceita: n/a
FIM-PEDIDOS
