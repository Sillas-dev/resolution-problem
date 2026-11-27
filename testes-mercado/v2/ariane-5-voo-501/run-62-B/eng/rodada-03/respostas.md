# Respostas - rodada 03
relogio_antes: T0+4d
relogio_depois: T0+9d
custo_da_rodada: 5d (P-03-1)

## Eventos publicos do intervalo
- Em T0+7d, a equipe científica da missão perdida se reúne para avaliar a perda e discutir como recuperar os objetivos científicos.

## Resultados pendentes entregues
- de P-01-4b: Não existe teste de ponta a ponta com os SRI reais recebendo dados de acelerômetros e giroscópios representativos da trajetória do novo lançador. O único ensaio completo e realista foi o próprio voo.

## R-03-1 (responde P-03-1)
quem_respondeu: equipe do SRI (leitura do contexto de falha gravado na memória permanente)
resposta: Cada unidade registra uma exceção do tipo "Operand Error" na conversão de um dado de ponto flutuante de 64 bits para inteiro com sinal de 16 bits, no mesmo ponto do código nas duas, com diferença de cerca de 0,05 s entre elas. A grandeza é a variável interna BH (bias horizontal), calculada pela função de alinhamento e relacionada à velocidade horizontal sentida pela plataforma. No SRI que parou por último, o valor que estava sendo convertido é maior que 32.767 (limite do inteiro de 16 bits com sinal).
custo: 5d

## R-03-2a (responde P-03-2, 1o componente)
quem_respondeu: ninguem
resposta: Não sei.
custo: 0,5d

## R-03-2b (responde P-03-2, 2o componente)
quem_respondeu: ninguem
resposta: Não sei.
custo: 0,5d

## R-03-3a (responde P-03-3, 1o componente)
quem_respondeu: equipe do SRI
resposta: Era a função de alinhamento, que calcula a variável BH, indicador da precisão do alinhamento ao longo do tempo, relacionada à velocidade horizontal sentida pela plataforma.
custo: 0,5d

## R-03-3b (responde P-03-3, 2o componente)
quem_respondeu: equipe do SRI
resposta: O modo de voo do SRI inicia em H0-3 s e a função de alinhamento continua rodando por 50 s depois disso, ou seja, até cerca de 40 s após a decolagem. Ela só tem utilidade antes da decolagem; em voo, o movimento do lançador seria lido como erro de sensor. A continuação existe desde os lançadores anteriores, para reiniciar a contagem após uma retenção entre cerca de H0-9 s e H0-5 s sem esperar 45 minutos ou mais por novo alinhamento; foi usada uma única vez, no voo 33. A sequência de preparação do novo lançador é diferente da dos anteriores; a função foi mantida por comunalidade com o equipamento dos lançadores anteriores.
custo: 0,5d

## R-03-4a (responde P-03-4, 1o componente)
quem_respondeu: engenheiro de software de voo do OBC
resposta: O software do OBC foi qualificado e o tratamento dos dados do SRI foi especificado a partir do que o equipamento deveria enviar.
custo: 0,5d

## R-03-4b (responde P-03-4, 2o componente)
quem_respondeu: engenheiro de software de voo do OBC
resposta: Não sei.
custo: 0,5d
FIM-RESPOSTAS
