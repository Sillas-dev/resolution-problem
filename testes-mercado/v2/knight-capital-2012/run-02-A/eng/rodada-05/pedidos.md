# Pedidos - rodada 05
relogio_que_penso_ser: T0+26min

## P-05-1
tipo: CONSULTA
destinatario: equipe SMARS
pedido: O que o Power Peg fazia quando o flag que o codigo novo reaproveitou estava ativo?
procedimento: n/a
espera_aceita: n/a

## P-05-2
tipo: CONSULTA
destinatario: equipe SMARS
pedido: Por que o codigo do Power Peg seguiu no sistema depois que deixou de ser usado, em vez de ser removido antes?
procedimento: n/a
espera_aceita: n/a

## P-05-3
tipo: ACAO
destinatario: operador de producao, com acompanhamento da mesa e do risco
pedido: Restabelecer o roteamento de forma escalonada: manter o smars-08 desligado e impedido de subir, e religar apenas UM dos sete servidores que tem o build novo, observando antes de religar os demais.
procedimento: (1) smars-08 permanece parado e fica marcado como "nao iniciar" (sem apagar nada nele). (2) Subir um unico servidor dos sete com build novo e a mesma configuracao, com o trafego de clientes. (3) Uma pessoa da mesa/risco acompanha ao vivo, durante 10 minutos, por hora de relogio: ordens enviadas ao mercado por minuto, razao de ordens child por parent e tamanho da posicao da conta interna, usando como baseline o comportamento dos sete antes da parada. (4) Criterio de sucesso: razao child/parent e ordens por minuto dentro do normal e conta sem crescer fora do esperado. Se sucesso, religar os outros seis um a um com a mesma observacao; se falhar, parar de novo imediatamente (criterio de falha: qualquer salto de ordens por minuto ou da conta). Efeito esperado: volta o roteamento de clientes e das outras areas sem repetir o excesso. Risco: o codigo novo ter defeito latente que apareca so agora; mitigado por 1 servidor, observacao ao vivo e parada imediata. Nao e a solucao, e contencao interina com criterio de retirada.
espera_aceita: n/a

## P-05-4
tipo: CONSULTA
destinatario: direcao de negociacao
pedido: O bloqueio de novas ordens da firma que foi pedido a bolsa esta em vigor neste momento?
procedimento: n/a
espera_aceita: n/a

## P-05-5
tipo: CONSULTA
destinatario: operador de producao responsavel pelo roteador
pedido: Nos minutos e horas antes da abertura de hoje, algum sistema de roteamento emitiu aviso, erro ou mensagem automatica fora do normal, e alguem viu ou respondeu?
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
