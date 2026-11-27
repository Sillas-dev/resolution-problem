# Pedidos - rodada 02
relogio_que_penso_ser: T0+1d

## P-02-1
tipo: ACAO
destinatario: a diretoria de qualidade e o departamento de relacionamento com proprietarios da montadora
pedido: Emitir, sem esperar o fim da investigacao, um aviso de seguranca aos proprietarios de todos os veiculos equipados com o componente que estejam registrados ou circulem na Florida e em Porto Rico, qualquer que seja o ano de fabricacao do componente, informando o risco de fragmentacao ao disparar e oferecendo inspecao e substituicao prioritaria sem custo. Em paralelo, informar o fornecedor e a autoridade de seguranca veicular dessa decisao.
procedimento: A montadora levanta pelos cadastros de registro e de revisao a lista de veiculos equipados nessas duas regioes, envia o aviso por correio e contato direto, abre canal de agendamento prioritario nas concessionarias, e informa a quantidade de veiculos alcancados, a disponibilidade de pecas de reposicao e quantos agendamentos forem feitos.
espera_aceita: n/a

## P-02-2
tipo: TESTE
destinatario: o laboratorio de ensaios da montadora, com apoio do fornecedor e acompanhamento da autoridade
pedido: Comparar a taxa de comportamento anormal ao disparo (rompimento do recipiente ou pressao fora do limite de projeto) entre unidades com mais de dez anos retiradas de veiculos que viveram na Florida e em Porto Rico e unidades equivalentes (mesmos anos de fabricacao e mesmo projeto) retiradas de veiculos que viveram em regioes de clima frio ou seco.
procedimento: Obter em ferros-velhos e oficinas um numero igual de unidades por grupo (no minimo 30 por grupo, pareadas por ano de fabricacao), com registro da origem de cada uma; disparar cada unidade em bancada fechada com sensores de pressao e protecao contra estilhacos, seguindo o mesmo procedimento para todas; registrar para cada unidade o pico de pressao, o tempo de subida e se houve ruptura. O ensaio e feito cego quanto ao grupo de origem. Resultado: taxa de anomalia por grupo e por ano de fabricacao.
espera_aceita: n/a

## P-02-3
tipo: TESTE
destinatario: o laboratorio de materiais da montadora ou do fornecedor
pedido: Comparar a condicao do material que gera o gas dentro das unidades e a estanqueidade do recipiente entre unidades da regiao quente e umida e unidades da regiao amena ou seca, de mesma idade e ano de fabricacao.
procedimento: Em unidades dos mesmos grupos de P-02-2 (separadas para exame sem disparo, pelo menos 10 por grupo), medir o teor de umidade do material gerador de gas, sua massa, dimensoes, densidade, presenca de trincas ou po, e fotografar o estado interno; testar a estanqueidade da vedacao do recipiente por ensaio de vazamento antes da abertura. Comparar os grupos com as mesmas medicoes.
espera_aceita: n/a

## P-02-4
tipo: ARTEFATO
destinatario: os resultados de vigilancia e de ensaios de unidades devolvidas ja existentes na montadora e no fornecedor
pedido: Informar o que ja existe de resultados de disparo ou exame de unidades devolvidas do campo (inclusive de campanhas anteriores): quantas unidades foram ensaiadas, de que regioes, de que idade, e quantas apresentaram comportamento anormal, separando por regiao de origem e por ano de fabricacao.
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
