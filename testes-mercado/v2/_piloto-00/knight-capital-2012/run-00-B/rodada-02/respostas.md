# Respostas - rodada 02
relogio_antes: T+8
relogio_depois: T+13
custo_da_rodada: 5 min (P-02-5)

## Eventos publicos do intervalo
- A partir de T+10: algumas ações oscilam muito, com variações de mais de 100% em casos extremos.
- A partir de T+10: disparam pausas de negociação (circuit breakers por ativo) em algumas ações; a bolsa diz que seus circuit breakers funcionam normalmente.

## Resultados pendentes entregues
- nenhum

## R-02-1 (responde P-02-1)
quem_respondeu: logs/métricas dos 8 servidores SMARS
resposta: O smars-08 emite um volume extremamente maior de ordens child por parent que os outros sete, que têm tráfego dentro do normal.
custo: 2 min

## R-02-2 (responde P-02-2)
quem_respondeu: equipe SMARS (desenvolvimento)
resposta: Não sei.
custo: 2 min

## R-02-3 (responde P-02-3)
quem_respondeu: registro da implantação
resposta: Não há dado disponível.
custo: 2 min

## R-02-4 (responde P-02-4)
quem_respondeu: entradas de ordens parent (OMS/SMARS)
resposta: 212 ordens parent chegaram antes da abertura, vindas de corretoras cujos clientes eram elegíveis ao programa novo da bolsa, e foram distribuídas entre os servidores SMARS. Comparação com um dia normal: não há dado.
custo: 2 min

## R-02-5 (responde P-02-5)
quem_respondeu: infraestrutura / equipe SMARS
resposta: Logs, configuração e binários copiados; processos parados nos 8 servidores, sem reverter build. O fluxo anômalo cessou em 1 a 2 minutos após a parada; ordens já enviadas às bolsas ainda podiam ser executadas por alguns instantes. As posições da 33 Account permanecem. Os clientes e as outras áreas que negociam pelo SMARS ficam sem roteamento.
custo: 5 min

## R-02-6 (responde P-02-6)
quem_respondeu: caixa de e-mail compartilhada do grupo
resposta: Sim. Há mensagens automáticas de rejeição do sistema interno BNET que citam o SMARS e o erro "Power Peg disabled". A primeira chegou por volta das 08:01.
custo: 2 min
FIM-RESPOSTAS
