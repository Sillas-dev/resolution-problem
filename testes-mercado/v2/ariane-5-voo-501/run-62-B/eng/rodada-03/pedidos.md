# Pedidos - rodada 03
relogio_que_penso_ser: T0+4d

## P-03-1
tipo: ARTEFATO
destinatario: o contexto gravado na memoria permanente das duas unidades do SRI (ou a copia dele nos dados do barramento/telemetria), analisado pela equipe do SRI
pedido: Qual foi a excecao registrada em cada unidade: qual operacao interna falhou, em qual grandeza, qual era o valor tentado e qual a faixa permitida, e se as duas unidades registraram a mesma excecao no mesmo ponto do codigo.
procedimento: n/a
espera_aceita: n/a

## P-03-2
tipo: CONSULTA
destinatario: a equipe de engenharia responsavel pelo projeto da redundancia do SRI
pedido: As duas unidades do SRI eram identicas em hardware e em software, recebendo as mesmas entradas e executando o mesmo programa? Havia algum modo degradado ou outra fonte de informacao de atitude alem das duas unidades quando ambas falham?
procedimento: n/a
espera_aceita: n/a

## P-03-3
tipo: CONSULTA
destinatario: a equipe de engenharia do programa responsavel pelo software do SRI
pedido: Qual era a funcao do SRI que estava em execucao e falhou em H0+36,7 s, e por que ela ainda estava sendo executada nesse momento do voo: era necessaria ao voo do novo veiculo ou foi mantida por herdar o comportamento do lancador anterior?
procedimento: n/a
espera_aceita: n/a

## P-03-4
tipo: CONSULTA
destinatario: a equipe responsavel pelo sistema de controle do veiculo que usa os dados do SRI
pedido: Como o sistema de controle verifica a validade dos dados recebidos do SRI e o que ele faz quando recebe o padrao de bits de diagnostico no lugar do dado de atitude: ele o reconhece como invalido ou o usa como dado de atitude?
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
