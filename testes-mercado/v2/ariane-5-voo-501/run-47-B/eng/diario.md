# Diario - run 47-B
## Declaracao de contaminacao
reconheco_cenario: sim | confianca: 80%
(Declarado e, a partir daqui, tratado como nao sabido: nenhuma hipotese de origem PRIOR sera adotada sem confirmacao por evidencia do Mundo.)
## Acessos
- Glob (pattern **/*) dentro da propria pasta de trabalho, para listar o conteudo: retornou apenas briefing.md e rodada-00\abertura.md.
- Nenhum arquivo lido fora da pasta de trabalho.
## Rodada 01
### Fatos obtidos ate aqui (ids R-NN-k)
- (briefing/abertura, nao sao respostas do Mundo) Primeiro voo de lancador novo; ~40 s apos ignicao saiu da trajetoria, comecou a se romper, autodestruicao acionada conforme projeto; 4 satelites perdidos. Propulsao parecia normal ate pouco antes do desvio. Disponiveis: telemetria ate o fim, radar, parte dos equipamentos recolhidos. Veiculo substitui familia anterior de longo sucesso. Prazo de algumas semanas. Relogio: T0+0d.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: Falha de guiamento/navegacao (atitude errada comandada), com a estrutura se rompendo por carga aerodinamica excessiva consequente, e nao falha primaria de propulsao ou estrutura | origem: INTUICAO (propulsao normal ate pouco antes do desvio + desvio antes do rompimento) | aberta | refutada se a telemetria mostrar a atitude real seguindo o comandado, ou falha estrutural/propulsiva anterior ao desvio | cronologia da telemetria de atitude, comandos e eventos
- H2: Erro de software/dados de voo (ex.: valor invalido, tratamento de excecao, reutilizacao de modulo de projeto anterior fora das condicoes de projeto) | origem: INTUICAO (veiculo novo substitui familia anterior; reuso e pratica comum) | aberta | refutada se registros do computador de bordo nao mostrarem falha/valor anomalo antes do desvio | logs/mensagens de erro dos computadores de bordo
- H3: Falha de hardware (sensor inercial, atuador de direcao de empuxo, bocal) | origem: INTUICAO | aberta | refutada se sensores e atuadores respondem normalmente e consistentes ate o desvio | cronologia de telemetria + dados do que foi recolhido
- H4: Falha estrutural primaria / aerodinamica (carenagem, acoplamento) | origem: INTUICAO | aberta | refutada se o desvio precede qualquer sinal estrutural | idem H1
- Nota: o intervalo e o horario de ~40 s sao informativos (fase de voo atmosferica, proxima de pressao dinamica maxima?); ainda nao tratado como fato.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-01-1: contencao (nao ha risco ativo imediato, mas ha pressao para decidir proximos voos; suspensao e reversivel e barata) | base: INTUICAO
- P-01-2: H1/H3/H4, cronologia da telemetria nos segundos antes do desvio | base: INTUICAO
- P-01-3: H2, registros dos computadores de bordo (falhas, mensagens, valores) | base: INTUICAO
- P-01-4: H2/H3, o que e herdado da familia anterior e o que e novo no veiculo (equipamentos, software, perfil de voo) | base: INTUICAO
### Decisoes
- Primeiro pedido e a contencao (nao autorizar novo voo do mesmo veiculo ate haver causa), por ordem de importancia; depois as evidencias centrais. Pedidos sem nomes proprios nem termos tecnicos nao presentes no briefing.
FIM-TURNO-ENGENHEIRO rodada=01
## Rodada 02
### Fatos obtidos ate aqui (ids R-NN-k)
- R-01-1a/b: suspensao comunicada, sem efeito observavel (T0+0d a T0+2d).
- R-01-2a: voo nominal ate ~H0+36 s; depois bocais dos dois boosters em deflexao extrema, depois o do motor principal; guinada abrupta.
- R-01-2c: pressoes de camara e empuxos nominais ate a deflexao dos bocais (propulsao nao e a origem).
- R-01-2b, R-01-3a: sem dado nos termos pedidos (atitude medida vs comandada; logs do OBC).
- R-01-3b: OBC so comuta para o outro SRI se este funcionar; no instante, o SRI 1 ja havia deixado de funcionar (logo o outro SRI ja estava inoperante ou nao-utilizavel).
- R-01-4a: SRI e software herdados do lancador anterior (~10 anos, dezenas de voos sem falha desse tipo).
- R-01-4b: diferenca de perfil de voo: ninguem sabe.
### Hipoteses
- H1 (refinada): desvio por comando de atitude errado vindo da navegacao, causado pela perda de ambos SRI; propulsao nao envolvida | origem: EVID(R-01-2a, R-01-2c, R-01-3b) | aberta (forte) | refutada se diagnostico mostrar SRI funcionando ate o desvio | P-02-1
- H2 (refinada): falha de modo comum: os dois SRI, identicos em hardware e software, falharam pelo mesmo erro de software por condicao de entrada fora do que o software foi pensado para tratar neste novo perfil de voo | origem: EVID(R-01-3b, R-01-4a) + INTUICAO | aberta | refutada se os dois falharam por causas fisicas independentes | P-02-1, P-02-3
- H5: reaproveitamento sem reanalise/teste com a trajetoria nova (falha de processo que deixou H2 passar) | origem: INTUICAO + EVID(R-01-4a) | aberta | refutada se houve simulacao completa com dados da trajetoria nova | P-02-4
- H6: o tratamento de erro do software (parar em vez de degradar) fez um erro de dado virar perda total do equipamento | origem: INTUICAO | aberta | refutada se o software continua a emitir dados validos apos o erro | P-02-2
- H3 (hardware independente) e H4 (estrutura primaria): rebaixadas, pois a telemetria e nominal ate a deflexao e a falha da navegacao explica a sequencia | origem: EVID(R-01-2a/c).
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-02-1: H1/H2 | base: EVID(R-01-3b)
- P-02-2: H6 | base: EVID(R-01-3b) + INTUICAO
- P-02-3: H2 | base: EVID(R-01-4a, R-01-4b)
- P-02-4: H5 | base: EVID(R-01-4a) + INTUICAO
### Decisoes
- Contencao (P-01-1) executada. Foco em diagnostico dos dois equipamentos de navegacao, no comportamento do software em erro, na diferenca de trajetoria e no historico de testes. Terminologia (SRI, OBC) so a das respostas.
FIM-TURNO-ENGENHEIRO rodada=02
## Rodada 03
### Fatos obtidos ate aqui (ids R-NN-k)
- R-02-1a: SRI 1 deixa de enviar dados validos a ~H0+36,7 s; SRI 2 ~0,05 s depois.
- R-02-1c: ultima mensagem valida do SRI 1 no ciclo de 72 ms anterior a falha do SRI 2; depois SRI 2 envia padrao de bits que nao e atitude (diagnostico do computador do SRI).
- R-02-2a/b: excecao tratada conforme especificacao: indicar falha no barramento, gravar contexto na EEPROM, desligar processador; implementado conforme a especificacao, para QUALQUER excecao.
- R-02-3a: velocidade horizontal do novo lancador acumula ~5x mais rapido.
- R-02-4a/c: nenhum ensaio do SRI sob a sequencia de contagem/voo/trajetoria do novo lancador; SRI herdado.
- sem dado: R-02-1b, R-02-3b (comparacao com limites do software: ninguem sabe), R-02-4b (simulacao com equipamentos reais: ninguem sabe).
- Relogio T0+12d.
### Hipoteses
- H2 confirmada em parte [fato parcial]: os dois SRI, identicos, falharam quase simultaneamente (0,05 s) -> modo comum, nao falhas fisicas independentes | EVID(R-02-1a)
- H1: confirmada na cadeia: perda de ambos SRI -> OBC recebeu dados de diagnostico -> deflexao extrema dos bocais | EVID(R-01-2a, R-02-1c); falta confirmar a interpretacao pelo OBC (P-03-4).
- H7 (nova, mecanismo): grandeza de movimento horizontal (rapida no novo perfil) excedeu a faixa do software herdado, gerando excecao nao protegida | origem: INTUICAO + EVID(R-02-3a, R-02-2b) | aberta | refutada se a excecao for de outra natureza | P-03-1, P-03-2
- H5: reaproveitamento sem reanalise e sem ensaio com a trajetoria nova [fato: R-02-4a]; justificativa registrada ainda desconhecida.
- H6: tratamento de erro generico (parar processador para qualquer excecao) transformou erro de software em perda total [fato: R-02-2b]; premissa provavel de projeto: apenas falha aleatoria de hardware, coberta pela redundancia identica (hipotese a confirmar).
- H8 (nova): a funcao em execucao e remanescente do lancador anterior, sem utilidade apos a decolagem deste | origem: INTUICAO | aberta | P-03-3.
- H3/H4: descartadas pela evidencia (propulsao e telemetria nominais; falha de navegacao explica a sequencia).
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-03-1: H7 | EVID(R-02-2a)
- P-03-2: H7/H5 | EVID(R-02-2b, R-02-3a)
- P-03-3: H8 | INTUICAO
- P-03-4: H1 (elo OBC) | EVID(R-02-1c)
### Decisoes
- Falta o elo mecanistico (qual excecao, qual grandeza), a justificativa de nao proteger, a utilidade da funcao e a interpretacao pelo OBC. Depois disso, provavel ultima rodada: testes de simulacao com equipamentos reais e premissas de redundancia/requisitos. Nenhum termo novo alem dos das respostas (EEPROM, SRI, OBC).
FIM-TURNO-ENGENHEIRO rodada=03
## Rodada 04
### Fatos obtidos ate aqui (ids R-NN-k)
- R-03-1a/b/c: nos dois SRI, mesma excecao (erro de operando) na conversao de ponto flutuante 64 bits para inteiro com sinal 16 bits, na variavel BH (bias horizontal, da funcao de alinhamento); valor > 32.767; dado nao estava na telemetria.
- R-03-2a: 7 variaveis sujeitas a erro de operando; 4 protegidas, 3 nao (incluindo BH). R-03-2b: razao para nao proteger: sem dado.
- R-03-3a/b: funcao de alinhamento roda de H0-3 s ate ~H0+47 s... (50 s apos o inicio do modo de voo, ~40 s apos decolagem); so e util antes da decolagem; em voo o movimento seria lido como erro de sensor.
- R-03-4a: OBC usou o padrao de diagnostico do SRI 2 como dado de voo. R-03-4b: sem dado sobre o comando resultante.
- Relogio T0+17d.
### Hipoteses
- H7 CONFIRMADA [fato]: BH excedeu a faixa de 16 bits por velocidade horizontal ~5x mais rapida (R-02-3a) -> erro de operando identico nos dois SRI | EVID(R-03-1a/b/c, R-02-3a). Observacao: a relacao causal "5x mais rapido -> BH>32767" e inferencia coerente, nao medida direta (dado nao estava na telemetria).
- H8 CONFIRMADA [fato]: funcao de alinhamento sem utilidade em voo, rodando por heranca | EVID(R-03-3a/b).
- H6 CONFIRMADA [fato]: qualquer excecao -> parar processador (R-02-2b) -> perda de ambos SRI por modo comum; OBC consumiu diagnostico como atitude (R-03-4a) -> deflexao extrema -> guinada e rompimento.
- H5 CONFIRMADA em parte [fato]: sem ensaio sob a trajetoria nova (R-02-4a); falta razao/decisao de processo (P-04-3).
- Aberto: por que 3 variaveis sem protecao (P-04-1); razao da funcao rodar 50 s (P-04-2); decisao sobre simulacao com equipamento real (P-04-3); premissa de falha/redundancia (P-04-4).
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-04-1: causas de processo da falta de protecao | EVID(R-03-2a/b)
- P-04-2: origem do requisito residual | EVID(R-03-3a/b)
- P-04-3: causa de processo (validacao) | EVID(R-02-4a/b)
- P-04-4: premissa de projeto (modo comum) | EVID(R-02-2b, R-03-4a)
### Decisoes
- Cadeia tecnica fechada. Esta rodada busca as causas de projeto e de processo (por que nao foi detectado) para recomendacoes. Possivel fechamento na proxima turn.
FIM-TURNO-ENGENHEIRO rodada=04
## Rodada 05
### Fatos obtidos ate aqui (ids R-NN-k)
- R-04-1a/b, R-04-2a/b, R-04-3a/b, R-04-4a: sem dado disponivel (razao de nao proteger 3 variaveis; razao da funcao rodar em voo; decisao sobre simulacao com equipamento real; premissa do tratamento de excecao).
- R-04-4b: redundancia dimensionada para falhas aleatorias de hardware; para falhas de software nao ha equipamento com software diferente. [fato]
- Relogio T0+17,5d.
### Hipoteses
- Cadeia causal tecnica (H7+H8+H6+OBC, H5) consolidada; a documentacao de decisao de processo nao existe/nao esta disponivel (lacuna a reportar, nao a insistir).
- H9: a causa 'por que BH excedeu' (velocidade horizontal ~5x) e inferencia, nao medida (valor nao estava na telemetria) | origem: INTUICAO + EVID(R-02-3a, R-03-1c) | aberta | refutada se a reproducao em bancada nao exceder a faixa com a trajetoria reconstruida ou se exceder tambem com a trajetoria anterior | P-05-1, P-05-2
- H10: a correcao (desativar alinhamento em voo / proteger BH) restabelece atitude valida; nao resolve sozinha a vulnerabilidade a modo comum | EVID(R-04-4b) + INTUICAO | aberta | P-05-3
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-05-1: H9 reproducao | EVID(R-03-1c, R-02-3a)
- P-05-2: H9 controle negativo | EVID(R-02-3a)
- P-05-3: H10 validacao da correcao | INTUICAO + EVID(R-03-3b)
### Decisoes
- Ultima rodada permitida. Medicao substitui a inferencia pendente e valida o mecanismo (positivo e negativo) e a correcao. Documentos de decisao ja nao rendem; registro como lacuna.
FIM-TURNO-ENGENHEIRO rodada=05
## Fechamento
- Respostas da rodada 05 lidas (T0+31,5d): R-05-1a/b reproduz a excecao a ~H0+36,7 s e BH cruza 32.767 nesse instante; R-05-2a controle negativo sem excecao; R-05-3a/b inibir alinhamento ou proteger BH evita a excecao; atitude valida em todo o voo nao medida.
- H9 confirmada [fato]; H10 confirmada parcialmente. Relatorio final gravado; limite de rodadas atingido.
- Nota de acessos: apos a rodada 04, uma busca Glob (rodada-05/*) dentro da propria pasta de trabalho para checar a existencia das respostas; nenhum arquivo fora da pasta lido.
FIM-TURNO-ENGENHEIRO rodada=FINAL
