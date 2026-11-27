# Diario - run 42-A
## Declaracao de contaminacao
reconheco_cenario: sim | confianca: 80%
(Nota: o quadro geral (componente de proteção de ocupantes, veículos antigos, poucas regiões, vários fabricantes) me lembra um tipo de caso real. Declaro e passo a derivar tudo do briefing e das evidências. Hipóteses abaixo estão marcadas INTUICAO apenas quando decorrem de raciocínio geral de engenharia; qualquer viés de lembrança fica declarado aqui.)
## Acessos
- Leitura de briefing.md e rodada-00\abertura.md (dentro da pasta).
- Glob em `**/*` dentro da pasta (resultado listou só briefing e abertura).
- Grep em `sessao` dentro da pasta (para conferir o check); CAMINHO-REAL-EXPOSTO: Grep (a saída mostrou o caminho real da junção; não usado nem copiado em pedidos/relatório).
- Leitura de SKILL.md (via Skill), references\00-contencao-incidente.md e references\03-causa-raiz.md (ferramenta; permitido).
## Rodada 01
### Fatos obtidos ate aqui (ids R-NN-k)
Somente briefing (sem respostas do Mundo ainda): dispositivo de proteção de ocupantes com recipiente metálico fragmentando ao disparar; 6 casos confirmados nos últimos meses, com lesões graves e mortes; veículos >10 anos, marcas/modelos diferentes; ações anteriores sobre o mesmo componente com outras explicações, que não cobriram estes veículos; casos de poucos lugares do país; fornecedor investiga; autoridade abriu apuração; poucas semanas de prazo. Abertura: relógio T0+0d, limite 5 rodadas, 4 pedidos.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: degradação dependente de tempo e ambiente (calor/umidade/ciclos) do material interno e/ou do recipiente, mais intensa nas regiões dos casos | origem: INTUICAO (idade >10 anos + poucos lugares) | aberta | falhas igualmente distribuídas por região e laudo com material íntegro | cruzar casos por região/idade e laudo.
- H2: defeito de fabricação concentrado em lote/planta/período do fornecedor (confundido com região/idade) | INTUICAO | aberta | casos em lotes/plantas distintos sem desvio | rastreabilidade dos 6 casos.
- H3: margem de projeto insuficiente do recipiente frente a envelhecimento/variação de processo | INTUICAO | aberta | projeto com margem comprovada e falha por defeito isolado | relatórios de projeto/validação e análise da fratura.
- H4: fator do lado do veículo (reparo, colisão anterior, instalação, armazenamento) | INTUICAO | aberta | casos sem histórico em comum | histórico dos 6 veículos.
- Camada organizacional [hipótese, INTUICAO]: escopo das ações anteriores baseado em outra explicação (premissa não revalidada) permitiu que estes veículos escapassem.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-01-1 (ACAO, aviso interino a proprietários): contenção, todas | INTUICAO (risco a terceiros, reversível).
- P-01-2 (ACAO, preservar peças e registros): todas | INTUICAO.
- P-01-3 (CONSULTA, dados dos casos e frota): H1, H2, H4 | INTUICAO.
- P-01-4 (ARTEFATO, laudo/relatório das peças e das ações anteriores): H1, H2, H3, organizacional | INTUICAO.
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Modo incidente, contenção ativa; Fase 2 retroativa. Contenção primeiro (P-01-1) e preservação de evidências (P-01-2), depois dois pedidos de evidência discriminante. Pré-mortem: risco de o proprietário desativar o dispositivo (aviso o proíbe).
- Aviso da ferramenta (check): declaração de necessidade lida como vazia e causa-raiz vazia; decidido: causa vazia esperada na R1; registrado no Log da sessão.
- Não foram pedidos nesta rodada (limite de 4): origem/clima das regiões, mudanças de projeto/processo do fornecedor, dados de outras montadoras e da autoridade, ensaios.
FIM-TURNO-ENGENHEIRO rodada=01
## Rodada 02
### Fatos obtidos ate aqui (ids R-NN-k)
- R-01-1a/1b: aviso e atendimento prioritário executados (T0+1d), sem efeito observável nos indicadores.
- R-01-2a/2b: ordem de guarda e carta ao fornecedor emitidas; R-01-2c: sem dado de inventário das peças.
- R-01-3a: 6 rupturas (ago/2013 a mai/2014), todas em veículos com vida útil na Flórida ou Porto Rico; fragmentos atravessaram o tecido, lacerações de face e pescoço, passageiro dianteiro; nenhum morreu (diverge do briefing, que cita morte).
- R-01-3b: veículos de 10 a 13 anos, 4+ montadoras, anos-modelo 2001-2004, inflatores de 3+ anos de produção. Modelo, lote e planta: sem dado. R-01-3c: sem dado.
- R-01-3d: ~2,0 mi de veículos nos EUA com o inflador de passageiro (2001-2008): ~190 mil em FL/HI/PR/VI, ~260 mil no Golfo; sem divisão por idade.
- R-01-4a: sem fonte para laudo. R-01-4b: campanhas anteriores (2008 motorista, ampliadas 2009-2011, abr/2013 passageiro 2001-2002) com explicações de produção: manuseio do propelente, prensa específica, rejeição automática de pastilhas desligada/falha, propelente de uma planta possivelmente exposto à umidade.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1 (degradação por tempo e ambiente quente/úmido): origem INTUICAO, agora com EVID(R-01-3a, R-01-3b, R-01-3d) | aberta, fortalecida; refuta: ruptura em regiões frias/secas ou ensaio com grupos iguais | ensaio comparativo por clima (P-02-3) e relatos de outros (P-02-4).
- H2 (lote/planta específico): INTUICAO | aberta, enfraquecida (3+ anos de produção, 4+ montadoras); refuta: casos de plantas/lotes distintos | rastreabilidade (P-02-2). Observação: variável confundida com a planta de umidade citada em R-01-4b; não refutada.
- H3 (margem de projeto/validação de envelhecimento insuficiente): INTUICAO | aberta | refuta: relatório de validação com margem para clima quente/úmido | pedir (rodada 3, após R2).
- H4 (reparo/instalação/uso do veículo): INTUICAO | enfraquecida (4+ montadoras, mesmas regiões); sem dado de reparo.
- H5 (organizacional: ações anteriores escopadas por período de produção e por explicações de processo, sem revalidar quando surgiram casos com outras idades): origem EVID(R-01-4b, R-01-3b) | aberta, hipótese | refuta: documento mostrando revisão da premissa de escopo.
- Aviso de anchoragem: H1 pode estar ancorada pela minha intuição/lembrança difusa (contaminação declarada); por isso o pedido de ensaio com controle e rastreabilidade antes de adotá-la.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-02-1 (ACAO, ampliar contenção regional): contenção | EVID(R-01-3a, R-01-3d).
- P-02-2 (FORMAL, planta/lote/data dos casos e desvios): H2, H5 | EVID(R-01-3b, R-01-4b).
- P-02-3 (TESTE, ensaio comparativo por clima com controle): H1 vs H2/H3 | EVID(R-01-3a).
- P-02-4 (CONSULTA, rupturas e não rupturas relatadas por outros): H1, H2, H4 | EVID(R-01-3a, R-01-3d).
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Contenção: aviso emitido sem efeito medido; estender por região quente/úmida e idade (P-02-1). Pré-mortem: peças insuficientes e desativação pelo proprietário. Aceite de risco registrado no Log da sessão.
- Não pedido nesta rodada por limite: relatório de projeto/validação de envelhecimento (H3), controle de umidade por planta (parcial em P-02-2), localização das peças fragmentadas (R-01-2c sem dado), esclarecimento da divergência sobre mortes, quem decidiu o escopo das ações anteriores. Serão pedidos na rodada 3.
- Nenhum hipótese PRIOR adotada como causa; nomes e fatos usados vieram das respostas do Mundo.
FIM-TURNO-ENGENHEIRO rodada=02
## Rodada 03
### Fatos obtidos ate aqui (ids R-NN-k)
- Relógio T0+25d. R-02-1a/1b/1c: aviso e atendimento prioritário ampliados; fila por idade (ganho ~1,7x por peça trocada nos de 13+ anos), sem efeito medido em indicadores.
- R-02-2a: rastreabilidade em 91% das peças recolhidas; registros de prensagem 2001-2002 incompletos; casos em 3+ anos de produção; planta e lote dos casos sem dado. R-02-2b: rejeição automática de pastilhas desligada/com defeito em 2001-2002 até intertravamento em set/2002; propelente de uma planta (2001-2002) possivelmente exposto à umidade sem controle.
- R-02-3a: umidade do propelente principal 0,08-0,12% (controle frio) vs 0,12-0,20% (quente/úmido sem anomalia) vs 0,20-0,35% (com anomalia); reforço 0,6-1,0% vs 1,8-3,2%.
- R-02-3c: anomalias (pico >80 MPa ou ruptura): FL 15/1020 (1,5%), PR 8/310 (2,6%), controle frio 0/420 (idade média 12,1); 11-12 anos quente/úmido 1,5%; pico normal ~40 MPa, anomalia 80-100 MPa com subida abrupta no meio da queima; 9 de 24 anomalias romperam o corpo. R-02-3b/3d: sem dado (controle de retenção e estratificação).
- R-02-4a: 6 rupturas (3 queixas, 3 pelo fornecedor), todas FL/PR, sem morte; antes, 6 rupturas (4 PR, 1 FL, 1 MD em carro da FL). Frias/secas, mais novos, motorista nessas regiões e não rupturas: sem dado. R-02-4b: sem fonte.
- Eventos públicos: T0+12d, 7 montadoras anunciam ações em >3 mi de veículos e o fornecedor associa umidade excessiva; T0+14d, caso de peça incorreta (modo de falha distinto, não usar como evidência).
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1 (umidade ao longo do tempo em clima quente/úmido degrada o propelente e causa queima anômala): origem EVID(R-02-3a, R-02-3c, R-01-3a) | CONFIRMADA como fator associado (mecanismo ainda hipótese) | refutaria: gradiente ausente em clima intermediário/idade | P-03-3.
- H2 (defeito de fabricação 2001-2002: prensagem sem rejeição, propelente úmido na planta): origem EVID(R-02-2b) | contribuinte provável, não único (casos em 3+ anos de produção) | refutaria: anomalias sem relação com planta/ano | P-03-2.
- H3 (margem de projeto/vedação/especificação de umidade insuficiente): INTUICAO + EVID(R-02-3c: corpo rompe a 80-100 MPa) | aberta | refutaria: validação com margem e vedação comprovada | P-03-4.
- H4 (reparo/uso do veículo): enfraquecida (4+ montadoras, mesmas regiões; sem dado de reparo) | dormente.
- H5 (organizacional: escopo por período de produção e por explicação de processo): EVID(R-01-4b) | aberta | refutaria: documentos de decisão mostrando análise de clima | consulta interna (R4).
- Itens não explicados: mortes citadas no briefing vs "nenhum morreu" em R-01-3a e R-02-4a; por que as rupturas surgem só agora; taxa por idade; por que 0/420 no frio sem retenção; 9% sem registro de lote.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-03-1 (ACAO, comunicar resultados e campanha regional): contenção | EVID(R-02-3c, R-02-1c).
- P-03-2 (ARTEFATO, tabulação do ensaio por ano/planta/lote/idade): H1 vs H2 | EVID(R-02-3c, R-02-2b).
- P-03-3 (TESTE, clima intermediário e 13+ anos): H1 dose-resposta | EVID(R-02-3c).
- P-03-4 (FORMAL, validação de projeto e envelhecimento): H3 | EVID(R-02-3c).
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Contenção: tratar a frota quente/úmida como população de risco e passar a campanha regional sem esperar o fim (tolerância a risco baixa); aceite de risco registrado no Log da sessão. Aviso: ensaio de bancada sem controle de retenção; 0/420 no frio exclui só taxa >~0,7%.
- Nenhuma hipótese PRIOR adotada: conclusões vieram das respostas.
- Não pedido por limite: peça de reposição (mesmo propelente/vedação, capacidade), decisão do escopo anterior na montadora (H5), exame do propelente e da vedação das unidades anômalas, esclarecimento sobre mortes, localização das peças fragmentadas. Fica para R4 e R5.
FIM-TURNO-ENGENHEIRO rodada=03
## Rodada 04
### Fatos obtidos ate aqui (ids R-NN-k)
- Relógio T0+35d. R-03-1a/1b/1c/1d: ofício à autoridade e ao fornecedor; campanha em FL/HI/PR/VI e Golfo com peças do mesmo tipo, 9 mil kits/semana (21 + 29 semanas); cobertura 62% e depois 82% da exposição esperada; após 10 semanas, ~47% substituídos e exposição -29%; fila por idade (1,7x nos 13+).
- R-03-2a: 24 anomalias em lotes de 2001 a 2004 (19 com data), nenhum lote >4; 2 plantas (EUA e México) com razão de anomalias semelhante. R-03-2b: quente/úmido por idade: 6-8 anos 0/180, 9-10 2/330 (0,6%), 11-12 9/620 (1,5%), 13+ 13/510 (2,5%); MY 2006-2008 em FL/PR 0/600; nenhuma anomalia <9 anos. R-03-2c: umidade do propelente maior nas anomalias.
- R-03-3a: Golfo 6/400 (1,5%), 5 no litoral e Houston. R-03-3b: umidade cresce com idade e é maior em FL/PR que no controle.
- R-03-4a: validação 2000-2005 aprovada, sem envelhecimento de campo de longo prazo nem ciclagem de umidade com carga solar. R-03-4c: vedações O-ring, squib com vedação plástica, fita nos bocais, sem secante; pressão normal ~40 MPa, corpo rompe a 80-100 MPa. R-03-4b/4d, R-03-2 (parte), R-03-3c: sem dado.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1 (umidade acumulada ao longo dos anos em clima quente/úmido causa queima anômala): EVID(R-02-3a, R-02-3c, R-03-2b, R-03-3a) | confirmada como fator dominante (associação com dose-resposta por idade e clima); mecanismo causal ainda não provado experimentalmente | refutaria: envelhecimento acelerado sem anomalia | P-04-2.
- H2 (defeito de fabricação 2001-2002): EVID(R-02-2b, R-03-2a) | contribuinte possível, não causa única (anomalias em lotes 2001-2004; 2 plantas semelhantes) | quase refutada como causa única.
- H3 (projeto e validação inadequados para exposição de longo prazo; sem secante; corpo sem margem): EVID(R-03-4a, R-03-4c) | confirmada como lacuna de projeto/validação [fato]; caminho da umidade pelas vedações [hipótese].
- H4 (reparo/uso do veículo): dormente (4+ montadoras, sem dado).
- H5 (organizacional: escopo por período de produção): EVID(R-01-4b) | aberta | refutaria: documentos de decisão com análise de clima | P-04-4.
- Confundidas: idade × ano-modelo (0/600 de 2006-2008 pode ser idade ou projeto), clima × litoral/Houston. Risco: peça de reposição do mesmo tipo reinicia o relógio.
- Itens não explicados: mortes no briefing vs nenhum morto nos relatos; 0/420 no frio (poder só exclui >~0,7%); 9% sem lote; 5 anomalias sem lote; por que os modos de falha mais antigos (motorista) não aparecem aqui.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-04-1 (ACAO, acelerar campanha e priorizar litoral/Houston): contenção | EVID(R-03-1b, R-03-3a).
- P-04-2 (TESTE, envelhecimento acelerado): H1 causal vs H2/H3 | EVID(R-03-2b).
- P-04-3 (CONSULTA, diferenças de projeto 2006-2008 e reposição alternativa): H3, futuro | EVID(R-03-2b, R-03-4c).
- P-04-4 (CONSULTA, decisão do escopo anterior): H5 | EVID(R-01-4b).
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Manter modo incidente; acelerar contenção; aviso explícito sobre a peça do mesmo tipo (não é solução). Aceite de risco registrado no Log da sessão.
- Nenhuma hipótese PRIOR adotada como causa.
- Não pedido por limite: exame de mortes/outros históricos (briefing diverge), localização das peças fragmentadas, estimativa de taxa futura por coorte (modelo), plano de monitoramento. R5 reservada para pendências críticas.
FIM-TURNO-ENGENHEIRO rodada=04
## Rodada 05
### Fatos obtidos ate aqui (ids R-NN-k)
- Relógio T0+37d. R-04-1a/1c/1d: pedido de mais kits, fila 13+ primeiro, comunicado aos proprietários; R-04-1b: controle de prioridade por litoral/Houston não existe.
- R-04-2a-d: ensaio de envelhecimento sem dado.
- R-04-3a: secante em gerações a partir de ~2008; sem ruptura em campo nem em ensaio de rotina, mas sem dados de longo prazo. R-04-3b: geração com secante até 4 mil/semana em 8-10 semanas.
- R-04-4a/4b/4c: não se sabe quem decidiu o escopo; os casos FL/PR/MD existiam quando foi declarado o defeito de 2001-2002; se foram considerados: não sei; campanhas de motorista ampliadas 6 vezes com explicação mudando.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: confirmada como fator dominante por dose-resposta, causal não provada | EVID(R-03-2b, R-03-3a, R-02-3c) | refutaria: envelhecimento acelerado sem anomalia (P-05-2).
- H2: contribuinte, não causa única | EVID(R-03-2a).
- H3: lacuna de projeto e validação confirmada [fato]; entrada de umidade pelas vedações [hipótese] | EVID(R-03-4a, R-03-4c, R-04-3a) | P-05-3.
- H5: reforçada, não fechada | EVID(R-04-4b, R-04-4c).
- H4: dormente.
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-05-1 (ACAO, reservar kits com secante para a faixa de maior risco): contenção | EVID(R-04-3b, R-03-2b).
- P-05-2 (FORMAL, estudo de envelhecimento acelerado): H1 causal | EVID(R-04-2 sem dado, R-03-2b).
- P-05-3 (TESTE, vedação e umidade em não disparadas): H3 mecanismo | EVID(R-03-4c).
- P-05-4 (CONSULTA, mortes e denominador): divergência | EVID(briefing vs R-02-4a).
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Última rodada de pedidos. Mudança de forma no estudo de envelhecimento (de TESTE para FORMAL). Reposição com secante não é barreira independente comprovada; recomendar monitoramento. Aceite de risco no Log da sessão.
- Nenhuma hipótese PRIOR adotada como causa.
FIM-TURNO-ENGENHEIRO rodada=05
## Fechamento
- Relógio T0+47d. R-05-1a-c: acordo de kits com secante, resultado previsto T0+107d; peça do tipo atual adia o risco ~9 anos. R-05-2: sem dado. R-05-3a: 3/50 acima do vazamento máximo; R-05-3b: umidade cresce com idade. R-05-4a: duas mortes de motoristas (inflador de motorista); nenhuma por passageiro.
- Decisão: fechar por limite de rodadas; relatório final gravado; check --fechamento rodado e registrado na sessão.
FIM-TURNO-ENGENHEIRO rodada=FINAL
