# Respostas - rodada 05
relogio_antes: T0+17d
relogio_depois: T0+27d
custo_da_rodada: 10d (P-05-2a, P-05-2b, P-05-2c, P-05-3a, P-05-3b, P-05-3c)

## Eventos publicos do intervalo
- nenhum

## Resultados pendentes entregues
- nenhum

## R-05-1a (responde P-05-1, 1o componente)
quem_respondeu: gestão do programa
resposta: Não sei.
custo: 0,5d

## R-05-1b (responde P-05-1, 2o componente)
quem_respondeu: gestão do programa
resposta: Não sei.
custo: 0,5d

## R-05-1c (responde P-05-1, 3o componente)
quem_respondeu: gestão do programa
resposta: Não sei.
custo: 0,5d

## R-05-2a (responde P-05-2, 1o componente)
quem_respondeu: atas de revisão do programa
resposta: As revisões trataram milhares de itens. Nelas não foram analisadas as limitações do software do SRI, nem a cobertura de teste foi considerada inadequada, nem as implicações de a função de alinhamento rodar em voo.
custo: 10d

## R-05-2b (responde P-05-2, 2o componente)
quem_respondeu: atas de revisão do programa
resposta: As revisões tiveram pouca participação de especialistas externos ao programa.
custo: 10d

## R-05-2c (responde P-05-2, 3o componente)
quem_respondeu: ninguem
resposta: Não há dado disponível.
custo: 10d

## R-05-3a (responde P-05-3, 1o componente)
quem_respondeu: ninguem
resposta: Não há dado disponível.
custo: 10d

## R-05-3b (responde P-05-3, 2o componente)
quem_respondeu: ninguem
resposta: Não há dado disponível.
custo: 10d

## R-05-3c (responde P-05-3, 3o componente)
quem_respondeu: ninguem
resposta: Não há dado disponível.
custo: 10d

## R-05-4a (responde P-05-4, 1o componente)
quem_respondeu: equipe do SRI (análise do código-fonte)
resposta: A conversão de BH, de ponto flutuante de 64 bits para inteiro de 16 bits com sinal, não tem proteção contra valores fora da faixa; outras conversões de variáveis comparáveis no mesmo trecho têm. Sete variáveis estavam sujeitas a erro de operando nessa conversão: quatro foram protegidas e três não, incluindo BH.
custo: 5d

## R-05-4b (responde P-05-4, 2o componente)
quem_respondeu: equipe do SRI (execução do software real em bancada)
resposta: Para BH, com a trajetória do voo, o valor cruza 32.767 a cerca de H0+36,7 s (39,7 s depois do início do modo de voo do SRI). Para as outras duas variáveis sem proteção, não há dado de análise.
custo: 8d
FIM-RESPOSTAS
