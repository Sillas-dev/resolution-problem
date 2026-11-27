# Pedidos - rodada 05
relogio_que_penso_ser: T0+23d

## P-05-1
tipo: ACAO
destinatario: direcao de operacoes de voo, manutencao e estacoes de abastecimento da companhia
pedido: Formalizar a correcao de sistema para toda a frota e as estacoes: (1) fichas e formularios de abastecimento passam a trazer a unidade impressa em cada numero e a unidade usada pelo tipo de aviao; (2) abastecedores sao avisados por escrito de que o modelo do evento trabalha em quilogramas; (3) a tarefa que o engenheiro de voo fazia (registrar e acompanhar a quantidade de combustivel) e reatribuida por escrito a um piloto e a um segundo verificador, com uma checagem de plausibilidade que nao seja circular (comparar o combustivel calculado a bordo com o consumo previsto e com um valor independente, por exemplo o total que o computador de voo recebe, e recusar partida se a soma nao cobrir o plano); (4) despacho com indicadores em branco passa a exigir autorizacao do controle de manutencao do dia do voo, e a etiqueta de disjuntor puxado passa a exigir registro de quem armou ou puxou. Informar o prazo e a adesao estimados.
procedimento: Emitir comunicado e revisao de procedimentos; treinamento curto de calculo por vareta em quilogramas com exercicio para todos os pilotos do modelo; auditoria de uma amostra de partidas nos 10 dias seguintes.
espera_aceita: n/a

## P-05-2
tipo: ARTEFATO
destinatario: boletim do fabricante da aeronave sobre o sistema de indicacao de combustivel e os registros da companhia sobre sua aplicacao
pedido: O conteudo do boletim emitido pelo fabricante (o que pede verificar e em que prazo), a data em que a companhia o recebeu, se foi cumprido na aeronave do evento e nas demais do mesmo modelo, e se os relatos de falhas intermitentes de outros operadores chegaram ao conhecimento da companhia antes do evento.
procedimento: n/a
espera_aceita: n/a

## P-05-3
tipo: ARTEFATO
destinatario: diario tecnico e ordens de servico da aeronave desde a manha de 23/jul ate a partida de Montreal
pedido: Todas as entradas e ordens de servico nesse intervalo, incluindo quem estava em Montreal, qualquer atuacao sobre o sistema de indicacao ou os disjuntores, e a assinatura de liberacao do voo do evento.
procedimento: n/a
espera_aceita: n/a

## P-05-4
tipo: TESTE
destinatario: laboratorio de bancada do fabricante ou da companhia, com o processador removido da aeronave
pedido: Ensaiar o processador removido para dizer por que os tres indicadores ficam em branco quando o canal 2 esta energizado: se o canal 2 tem falha, se o canal 1 tem falha intermitente, e se o comportamento reproduz o de outras aeronaves que tiveram indicadores em branco.
procedimento: Ensaio de bancada de ambos os canais separadamente e em conjunto com o procedimento do fabricante, com registro das falhas observadas.
espera_aceita: n/a
FIM-PEDIDOS
