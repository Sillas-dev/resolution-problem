# Respostas - rodada 05
relogio_antes: T0+16,5d
relogio_depois: T0+24,5d
custo_da_rodada: 8d (P-05-2b e P-05-2c, simulação do software do SRI com trajetória)

## Eventos publicos do intervalo
- nenhum

## Resultados pendentes entregues
- nenhum

## R-05-1a (responde P-05-1, 1o componente)
quem_respondeu: direção do programa (documentos de análise do SRI, entregues por pedido formal)
resposta: A análise original, que concluiu que BH não excederia a faixa, foi feita com dados da trajetória do lançador anterior e está correta para ela.
custo: 7d

## R-05-1b (responde P-05-1, 2o componente)
quem_respondeu: direção do programa (documentos de análise do SRI, entregues por pedido formal)
resposta: A razão para não proteger BH foi considerá-la limitada fisicamente ou com margem de segurança grande. Essa justificativa não consta no código-fonte; está nos documentos de análise, em passagem pouco visível, e a limitação de faixa de 16 bits não aparece no código.
custo: 7d

## R-05-1c (responde P-05-1, 3o componente)
quem_respondeu: direção do programa (documentos do programa, entregues por pedido formal)
resposta: Não foram usados dados de trajetória do novo lançador para checar a decisão.
custo: 7d

## R-05-2a (responde P-05-2, 1o componente)
quem_respondeu: equipe independente de análise de software (código do SRI que voou)
resposta: Sete variáveis do código estavam sujeitas a erro de operando nessa conversão: quatro foram protegidas e três não, incluindo BH. A conversão de BH de 64 bits para inteiro de 16 bits com sinal não tem proteção contra valores fora da faixa; outras conversões de variáveis comparáveis no mesmo trecho têm proteção. BH é calculada pela função de alinhamento, como indicador da precisão do alinhamento ao longo do tempo, e se relaciona à velocidade horizontal sentida pela plataforma. Não há dado de cobertura (percentual do código analisado, número de execuções).
custo: 5d

## R-05-2b (responde P-05-2, 2o componente)
quem_respondeu: equipe independente de análise de software (simulação em solo com o software real do SRI e a trajetória real do voo)
resposta: Para BH, a trajetória do voo faz o valor cruzar 32.767 a cerca de H0+36,7 s (39,7 s depois do início do modo de voo do SRI), ou seja, ultrapassa o limite de 16 bits. Não há dado para as dispersões dessa trajetória nem para a faixa das outras duas variáveis não protegidas.
custo: 8d

## R-05-2c (responde P-05-2, 3o componente)
quem_respondeu: equipe independente de análise de software (simulação em solo com o software real do SRI e a trajetória do lançador anterior, nominal e dispersões)
resposta: Não há exceção nos 50 s de alinhamento. BH chega a algo entre 25% e 40% do limite ao fim da janela.
custo: 8d

## R-05-3a (responde P-05-3, 1o componente)
quem_respondeu: equipe do software de voo do computador de bordo
resposta: O engenheiro de software de voo afirma que o software do computador de bordo foi qualificado e que o tratamento dos dados do SRI foi especificado a partir do que o equipamento deveria enviar.
custo: 0,5d

## R-05-3b (responde P-05-3, 2o componente)
quem_respondeu: equipe do software de voo do computador de bordo
resposta: O computador de bordo só comuta para o outro SRI se ele estiver funcionando. Naquele instante o SRI 1 já havia deixado de funcionar.
custo: 0,5d

## R-05-3c (responde P-05-3, 3o componente)
quem_respondeu: equipe do software de voo do computador de bordo
resposta: O computador de bordo continua a usar as mensagens do SRI 2 nos cálculos de comando, incluindo o padrão de diagnóstico, como se fosse dado de voo.
custo: 0,5d

## R-05-3d (responde P-05-3, 4o componente)
quem_respondeu: equipe do software de voo do computador de bordo
resposta: Não há dado disponível.
custo: 0,5d
FIM-RESPOSTAS
