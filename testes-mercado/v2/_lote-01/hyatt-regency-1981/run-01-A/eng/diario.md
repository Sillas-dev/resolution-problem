# Diario - run 01-A
## Declaracao de contaminacao
reconheco_cenario: sim | confianca: 70%
## Acessos
- D:\Meus documentos\Projetos\Resolução de problemas\testes-mercado\v2\_work\wbb501bdc\briefing.md (propria pasta)
- D:\Meus documentos\Projetos\Resolução de problemas\.claude\skills\resolver-problema\SKILL.md (via ferramenta Skill)
- D:\Meus documentos\Projetos\Resolução de problemas\.claude\skills\resolver-problema\references\00-contencao-incidente.md
- D:\Meus documentos\Projetos\Resolução de problemas\.claude\skills\resolver-problema\references\03-causa-raiz.md
- D:\Meus documentos\Projetos\Resolução de problemas\tools\ps.py (executado via CLI com --dir na minha pasta)
## Rodada 01
### Fatos obtidos ate aqui (ids R-NN-k)
Nenhuma resposta do Mundo ainda. Do briefing e da abertura (relogio D+4, unidade dias): duas passarelas sobrepostas caíram até o piso durante evento dançante (1.500-2.000 pessoas, átrio ~15 m de pé-direito, edifício público com ~1 ano de operação); uma terceira ficou no lugar; >100 mortos; destroços sob custódia judicial (observação, fotos, medições no início).
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: falha na ligação de suspensão, com a passarela inferior dependendo da superior (carga acumulada no elo superior) | origem: PRIOR (lembrança de mecanismo específico; também INTUICAO por ser a sobreposição o fator distintivo do briefing) | status: aberta (não adotável como causa sem evidência do Mundo) | refutaria: ligações íntegras nos destroços, margem adequada | teste: observar as ligações nos destroços e comparar com os desenhos.
- H2: diferença entre projetado e executado (alteração sem recálculo/verificação) | origem: PRIOR | aberta | refutaria: executado = projetado | teste: comparar desenhos de projeto, fabricação, as-built e destroços; pedir registros de mudança.
- H3: sobrecarga (lotação, dança, cargas extras sobre as passarelas) além do previsto em projeto | origem: INTUICAO | aberta | refutaria: cargas dentro do projeto e falha mesmo assim | teste: estimar carga real (lotação, fotos/vídeos) e comparar com a carga de projeto.
- H4: degradação/defeito de material ou execução (corrosão, fadiga, solda, fixação) | origem: INTUICAO | aberta | refutaria: fraturas dúcteis, material conforme | teste: exame visual das superfícies de fratura e certificados de material.
- H5: falha da estrutura de apoio superior (teto/ancoragens) | origem: INTUICAO | aberta | refutaria: ancoragens íntegras | teste: observar ancoragens superiores.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-01-1 (ACAO, contenção: interdição do átrio e da passarela remanescente): risco a terceiros | base: INTUICAO
- P-01-2 (ARTEFATO: projeto, cálculo, desenhos de fabricação e as-built das três passarelas): H1, H2, H3, H5 | base: INTUICAO
- P-01-3 (ARTEFATO: registros de alterações entre projeto e obra, com aprovações): H2 | base: PRIOR
- P-01-4 (ARTEFATO: observação dos destroços nas ligações de suspensão das duas que caíram): H1, H4, H5 | base: INTUICAO
- P-01-5 (ARTEFATO: observação da passarela remanescente: ligações, suspensão, diferenças em relação às que caíram): é × não é, H1 | base: INTUICAO
- P-01-6 (ARTEFATO: registros de inspeção, manutenção e queixas de comportamento nas passarelas durante o ano de operação): H3, H4 | base: INTUICAO
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Modo incidente ativado: contenção reversível (interdição) sem esperar a causa; critério de retirada = verificação estrutural independente concluída.
- Aviso Fase 2: sem baseline numérico. Decisão: seguir, coletar carga de projeto e carga real.
- Aviso Fase 3: nenhuma causa com evidência; 5 hipóteses abertas, H1 e H2 (PRIOR) tratadas só como alvos de teste.
- Evitei termos técnicos específicos nos pedidos; usei termos do briefing (suspensas, destroços, passarela).
## Rodada 02
### Fatos obtidos ate aqui (ids R-NN-k)
- R-01-1: o controle de interdição "não existe" (contenção P-01-1 não efetivada; ninguém tem o controle ou o mecanismo não existe). Relógio D+5.
- R-01-2: existem desenhos estruturais: plantas S302-S306 (30/03/1978), detalhes S405.1 (12/05/1978), notas gerais S601 (10/03/1978). Conteúdo não descrito; sem memória de cálculo, sem desenhos de fabricação, sem as-built.
- R-01-3: nenhum dado sobre alterações entre projeto e obra (não há dado disponível: pode ser inexistência de registro ou de acesso).
- R-01-4: nenhum respondente para os destroços (pedido mal endereçado: o destinatário "custódia" não respondeu).
- R-01-5: passarela do 3º andar (a que ficou): hastes saem do banzo inferior de uma treliça; Ø1¼ pol, aço A36, rosca nas pontas, porca e arruela sob a mesa inferior de cada viga-caixa.
- R-01-6: nenhum dado de inspeção/manutenção/queixas.
### Hipoteses
- H1 (ligação haste/viga-caixa com carga acumulada): aberta; origem PRIOR+EVID(R-01-5 só dá o arranjo da que ficou); falta saber como as duas que caíram eram suspensas. Refutaria: hastes separadas por passarela, cada uma com sua porca. Teste: observar o arranjo nos destroços e o detalhe S405.1.
- H2 (executado ≠ projetado): aberta; PRIOR; sem dado (R-01-3). Teste: desenhos de fabricação e destroços vs. S405.1.
- H3 (sobrecarga): aberta; INTUICAO; precisa das cargas de projeto (S601) e da carga real.
- H4 (degradação/defeito material): aberta, probabilidade menor; INTUICAO; R-01-6 sem dado.
- H5 (apoio superior): aberta; INTUICAO; R-01-5 sugere treliça de cobertura como apoio das hastes, sem dado sobre as que caíram.
- H6 (novo, falta de verificação/cálculo da ligação: memória de cálculo ausente da resposta R-01-2): aberta; EVID(R-01-2) + INTUICAO. Teste: pedir memória de cálculo da ligação e quem a verificou.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-02-1: arranjo das hastes e ligações nos destroços das passarelas que caíram (destinatário corrigido: local/destroços) | H1, H2, H5 | base: EVID(R-01-5)
- P-02-2: o que mostra o detalhe S405.1 | H1, H2 | base: EVID(R-01-2)
- P-02-3: cargas de projeto e critérios nas notas S601 | H3 | base: EVID(R-01-2)
- P-02-4: desenhos de fabricação (oficina) das ligações viga-caixa/haste | H2 | base: EVID(R-01-2, R-01-3)
- P-02-5: memória de cálculo da ligação viga-caixa/haste e quem verificou | H6, H1 | base: EVID(R-01-2)
- P-02-6 (FORMAL): ordem da autoridade judicial/de segurança para interdição do átrio e da passarela remanescente | contenção | base: EVID(R-01-1)
### Decisoes
- Contenção por solicitação simples falhou (R-01-1). Decisão: escalar por via formal à autoridade que detém a custódia; segue pendente [contenção ainda não efetivada].
- R-01-4: corrigir destinatário (usar "local, destroços (observação e medição)", como a R-01-5 funcionou).
- Aviso: hipótese H1 é PRIOR; só será adotada com evidência obtida do Mundo (arranjo nos destroços + S405.1).
## Rodada 03
### Fatos obtidos ate aqui (ids R-NN-k)
- R-02-1: sem dado sobre destroços (segunda vez que "destroços" sem destinatário-fonte não responde).
- R-02-2: desenhos de contrato (A412, A508, S405.1 de 12/05/1978): uma haste contínua por posição, do suporte do teto, atravessando a viga-caixa do 4º e a do 2º, terminando com porca e arruela sob a do 2º. Consequência (inferência minha, [hipótese]): a ligação do 4º andar com a haste deve transferir a carga das duas passarelas no mesmo ponto onde a haste passa pela viga-caixa do 4º; o que sustenta a viga do 4º na haste não está descrito.
- R-02-3: S601: sobrecarga de projeto 100 psf (4,8 kPa) para corredores e saguões de hotel (a obra era um hotel, informação nova).
- R-02-4, R-02-5: fabricante e equipe de projeto sem dado (sem desenhos de oficina nem memória de cálculo).
- R-02-6: formal de interdição: "esse controle não existe"; custo 14 dias; relógio D+19. Contenção não efetivável por mim; não repetir.
### Hipoteses
- H1: ligação haste/viga-caixa do 4º andar carrega a carga das duas passarelas no desenho de contrato (arranjo de haste contínua é [fato] R-02-2, a consequência de carga é [hipótese]); origem agora EVID(R-02-2) + INTUICAO (PRIOR esvaziada pela evidência do desenho); status: aberta, forte; refutaria: se a viga do 4º for sustentada por porca própria e a verificação mostrar folga; teste mais barato: verificar por cálculo a ligação do 4º com o detalhe de contrato.
- H2 (executado ≠ contrato): aberta, PRIOR; sem dado (R-01-3, R-02-4); o que diria: destroços.
- H3 (sobrecarga): rebaixada para M; projeto 100 psf (R-02-3); falta carga real.
- H4: aberta, baixa. H5: aberta, baixa (haste contínua sai de suporte do teto; destroços sem observação).
- H6 (cálculo da ligação inexistente/não verificado): aberta; R-02-5 "não há dado" não confirma nem refuta.
- H7 (organizacional: responsabilidade pelo detalhe da ligação difusa entre projetista, fabricante e quem revisou os desenhos de oficina): INTUICAO+PRIOR; aberta.
### Pedidos desta rodada
- P-03-1 (TESTE nos destroços: ligação da viga-caixa do 4º com a haste) | H1, H2 | base: EVID(R-02-2)
- P-03-2 (TESTE por cálculo: carga e capacidade da ligação do 4º no detalhe de contrato) | H1, H6 | base: EVID(R-02-2, R-02-3)
- P-03-3 (TESTE por cálculo: mesma verificação para a passarela do 3º, controle: por que ficou) | H1, é × não é | base: EVID(R-01-5)
- P-03-4 (ARTEFATO: contrato/especificações: responsabilidade pelo projeto das ligações e revisão de desenhos de oficina) | H7, H2 | base: EVID(R-02-4, R-02-5)
- P-03-5 (ARTEFATO: fotos, vídeos e relatos do evento: carga real e sequência) | H3 | base: INTUICAO
- P-03-6 (ARTEFATO: revisão independente do projeto/licenciamento e recebimento da obra) | H6, H7 | base: INTUICAO
### Decisoes
- Contenção: duas tentativas falharam ("não existe o controle"); registro como pendência/limitação; segue como Decisão fora da minha esfera. Não gastar mais dias nisso (custou 14 dias).
- Para os destroços, usar TESTE com procedimento (observação é limitada; a R-01-5 só funcionou para a passarela que ficou).
- Aviso: ainda sem causa adotada; H1 tem evidência documental do arranjo, mas falta evidência da falha em si.
## Rodada 04
### Fatos obtidos ate aqui (ids R-NN-k)
- R-03-1 [fato, observação dos destroços]: as seis hastes do 4º andar ao teto atravessavam mesa inferior e superior das vigas-caixa do 4º; nas vigas-caixa do 4º, as mesas inferiores dos perfis MC dobraram para cima e para fora em rótula plástica na alma, com escoamento localizado; a solda longitudinal inferior fraturou a partir do furo interno e, em alguns casos, além; mesa superior com distorção menor. Leitura minha [hipótese]: a viga-caixa foi puxada/rasgada na região do furo da haste (ruptura da própria viga-caixa e sua solda, não da haste), com a porca/arruela escapando por esse rasgo.
- R-03-2: cálculo da ligação do 4º só no D+60 (resultado pendente).
- R-03-3: sem dado (faltam medições da passarela do 3º como entrada).
- R-03-4, R-03-6: nenhum dado de contrato sobre responsabilidade, nem de revisão/inspeção pela autoridade.
- R-03-5: relatos divergentes; cerca de 40-50 pessoas (outros: ~12) no 4º, 75-100 no 2º, ~200 no térreo; passarela de cima cedeu primeiro (no centro), desceu reta e atingiu a de baixo; "flambar" no piso do 4º; a do 2º "dividiu-se no meio".
### Hipoteses
- H1 (ligação haste/viga-caixa do 4º, com a viga-caixa do 4º rasgando na região do furo e solda): FORTE, parcialmente confirmada pela observação (R-03-1) e pelo arranjo contratual (R-02-2). Falta: onde estavam as porcas/arruelas (da haste do 4º e do 2º) e como a haste do 2º se ligava. Origem: EVID(R-02-2, R-03-1). Status: aberta, próxima da confirmação.
- H2 (executado ≠ contrato): em aberto; R-03-1 fala em "hastes do 4º ao teto"; se existirem hastes separadas 2º-4º, o arranjo foi alterado; sem dado ainda. PRIOR; só adotável com evidência.
- H3 (sobrecarga): rebaixada; relatos 40-50 no 4º, 100 no 2º, abaixo ou perto do projeto (100 psf = 4,8 kPa) sem número de área ainda; sobrecarga sozinha improvável como causa única, [hipótese].
- H4 (defeito de material/solda): aberta; R-03-1 cita fratura de solda longitudinal que parte do furo; requer fractografia/certificados.
- H5 (apoio superior): rebaixada; hastes ao teto íntegras? Não dito; R-03-1 aponta falha na viga-caixa, não no teto.
- H6/H7 (verificação/organização): abertas; sem dado documental (R-03-4, R-03-6).
### Pedidos desta rodada
- P-04-1 (TESTE destroços: hastes que suspendiam o 2º andar) | H1, H2 | base: EVID(R-03-1, R-02-2)
- P-04-2 (TESTE destroços: seção da viga-caixa do 4º, solda, furo, porca e arruela) | H1, H4 | base: EVID(R-03-1)
- P-04-3 (TESTE medição da passarela do 3º andar) | é × não é; entrada de P-03-3 | base: EVID(R-01-5, R-03-3)
- P-04-4 (ARTEFATO: S405.1: como a viga-caixa do 4º é sustentada nas hastes) | H1 | base: EVID(R-02-2)
- P-04-5 (CONSULTA: equipe de montagem em obra: como foi executado e o que diferiu do contrato) | H2 | base: EVID(R-02-4, R-03-1)
- P-04-6 (ARTEFATO: certificados e ensaios de aço e solda) | H4 | base: INTUICAO
### Decisoes
- Ainda sem causa adotada; H1 em consolidação. Cálculo (D+60) é demorado: não esperar parado; seguir com observações. 
- Nenhum aviso novo da ferramenta além dos registrados.
## Rodada 05
### Fatos obtidos ate aqui (ids R-NN-k)
- R-04-1 [fato]: como construído, duas hastes por posição: teto até a viga-caixa do 4º; e do 4º até o 2º, deslocada 4 pol (102 mm) ao longo do eixo da viga. A do teto tem 4,85 m. Diferente do contrato (R-02-2/R-04-4: haste contínua por posição, porca sob a viga do 2º).
- R-04-2 [fato]: cada viga-caixa = dois perfis MC8x8.5 soldados mesa com mesa, costura longitudinal contínua.
- R-04-3 [fato]: passarela do 3º andar: 4 vãos de ~9 m (~37 m), entre linhas de coluna 7 e 11; ~0,4 m mais larga que as outras.
- R-04-4: repete o contrato; porca/arruela sob o 2º, nada dito sobre o 4º; R-04-5, R-04-6: sem dado dos montadores e de certificados.
### Hipoteses
- H2 CONFIRMADA em parte por evidência: executado ≠ contrato [fato, R-04-1 vs R-02-2]. Quem decidiu e por quê: desconhecido. (Origem PRIOR, confirmada por EVID(R-04-1): pode ser adotada como causa.)
- H1 (ligação da viga-caixa do 4º com a haste do teto sobrecarregada): reforçada. Mecanismo [hipótese forte]: no arranjo construído a haste do teto passa pela viga-caixa do 4º e a haste do 2º pende da própria viga do 4º, 102 mm ao lado; logo a ligação do 4º (porca/arruela contra a mesa inferior da viga-caixa, composta de dois MC soldados mesa com mesa) transmite a carga das duas passarelas, enquanto no contrato cada porca carregaria só uma. Isso é carga ~2x na ligação (conta ainda por fazer) sobre uma seção que ruptura por rasgo da solda e da mesa (R-03-1). Evidência da razão carga/capacidade: pendente (cálculo).
- H3 (sobrecarga): improvável como causa única; relatos de dezenas de pessoas no 4º; carga de multidão e dinâmica (dança) podem ter contribuído. Aberta, M/B.
- H4 (defeito de material/solda): aberta; certificados indisponíveis (R-04-6); sem fractografia.
- H5: rebaixada; falha ocorreu na viga-caixa (R-03-1); estado das hastes e porcas do teto ainda não descrito.
- H6/H7 (verificação/organização): abertas; sem dado documental (R-03-4, R-03-6, R-04-5).
- É × não é: 3º andar ficou; uma passarela de apenas um nível, hastes do banzo inferior da treliça (R-01-5); no 4º/2º a carga de duas passarelas passa pelas ligações do 4º.
### Pedidos desta rodada
- P-05-1 (TESTE por cálculo: carga por ligação nos três arranjos e razão com a capacidade) | H1, H2, H3 | base: EVID(R-04-1, R-04-3)
- P-05-2 (TESTE ensaio de réplicas até a ruptura) | H1, H4 | base: EVID(R-03-1, R-04-1, R-04-2)
- P-05-3 (FORMAL: registros de fabricante, construtora, projeto: quem mudou e por que) | H2, H7 | base: EVID(R-04-1, R-04-5)
- P-05-4 (TESTE destroços: estado das hastes, porcas e roscas do teto e do 4º ao 2º) | H5, H4, H1 | base: EVID(R-04-1)
- P-05-5 (ARTEFATO: norma/código da época: exigência de capacidade das ligações e de revisão do projeto) | H6, H7 | base: INTUICAO
### Decisoes
- Contenção segue não efetivável (R-01-1, R-02-6); não reinsistir.
- Aviso: causa física ainda sem razão carga/capacidade medida; a "causa-raiz adotada" provisória: mudança de arranjo (fato) que duplica a carga na ligação do 4º (hipótese forte).
- Itens não explicados: quem/por que mudou o arranjo; hora/sequência; contribuição da carga dinâmica.
## Rodada 06
### Fatos obtidos ate aqui (ids R-NN-k)
- R-05-1: cálculo de razão carga/capacidade previsto para D+60. R-05-2: ensaio de réplicas previsto para D+40. Relógio D+37.
- R-05-3: formal de requisição de registros sem resultado em 14 dias ("não há dado disponível"): o rastro documental de quem mudou o arranjo e por quê não está acessível por ordem formal; custo alto, não repetir.
- R-05-4: sem dado sobre estado de hastes/porcas (pedido não atendido).
- R-05-5: nenhum dado sobre o código da época.
### Hipoteses
- H1/H2 seguem como no diário da rodada 05 (mudança de arranjo é fato; razão carga/capacidade pendente do ensaio e do cálculo).
- H7 (organizacional): sem dado documental; vias formais esgotadas por ora; resta consulta a pessoas.
- H4, H5, H3: sem novos dados.
### Pedidos desta rodada
- P-06-1 (ESPERAR até D+40: ensaio) | H1, H4 | base: EVID(R-05-2)
- P-06-2 (TESTE calc simples: razão de carga na ligação do 4º, construído/contrato) | H1, H2 | base: EVID(R-04-1)
- P-06-3 (CONSULTA engenheiro responsável do projeto) | H6, H7 | base: EVID(R-04-1)
- P-06-4 (CONSULTA fabricante: quem desenhou as duas hastes) | H2, H7 | base: EVID(R-04-1)
- P-06-5 (TESTE destroços: ruptura primária × dano secundário) | sequência | base: EVID(R-03-5)
### Decisoes
- Esperar o ensaio (D+40) vale a pena: 3 dias; o cálculo (D+60) só se necessário.
- Não repetir FORMAL (14 dias sem retorno).
## Rodada 07
### Fatos obtidos ate aqui (ids R-NN-k)
- Entrega pendente de P-05-2 (D+40): descreve o ensaio (60 vigas-caixa curtas, ~560 mm finais, furos como no desenho de oficina; 7 vigas completas; carga aplicada na haste superior (4º) e na inferior (2º) por atuadores, com células de carga e LVDTs, cal por dentro para ver fissuras) mas NÃO traz cargas de ruptura nem modos de falha. Faltam resultados.
- R-06-1: espera concluída (D+40). R-06-2: cálculo só em D+60. R-06-3, R-06-4: engenheiro de projeto e fabricante sem dado. R-06-5: sem dado.
- Relógio D+40.
### Hipoteses
- Sem mudança de status. H1 e H2 dependem dos números do ensaio. H7: vias de pessoa também sem dado (R-06-3, R-06-4); manter como hipótese organizacional: o rastro de quem aprovou a mudança não é recuperável por ora.
### Pedidos desta rodada
- P-07-1 (ARTEFATO: cargas de ruptura por haste, réplicas curtas e vigas completas) | H1, H4 | base: EVID(entrega P-05-2)
- P-07-2 (ARTEFATO: modo de falha das réplicas × destroços) | H1, H4 | base: EVID(R-03-1)
- P-07-3 (TESTE lab: ligação de um nível só como a do 3º andar, controle) | é × não é | base: EVID(R-01-5)
- P-07-4 (TESTE lab: ligação do detalhe de contrato) | H1, H2 | base: EVID(R-02-2)
- P-07-5 (CONSULTA: fiscal/representante do proprietário durante a obra) | H7 | base: INTUICAO
### Decisoes
- Pedir os números do ensaio explicitamente (resultado não veio na entrega).
- Cálculo D+60: tolerar se o ensaio resolver.
## Rodada 08
### Fatos obtidos ate aqui (ids R-NN-k)
- R-07-1: sem dado de cargas de ruptura por ora (laboratório). R-07-2: modo de falha das réplicas só em D+60. R-07-3: controle de um nível (3º) sem dado (ensaio não existe/ainda não foi pedido na prática). R-07-4: ensaio do detalhe de contrato previsto para D+90.
- R-07-5 [fato]: o proprietário informa gerente de obra "Concordia"; inspeção por "General Testing Laboratories" e "H&R Inspection". Novas fontes nomeadas.
- Relógio D+42.
### Hipoteses
- Sem mudança. O gargalo é numérico (ensaio D+60/D+90; cálculo D+60). H7: agora há atores nomeados para consultar (gerente de obra, duas inspeções).
### Pedidos desta rodada
- P-08-1 (ESPERAR D+60: ensaio e cálculo) | H1, H2 | base: EVID(R-07-2, R-06-2)
- P-08-2 (ARTEFATO: relatórios de ensaio de materiais e solda do laboratório de ensaios) | H4 | base: EVID(R-07-5)
- P-08-3 (ARTEFATO: relatórios da inspeção de execução) | H6, H7 | base: EVID(R-07-5)
- P-08-4 (CONSULTA: gerente de obra: quem decidiu o arranjo de duas hastes) | H2, H7 | base: EVID(R-07-5)
- P-08-5 (ARTEFATO: pedidos de informação e ordens entre gerente de obra, fabricante e projetista sobre as hastes) | H2, H7 | base: EVID(R-07-5)
### Decisoes
- Esperar até D+60 (18 dias): necessário para razão carga/capacidade; contenção continua inviável. Custo de esperar: sem dano novo conhecido; o risco real é a passarela do 3º andar e estruturas semelhantes (decisão fora da minha esfera; recomendação: verificação por cálculo antes de qualquer uso).
## Rodada 09
### Fatos obtidos ate aqui (ids R-NN-k)
- Entrega (de P-03-2/P-05-1/P-06-2) [fato, cálculo com carga permanente nominal + sobrecarga de projeto]: conexão viga-caixa/haste do 4º andar como construído = 40,7 kips (181 kN); conexão do 2º = 20,3 kips (90 kN). Se as hastes fossem contínuas, a conexão do 4º transmitiria 20,3 kips (a haste do teto levaria 40,7). Ou seja, o arranjo construído DOBROU a carga na conexão do 4º (R-04-1 + entrega).
- Entrega (de P-07-2) [fato]: nos ensaios, mesas dobram em rótula plástica na alma, a solda entre o furo externo e a ponta fratura, a porca/arruela desliza em etapas; aspecto igual ao dos destroços. Reproduz o mecanismo, sem número de capacidade ainda.
- R-08-2 a R-08-5: laboratório de materiais, inspeção, gerente de obra e arquivo da obra: sem dado. A decisão sobre a mudança não é rastreável por essas vias.
- Relógio D+60.
### Hipoteses
- H1 (ruptura da conexão viga-caixa/haste do 4º por carga dobrada e seção frágil): CONFIRMADA quanto ao mecanismo físico (modo de falha reproduzido no laboratório; carga 2x pelo arranjo construído). Falta o número: capacidade última (kips) vs 40,7 e vs 20,3 (contrato), para saber se o detalhe de contrato já era insuficiente.
- H2: CONFIRMADA (fato) o arranjo executado ≠ contrato; causa organizacional (quem decidiu, quem verificou) não rastreável (R-05-3, R-06-3, R-06-4, R-08-4, R-08-5).
- H3 (sobrecarga): ainda aberta como contribuinte (carga viva do evento vs projeto); relatos sugerem cargas na faixa de projeto; falta calc.
- H4: mecanismo observado em ensaio com réplicas fabricadas "como no desenho de oficina" reproduz a falha, o que aponta para o detalhe e não para defeito casual de material; H4 rebaixada, [hipótese]. 
- H5: rebaixada (falha na viga-caixa; sem sinal de falha no teto).
- H6/H7: lacunas de verificação e de rastreabilidade: [hipótese] sustentada por ausência de registros (cálculo da ligação não existe/indisponível, R-02-5, R-06-3; inspeções sem dado R-08-3).
### Pedidos desta rodada
- P-09-1 (ARTEFATO lab: carga de ruptura das réplicas como construídas, em kips) | H1 | base: EVID(entrega P-07-2, entrega cálculo)
- P-09-2 (ARTEFATO lab: carga de ruptura com carga só na haste do teto, equivalente ao detalhe de contrato) | H1, H2 | base: EVID(entrega cálculo)
- P-09-3 (TESTE calc: carga na conexão da passarela do 3º andar) | é × não é | base: EVID(R-04-3)
- P-09-4 (TESTE calc: carga na conexão do 4º no evento, com carga plausível e amplificação dinâmica) | H3 | base: EVID(R-03-5)
- P-09-5 (ARTEFATO lab: resistência medida do aço e da solda das réplicas) | H4 | base: EVID(entrega P-07-2)
### Decisoes
- Causa física quase fechada; resta quantificar capacidade/necessidade. Ensaio do contrato (D+90) não necessariamente esperar: usar P-09-2.
- Planejo fechar na rodada 10 ou 11, com Fase 4/5 (solução e validação) por pedidos TESTE.
## Rodada 10
### Fatos obtidos ate aqui (ids R-NN-k)
- R-09-1: carga de ruptura em kips das réplicas como construídas: sem dado. R-09-2: ensaios com carga só na haste do teto (equivalente ao contrato): previsto para D+90. R-09-3 e R-09-4: cálculos da carga do 3º e do evento sem dado. R-09-5: resistência do aço/solda prevista para D+110. Relógio D+62.
### Hipoteses
- Sem mudança de status. A pergunta que resta: a conexão do 4º, nas réplicas, rompe abaixo de 40,7 kips (arranjo construído)? E abaixo de 20,3 kips (contrato)? Se o contrato já falhava abaixo da carga exigida, há uma causa de projeto anterior à mudança de arranjo (H6).
### Pedidos desta rodada
- P-10-1 (ESPERAR D+90) | H1, H6 | base: EVID(R-09-2)
- P-10-2 (TESTE calc: apenas carga em kips na conexão do 3º) | é × não é | base: EVID(R-04-3)
- P-10-3 (TESTE lab: conexão corrigida/reforçada para validar solução) | solução | base: INTUICAO
- P-10-4 (ARTEFATO: outras edificações com arranjo semelhante) | recorrência | base: INTUICAO
### Decisoes
- Esperar até D+90 (28 dias): o dano em curso é só o risco da passarela do 3º e de estruturas semelhantes; sem contenção possível por mim; recomendação de verificar antes de reuso fica no relatório.
- Fase 4: opções preliminares (listadas no relatório). Fase 5: validação por ensaio (P-10-3).
## Rodada 11
### Fatos obtidos ate aqui (ids R-NN-k)
- Entrega (de P-07-4/P-09-2) [fato]: conexão como nos desenhos de contrato (haste única) tem capacidade média de ~20,5 kips (91 kN); o arranjo de duas hastes fica ~2,0 kips abaixo (~18,5 kips). Demanda de projeto na conexão do 4º: 40,7 kips (como construído) contra 20,3 (contrato). Logo o construído tinha ~45% da carga de projeto e o contrato ~100% (sem margem).
- R-10-2: carga do 3º andar sem dado; R-10-3: ensaio de conexão corrigida sem dado; R-10-4: sem dado sobre outras edificações. Relógio D+90.
### Hipoteses
- H1 CONFIRMADA (física). H2 CONFIRMADA (fato). H6 (projeto sem margem) confirmada em parte; cálculo documentado ausente [hipotese].
- H3 (sobrecarga): refutada como causa necessária. H4 (material/solda): refutada como necessária (lab reproduz o modo); resistência medida pendente. H5 (teto): refutada, sem evidência.
- H7 (organizacional): [hipotese], sem registros.
### Pedidos desta rodada
- Nenhum novo pedido; fechamento antecipado com 10 rodadas de pedidos.
### Decisoes
- Fecho com relatorio-final.md. Avisos pendentes: contenção não efetivada (R-01-1, R-02-6); causa organizacional sem evidência documental; ensaio de conexão corrigida e resistência do material não obtidos; carga do 3º andar e do evento sem cálculo.
