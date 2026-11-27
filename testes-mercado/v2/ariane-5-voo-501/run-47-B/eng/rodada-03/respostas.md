# Respostas - rodada 03
relogio_antes: T0+12d
relogio_depois: T0+17d
custo_da_rodada: 5d (P-03-1, P-03-2a e P-03-4a: leitura da memoria, inspecao do codigo, analise do OBC)

## Eventos publicos do intervalo
- nenhum

## Resultados pendentes entregues
- nenhum

## R-03-1a (responde P-03-1, 1o componente)
quem_respondeu: equipe de análise dos equipamentos recolhidos (memória dos SRI)
resposta: O contexto de falha gravado na EEPROM de cada SRI registra uma exceção do tipo "Operand Error" (erro de operando), na execução de uma conversão de dado de ponto flutuante de 64 bits para inteiro com sinal de 16 bits, no mesmo ponto do código nos dois equipamentos.
custo: 5d

## R-03-1b (responde P-03-1, 2o componente)
quem_respondeu: equipe de análise dos equipamentos recolhidos (memória dos SRI)
resposta: O valor convertido refere-se a uma variável interna chamada BH (bias horizontal), calculada pela função de alinhamento e relacionada à velocidade horizontal sentida pela plataforma.
custo: 5d

## R-03-1c (responde P-03-1, 3o componente)
quem_respondeu: equipe de análise dos equipamentos recolhidos (memória do SRI 2)
resposta: O valor que estava sendo convertido, registrado no contexto de falha do SRI que parou por último, é maior que 32.767 (limite do inteiro de 16 bits com sinal). O dado não estava na telemetria.
custo: 5d

## R-03-2a (responde P-03-2, 1o componente)
quem_respondeu: equipe do SRI (código e análise de proteção)
resposta: Sete variáveis do código estavam sujeitas a erro de operando nessa conversão: quatro foram protegidas e três não, incluindo BH.
custo: 5d

## R-03-2b (responde P-03-2, 2o componente)
quem_respondeu: equipe do SRI
resposta: Não sei. Não há dado disponível.
custo: 0,5d

## R-03-3a (responde P-03-3, 1o componente)
quem_respondeu: equipe do SRI
resposta: A função de alinhamento. O modo de voo do SRI inicia em H0-3 s e a função continua rodando por 50 s depois disso, ou seja, até cerca de 40 s após a decolagem.
custo: 0,5d

## R-03-3b (responde P-03-3, 2o componente)
quem_respondeu: equipe do SRI
resposta: A função de alinhamento só tem utilidade antes da decolagem; em voo, o movimento do lançador seria lido como erro de sensor.
custo: 0,5d

## R-03-4a (responde P-03-4, 1o componente)
quem_respondeu: equipe do software de voo do OBC
resposta: O OBC continua a usar as mensagens do SRI 2 nos cálculos de comando, incluindo o padrão de diagnóstico, como se fosse dado de voo.
custo: 5d

## R-03-4b (responde P-03-4, 2o componente)
quem_respondeu: equipe do software de voo do OBC
resposta: Não há dado disponível.
custo: 2d
FIM-RESPOSTAS
