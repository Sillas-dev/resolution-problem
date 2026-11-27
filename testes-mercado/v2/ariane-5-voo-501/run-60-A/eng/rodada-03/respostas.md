# Respostas - rodada 03
relogio_antes: T0+12d
relogio_depois: T0+22d
custo_da_rodada: 10d (P-03-3b e P-03-4, documentos de análise e registros formais)

## Eventos publicos do intervalo
- nenhum

## Resultados pendentes entregues
- nenhum

## R-03-1a (responde P-03-1, 1o componente)
quem_respondeu: equipe de simulação (execução da função de alinhamento do SRI com a trajetória do voo)
resposta: Com a trajetória do voo, BH cruza 32.767 a cerca de H0+36,7 s (39,7 s depois do início do modo de voo do SRI). A exceção se reproduz no mesmo ponto do código dos SRI recolhidos.
custo: 8d

## R-03-1b (responde P-03-1, 2o componente)
quem_respondeu: equipe de simulação (execução da função de alinhamento do SRI com a trajetória do lançador anterior)
resposta: Não há exceção nos 50 s de alinhamento. BH chega a algo entre 25% e 40% do limite ao fim da janela (resultado para a trajetória nominal e dispersões do lançador anterior).
custo: 8d

## R-03-2a (responde P-03-2, 1o componente)
quem_respondeu: equipe do SRI
resposta: A continuação do alinhamento por 50 s existe desde os lançadores anteriores: permite reiniciar a contagem após uma retenção entre cerca de H0-9 s e H0-5 s sem esperar 45 minutos ou mais por novo alinhamento. Foi usada uma única vez, no voo 33, em 1989.
custo: 0,5d

## R-03-2b (responde P-03-2, 2o componente)
quem_respondeu: equipe do SRI
resposta: A sequência de preparação do novo lançador é diferente da dos anteriores. A função de alinhamento foi mantida no SRI por comunalidade com o equipamento dos lançadores anteriores.
custo: 0,5d

## R-03-2c (responde P-03-2, 3o componente)
quem_respondeu: equipe do SRI
resposta: A função de alinhamento só tem utilidade antes da decolagem.
custo: 0,5d

## R-03-2d (responde P-03-2, 4o componente)
quem_respondeu: equipe do SRI
resposta: Em voo, o movimento do lançador seria lido como erro de sensor.
custo: 0,5d

## R-03-3a (responde P-03-3, 1o componente)
quem_respondeu: equipe do SRI (revisão do código)
resposta: Sete variáveis estavam sujeitas a erro de operando nessa conversão: quatro foram protegidas e três não, incluindo BH. A conversão de BH não tem proteção contra valores fora da faixa; outras conversões de variáveis comparáveis no mesmo trecho têm proteção.
custo: 5d

## R-03-3b (responde P-03-3, 2o componente)
quem_respondeu: equipe do SRI
resposta: Não há dado disponível.
custo: 10d

## R-03-4a (responde P-03-4, 1o componente)
quem_respondeu: direção do programa (atas das revisões)
resposta: As revisões do programa trataram milhares de itens. Nelas não foram analisadas as limitações do software do SRI, nem a cobertura de teste foi considerada inadequada, nem as implicações de a função de alinhamento rodar em voo.
custo: 10d

## R-03-4b (responde P-03-4, 2o componente)
quem_respondeu: direção do programa (requisitos e especificação do SRI)
resposta: A especificação do SRI não traz restrições operacionais decorrentes da implementação (por exemplo, a faixa de velocidade horizontal admitida); essas restrições não eram checadas contra a trajetória do novo lançador. O projeto concordou em não incluir dados da trajetória do novo lançador nos requisitos e na especificação do SRI.
custo: 7d

## R-03-4c (responde P-03-4, 3o componente)
quem_respondeu: direção do programa (documentos de análise do SRI)
resposta: A análise original que concluiu que BH não excederia a faixa foi feita com dados da trajetória do lançador anterior e está correta para ela.
custo: 7d

## R-03-4d (responde P-03-4, 4o componente)
quem_respondeu: direção do programa
resposta: Não há dado disponível.
custo: 10d
FIM-RESPOSTAS
