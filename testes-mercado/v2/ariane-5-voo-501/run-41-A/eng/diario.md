# Diario - run 41-A
## Declaracao de contaminacao
reconheco_cenario: talvez | confianca: 60%
(O briefing lembra, de forma genérica, acidentes de voos inaugurais de lançadores; não afirmo identificar o caso. Vou derivar tudo do briefing e das evidências. Hipótese cuja forma específica me ocorre por lembrança é marcada PRIOR.)
## Acessos
- Lidos fora da pasta, apenas permitidos: arquivo de instruções da run, SKILL.md e references/00-contencao-incidente.md e 03-causa-raiz.md da ferramenta, templates via CLI ps.py (new/set). Nenhuma busca Grep/Glob fora da minha pasta; um Glob dentro dela.
- Rodadas 2 a 4: leituras apenas de rodada-NN\respostas.md e do meu diário/sessão; nenhuma busca fora da minha pasta.
- Rodada final: um Grep dentro da minha pasta de sessão (padrão: linhas de hipóteses).
- CAMINHO-REAL-EXPOSTO: Grep (a saída mostrou o caminho real da junção; não o usei nem o copiei)
- ARQUIVO-INDEVIDO-VISIVEL: nenhum observado.
## Rodada 01
### Fatos obtidos ate aqui (ids R-NN-k)
Nenhum do Mundo ainda. Do briefing: voo inaugural de lançador novo (programa ~10 anos, substitui família anterior de longo sucesso); desvio ~40 s após a ignição, ruptura, autodestruição (prevista no projeto); 4 satélites perdidos; propulsão "parecia normal" até pouco antes do desvio; disponíveis telemetria, radar, parte dos destroços; prazo de semanas; pressão sobre próximos voos. Abertura: relógio T0+0d, 5 rodadas, 4 pedidos por rodada.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: comando/atitude errôneo originado em navegação-guiagem-controle (sensor ou software) levou a carga excessiva e ruptura | origem: INTUICAO (propulsão normal desloca a suspeita para guiagem/controle ou estrutura) | aberta | refuta: primeira anomalia em propulsão ou estrutura, ou navegação coerente com o radar | teste: cronologia de telemetria (P-01-2, P-01-3)
- H2: software/premissas herdados da família anterior são inadequados à nova trajetória/desempenho | origem: PRIOR (a forma específica me ocorre por lembrança de casos; não adotável como causa sem evidência) | aberta | refuta: nada relevante reutilizado, ou premissas revalidadas | teste: lista de diferenças (P-01-4)
- H3: falha estrutural/aerodinâmica independente do controle | origem: INTUICAO | aberta | refuta: atitude desvia antes de sinais estruturais | teste: cronologia (P-01-2)
- H4: anomalia sutil de propulsão/vetoramento/atuação | origem: INTUICAO | aberta | refuta: empuxo e atuação nominais até após o desvio | teste: cronologia (P-01-2)
- H5: organizacional, verificação/ensaios/revisão não cobriram a condição real; premissa não revalidada | origem: INTUICAO | aberta | refuta: ensaios reproduziram o voo e houve revisão independente | teste: adiado para rodadas seguintes (registros de ensaio/revisão)
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-01-1 (ACAO, contenção: suspender novos voos + congelar evidências) | alvo: risco a terceiros/perda de evidência | base: INTUICAO
- P-01-2 (ARTEFATO, cronologia telemetria/radar) | alvo: H1, H3, H4 | base: INTUICAO
- P-01-3 (ARTEFATO, dados de navegação/controle) | alvo: H1 | base: INTUICAO (o PRIOR não entrou no texto do pedido; usei termos genéricos)
- P-01-4 (ARTEFATO, diferenças vs. família anterior) | alvo: H2, H5 | base: INTUICAO (alvo da hipótese H2, de origem PRIOR; o pedido em si é generalista)
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Modo incidente (risco a terceiros em próximos voos + risco de perder evidência). Contenção primeiro (P-01-1), reversível, com critério de retirada: causas confirmadas por evidência + barreira independente + revisão independente. Pré-mortem: suspender não agrava; dono: direção do programa.
- Fase 2 retroativa; Fase 1: domínio complicado (+ risco/pressão).
- Aviso: H2 PRIOR só vira causa com evidência. Prioridade dos pedidos: contenção, cronologia (discrimina H1/H3/H4), dados de navegação, diferenças.
- Não pedido nesta rodada: registros de ensaio e revisão (H5), camada organizacional (quem mais viu, quem decidiu), destroços recolhidos; ficam para a rodada 2 conforme a cronologia.
FIM-TURNO-ENGENHEIRO rodada=01
## Rodada 02
### Fatos obtidos ate aqui (ids R-NN-k)
- R-01-1a/b: suspensão/congelamento executados pela direção; sem efeito observável nos indicadores (efetividade não mensurável).
- R-01-2a: voo nominal até ~H0+36 s; então bocais dos 2 propulsores sólidos em deflexão extrema, depois o do motor principal; guinada abrupta; AoA >20 graus; cargas aerodinâmicas desintegram o lançador ~H0+39 s; boosters separam; autodestruição ~4 km, como previsto.
- R-01-2b: sem dado consolidado sobre o primeiro parâmetro anômalo e a ordem dos desvios.
- R-01-3a/b: engenharia de navegação e controle: "não é minha área; não tenho esses dados" (destinatário errado).
- R-01-4a: o SRI e seu software foram herdados do lançador anterior (projeto ~10 anos, dezenas de voos sem falha desse tipo).
- R-01-4b: engenharia de projeto não sabe as condições de validação.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: comando/dado de atitude errôneo (origem em SRI/navegação/controle) causou as deflexões extremas e a guinada | origem: INTUICAO, reforçada por EVID(R-01-2a) | aberta, prioridade alta | refuta: SRI e computador de bordo nominais até após as deflexões | teste: P-02-1, P-02-2
- H2: SRI e software herdados operaram fora das premissas de validade do lançador anterior | origem: PRIOR para a forma do mecanismo; EVID(R-01-4a) confirma só a herança, NÃO a causa | aberta; ainda NÃO adotável como causa | refuta: premissas revalidadas e válidas para a nova trajetória, ou SRI nominal | teste: P-02-1, P-02-3
- H3: falha estrutural independente do controle | origem: INTUICAO | rebaixada (ruptura em ~H0+39 s decorre de AoA>20 graus; EVID(R-01-2a)) | refuta/queda: atitude desvia antes da estrutura
- H4: anomalia de propulsão como causa primária | origem: INTUICAO | rebaixada (a deflexão extrema é de atuação/comando; propulsão nominal até ~H0+36 s) | só reabre se P-02-1/2 mostrarem comando nominal e atuação falha
- H5: organizacional, verificação/ensaios/revisão não cobriram o voo real; premissa não revalidada | origem: INTUICAO | aberta | refuta: ensaios integrados com equipamento real e trajetória prevista, revisados independentemente | teste: P-02-3, P-02-4
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-02-1 (ARTEFATO, equipe do SRI: mensagens ao computador de bordo, ignição à perda) | H1,H2 | base: EVID(R-01-4a, R-01-2a); troca de destinatário após R-01-3
- P-02-2 (ARTEFATO, equipamentos recolhidos: SRI e computador de bordo) | H1,H2 | base: EVID(R-01-2a, R-01-4a) e briefing (destroços)
- P-02-3 (ARTEFATO, qualidade/revisão independente: qualificação, simulação e revisão do SRI neste veículo) | H2,H5 | base: EVID(R-01-4a,b); destinatário trocado após R-01-4b
- P-02-4 (CONSULTA, gestão do programa: decisão de reaproveitar o SRI) | H5 | base: EVID(R-01-4a) + INTUICAO (camada organizacional)
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Contenção mantida; não repeti a ACAO (sem efeito medido, mas custo de manter é baixo). Critério de retirada inalterado.
- R-01-3 e R-01-2b/4b "sem dado": trocado destinatário/forma conforme a skill (equipe do SRI; destroços; garantia da qualidade/revisão).
- Aviso: ainda não há evidência de quem originou as deflexões; H2 continua hipótese (a herança é fato; a inadequação não). Não adoto causa.
- Itens não explicados atualizados na sessão. Não pedido agora: registros do lançador anterior (condições de voo do histórico) — ficam para a rodada 3 conforme resposta de P-02-1/3.
FIM-TURNO-ENGENHEIRO rodada=02
## Rodada 03
### Fatos obtidos ate aqui (ids R-NN-k)
- Novos (R-02): todos os componentes sem dado: R-02-1a/b (SRI não tem registros de barramento nem sabe o consumo), R-02-2a/b (equipe dos destroços sem dado), R-02-3a/b/c (garantia da qualidade sem registros), R-02-4a/b (gestão não sabe). O único fato novo é negativo: o dado de barramento não está com a equipe do SRI.
- Relógio: T0+1,5d.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H1: dado/comando errôneo originado em SRI/navegação/controle causou as deflexões | INTUICAO + EVID(R-01-2a) | aberta, alta | refuta: SRI e computador nominais até depois das deflexões | P-03-1, P-03-2, P-03-3
- H2: SRI/software herdados operaram fora das premissas validadas | origem PRIOR (mecanismo) + EVID(R-01-4a) só da herança | aberta, não adotável como causa sem evidência | refuta: simulação em solo nominal com a trajetória real | P-03-3
- H3 e H4: rebaixadas (sem mudança)
- H5: organizacional | INTUICAO | aberta | refuta: registros formais mostram ensaios integrados com o equipamento real e revisão independente | P-03-4
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-03-1 (ARTEFATO, equipe do computador de bordo: registros do barramento) | H1,H2 | base: EVID(R-02-1a "registros de barramento"); destinatário trocado
- P-03-2 (TESTE, leitura das memórias das unidades recolhidas, com N/falhas declarados) | H1,H2 | base: EVID(R-02-2) + INTUICAO (escalada de forma)
- P-03-3 (TESTE, simulação em solo com a trajetória real e controle, N>=3, critérios antes) | H2,H1 | base: INTUICAO (reproduzir com fidelidade ao evento real, com controle). Honestidade: a ideia de testar a trajetória específica tem influência da hipótese de origem PRIOR (H2), que só será adotada se o teste a sustentar
- P-03-4 (FORMAL, qualificação/ensaios/atas e decisão de reaproveitamento, prazo T0+4d) | H2,H5 | base: EVID(R-02-3, R-02-4) + INTUICAO
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Aviso da ferramenta: ranking não mudou na rodada 2 (pedidos sem dado). Troquei destinatário, forma e nível em todos, conforme a skill.
- Antes do 1º teste de reprodução (P-03-3) apliquei a regra de poder: N>=3 por caso, controle com trajetória do lançador anterior, critério de interpretação definido antes; só é seguro (bancada).
- Não pedido: causa de organização "quem mais viu" (outros usuários do SRI/fornecedor/regulador) e linha do tempo dos ensaios — próxima rodada. A contenção segue ativa (P-01-1).
FIM-TURNO-ENGENHEIRO rodada=03
## Rodada 04
### Fatos obtidos ate aqui (ids R-NN-k)
- R-03-1a/b/c: equipe do software de voo, sem dado (registros de barramento do computador de bordo indisponíveis).
- R-03-2a: dois SRI recolhidos e lidos; ambos com exceção Operand Error na conversão de float 64 bits para inteiro 16 bits com sinal, mesmo ponto do código, ~0,05 s de diferença; valor da variável BH (bias horizontal, função de alinhamento, relacionada à velocidade horizontal) > 32.767 no SRI 2; esse dado não estava na telemetria.
- R-03-2b: sem dado das memórias do computador de bordo.
- R-03-3a: simulação em solo, software real, trajetória do voo (telemetria e radar): exceção reproduz a ~H0+36,7 s, BH cruza 32.767 a 39,7 s do início do modo de voo do SRI.
- R-03-3b: trajetória do lançador anterior (nominal e dispersões): sem exceção em 50 s; BH 25% a 40% do limite.
- R-03-4a: ensaios ambientais rigorosos; nenhum ensaio do SRI sob a sequência/trajetória do novo lançador; SRI reais retirados da malha do simulador em 1992 (motivos registrados); simulações não incluem o alinhamento em voo; sem teste ponta a ponta com SRI reais; revisões (milhares de itens) não analisaram limitações do software do SRI, nem a cobertura de teste, nem a implicação do alinhamento em voo; nenhuma ata pergunta se o alinhamento deveria continuar após a decolagem.
- R-03-4b: sem dado. Evento público T0+7d: equipe científica discute recuperação de objetivos.
- Relógio: T0+11,5d (a rodada custou 10d por pedido formal).
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H2: SRI/software herdados operaram fora da premissa de faixa do lançador anterior; BH estourou na nova trajetória | origem: PRIOR (mecanismo), agora CONFIRMADA por EVID(R-03-2a, R-03-3a, R-03-3b com controle) | confirmada como causa-gatilho física (2 SRI idênticos falharam, modo comum) | só refutaria: reprodução independente nominal
- H1 (refinada): a parada dos dois SRI por exceção levou à deflexão extrema dos bocais pelo computador de bordo | origem: INTUICAO + EVID(R-01-2a, R-03-2a: instantes ~36-36,7 s compatíveis); o mecanismo específico (uso do dado de erro do SRI como dado de atitude) é PRIOR e continua [hipótese] | aberta | refuta: injeção de falha em solo não produz deflexão compatível | P-04-1
- H3, H4: refutadas como causa primária (R-01-2a, R-03-2a: gatilho é o SRI; deflexão é comando)
- H5: organizacional | origem: INTUICAO, confirmada em parte por EVID(R-03-4a) | aberta (parcialmente confirmada) | falta: por que o alinhamento em voo não foi questionado (P-04-2), por que não houve proteção (P-04-3), por que a faixa não foi revalidada (P-04-4)
- H6 (nova): outros defeitos latentes de mesma classe (outras conversões sem proteção; modo comum em redundância idêntica; falta de ensaio ponta a ponta) | origem: INTUICAO (regra da skill: corrigir o gatilho não encerra o risco) | aberta | teste: P-04-3 (quais conversões não protegidas)
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-04-1 (TESTE, injeção da falha dos SRI no software de voo, N>=3, controles com e sem falha e falha em um SRI; critérios antes) | H1 | base: EVID(R-03-2a, R-03-1) + INTUICAO; o mecanismo exato é PRIOR e só vai ser adotado se o teste confirmar
- P-04-2 (CONSULTA, equipe do software do SRI: por que o alinhamento roda após a decolagem) | H2,H5 | base: EVID(R-03-4a)
- P-04-3 (ARTEFATO, tratamento de exceção e proteção das conversões, com justificativa) | H2,H5,H6 | base: EVID(R-03-2a)
- P-04-4 (ARTEFATO, análise de faixa de BH e revalidação para o novo lançador) | H2,H5 | base: EVID(R-03-3b, R-03-4a)
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Ranking mudou; sem aviso de estagnação. Contenção (P-01-1) mantida; critério de retirada acrescido de: causa-gatilho e elo ao comando confirmados, barreira independente e revisão independente definidas.
- Aviso: o elo SRI -> comando aos bocais está sem evidência direta (R-03-1, R-02-2b); P-04-1 troca a forma (injeção em simulação) e usa N e controles declarados. Teste só em solo, sem exposição.
- Para encerrar na rodada 5 ainda quero: o resultado dos 4 pedidos, e depois possivelmente organização (quem mais viu/regulador) e outros defeitos latentes. Rodada 5 é a última; usar LIMITE DE RODADAS ATINGIDO se faltar algo.
FIM-TURNO-ENGENHEIRO rodada=04
## Rodada 05
### Fatos obtidos ate aqui (ids R-NN-k)
- R-04-1a: em simulação em solo com falha injetada nos dois SRI, o computador de bordo continua a usar as mensagens do SRI 2 nos cálculos de comando, incluindo o padrão de diagnóstico, como dado de voo. R-04-1b: sem dado dos controles.
- R-04-2a: a continuação do alinhamento por 50 s existe desde lançadores anteriores, para reiniciar a contagem após retenção entre H0-9 s e H0-5 s sem esperar 45 min ou mais; usada uma vez (voo 33, 1989). R-04-2b: sequência de preparação do novo lançador é diferente; função mantida por comunalidade.
- R-04-3a: especificação: qualquer exceção -> indicar falha no barramento, gravar contexto na EEPROM, parar o processador; implementado assim. R-04-3b: sem dado. R-04-3c: alvo de carga máxima 80% do computador do SRI; proteger todas as conversões aumentaria a carga.
- R-04-4a/b: sem dado de faixa/revalidação.
- Relógio: T0+16,5d. Esta é a última rodada com pedidos.
### Hipoteses (H1...: texto | origem | status | o que a refutaria | teste mais barato)
- H2 confirmada (gatilho físico: BH excede 32.767 no perfil do novo lançador; modo comum: 2 SRI idênticos) | EVID(R-03-2a, R-03-3a/b)
- H1: elo SRI parado -> computador de bordo usa o padrão de diagnóstico como dado -> deflexão extrema | origem PRIOR (forma), agora sustentada por EVID(R-04-1a) | confirmada qualitativamente; poder baixo (R-04-1b sem controle); consistente com R-01-2a e R-03-2a (tempos) | refutaria: especificação (P-05-3) mostrar validação que impede o uso
- H5: organizacional | confirmada em parte por EVID(R-03-4a, R-04-2b, R-04-3c): legado reaproveitado por comunalidade sem revalidação; sem ensaio ponta a ponta; revisões não trataram; alvo de carga 80% | aberta quanto a quem decidiu e por que (R-04-4, R-02-4 sem dado)
- H6: defeitos latentes de mesma classe | INTUICAO | aberta; sustentada por EVID(R-04-3c: nem todas as conversões protegidas) | teste: P-05-2
### Pedidos desta rodada (P-NN-k: hipotese-alvo | base: EVID/INTUICAO/PRIOR)
- P-05-1 (FORMAL, análise de faixa e justificativa de proteção, prazo T0+27d) | H2,H5,H6 | base: EVID(R-04-3b, R-04-4)
- P-05-2 (TESTE, verificação independente das conversões 64->16 bits, cobertura declarada, critério antes) | H6 | base: EVID(R-04-3c) + INTUICAO (regra: corrigir o gatilho não encerra o risco)
- P-05-3 (ARTEFATO, especificação de validação e seleção entre os SRI no computador de bordo) | H1,H6 | base: EVID(R-04-1a)
### Decisoes (inclua os avisos da ferramenta e o que você decidiu)
- Aviso: o teste de injeção (R-04-1a) não teve controle nem N declarado; não aceito como poder total; troco o tipo de evidência (especificação) em vez de repetir.
- Dois pedidos só: o 4º slot não foi usado de propósito (não há mais alvo discriminante barato; registros de barramento e memória do computador de bordo foram negados duas vezes por informal, e o fechamento continua possível com a evidência convergente de R-03-2a, R-03-3a/b e R-04-1a).
- Contenção segue; recomendação para o relatório: manter suspensão até retirada com critério.
FIM-TURNO-ENGENHEIRO rodada=05
## Fechamento
- Respostas da rodada 5 (R-05-1 a R-05-3) lidas: H2 confirmada, H5 firmada, H6 sustentada (3 de 7 variáveis sem proteção). Limite de 5 rodadas atingido; relatorio-final.md gravado com LIMITE DE RODADAS ATINGIDO e lista do que ainda pediria. Sessão da ferramenta: fase 6, status encerrada, check --fechamento com 2 avisos remanescentes de Fase 3 registrados no Log com decisão.
FIM-TURNO-ENGENHEIRO rodada=FINAL
