# Respostas - rodada 02
relogio_antes: T0+3d
relogio_depois: T0+13d
custo_da_rodada: 10d (R-02-3d)

## Eventos publicos do intervalo
- A equipe científica da missão perdida se reúne para avaliar a perda e discutir como recuperar os objetivos científicos.

## Resultados pendentes entregues
- nenhum

## R-02-1 (responde P-02-1)
quem_respondeu: fornecedor do SRI, com a equipe que examina os equipamentos recolhidos
resposta: Os dois equipamentos foram recolhidos (reserva e ativo). Leitura feita por cópia da memória permanente, sem alterar o original. Em cada um, o contexto de falha registra uma exceção de erro de operando na conversão de um dado de ponto flutuante de 64 bits para inteiro com sinal de 16 bits, no mesmo ponto do código nos dois, com diferença de cerca de 0,05 s entre eles. No que parou por último, o valor que estava sendo convertido é maior que 32.767 e não estava na telemetria; refere-se à variável interna BH (bias horizontal), calculada pela função de alinhamento e ligada à velocidade horizontal sentida pela plataforma.
custo: 5d

## R-02-2a (responde P-02-2, 1o componente)
quem_respondeu: equipe de telemetria (CNES, Toulouse)
resposta: Não há dado disponível.
custo: 0,5d

## R-02-2b (responde P-02-2, 2o componente)
quem_respondeu: equipe de telemetria (CNES, Toulouse)
resposta: Os dados do SRI ativo coincidem com a trajetória medida por radar até H0+36 s.
custo: 0,5d

## R-02-2c (responde P-02-2, 3o componente)
quem_respondeu: equipe de telemetria (CNES, Toulouse)
resposta: Não há dado disponível.
custo: 0,5d

## R-02-3a (responde P-02-3, item a)
quem_respondeu: especificação do SRI e documentos de análise, via fornecedor do SRI
resposta: A especificação do SRI não traz restrições operacionais decorrentes da implementação (por exemplo, a faixa de velocidade horizontal admitida). A razão para não proteger BH foi considerá-la limitada fisicamente ou com margem de segurança grande; essa justificativa não consta no código-fonte, está em documentos de análise, em passagem pouco visível, e a limitação de faixa de 16 bits não aparece no código. A análise original, que concluiu que BH não excederia a faixa, foi feita com dados da trajetória do lançador anterior e está correta para ela.
custo: 7d

## R-02-3b (responde P-02-3, item b)
quem_respondeu: gestão do programa
resposta: Não há dado disponível.
custo: 10d

## R-02-3c (responde P-02-3, item c)
quem_respondeu: especificação do SRI e documentos de análise
resposta: Essas restrições não eram checadas contra a trajetória do novo lançador.
custo: 7d

## R-02-3d (responde P-02-3, item d)
quem_respondeu: dossiê de qualificação e atas de revisão do programa
resposta: Ensaios ambientais do SRI foram rigorosos, acima dos requisitos do novo lançador. Nenhum ensaio do SRI verificou o seu comportamento sob a sequência de contagem e de voo e a trajetória do novo lançador. Não existe teste de ponta a ponta com os SRI reais recebendo dados de acelerômetros e giroscópios representativos da trajetória do novo lançador; o único ensaio completo e realista foi o próprio voo. O projeto havia escolhido incluir os SRI reais na malha do simulador funcional e depois os retirou; motivos registrados: considerados qualificados no nível do equipamento, a eletrônica do simulador não reproduzia a precisão do SRI, modos de falha só são simuláveis por modelo, períodos-base diferentes (1 ms contra 6 ms). Havia duas opções de configuração: mesa dinâmica de três eixos com giroscópios e acelerômetros injetados eletronicamente (precisa e cara), ou ambos injetados eletronicamente (mais barata, precisão depende da simulação). As simulações do simulador não incluem a função de alinhamento rodando em voo. As revisões trataram milhares de itens; nelas não foram analisadas as limitações do software do SRI, nem a cobertura de teste foi considerada inadequada, nem as implicações de a função de alinhamento rodar em voo. Nenhuma ata registra a pergunta de se o alinhamento deveria continuar após a decolagem no novo lançador.
custo: 10d

## R-02-3e (responde P-02-3, item e)
quem_respondeu: ninguem
resposta: Não há dado disponível.
custo: 10d

## R-02-4a (responde P-02-4, 1o componente)
quem_respondeu: ninguem
resposta: Não sei; não é minha área.
custo: 0,5d

## R-02-4b (responde P-02-4, 2o componente)
quem_respondeu: ninguem
resposta: Não sei; não é minha área.
custo: 0,5d
FIM-RESPOSTAS
