# Respostas - rodada 02
relogio_antes: T0+1d
relogio_depois: T0+6d
custo_da_rodada: 5d (P-02-2)

## Eventos publicos do intervalo
- nenhum

## Resultados pendentes entregues
- nenhum

## R-02-1 (responde P-02-1)
quem_respondeu: equipe de telemetria (CNES)
resposta: No barramento, a última mensagem válida do SRI 1 ocorre a cerca de H0+36,7 s, no ciclo de 72 ms que precede a falha do SRI 2; cerca de 0,05 s depois o SRI 2 também deixa de enviar dados válidos. A partir daí o SRI 2 envia um padrão de bits que não é dado de atitude (padrão de diagnóstico do computador do SRI).
custo: 2d

## R-02-2 (responde P-02-2)
quem_respondeu: equipe do software de voo do OBC
resposta: O OBC só comuta para o outro SRI se ele estiver funcionando; naquele instante o SRI 1 já havia deixado de funcionar. O OBC continua a usar as mensagens do SRI 2 nos cálculos de comando, incluindo o padrão de diagnóstico, como se fosse dado de voo. O OBC executa o programa de voo corretamente; não há indício de falha do computador de bordo como equipamento.
custo: 5d

## R-02-3 (responde P-02-3)
quem_respondeu: equipe do SRI
resposta: Não há dado disponível.
custo: 0,5d

## R-02-4 (responde P-02-4)
quem_respondeu: equipe de simulação/validação de sistema
resposta: O simulador funcional, instalado no arquiteto industrial, testa guiamento, navegação e controle em todo o envelope de voo, com malha fechada, trajetórias nominais e degradadas e falhas de equipamento. Nele os dois SRI são simulados em software; só testes elétricos em malha aberta e de comunicação por barramento usaram o SRI real.
custo: 0,5d
FIM-RESPOSTAS
