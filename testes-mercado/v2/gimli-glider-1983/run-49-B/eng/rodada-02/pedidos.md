# Pedidos - rodada 02
relogio_que_penso_ser: T0+5d

## P-02-1
tipo: ACAO
destinatario: controle de operacoes de voo da companhia (todos os avioes do mesmo modelo e demais da frota)
pedido: Como contencao reversivel e imediata, antes de cada partida, exigir que o calculo de combustivel a bordo seja refeito por uma segunda pessoa de forma independente, com a unidade de peso escrita em cada numero (densidade, quantidade a bordo, quantidade a abastecer, total exigido pelo plano), e comparado com o total exigido pelo plano de voo; qualquer divergencia ou unidade nao impressa na ficha do abastecedor impede a partida ate esclarecer. Alem disso, nao despachar aviao do mesmo modelo cujo indicador de quantidade de combustivel esteja inoperante sem essa dupla checagem. Informar quantos avioes estao afetados.
procedimento: Emitir ordem operacional imediata do controle de operacoes a todas as bases e tripulacoes; verificar nos registros dos avioes do mesmo modelo quais tem indicadores de combustivel inoperantes ou itens de lista de equipamento minimo abertos; registrar cada verificacao dupla.
espera_aceita: n/a

## P-02-2
tipo: ARTEFATO
destinatario: lista de equipamento minimo (restricoes de despacho) aplicavel ao modelo e registro da autorizacao de despacho do voo
pedido: O texto do item de equipamento minimo citado no diario tecnico para os indicadores de combustivel em branco (o que exige para despachar, incluindo qualquer verificacao manual de combustivel), quem autorizou o despacho deste voo com o indicador inoperante, e qual era o estado do componente desativado e do disjuntor no momento do despacho.
procedimento: n/a
espera_aceita: n/a

## P-02-3
tipo: CONSULTA
destinatario: chefe de operacoes de voo / treinamento de pilotos da companhia
pedido: Em que unidades de peso e volume os avioes mais antigos da frota fazem e documentam o calculo de combustivel e em que unidades este modelo novo o faz; quem fazia a conversao antes (por exemplo um terceiro tripulante) e se isso mudou com este modelo; qual treinamento os pilotos receberam sobre essa conversao; e se a companhia ja teve calculos de combustivel divergentes de unidade antes.
procedimento: n/a
espera_aceita: n/a

## P-02-4
tipo: TESTE
destinatario: engenharia de operacoes (calculo independente do investigador)
pedido: Refazer o calculo de combustivel desta rota usando a unidade de peso do plano de voo: converter os volumes medidos nas asas em Montreal e o volume total a bordo na unidade do plano usando a densidade real do combustivel nessa unidade (por kg/L), comparar o peso realmente a bordo ao exigido pelo plano (22.300 na unidade do plano), calcular a diferenca (deficit), e estimar se o combustivel restante no ponto do primeiro alarme seria proximo de zero dado o consumo previsto no plano ate Red Lake.
procedimento: Usar os numeros ja obtidos nas respostas (varetas, volumes pela tabela, litros abastecidos, plano de voo, consumo previsto do plano); densidade real obtida de dados do fornecedor/laboratorio do combustivel ou da ficha tecnica do combustivel; apresentar o deficit em litros e em % da necessidade e o consumo ate o ponto do alarme.
espera_aceita: n/a
FIM-PEDIDOS
