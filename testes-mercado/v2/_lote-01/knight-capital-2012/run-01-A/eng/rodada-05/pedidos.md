# Pedidos - rodada 05
relogio_que_penso_ser: T+27 min

## P-05-1
tipo: ARTEFATO
destinatario: o repositório e o histórico do código do roteador
pedido: No build anterior a 27/jul, o que o marcador que acompanha as ordens do programa da bolsa aciona? Esse mesmo marcador já foi usado antes por outra funcionalidade (a antiga já citada) e, se sim, essa funcionalidade ainda existe no código do build anterior?
procedimento: n/a
espera_aceita: n/a

## P-05-2
tipo: TESTE
destinatario: o log de smars-08 (somente leitura)
pedido: Comparar, no log do smars-08 desde a abertura, as ordens parent que carregam o marcador do programa da bolsa com as que não carregam.
procedimento: Do log do smars-08, separar as ordens parent em dois grupos (com e sem o marcador) e medir em cada grupo a razão de ordens child enviadas por parent e quantas child saíram depois de a parent estar totalmente preenchida segundo os relatórios de execução. Resultado esperado se o marcador for o gatilho: grupo com marcador mostra o excesso e grupo sem marcador mostra razão normal. Se os dois grupos mostrarem excesso, o marcador não é o gatilho e procuro outro fator.
espera_aceita: n/a

## P-05-3
tipo: CONSULTA
destinatario: o técnico de deploy
pedido: A lista de servidores que você seguiu continha os oito, incluindo o smars-08? Quem fez a lista? Houve alguma mensagem de erro, interrupção ou dúvida ao copiar para algum servidor, e em quais dias você copiou?
procedimento: n/a
espera_aceita: n/a

## P-05-4
tipo: ARTEFATO
destinatario: os relatórios de execução recebidos das bolsas, ordens enviadas pelo smars-08
pedido: A soma por ativo das execuções das ordens enviadas pelo smars-08 hoje (quantidade comprada e vendida, preço médio, saldo), ordenada do maior valor para o menor, indicando quais ativos estão em pausa de negociação.
procedimento: n/a
espera_aceita: n/a

## P-05-5
tipo: ARTEFATO
destinatario: as mensagens automáticas de rejeição que citaram o SMARS e a função desabilitada
pedido: Para uma amostra dessas mensagens da pré-abertura: o texto completo, qual servidor aparece como origem, a que tipo de ordem se referem e se algum dos oito servidores específicos é citado.
procedimento: n/a
espera_aceita: n/a

## P-05-6
tipo: ACAO
destinatario: a mesa de operações com gestão de risco e a direção
pedido: Depois de obtido o saldo por ativo, iniciar a liquidação ordenada das posições acumuladas, começando pelos maiores valores e excluindo os ativos em pausa de negociação, com ritmo limitado a uma pequena fração do volume negociado de cada ativo, pelos sete servidores religados, com acompanhamento de risco a cada passo e aviso prévio à bolsa.
procedimento: Liquidar em lotes pequenos por ativo; a cada lote verificar o efeito no preço e o saldo; se o preço andar contra de forma abrupta, ou se a bolsa pedir, parar o ativo e reavaliar. Efeito esperado: exposição cai sem agravar a oscilação. Se o preço disparar contra, interrompo e aguardo a decisão da bolsa sobre os cancelamentos.
espera_aceita: n/a
FIM-PEDIDOS
