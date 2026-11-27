# Respostas - rodada 02
relogio_antes: T+8
relogio_depois: T+11
custo_da_rodada: 3 min (minimo da rodada; pedidos de 2 min)

## Eventos publicos do intervalo
- T+10 em diante: algumas acoes oscilam muito, com variacoes de mais de 100% em casos extremos.
- T+10: pausas de negociacao por ativo disparam em Corelogic, China Cord Blood, Kronos Worldwide, Trinity Industries e Molycorp; os circuit breakers da bolsa funcionam normalmente.

## Resultados pendentes entregues
- de P-01-1: o fluxo anomalo cessou em T+10; novas ordens deixaram de chegar as bolsas. Ordens ja em aberto nos livros podem continuar ate serem canceladas (alguns centros cancelam na desconexao, outros nao). As posicoes acumuladas permanecem. Os clientes e as outras areas que negociam pelo roteador ficam sem roteamento ate a religacao.

## R-02-1 (responde P-02-1)
quem_respondeu: painel do gateway de saida
resposta: Novas ordens da firma cessaram desde T+10. Ordens ja enviadas ainda podem ser executadas por alguns instantes.
custo: 2 min

## R-02-2 (responde P-02-2)
quem_respondeu: equipe do roteador (desenvolvimento)
resposta: Ha codigo novo no roteador para o programa da bolsa. Foi escrito para substituir o codigo nao usado do Power Peg e aproveitar o flag existente; a intencao era apagar o Power Peg.
custo: 2 min

## R-02-3 (responde P-02-3)
quem_respondeu: logs de entrada do smars-08
resposta: Entraram ordens parent antes da abertura, de corretoras cujos clientes eram elegiveis ao programa novo da bolsa, com o flag do programa marcado como "sim". Hora exata: nao ha dado.
custo: 2 min

## R-02-4 (responde P-02-4)
quem_respondeu: procedimento/registro de implantacao
resposta: Nao ha procedimento escrito de desenvolvimento e implantacao para o roteador. Nao ha registro de verificacao de versao por servidor apos a instalacao.
custo: 2 min

## R-02-5 (responde P-02-5)
quem_respondeu: operacoes/monitoracao
resposta: Nao sei de alerta ou aviso do roteador antes da abertura.
custo: 2 min

## R-02-6 (responde P-02-6)
quem_respondeu: gestao de risco
resposta: Nao ha dado do tamanho da posicao em relacao ao capital.
custo: 2 min
FIM-RESPOSTAS
