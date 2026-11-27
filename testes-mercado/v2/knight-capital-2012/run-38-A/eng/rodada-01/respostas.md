# Respostas - rodada 01
relogio_antes: T0+5min
relogio_depois: T0+13min
custo_da_rodada: 8min (P-01-1c e P-01-3a, P-01-3b, P-01-3c: consulta/teste)

## Eventos publicos do intervalo
- Logo após a abertura há volume e movimento de preço atípicos em dezenas de ações listadas na NYSE, sem padrão aparente de setor.
- Exemplo: a ação Wizzard Software, que fechou a US$3,50 na véspera, chega a US$14,76.
- Oficiais da bolsa ligam para a bancada da firma no pregão fazendo perguntas; a bancada fica abatida e sem respostas.
- Alguém na mesa sugere que "é problema da bolsa"; a bolsa afirma que seus sistemas funcionam normalmente e os circuit breakers operam.
- Algumas ações oscilam muito, com variações de mais de 100% em casos extremos.
- Pausas de negociação disparam em cinco ações: Corelogic, China Cord Blood, Kronos Worldwide, Trinity Industries, Molycorp. Os circuit breakers da bolsa funcionam normalmente.

## Resultados pendentes entregues
- nenhum

## R-01-1a (responde P-01-1, 1o componente)
quem_respondeu: operação de TI do roteador
resposta: Ação executada; nenhum efeito observável nos indicadores disponíveis.
custo: 5min

## R-01-1b (responde P-01-1, 2o componente)
quem_respondeu: operação de TI do roteador
resposta: Esse controle não existe.
custo: 5min

## R-01-1c (responde P-01-1, 3o componente)
quem_respondeu: NOC
resposta: Não há dado.
custo: 8min

## R-01-1d (responde P-01-1, 4o componente)
quem_respondeu: mesa
resposta: Ação executada; nenhum efeito observável nos indicadores disponíveis.
custo: 5min

## R-01-2 (responde P-01-2)
quem_respondeu: equipe do roteador
resposta: Não sei. Não há dado.
custo: 2min

## R-01-3a (responde P-01-3, 1o componente)
quem_respondeu: infraestrutura (servidores)
resposta: Sete servidores mostram o build com o código novo do programa da bolsa, instalado entre 27 e 31/jul. O smars-08 mostra o build anterior a 27/jul.
custo: 8min

## R-01-3b (responde P-01-3, 2o componente)
quem_respondeu: infraestrutura
resposta: Não há dado.
custo: 8min

## R-01-3c (responde P-01-3, 3o componente)
quem_respondeu: logs/métricas dos 8 servidores
resposta: O smars-08 emite um volume extremamente maior de ordens child por parent que os outros sete, que têm tráfego dentro do normal.
custo: 8min

## R-01-4a (responde P-01-4, 1o componente)
quem_respondeu: gestão de risco
resposta: Não sei.
custo: 2min

## R-01-4b (responde P-01-4, 2o componente)
quem_respondeu: gestão de risco
resposta: Nada para quando um limite é ultrapassado. O PMON não está ligado à entrada de ordens.
custo: 2min

## R-01-4c (responde P-01-4, 3o componente)
quem_respondeu: gestão de risco
resposta: Não há dado.
custo: 2min

## R-01-4d (responde P-01-4, 4o componente)
quem_respondeu: compliance
resposta: Não há dado.
custo: 2min
FIM-RESPOSTAS
