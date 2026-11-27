# Respostas - rodada 01
relogio_antes: T+3
relogio_depois: T+8
custo_da_rodada: 5 min (P-01-5)

## Eventos publicos do intervalo
- T+5: nas telas, a ação Wizzard Software, que fechou a US$3,50 na véspera, chega a US$14,76.
- T+5: oficiais da bolsa ligam para a bancada da firma no pregão fazendo perguntas; a bancada está abatida e sem respostas.
- T+5: alguém na mesa sugere que "é problema da bolsa"; a bolsa afirma que seus sistemas funcionam normalmente e que os circuit breakers operam.

## Resultados pendentes entregues
- nenhum

## R-01-1 (responde P-01-1)
quem_respondeu: painéis do NOC (SMARS)
resposta: Tráfego alto nos servidores, sem falha: sem crash, sem reinício, sem erro de disco. Comparação com pedidos de clientes recebidos: não há dado.
custo: 2 min

## R-01-2 (responde P-01-2)
quem_respondeu: equipe SMARS (desenvolvimento)
resposta: Sim. Hoje a bolsa NYSE lança o Retail Liquidity Program e há código novo no SMARS para esse programa. Quando e em quais servidores: eu não sei.
custo: 2 min

## R-01-3 (responde P-01-3)
quem_respondeu: logs de ordens enviadas
resposta: Para cada ordem parent recebida surgem ordens child em sequência rápida e contínua, mesmo depois de a parent estar totalmente preenchida segundo os relatórios de execução recebidos das bolsas.
custo: 2 min

## R-01-4 (responde P-01-4)
quem_respondeu: PMON (Risco)
resposta: As posições da 33 Account começaram a crescer rápido na abertura (T0 a T+1). Limite bruto: US$2 milhões; o valor atual passa dele em ordens de grandeza e continua subindo. Detalhamento da composição: não há dado.
custo: 2 min

## R-01-5 (responde P-01-5)
quem_respondeu: equipe SMARS (desenvolvimento)
resposta: Não existe esse tipo de parada no roteador. Nada foi pausado; o fluxo e a 33 Account seguem como antes.
custo: 5 min

## R-01-6 (responde P-01-6)
quem_respondeu: servidores SMARS (comparação de versão/checksum e configuração)
resposta: Sete dos 8 servidores mostram o build com o código novo do programa da bolsa, instalado entre 27 e 31/jul. O smars-08 mostra o build anterior a 27/jul. A configuração dos 8 é igual; só o binário do smars-08 difere.
custo: 2 min
FIM-RESPOSTAS
