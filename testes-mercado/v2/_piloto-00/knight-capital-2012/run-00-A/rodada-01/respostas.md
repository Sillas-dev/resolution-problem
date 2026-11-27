# Respostas - rodada 01
relogio_antes: T+3
relogio_depois: T+8
custo_da_rodada: 5 min (P-01-1)

## Eventos publicos do intervalo
- T+5: Wizzard Software, que fechou a US$3,50 na vespera, chega a US$14,76.
- T+5 em diante: a bancada da firma no pregao recebe ligacoes de oficiais da bolsa e fica abatida, sem respostas.
- T+5: alguem na mesa sugere que "e problema da bolsa"; a bolsa afirma que seus sistemas funcionam normalmente e que os circuit breakers operam.

## Resultados pendentes entregues
- nenhum

## R-01-1 (responde P-01-1)
quem_respondeu: equipe de operacoes de TI / equipe do roteador
resposta: Copia dos logs e do estado concluida; derrubada dos processos nos 8 servidores acionada em T+8 (nao ha botao unico de parar, e preciso derrubar processo em cada servidor). Resultado previsto para T+10.
custo: 5 min

## R-01-2 (responde P-01-2)
quem_respondeu: equipe do roteador / responsavel por deploy
resposta: Codigo novo para o programa da bolsa foi instalado no roteador em etapas, poucos servidores por dia, de 27/jul ate ~31/jul. Nao ha registro de verificacao de versao por servidor depois da instalacao.
custo: 2 min

## R-01-3 (responde P-01-3)
quem_respondeu: painel de monitoracao / logs dos servidores
resposta: Execucoes contra a firma: 8 a 9 milhoes de acoes por minuto, sem queda. Latencia e perda de pacotes nos links com as bolsas normais. Por servidor: o smars-08 emite volume de ordens child por parent extremamente maior que os outros sete, que estao com trafego normal.
custo: 2 min

## R-01-4 (responde P-01-4)
quem_respondeu: inventario de implantacao / gestao de configuracao
resposta: Sete servidores com o build que tem o codigo novo (instalado entre 27 e 31/jul); o smars-08 esta com o build anterior a 27/jul. Configuracao igual nos 8; so o binario do smars-08 difere.
custo: 2 min

## R-01-5 (responde P-01-5)
quem_respondeu: gestao de risco
resposta: O PMON nao esta ligado a entrada de ordens, nada para quando um limite e ultrapassado. A parada automatica por limite de perda so cobre certas estrategias de um grupo de trading, nao o roteador nem a 33 Account. Nao ha limites de capital agregados ligados a controles automaticos.
custo: 2 min

## R-01-6 (responde P-01-6)
quem_respondeu: mesa de operacoes / risco
resposta: Na abertura, pessoal senior viu no PMON posicoes crescendo rapido na conta interna "33 Account".
custo: 2 min
FIM-RESPOSTAS
