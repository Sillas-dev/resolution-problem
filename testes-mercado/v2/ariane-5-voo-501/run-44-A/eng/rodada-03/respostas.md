# Respostas - rodada 03
relogio_antes: T0+13d
relogio_depois: T0+18d
custo_da_rodada: 5d (P-03-1)

## Eventos publicos do intervalo
- nenhum

## Resultados pendentes entregues
- nenhum

## R-03-1a (responde P-03-1, 1o componente)
quem_respondeu: fornecedor do SRI (leitura das memorias dos equipamentos recolhidos)
resposta: Os dois equipamentos registram, na memoria permanente, uma excecao do tipo erro de operando na execucao de uma conversao de dado de ponto flutuante de 64 bits para inteiro com sinal de 16 bits, no mesmo ponto do codigo nos dois.
custo: 5d

## R-03-1b (responde P-03-1, 2o componente)
quem_respondeu: fornecedor do SRI (leitura das memorias dos equipamentos recolhidos)
resposta: No contexto de falha do equipamento que parou por ultimo (o ativo), o valor que estava sendo convertido e maior que 32.767. Refere-se a variavel interna BH (bias horizontal), calculada pela funcao de alinhamento e relacionada a velocidade horizontal sentida pela plataforma.
custo: 5d

## R-03-1c (responde P-03-1, 3o componente)
quem_respondeu: fornecedor do SRI (leitura das memorias dos equipamentos recolhidos)
resposta: Sim: os dois registram a mesma excecao no mesmo ponto do codigo, com diferenca de cerca de 0,05 s entre eles.
custo: 5d

## R-03-2a (responde P-03-2, 1o componente)
quem_respondeu: equipe do software de voo do computador de bordo
resposta: Nao sei.
custo: 0,5d

## R-03-2b (responde P-03-2, 2o componente)
quem_respondeu: equipe do software de voo do computador de bordo
resposta: Nao sei.
custo: 0,5d

## R-03-3a (responde P-03-3, 1o componente)
quem_respondeu: fornecedor do SRI
resposta: A funcao de alinhamento so tem utilidade antes da decolagem; em voo, o movimento do lancador seria lido como erro de sensor.
custo: 0,5d

## R-03-3b (responde P-03-3, 2o componente)
quem_respondeu: fornecedor do SRI
resposta: Sim. O modo de voo do SRI inicia em H0-3 s e a funcao de alinhamento continua rodando por 50 s depois disso, ou seja, ate cerca de 40 s apos a decolagem.
custo: 0,5d

## R-03-3c (responde P-03-3, 3o componente)
quem_respondeu: fornecedor do SRI
resposta: A continuacao do alinhamento por 50 s existe desde os lancadores anteriores: permite reiniciar a contagem apos uma retencao entre cerca de H0-9 s e H0-5 s sem esperar 45 minutos ou mais por novo alinhamento. Foi usada uma unica vez, no voo 33, em 1989. No novo lancador a sequencia de preparacao e diferente; a funcao foi mantida no SRI por comunalidade com o equipamento dos lancadores anteriores.
custo: 0,5d

## R-03-4a (responde P-03-4, 1o componente)
quem_respondeu: gestao do programa
resposta: Nao ha dado disponivel.
custo: 0,5d

## R-03-4b (responde P-03-4, 2o componente)
quem_respondeu: gestao do programa
resposta: Nao ha dado disponivel.
custo: 0,5d
FIM-RESPOSTAS
