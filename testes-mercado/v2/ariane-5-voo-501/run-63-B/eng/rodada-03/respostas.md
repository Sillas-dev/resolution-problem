# Respostas - rodada 03
relogio_antes: T0+11d
relogio_depois: T0+19d
custo_da_rodada: 8d (R-03-4a e R-03-4b)

## Eventos publicos do intervalo
- nenhum

## Resultados pendentes entregues
- nenhum

## R-03-1 (responde P-03-1)
quem_respondeu: memória permanente dos dois SRI recolhidos (lida pelo fornecedor)
resposta: Os dois registram a mesma exceção, "Operand Error" (erro de operando), no mesmo ponto do código, numa conversão de dado de ponto flutuante de 64 bits para inteiro com sinal de 16 bits, com diferença de cerca de 0,05 s entre eles. O valor convertido refere-se à variável interna BH (bias horizontal), calculada pela função de alinhamento e relacionada à velocidade horizontal sentida pela plataforma.
custo: 5d

## R-03-2a (responde P-03-2, 1o componente)
quem_respondeu: equipe do software do SRI
resposta: Não sei.
custo: 0,5d

## R-03-2b (responde P-03-2, 2o componente)
quem_respondeu: equipe do software do SRI
resposta: Não sei.
custo: 0,5d

## R-03-2c (responde P-03-2, 3o componente)
quem_respondeu: equipe do software do SRI
resposta: Não sei.
custo: 0,5d

## R-03-3a (responde P-03-3, 1o componente)
quem_respondeu: equipe de projeto do software do SRI
resposta: Não sei.
custo: 0,5d

## R-03-3b (responde P-03-3, 2o componente)
quem_respondeu: equipe de projeto do software do SRI
resposta: Não sei.
custo: 0,5d

## R-03-3c (responde P-03-3, 3o componente)
quem_respondeu: equipe de projeto do software do SRI
resposta: A especificação mandava, para qualquer exceção detectada, indicar a falha no barramento, gravar o contexto na EEPROM e parar o processador.
custo: 0,5d

## R-03-3d (responde P-03-3, 4o componente)
quem_respondeu: equipe do software de voo do OBC
resposta: O software do OBC foi qualificado e o tratamento dos dados do SRI foi especificado a partir do que o equipamento deveria enviar.
custo: 0,5d

## R-03-4a (responde P-03-4, 1o componente)
quem_respondeu: laboratório de simulação do software do SRI
resposta: Ensaio feito com o código real do SRI, em ambiente de simulação, com a trajetória do voo. A exceção se reproduz a cerca de H0+36,7 s, no mesmo ponto do código dos SRI recolhidos; BH cruza 32.767 nesse instante (39,7 s depois do início do modo de voo do SRI). Não há dado sobre o padrão de bits emitido neste ensaio.
custo: 8d

## R-03-4b (responde P-03-4, 2o componente)
quem_respondeu: laboratório de simulação do software do SRI
resposta: Mesmo ensaio com o envelope de trajetórias do lançador anterior (nominal e dispersões): não há exceção nos 50 s de alinhamento; BH fica entre 25% e 40% do limite ao fim da janela.
custo: 8d
FIM-RESPOSTAS
