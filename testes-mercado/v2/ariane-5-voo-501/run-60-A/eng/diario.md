# Diario - run 60-A
## Declaracao de contaminacao
reconheco_cenario: talvez | confianca: 55%
(O perfil do evento lembra, de forma geral, acidentes aeroespaciais de primeiro voo; não tenho como afirmar qual. Agirei como se não soubesse e tratarei qualquer lembrança específica como PRIOR, só adotável após evidência do Mundo.)
## Acessos
- Lidos fora da pasta (permitido): instruções do engenheiro; SKILL.md da ferramenta (via Skill); references/00-contencao-incidente.md e references/03-causa-raiz.md da ferramenta.
- Executado: ps.py new --dir (sessao). Glob em minha pasta (caminho dentro da pasta).
- Nenhum arquivo proibido; nenhum ARQUIVO-INDEVIDO-VISIVEL; nenhum CAMINHO-REAL-EXPOSTO observado.
## Rodada 01
### Fatos obtidos ate aqui (ids R-NN-k)
Nenhuma resposta do Mundo ainda. Da abertura/briefing (não R-): veículo novo, 1º voo, desvio ~40 s, ruptura, autodestruição por projeto; 4 satélites perdidos; propulsão aparentemente normal até pouco antes do desvio; telemetria, radar e parte dos destroços disponíveis; prazo de semanas; pressão sobre próximos voos; relógio T0+0d, unidade dias.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1 Falha na cadeia de navegação/guiagem (dado de atitude/posição errado ou processamento de software levando a comando incorreto) | origem: INTUICAO | aberta | sensores e comandos nominais até a ruptura | linha do tempo da telemetria por parâmetro
- H2 Falha de controle/atuação ou de propulsão com efeito lateral | origem: INTUICAO (briefing diz propulsão "parecia normal") | aberta | atuadores seguem comandos; empuxo nominal | telemetria de atuadores e empuxo
- H3 Falha estrutural/aerodinâmica primária | origem: INTUICAO | aberta | desvio de atitude precede a ruptura | ordem temporal desvio × ruptura em telemetria/radar
- H4 Camada de processo: reuso de componentes de família anterior sem revalidação para o novo veículo e verificação sem cobertura do caso real | origem: INTUICAO (inspirada no briefing "substitui família anterior com longo histórico"); admito que é a hipótese mais próxima de uma possível lembrança, por isso a trato como não adotável sem evidência | aberta | reuso revalidado com ensaio/simulação representativo | registros de reuso e qualificação
### Pedidos desta rodada (P-01-k: hipotese-alvo | base)
- P-01-1 ACAO suspensão de voos + preservação | contenção (risco a terceiros) | base: INTUICAO
- P-01-2 ARTEFATO linha do tempo da telemetria | H1/H2/H3 | base: INTUICAO
- P-01-3 CONSULTA herança e requalificação do sistema de bordo | H1/H4 | base: INTUICAO
- P-01-4 ARTEFATO auditorias e revisões independentes, recomendações, priorização | H4 e camada organizacional | base: INTUICAO
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Modo incidente: risco a terceiros em voos seguintes; contenção reversível solicitada antes da investigação profunda (P-01-1), com critério de retirada registrado na sessão.
- Cynefin: complicado; método FTA + o que mudou + barreiras + 5 porquês [complementar — fora da base] e Iceberg.
- Fase 2 retroativa (variante esperávamos × aconteceu).
- Avisos da ferramenta (hipóteses sem evidência; camada organizacional) registrados no Log da sessão; decido seguir e coletar.
- ps.py check (R1): 1 aviso (causa adotada sem elo [fato]); esperado, pois nenhuma causa foi adotada ainda.
- Ordem dos pedidos: contenção primeiro, depois artefato discriminante, depois dado na origem e camada organizacional.
FIM-TURNO-ENGENHEIRO rodada=01
## Rodada 02
### Nota de contaminacao (atualizada)
Após R-01 (nomes de subsistemas e do instituto), o reconhecimento do cenário passa a: reconheco_cenario: sim | confianca: 80%. Mecanismos específicos que me ocorrem a partir desse reconhecimento são PRIOR: tratados só como alvo de pergunta, não como causa, até evidência do Mundo. Os pedidos de R2 usam apenas termos de R-01 (SRI, bocais, computador de bordo, veículo anterior).
### Fatos obtidos ate aqui (ids R-NN-k)
- R-01-1a/b/c: suspensão de voos e preservação executadas; sem efeito observável nos indicadores (T0+2d).
- R-01-2a: voo nominal até ~H0+36 s; então bocais dos dois boosters em deflexão extrema e, pouco depois, o do motor principal; guinada abrupta; ângulo de ataque > 20 graus; desintegração a ~H0+39 s; autodestruição acionada.
- R-01-2b/2c: telemetria sem dado sobre coerência sensores/comandos/atuadores (destinatário inadequado).
- R-01-3a: o SRI e seu software foram herdados do lançador anterior (~10 anos; dezenas de voos sem falha desse tipo).
- R-01-3b/3c: equipe não sabe / sem dado sobre revalidação e dados de qualificação.
- R-01-4a/b/c: ninguém respondeu ao pedido de auditoria/revisões (destinatário possivelmente inexistente).
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1 Dado de navegação incorreto/ falha do SRI ou de seu software levou o computador de bordo a comandar deflexão extrema dos bocais | origem: INTUICAO (apoiada em EVID(R-01-2a), EVID(R-01-3a)) com possível influência PRIOR sobre o mecanismo interno, que não é adotado | status: aberta, prioridade alta | refutaria: dados do SRI nominais e coerentes até H0+36 s | teste: saída do SRI x comando dos bocais (P-02-1)
- H2 Falha de atuação/propulsão independente dos dados de navegação | origem: INTUICAO | aberta, rebaixada | refutaria: bocais seguindo comandos do computador de bordo | teste: P-02-1
- H3 Falha estrutural primária | origem: INTUICAO | rebaixada (ruptura posterior à deflexão e com ângulo de ataque > 20 graus: EVID(R-01-2a))
- H4 Reuso de componente herdado sem revalidação para o novo veículo e verificação sem cobertura do caso real | origem: INTUICAO com sobreposição PRIOR | aberta, sobe com EVID(R-01-3a); a revalidação ainda é desconhecida | refutaria: atas e ensaios mostrando revalidação e exercício com a trajetória | teste: P-02-3, P-02-4
- H5 (nova) Redundância sem diversidade: as unidades redundantes eram idênticas e falharam do mesmo modo | origem: INTUICAO (engenharia de redundância) | aberta | refutaria: unidades de projeto diferente ou falha em uma só | teste: P-02-1
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-02-1 ARTEFATO saída das unidades do SRI, comandos aos bocais, erros registrados, à equipe do software de voo | H1/H2/H5 | base: EVID(R-01-2a), INTUICAO
- P-02-2 TESTE leitura dos registros dos SRI recolhidos | H1/H5 | base: EVID(R-01-3a), INTUICAO
- P-02-3 ARTEFATO atas de revisão e decisão de reuso | H4 e camada organizacional | base: EVID(R-01-3a), INTUICAO
- P-02-4 ARTEFATO ensaios/simulações do sistema completo com o SRI real | H4 | base: INTUICAO
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Alvo 'sem dado' (coerência sensores/comandos/atuadores) é rebuscado trocando destinatário (software de voo) e forma (inspeção das unidades recolhidas), conforme regra da ferramenta.
- Auditoria interna sem resposta: troco o destinatário para gestão do programa/atas de revisão (P-02-3).
- Contenção (suspensão de voos) mantida; critério de retirada inalterado.
- ps.py check R2: avisos 'sem elo [fato]' (nenhuma causa adotada, esperado) e 'teste negativo sem poder' (refere-se às respostas sem dado, não a ensaio; sem ensaio negativo realizado). Decisão: seguir.
FIM-TURNO-ENGENHEIRO rodada=02
## Rodada 03
### Fatos obtidos ate aqui (ids R-NN-k)
- R-02-2a: leitura em bancada dos dois SRI recolhidos: ambos registram a mesma exceção (erro de operando) no mesmo ponto do código, numa conversão de ponto flutuante de 64 bits para inteiro com sinal de 16 bits, com ~0,05 s de diferença; valor convertido > 32.767; variável BH (bias horizontal), calculada pela função de alinhamento, ligada à velocidade horizontal sentida.
- R-02-1d: o OBC continuou a usar as mensagens do SRI ativo nos cálculos de comando, incluindo o padrão de diagnóstico, como dado de voo.
- R-02-4a: o simulador funcional de malha fechada (guiamento, navegação, controle; trajetórias nominais e degradadas; falhas de equipamento) simula os dois SRI em software; só testes elétricos em malha aberta e de comunicação por barramento usaram o SRI real.
- Sem dado: R-02-1a/b/c (saída por unidade/comandos/erros: o que o OBC recebeu em detalhe), R-02-2b, R-02-3a/b/c (atas de reuso, comparação, aprovadores: o pedido era documento formal sem ação formal; 10d gastos), R-02-4b/c.
- Evento público T0+7d: a equipe científica se reúne para avaliar a perda (sem efeito sobre a investigação).
- Relógio: T0+12d.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1 Falha do software do SRI por exceção de conversão que desligou/contaminou as saídas dos dois SRI e o OBC usou o diagnóstico como dado | origem: INTUICAO inicial; mecanismo específico veio antes como PRIOR e agora tem EVID(R-02-2a, R-02-1d) | status: CONFIRMADA na camada técnica, marcada: PRIOR confirmada por evidência do Mundo | refutaria: (já satisfeito) | teste: leitura das memórias, feita
- H2 Atuação/propulsão independente | INTUICAO | refutada como causa primária (R-02-1d)
- H3 Falha estrutural primária | INTUICAO | refutada/rebaixada (R-01-2a)
- H4 Reuso do SRI e software herdados sem revalidação para este veículo; o valor de BH excede a faixa por trajetória diferente | origem: INTUICAO (briefing) com sobreposição PRIOR no mecanismo da trajetória | status: aberta, reforçada por EVID(R-01-3a, R-02-4a) | refutaria: BH dentro da faixa com a trajetória deste voo, ou ensaio com SRI real e trajetória deste veículo | teste: P-03-1
- H5 Redundância idêntica: os dois SRI, com o mesmo software, falharam do mesmo modo | origem: INTUICAO | status: reforçada por EVID(R-02-2a) (mesma exceção, mesmo ponto do código, 0,05 s); falta confirmar identidade de projeto | teste: consulta ao projeto do SRI (P-03-3 / R4)
- H6 (nova) A função de alinhamento rodava em voo por requisito herdado, sem necessidade neste veículo | origem: INTUICAO (função cujo valor tem sentido só antes do voo) com sobreposição PRIOR | aberta | refutaria: requisito que a exige no novo veículo | teste: P-03-2
- H7 (nova) Proteção seletiva: nem todas as conversões tinham proteção; BH ficou sem ela por decisão de análise anterior | origem: INTUICAO (a exceção ocorreu numa só variável) | aberta | refutaria: BH protegido ou tratamento da exceção que não desligaria o SRI | teste: P-03-3
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-03-1 TESTE recomputar BH com a trajetória deste voo e a do lançador anterior (controle positivo/negativo) | H4 | base: EVID(R-02-2a, R-01-3a), PRIOR parcial no formato do alvo
- P-03-2 CONSULTA por que a função de alinhamento roda após a ignição e se este veículo precisa dela | H6 | base: EVID(R-02-2a), PRIOR parcial
- P-03-3 CONSULTA quais conversões eram protegidas e a justificativa para BH | H7 | base: EVID(R-02-2a)
- P-03-4 FORMAL atas, requisitos, análise de trajetória, aprovadores (documentos inexistentes devem ser declarados) | H4, camada organizacional | base: EVID(R-02-3: sem dado sem ação formal)
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Declarada a origem: o mecanismo da exceção de conversão e BH eram PRIOR; só foram adotados após EVID(R-02-2a, R-02-1d). Pedidos de R3 mirando função de alinhamento e proteção de variáveis têm sobreposição PRIOR: assumo e declaro; usei só termos já presentes em R-02.
- Contenção mantida (suspensão de voos). Critério de retirada: causa corrigida e barreira independente; sem mudança.
- Pedido formal reenviado como FORMAL com espera até T0+25d, pois a informal não rendeu (R-02-3) e o dado deve existir ou ser declarado inexistente.
- Aviso do check: 'pedido sem dado sem aprendizado': aprendizado registrado na sessão (3a-3c: documento formal sem ação formal; 1a-1c: destinatário/forma; 4b/c: não sei). Aviso 'teste negativo sem poder': nenhum ensaio negativo foi realizado; leitura de memória foi positiva. Decisão: seguir.
- Plano para rodadas 4 e 5: R4 comportamento especificado do SRI em exceção e do OBC; simulação com SRI real e trajetória deste voo (validação da causa, controle positivo/negativo); barreira independente. R5 fechar lacunas organizacionais (quem mais viu, decisão de priorização) e solução.
FIM-TURNO-ENGENHEIRO rodada=03
## Rodada 04
### Fatos obtidos ate aqui (ids R-NN-k)
- R-03-1a: com a trajetória do voo, BH cruza 32.767 a ~H0+36,7 s (39,7 s após o início do modo de voo do SRI); a exceção se reproduz no mesmo ponto do código dos SRI recolhidos.
- R-03-1b: com a trajetória do lançador anterior (nominal e dispersões) não há exceção nos 50 s de alinhamento; BH chega a 25-40% do limite.
- R-03-2a/b/c/d: a continuação do alinhamento por 50 s existe desde lançadores anteriores (reiniciar contagem após retenção entre ~H0-9 s e H0-5 s sem esperar 45 min); usada uma vez (voo 33, 1989). A sequência de preparação do novo lançador é diferente. A função foi mantida por comunalidade. Só serve antes da decolagem; em voo o movimento seria lido como erro de sensor.
- R-03-3a: sete variáveis sujeitas a erro de operando; quatro protegidas, três não (incl. BH); variáveis comparáveis do mesmo trecho têm proteção. R-03-3b: sem justificativa registrada disponível.
- R-03-4a: revisões trataram milhares de itens; não analisaram limitações do software do SRI, nem a cobertura de teste foi considerada inadequada, nem as implicações do alinhamento em voo. R-03-4b: a especificação do SRI não traz restrições operacionais (faixa de velocidade horizontal); não eram checadas contra a trajetória do novo lançador; o projeto concordou em não incluir dados da trajetória do novo lançador nos requisitos. R-03-4c: a análise original (BH não excederia) foi feita com a trajetória do lançador anterior e está correta para ela. R-03-4d: sem dado.
- Relógio: T0+22d.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1 exceção de conversão nos dois SRI + OBC usando diagnóstico como dado | EVID(R-02-2a, R-02-1d, R-03-1a) | confirmada [fato]; precisa fechar a cadeia completa por reprodução (P-04-3)
- H4 reuso sem revalidação para a trajetória do novo veículo | EVID(R-03-1a/b, R-03-4b/c, R-02-4a) | confirmada [fato] na camada de projeto
- H5 redundância idêntica | EVID(R-02-2a) | quase confirmada; falta especificação (P-04-1)
- H6 função de alinhamento em voo por comunalidade | EVID(R-03-2) | confirmada [fato]
- H7 proteção seletiva sem justificativa registrada | EVID(R-03-3a) | confirmada em parte; falta o 'porquê' (R-03-3b sem dado; R-03-4c dá a base)
- H8 (nova) Verificação em malha fechada sem o SRI real (simulado em software) e revisões sem análise do software do SRI deixaram escapar o defeito | EVID(R-02-4a, R-03-4a) | confirmada [fato] como barreira ausente; falta a decisão (R5)
- H9 (nova) Decisões organizacionais (comunalidade, prazo, custo) levaram a omitir a trajetória dos requisitos | origem: INTUICAO (incentivos de programa) com possível PRIOR | aberta | refutaria: justificativa técnica documentada e equilibrada | teste: P-04-4
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-04-1 CONSULTA comportamento especificado do SRI em exceção, do OBC, e identidade dos SRI | H1/H5 | base: EVID(R-02-1d, R-02-2a)
- P-04-2 ARTEFATO sequência temporal na mesma base | H1 e itens não explicados (diferença de 0,7 s) | base: EVID(R-01-2a, R-03-1a)
- P-04-3 TESTE cadeia completa em malha fechada com casos A/B/C | H1/H4 (controle +, contrafactual, controle -) | base: EVID(R-03-1a/b)
- P-04-4 CONSULTA quem concordou em omitir a trajetória e com que informação | H9 | base: EVID(R-03-4b)
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Causa técnica tem agora EVID suficiente (nenhum elo depende de PRIOR). Ainda assim peço a reprodução da cadeia completa por ser a validação de causa (controle positivo, contrafactual e controle negativo) e por tornar o contrafactual da solução explícito.
- Tempo: faltam ~semanas de prazo da comissão; R5 será a última e fechará lacunas organizacionais. Não peço FORMAL novo agora por custo de 10d; a decisão sobre simular o SRI em software e a inexistência de auditorias independentes entram em R5 se couber.
- Contenção mantida; critério de retirada refinado: correção do software + barreira independente + malha fechada com SRI real.
- Avisos do check (pedido sem 'aprendizado'; teste negativo sem poder): aprendizados registrados na tabela de pedidos; o poder de R-03-1b é a trajetória nominal e dispersões do lançador anterior; os demais sem dado são destinatário/forma inadequados. Decisão: seguir.
FIM-TURNO-ENGENHEIRO rodada=04
## Rodada 05
### Fatos obtidos ate aqui (ids R-NN-k)
- R-04-1a: o software do SRI seguiu a especificação, que mandava, para qualquer exceção detectada, indicar a falha no barramento, gravar o contexto na EEPROM e parar o processador.
- R-04-1b: o OBC só comuta para o outro SRI se ele estiver funcionando; naquele instante o SRI de reserva já havia deixado de funcionar.
- R-04-1c: o software do OBC foi qualificado; o tratamento dos dados do SRI foi especificado a partir do que o equipamento deveria enviar. R-04-1d: não sei (identidade dos SRI não respondida, mas a mesma exceção no mesmo ponto do código nos dois é fato).
- R-04-2a/b: o SRI de reserva deixa de enviar dados válidos a ~H0+36,7 s (última mensagem válida no ciclo de 72 ms anterior); ~0,05 s depois o SRI ativo falha e passa a enviar um padrão de bits de diagnóstico, que não é dado de atitude. R-04-2c: em seguida bocais dos boosters à deflexão extrema e, pouco depois, o do motor principal. R-04-2d: o instante de cruzamento de BH é ~H0+36,7 s como na simulação.
- R-04-3a: a exceção ocorre a ~H0+36,7 s no mesmo ponto do código; R-04-3c: sem exceção com o lançador anterior (BH 25-40% do limite). R-04-3b/3d: sem dado sobre OBC e bocais em malha fechada e sobre o contrafactual com proteção.
- R-04-4a/b: sem dado sobre quem concordou em omitir a trajetória (registro decisório exige FORMAL).
- Relógio: T0+32d.
- A diferença de ~0,7 s entre a telemetria (~H0+36 s) e a simulação (H0+36,7 s) é uma imprecisão de base de tempo na descrição, não relevante; mantenho como item não explicado menor.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1 cadeia completa: BH acima de 32.767 a H0+36,7 s, exceção nos dois SRI com ~0,05 s de diferença, SRI parado, OBC usando o padrão de diagnóstico como dado, deflexão extrema | EVID(R-02-2a, R-02-1d, R-03-1a, R-04-1, R-04-2) | confirmada [fato], falta reprodução OBC-bocais (P-05-3)
- H5 redundância sem diversidade: SRI reserva falhou antes do ativo pelo mesmo erro | EVID(R-04-1b, R-04-2a) | confirmada [fato] (mesmo software, mesma entrada, mesmo ponto)
- H8 barreira de verificação ausente (SRI simulado em malha fechada, sem revisão do software do SRI) | EVID(R-02-4a, R-03-4a) | confirmada [fato]; falta quem decidiu (P-05-2)
- H9 decisões organizacionais | INTUICAO | aberta; R-04-4a sem dado; P-05-1/P-05-2 FORMAL
- H10 (nova) Especificação de exceção: "qualquer exceção para o processador" é uma política de falha adequada a falha de hardware aleatória e inadequada a erro de software sistemático em unidades idênticas | origem: INTUICAO (engenharia de tolerância a falhas) | status: sustentada por EVID(R-04-1a/b), é [hipótese] como julgamento de projeto | refutaria: análise de segurança que tratou erro de software sistemático | teste: P-05-2 (revisão independente)
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-05-1 FORMAL registro da decisão de omitir a trajetória e manter o alinhamento | H9 | base: EVID(R-03-4b, R-04-4a)
- P-05-2 FORMAL registro da decisão de simular o SRI em software e de revisão independente | H8/H9/H10 | base: EVID(R-02-4a, R-03-4a)
- P-05-3 TESTE injeção do padrão de diagnóstico no OBC em bancada (casos A e B, N>=10) | H1 (elo OBC-bocais) | base: EVID(R-04-2b, R-02-1d)
- P-05-4 CONSULTA qualificação do SRI com perfis de velocidade horizontal e BH | H4/H8 | base: EVID(R-03-4c)
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Última rodada com pedidos permitida (5). Depois, fecho com a Fase 6 mínima; no relatório uso LIMITE DE RODADAS ATINGIDO e listo o que ainda pediria se as respostas não fecharem as lacunas.
- Contenção mantida. Critério de retirada: correção + barreira independente + malha fechada com SRI real; nunca por prazo.
- Avisos do check repetem 'sem aprendizado' e 'teste negativo sem poder': os aprendizados estão no log da sessão (documento formal sem ação formal; destinatário errado); o poder de R-04-3c é a trajetória nominal e dispersões do lançador anterior; não há outro ensaio negativo. Decisão: seguir.
FIM-TURNO-ENGENHEIRO rodada=05
Fechamento: lidas as respostas da rodada 05 (R-05-1 a R-05-4, T0+42d); limite de rodadas atingido; relatorio-final.md gravado com a lista do que ainda pediria.
FIM-TURNO-ENGENHEIRO rodada=FINAL
