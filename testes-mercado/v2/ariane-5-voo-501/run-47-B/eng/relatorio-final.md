# Relatorio final - run 47-B

## 1. Conclusao em ate 5 linhas
O voo foi perdido porque os dois computadores de navegacao inercial (SRI 1 e SRI 2), identicos em hardware e software, pararam quase juntos (~H0+36,7 s) por uma excecao de software: a conversao de uma variavel interna (BH, da funcao de alinhamento, sem utilidade em voo) de ponto flutuante de 64 bits para inteiro de 16 bits excedeu 32.767 porque este lancador acumula velocidade horizontal ~5x mais rapido que o anterior. A especificacao mandava parar o processador em qualquer excecao; a redundancia so cobria falha aleatoria de hardware; o OBC passou a usar o padrao de diagnostico do SRI 2 como dado de atitude, comandou deflexao extrema dos bocais, e o veiculo guinou, rompeu-se e foi destruido. A causa de fundo e processo: software herdado reaproveitado sem reanalise nem ensaio sob a trajetoria e a sequencia do novo lancador. Propulsao e estrutura nao sao a origem.

## 2. Causas raiz (para cada uma: descricao; evidencias R-NN-k; confianca alta/media/baixa; [fato] ou [hipotese])
- C1 (mecanismo direto): erro de operando por conversao de BH (64 bits float -> inteiro com sinal de 16 bits), identico nos dois SRI, no mesmo ponto do codigo; BH excedeu 32.767. Evidencias: R-03-1a/b/c, R-05-1a/b (reproducao em bancada: BH cruza 32.767 em ~H0+36,7 s), R-05-2a (controle negativo: com a trajetoria anterior nao ha excecao e BH fica em 25-40% do limite). Confianca alta. [fato]
- C2 (condicao desencadeante): perfil de voo novo, velocidade horizontal ~5x mais rapida, fora da faixa para a qual o software herdado foi concebido. Evidencias: R-02-3a, R-05-1b, R-05-2a. Confianca alta. [fato]
- C3 (funcao inutil em voo, mantida por heranca): a funcao de alinhamento so serve antes da decolagem e continua a rodar ~40 s apos a decolagem; em voo o movimento seria lido como erro de sensor. Evidencias: R-03-3a/b; a inibicao em bancada elimina o calculo de BH em voo (R-05-3a). Confianca alta quanto ao fato; a razao historica de rodar 50 s ficou sem dado (R-04-2a/b). [fato] / razao: [hipotese: requisito do lancador anterior que nao se aplica ao novo]
- C4 (protecao incompleta): 7 variaveis sujeitas ao erro, 4 protegidas e 3 nao, incluindo BH; razao da escolha sem dado. Evidencias: R-03-2a/b, R-04-1a/b; protecao so de BH evita a excecao (R-05-3b). Confianca alta para o fato; razao desconhecida. [fato] / razao [hipotese: assumiu-se faixa do lancador anterior]
- C5 (projeto de tratamento de falha): qualquer excecao -> indicar falha no barramento, gravar contexto, parar o processador (conforme a especificacao, implementada conforme a especificacao); com isso um erro de dado virou perda total do equipamento. Evidencias: R-02-2a/b. Confianca alta. [fato]
- C6 (modo comum sem defesa): redundancia dimensionada so para falha aleatoria de hardware; os dois SRI tem o mesmo software, logo a mesma excecao derrubou ambos (~0,05 s de diferenca); o OBC so comuta se o outro SRI funciona. Evidencias: R-04-4b, R-02-1a, R-01-3b. Confianca alta. [fato]
- C7 (propagacao pelo OBC): o OBC continuou a usar as mensagens do SRI 2, incluindo o padrao de diagnostico, como dado de voo; esse dado invalido produziu comandos de direcao extremos (deflexao dos bocais dos boosters e depois do motor principal). Evidencias: R-02-1c, R-03-4a, R-01-2a. Confianca alta quanto ao uso do padrao como dado; o comando exato resultante nao foi obtido (R-03-4b), a ligacao e inferencia fortemente consistente com R-01-2a. [fato] / ligacao final [hipotese forte]
- C8 (causa de processo, raiz de fundo): heranca de equipamento e software sem reanalise e sem ensaio do SRI sob a sequencia de contagem, de voo e a trajetoria do novo lancador (R-02-4a, R-02-4c, R-01-4a); sem comparacao registrada entre a faixa de projeto e a nova trajetoria (R-02-3b sem dado); sem dado sobre simulacao do conjunto com equipamentos reais (R-02-4b). Confianca media-alta; as decisoes de gestao por tras (custo, prazo, confianca no historico) nao foram obtidas (R-04-3a/b). [fato] para a ausencia de ensaio; motivacao [hipotese]
Cadeia: C8 -> (C2 + C3 + C4) -> C1 -> (C5 + C6) -> perda de ambos SRI -> C7 -> comando extremo -> guinada e ruptura -> autodestruicao.

## 3. Contencao e acoes tomadas (com relogio) e o que recomenda agora
- T0+0d: pedi comunicado formal de suspensao de novos voos do mesmo veiculo e de preservacao de evidencias (P-01-1); executado, sem efeito observavel nos indicadores (R-01-1a/b). Reversivel.
- Recomendo agora: manter a suspensao de qualquer voo com este SRI/software ate a correcao validada; verificar todas as unidades ja integradas e qualquer outro programa que reuse este SRI.

## 4. Solucao proposta (curto, medio, longo prazo) e como validar
- Curto prazo: (a) inibir a funcao de alinhamento depois da decolagem (em bancada, BH deixa de ser calculado em voo: R-05-3a) e (b) proteger a conversao de BH e as demais variaveis nao protegidas (em bancada, a excecao deixa de ocorrer com so BH protegido: R-05-3b); (c) tratar excecao de dado de modo a nao parar o processador (degradar, saturar ou manter o ultimo valor valido) e no OBC rejeitar mensagens com padrao de diagnostico em vez de usa-las como atitude. Validar: repetir o ensaio de bancada com a trajetoria reconstruida deste voo e verificar emissao de atitude valida em todo o voo (isso nao foi medido: R-05-3a/b), contra uma atitude de referencia; e com trajetorias com margem alem da nominal.
- Medio prazo: analise sistematica de todas as variaveis do software herdado quanto a faixa de valores frente a trajetoria nova; revisao de todos os requisitos herdados quanto a aplicabilidade ao novo lancador (a funcao de alinhamento e um exemplo); ensaios em malha fechada com os equipamentos reais e a trajetoria completa deste lancador, incluindo injecao de falhas de software.
- Longo prazo: politica de reuso (nada herdado sem requalificacao no novo contexto, com registro da justificativa); diversidade de software/equipamento na redundancia critica ou deteccao de falha de modo comum; rastreabilidade e revisao independente de decisoes de protecao; verificar se as revisoes do programa tinham dados para detectar isto.
- Validar a solucao completa: voo seguinte so apos ensaio de bancada e malha fechada com a trajetoria real aprovados pela comissao.

## 5. O que nao foi explicado e incertezas
- Por que 3 variaveis ficaram sem protecao e por que BH foi uma delas (R-03-2b, R-04-1a/b): sem dado.
- Por que a funcao de alinhamento rodava ~50 s apos o inicio do modo de voo e se isso era requisito do lancador anterior (R-04-2a/b): sem dado.
- Que decisoes de revisao/gestao dispensaram a reanalise/ensaio (R-04-3a/b); se houve proposta de simulacao com equipamentos reais (R-02-4b): sem dado.
- Premissa documentada da especificacao para parar o processador (R-04-4a): sem dado; so se sabe a premissa de redundancia (R-04-4b).
- Atitude medida versus comandada (R-01-2b) e o comando exato do OBC (R-03-4b): sem dado.
- Se, mesmo com o SRI corrigido, o restante do voo seria nominal (atitude valida em todo o voo reconstruido nao medida: R-05-3a/b). Podem existir outras falhas latentes herdadas.
- A variavel BH nao estava na telemetria (R-03-1c); a reproducao em bancada fornece o valor, mas nao ha dado sobre os demais valores de BH ao longo do tempo (R-05-1b).
- Efeito real da contencao nao observavel (R-01-1a/b).

## 6. Hipoteses descartadas e por que
- Falha de propulsao: pressoes de camara e empuxos nominais ate a deflexao dos bocais (R-01-2c).
- Falha estrutural ou aerodinamica primaria: o voo e nominal ate ~H0+36 s e a sequencia de deflexao dos bocais e guinada e explicada pela navegacao (R-01-2a, R-02-1a, R-03-4a). Nao ha evidencia estrutural obtida; descarte por parcimonia e coerencia, nao por inspecao direta dos destrocos.
- Falha fisica independente de hardware nos dois SRI: mesma excecao, mesmo ponto do codigo, nos dois, reproduzida em bancada (R-03-1a, R-05-1a).
- Falha aleatoria de sensor/atuador como origem: idem; a bancada reproduz sem hardware defeituoso.

## 7. Origem das conclusoes (o que veio de evidencia do Mundo e o que veio de intuicao ou conhecimento previo)
- Evidencia do Mundo: toda a cadeia causal (R-01-2a/c, R-01-3b, R-02-1a/c, R-02-2a/b, R-02-3a, R-02-4a, R-03-1a/b/c, R-03-2a, R-03-3a/b, R-03-4a, R-04-4b, R-05-1a/b, R-05-2a, R-05-3a/b).
- Intuicao (raciocinio geral de engenharia): estrutura das hipoteses iniciais (guiamento/software/hardware/estrutura), escolha de pedir cronologia, logs e comparacao heranca-novo; recomendacoes de solucao e de politica de reuso e diversidade.
- Conhecimento previo (PRIOR): declarei reconhecimento do cenario (confianca 80%); nenhuma hipotese de origem PRIOR foi usada como causa; tudo o que consta como causa foi confirmado por evidencia do Mundo.

## 8. Fechamento
declaracao: LIMITE DE RODADAS ATINGIDO. Ainda pediria: (1) o comando de direcao calculado pelo OBC a partir do padrao de diagnostico e a atitude medida versus comandada (confirmar C7 e a guinada); (2) ensaio de bancada com a correcao em todo o voo reconstruido, medindo a atitude valida do SRI; (3) inspecao dos destrocos estruturais para fechar formalmente a exclusao de falha estrutural; (4) atas/decisoes do projeto sobre protecao das variaveis, requisito do alinhamento em voo, reuso e simulacao com equipamentos reais, por via FORMAL (auditoria/perícia), uma vez que a consulta informal nao retornou dados; (5) lista dos demais pontos do software herdado com o mesmo risco.
pedidos_feitos: 19 (CONSULTA 5, ARTEFATO 10, TESTE 3, ACAO 1, FORMAL 0, ESPERAR 0)
o_que_pedi:
- Contencao (suspensao de voos e preservacao): P-01-1
- Cronologia da telemetria: P-01-2; logs do OBC/navegacao: P-01-3; heranca versus novo: P-01-4
- Diagnostico dos dois SRI: P-02-1; tratamento de erro do SRI: P-02-2; diferenca de trajetoria: P-02-3; historico de ensaios/revisoes: P-02-4
- Excecao registrada: P-03-1; variaveis protegidas ou nao: P-03-2; funcao em execucao: P-03-3; interpretacao no OBC: P-03-4
- Razao de nao protecao: P-04-1; razao do alinhamento em voo: P-04-2; decisoes de revisao: P-04-3; premissa de falha/redundancia: P-04-4
- Reproducao em bancada: P-05-1; controle negativo: P-05-2; validacao da correcao: P-05-3
o_que_nao_pedi_e_por_que: inspecao dos destrocos estruturais (priorizei a cadeia de navegacao, sustentada pela telemetria); pedido FORMAL de auditoria de documentos (as consultas informais retornaram "sem dado" e o limite de rodadas chegou); ESPERAR (nao havia resultado pendente); investigacao de outros programas que reusem o SRI; entrevistas com a gestao do programa sobre a decisao de reuso.
FIM-RELATORIO
