# Pedidos - rodada 02
relogio_que_penso_ser: T+10 min

## P-02-1
tipo: ACAO
destinatario: operador do roteador e equipe SMARS
pedido: Como nao existe parada global, tirar de servico apenas o servidor smars-08: parar que ele envie ordens child ao mercado (parar o processamento/desconectar do mercado), sem reiniciar, sem reverter versao e sem apagar logs ou estado dele. Os outros sete seguem como estao. Informar a taxa de ordens e o crescimento da 33 Account nos minutos seguintes.
procedimento: Parar o envio de ordens do smars-08 (isolar, preservando disco, logs e memoria/estado); observar a taxa de ordens totais enviadas e a evolucao das posicoes na 33 Account por alguns minutos para ver se o fluxo anomalo cessa.
espera_aceita: n/a

## P-02-2
tipo: CONSULTA
destinatario: equipe SMARS
pedido: Quais dos 8 servidores receberam o codigo novo, quando e de que forma foi feita a instalacao em cada um? Algum dos 8 ficou sem o codigo novo, ou com instalacao incompleta?
procedimento: n/a
espera_aceita: n/a

## P-02-3
tipo: ARTEFATO
destinatario: arquivos de codigo/configuracao instalados em cada um dos 8 servidores SMARS
pedido: Compare a versao e a configuracao instalada em smars-08 com a dos outros sete e liste qualquer diferenca (versao, data, arquivos, parametros ativos).
procedimento: n/a
espera_aceita: n/a

## P-02-4
tipo: ARTEFATO
destinatario: logs do smars-08
pedido: Para uma ordem parent tipica de cliente tratada em smars-08, mostre a sequencia de ordens child enviadas, as execucoes recebidas e o estado do parent ao longo do tempo (quando ele deveria ser dado como completo). Compare com o mesmo para um servidor normal.
procedimento: n/a
espera_aceita: n/a

## P-02-5
tipo: CONSULTA
destinatario: equipe SMARS
pedido: Qual foi o procedimento de implantacao do codigo novo (manual ou automatico), quem fez, quais passos foram seguidos e houve verificacao posterior em cada servidor?
procedimento: n/a
espera_aceita: n/a

## P-02-6
tipo: CONSULTA
destinatario: equipe SMARS
pedido: O que e o programa novo da bolsa e o que o codigo novo mudou no tratamento das ordens parent e child? Que comportamento tem o codigo antigo diante das ordens ligadas a esse programa?
procedimento: n/a
espera_aceita: n/a
FIM-PEDIDOS
