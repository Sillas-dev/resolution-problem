# Respostas - rodada 04
relogio_antes: T0+19d
relogio_depois: T0+29d
custo_da_rodada: 10d (R-04-1c)

## Eventos publicos do intervalo
- nenhum

## Resultados pendentes entregues
- nenhum

## R-04-1a (responde P-04-1, 1o componente)
quem_respondeu: documentos de análise do SRI
resposta: Sete variáveis do código estavam sujeitas a erro de operando nessa conversão: quatro foram protegidas e três não, incluindo BH.
custo: 5d

## R-04-1b (responde P-04-1, 2o componente)
quem_respondeu: documentos de análise do SRI
resposta: A razão para não proteger BH foi considerá-la limitada fisicamente ou com margem de segurança grande. Essa justificativa não consta no código-fonte; está em documentos de análise, em passagem pouco visível, e a limitação de faixa de 16 bits não aparece no código.
custo: 7d

## R-04-1c (responde P-04-1, 3o componente)
quem_respondeu: atas de revisão do programa
resposta: As revisões do programa trataram milhares de itens. Nelas não foram analisadas as limitações do software do SRI, nem a cobertura de teste foi considerada inadequada, nem as implicações de a função de alinhamento rodar em voo.
custo: 10d

## R-04-2a (responde P-04-2, 1o componente)
quem_respondeu: equipe do SRI
resposta: O modo de voo do SRI inicia em H0-3 s e a função de alinhamento continua rodando por 50 s depois disso, ou seja, até cerca de 40 s após a decolagem. Essa continuação existe desde os lançadores anteriores: permite reiniciar a contagem após uma retenção entre cerca de H0-9 s e H0-5 s sem esperar 45 minutos ou mais por novo alinhamento. Foi usada uma única vez, no voo 33.
custo: 0,5d

## R-04-2b (responde P-04-2, 2o componente)
quem_respondeu: equipe do SRI
resposta: A função de alinhamento só tem utilidade antes da decolagem; em voo, o movimento do lançador seria lido como erro de sensor. A sequência de preparação do novo lançador é diferente da dos anteriores; a função foi mantida no SRI por comunalidade com o equipamento dos lançadores anteriores.
custo: 0,5d

## R-04-2c (responde P-04-2, 3o componente)
quem_respondeu: equipe de operações de lançamento
resposta: Não é minha área.
custo: 0,5d

## R-04-3a (responde P-04-3, 1o componente)
quem_respondeu: gerência técnica do projeto
resposta: Não sei.
custo: 0,5d

## R-04-3b (responde P-04-3, 2o componente)
quem_respondeu: equipe de revisão de projeto
resposta: Não sei.
custo: 0,5d

## R-04-3c (responde P-04-3, 3o componente)
quem_respondeu: gerência técnica do projeto
resposta: Não sei.
custo: 0,5d

## R-04-4 (responde P-04-4)
quem_respondeu: laboratório de simulação do software de voo do OBC
resposta: Ensaio feito em simulação do OBC com o software de voo. O OBC usa as mensagens do SRI 2, incluindo o padrão de diagnóstico, nos cálculos de comando como se fosse dado de voo; os comandos de deflexão dos bocais são consistentes com o valor de atitude recebido do SRI 2 nos ciclos finais, e não com a atitude real. Não há dado sobre o ângulo de ataque resultante nesta simulação.
custo: 2d
FIM-RESPOSTAS
