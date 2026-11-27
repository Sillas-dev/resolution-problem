# Respostas - rodada 04
relogio_antes: T0+22d
relogio_depois: T0+32d
custo_da_rodada: 10d (P-04-4a, pedido de decisão registrada de projeto sem a ação formal)

## Eventos publicos do intervalo
- nenhum

## Resultados pendentes entregues
- nenhum

## R-04-1a (responde P-04-1, 1o componente)
quem_respondeu: equipe do SRI
resposta: O software do SRI foi implementado conforme a especificação, que mandava, para qualquer exceção detectada, indicar a falha no barramento, gravar o contexto na EEPROM e parar o processador.
custo: 0,5d

## R-04-1b (responde P-04-1, 2o componente)
quem_respondeu: equipe do software de voo do OBC
resposta: O OBC só comuta para o outro SRI se ele estiver funcionando. Naquele instante o SRI de reserva já havia deixado de funcionar.
custo: 0,5d

## R-04-1c (responde P-04-1, 3o componente)
quem_respondeu: equipe do software de voo do OBC
resposta: O software do OBC foi qualificado, e o tratamento dos dados do SRI foi especificado a partir do que o equipamento deveria enviar.
custo: 0,5d

## R-04-1d (responde P-04-1, 4o componente)
quem_respondeu: equipe do SRI e equipe do OBC
resposta: Não sei.
custo: 0,5d

## R-04-2a (responde P-04-2, 1o componente)
quem_respondeu: equipe de telemetria (registros do barramento)
resposta: O SRI de reserva deixa de enviar dados válidos a cerca de H0+36,7 s; cerca de 0,05 s depois o SRI ativo também.
custo: 3d

## R-04-2b (responde P-04-2, 2o componente)
quem_respondeu: equipe de telemetria (registros do barramento)
resposta: No barramento, a última mensagem válida do SRI de reserva ocorre no ciclo de dados de 72 ms que precede a falha do SRI ativo. O SRI ativo passa, a partir daí, a enviar um padrão de bits que não é um dado de atitude (padrão de diagnóstico do computador do SRI).
custo: 3d

## R-04-2c (responde P-04-2, 3o componente)
quem_respondeu: equipe de telemetria
resposta: Em seguida à falha dos dois SRI, os bocais dos boosters vão à deflexão extrema e, pouco depois, o do Vulcain. Não há dado de instante mais preciso.
custo: 0,5d

## R-04-2d (responde P-04-2, 4o componente)
quem_respondeu: equipe de telemetria
resposta: Cerca de H0+36,7 s (39,7 s depois do início do modo de voo do SRI), como na simulação já informada.
custo: 0,5d

## R-04-3a (responde P-04-3, 1o componente)
quem_respondeu: equipe de simulação de sistema
resposta: A exceção do SRI ocorre a cerca de H0+36,7 s, quando BH cruza 32.767, no mesmo ponto do código dos SRI recolhidos. Não há dado disponível sobre o comportamento do OBC e dos bocais em malha fechada nessa simulação.
custo: 2d

## R-04-3b (responde P-04-3, 2o componente)
quem_respondeu: equipe de simulação de sistema
resposta: Não há dado disponível.
custo: 2d

## R-04-3c (responde P-04-3, 3o componente)
quem_respondeu: equipe de simulação de sistema
resposta: Não há exceção nos 50 s de alinhamento. BH fica entre 25% e 40% do limite ao fim da janela.
custo: 0,5d

## R-04-3d (responde P-04-3, 4o componente)
quem_respondeu: equipe de simulação de sistema
resposta: Não há dado disponível.
custo: 2d

## R-04-4a (responde P-04-4, 1o componente)
quem_respondeu: direção do programa
resposta: Não há dado disponível.
custo: 10d

## R-04-4b (responde P-04-4, 2o componente)
quem_respondeu: direção do programa
resposta: Não há dado disponível.
custo: 0,5d
FIM-RESPOSTAS
