# Respostas - rodada 02
relogio_antes: T0+2d
relogio_depois: T0+12d
custo_da_rodada: 10d (P-02-4a, revisao do dossie de qualificacao)

## Eventos publicos do intervalo
- A equipe científica da missão perdida se reúne para avaliar a perda e discutir como recuperar os objetivos científicos (T0+7d).

## Resultados pendentes entregues
- nenhum

## R-02-1a (responde P-02-1, 1o componente)
quem_respondeu: equipe de telemetria (CNES)
resposta: A cerca de H0+36,7 s o SRI 1 deixa de enviar dados válidos; cerca de 0,05 s depois o SRI 2 também.
custo: 3d

## R-02-1b (responde P-02-1, 2o componente)
quem_respondeu: equipe de telemetria (CNES)
resposta: Não há dado disponível.
custo: 2d

## R-02-1c (responde P-02-1, 3o componente)
quem_respondeu: equipe de telemetria (CNES)
resposta: No barramento, a última mensagem válida do SRI 1 ocorre no ciclo de dados de 72 ms que precede a falha do SRI 2. A partir daí o SRI 2 envia um padrão de bits que não é dado de atitude (padrão de diagnóstico do computador do SRI).
custo: 3d

## R-02-2a (responde P-02-2, 1o componente)
quem_respondeu: equipe do SRI
resposta: A exceção é tratada como a especificação do SRI prevê: falha indicada no barramento, contexto gravado na EEPROM e processador do SRI desligado.
custo: 0,5d

## R-02-2b (responde P-02-2, 2o componente)
quem_respondeu: equipe do SRI
resposta: O software foi implementado conforme a especificação, que mandava, para qualquer exceção detectada, indicar a falha no barramento, gravar o contexto na EEPROM e parar o processador.
custo: 0,5d

## R-02-3a (responde P-02-3, 1o componente)
quem_respondeu: equipe de trajetória
resposta: A velocidade horizontal do novo lançador é muito maior que a do anterior: o acúmulo de velocidade horizontal é da ordem de 5 vezes mais rápido.
custo: 0,5d

## R-02-3b (responde P-02-3, 2o componente)
quem_respondeu: equipe de trajetória
resposta: Não sei; não é minha área.
custo: 0,5d

## R-02-4a (responde P-02-4, 1o componente)
quem_respondeu: equipe de qualificação (dossiê de qualificação)
resposta: Nenhum ensaio do SRI verificou o seu comportamento sob a sequência de contagem e de voo e a trajetória do novo lançador.
custo: 10d

## R-02-4b (responde P-02-4, 2o componente)
quem_respondeu: equipe de qualificação
resposta: Não sei; não é minha área.
custo: 0,5d

## R-02-4c (responde P-02-4, 3o componente)
quem_respondeu: equipe de qualificação
resposta: O SRI e seu software foram herdados do lançador anterior, de projeto com cerca de dez anos, que acumula dezenas de voos sem falha desse tipo.
custo: 0,5d
FIM-RESPOSTAS
