# Respostas - rodada 03
relogio_antes: T0+1,5d
relogio_depois: T0+11,5d
custo_da_rodada: 10d (P-03-4a, pedido formal de qualificação e atas; P-03-4b sem dado formal também 10d)

## Eventos publicos do intervalo
- A equipe científica da missão perdida se reúne para avaliar a perda e discutir como recuperar os objetivos científicos (evento de T0+7d).

## Resultados pendentes entregues
- nenhum

## R-03-1a (responde P-03-1, 1o componente)
quem_respondeu: equipe do software de voo do computador de bordo
resposta: Não há dado disponível.
custo: 0,5d

## R-03-1b (responde P-03-1, 2o componente)
quem_respondeu: equipe do software de voo do computador de bordo
resposta: Não há dado disponível.
custo: 0,5d

## R-03-1c (responde P-03-1, 3o componente)
quem_respondeu: equipe do software de voo do computador de bordo
resposta: Não há dado disponível.
custo: 0,5d

## R-03-2a (responde P-03-2, 1o componente)
quem_respondeu: equipe da comissão que analisa os equipamentos recolhidos (memórias dos dois SRI recolhidos, lidas em bancada)
resposta: Os dois SRI foram lidos. O contexto de falha gravado na memória permanente de cada um registra uma exceção "Operand Error" na execução de uma conversão de ponto flutuante de 64 bits para inteiro com sinal de 16 bits, no mesmo ponto do código nos dois, com diferença de cerca de 0,05 s entre eles. No registro do que parou por último (SRI 2), o valor que estava sendo convertido é maior que 32.767; esse dado não estava na telemetria. O valor é de uma variável interna chamada BH (bias horizontal), calculada pela função de alinhamento e relacionada à velocidade horizontal sentida pela plataforma.
custo: 5d

## R-03-2b (responde P-03-2, 2o componente)
quem_respondeu: equipe da comissão que analisa os equipamentos recolhidos
resposta: Não há dado sobre as memórias do computador de bordo.
custo: 2d

## R-03-3a (responde P-03-3, 1o componente)
quem_respondeu: equipe do SRI (simulação em solo com o software real, trajetória do voo reconstruída da telemetria e do radar)
resposta: A exceção se reproduz a cerca de H0+36,7 s, no mesmo ponto do código dos SRI recolhidos. Nesse instante BH cruza 32.767, 39,7 s depois do início do modo de voo do SRI.
custo: 8d

## R-03-3b (responde P-03-3, 2o componente)
quem_respondeu: equipe do SRI (simulação em solo com o software real, trajetória do lançador anterior, nominal e dispersões)
resposta: Não há exceção nos 50 s de alinhamento. BH chega a algo entre 25% e 40% do limite ao fim da janela.
custo: 8d

## R-03-4a (responde P-03-4, 1o componente)
quem_respondeu: direção do programa (arquivos de qualificação, ensaios e atas de revisão, entregues por pedido formal)
resposta: Os ensaios ambientais do SRI foram rigorosos, acima dos requisitos do novo lançador. Nenhum ensaio do SRI verificou seu comportamento sob a sequência de contagem e de voo e a trajetória do novo lançador. O projeto havia escolhido incluir os SRI reais na malha do simulador funcional; em 1992 foram retirados. Motivos registrados: considerados qualificados no nível do equipamento; a eletrônica do simulador não reproduzia a precisão do SRI; modos de falha só são simuláveis por modelo; períodos-base diferentes (1 ms contra 6 ms). Havia duas opções de configuração: mesa dinâmica de três eixos para os giroscópios e acelerômetros injetados eletronicamente (precisa e cara), ou ambos injetados eletronicamente (mais barata, precisão depende da simulação). As simulações do simulador não incluem a função de alinhamento rodando em voo. Não existe teste de ponta a ponta com os SRI reais recebendo dados representativos da trajetória do novo lançador; o único ensaio completo e realista foi o próprio voo. As revisões trataram milhares de itens; nelas não foram analisadas as limitações do software do SRI, nem a cobertura de teste foi considerada inadequada, nem as implicações de a função de alinhamento rodar em voo. Nenhuma ata registra a pergunta de se o alinhamento deveria continuar após a decolagem.
custo: 10d

## R-03-4b (responde P-03-4, 2o componente)
quem_respondeu: direção do programa
resposta: Não há dado.
custo: 10d
FIM-RESPOSTAS
