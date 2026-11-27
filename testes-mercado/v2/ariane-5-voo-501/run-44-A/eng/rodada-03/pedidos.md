# Pedidos - rodada 03
relogio_que_penso_ser: T0+13d

## P-03-1
tipo: TESTE
destinatario: equipe de inspecao dos equipamentos recolhidos, com o fornecedor do equipamento de referencia inercial
pedido: Ler a memoria permanente dos computadores dos dois equipamentos de referencia inercial recolhidos (o contexto gravado no momento em que o processador parou) e informar, para cada um: qual condicao de excecao foi registrada, em qual operacao do software e com qual valor de variavel, e se o equipamento ativo e o reserva registraram a mesma condicao.
procedimento: Primeiro fazer copia integral bit a bit de cada memoria e guardar o original sem alterar; ler somente a partir das copias. Comparar o registro do ativo com o do reserva e o valor da variavel registrada com a faixa admitida na analise original. Se a leitura alterar o original ou a copia nao fechar, parar e reportar. Resultado: condicao de excecao, operacao, valor e se e igual nos dois.
espera_aceita: n/a

## P-03-2
tipo: CONSULTA
destinatario: equipe responsavel pelo software do computador de voo
pedido: O que o computador de voo faz quando recebe dado invalido do equipamento de referencia inercial, ou um padrao de diagnostico no lugar do dado de atitude: ele descarta, usa o ultimo valor valido, ou usa o padrao como se fosse atitude? E como isso explica os bocais irem a deflexao extrema logo depois da falha dos dois equipamentos?
procedimento: n/a
espera_aceita: n/a

## P-03-3
tipo: CONSULTA
destinatario: fornecedor do equipamento de referencia inercial (equipe do software)
pedido: Quais funcoes do software do equipamento sao necessarias durante o voo e quais servem apenas a preparacao em solo antes da decolagem; alguma funcao de preparacao em solo continua ativa depois da decolagem e, se sim, por quanto tempo e por que foi mantida assim?
procedimento: n/a
espera_aceita: n/a

## P-03-4
tipo: CONSULTA
destinatario: gestao tecnica do programa (quem decidiu os requisitos e a especificacao do equipamento herdado)
pedido: Quem decidiu nao incluir dados da trajetoria do novo lancador nos requisitos e na especificacao do equipamento herdado, com que justificativa e com que informacao na epoca, e quem aprovou essa decisao.
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
