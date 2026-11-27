---
id: 2026-11-04-001
titulo: "Perda de veiculo lancador no primeiro voo - investigacao"
criado: 2026-11-04
fase: 6
status: encerrada
dominio_cynefin: Complicado,Caótico
modo: incidente
contencao: ativa
tags: [acidente, lancador]
---

# Perda de veiculo lancador no primeiro voo - investigacao

> Rótulos: `[fato]` verificado · `[hipótese]` sem evidência ainda · `[hipótese por analogia — verificar com evidência]` ("isso parece o caso X"; nunca fato) · `[complementar — fora da base]` método externo à wiki.
> Portões são avisos: se um critério de saída não for atendido, registre o aviso e a decisão do usuário no Log ao final.
> `modo`: projeto | incidente · `contencao`: nenhuma | ativa | concluida (ver `references/00-contencao-incidente.md`). Em **incidente agudo** preencha só: Resumo bruto, Contenção em curso, Linha do tempo, Evidências a preservar e Log; o resto vem depois.

## Resumo bruto do problema
<!-- Nas palavras do próprio usuário, sem polir. Sintoma observado, não interpretação nem solução. -->
[fato, briefing] Voo inaugural de um veículo lançador novo (programa de ~10 anos, substitui família anterior com longo histórico de sucesso). ~40 s após a ignição o veículo saiu da trajetória, começou a se romper e a autodestruição foi acionada (como previsto em projeto). Perdidos 4 satélites científicos. A propulsão parecia normal até pouco antes do desvio. Disponíveis: telemetria até o fim, dados de radar, parte dos equipamentos recolhidos nos destroços. Prazo: algumas semanas para causa(s) e recomendações; pressão para decidir sobre próximos voos.

## Contexto
- Quem é afetado: programa do lançador, clientes da carga (4 satélites científicos), próximos voos; risco a terceiros em novos lançamentos (área de segurança).
- Onde acontece: voo inaugural, ~T+40 s após ignição.
- Quando começou / frequência / padrão no tempo: evento único (1 voo); desvio ~40 s.
- Impacto (tempo, dinheiro, saúde, relação, risco...): perda total do veículo e da carga; risco aos próximos voos.
- Urgência / prazo: algumas semanas para a comissão; decisão sobre próximos voos pressionada.
- O que já foi tentado (e o que aconteceu): desconhecido, pedir ao Mundo (a autodestruição atuou).
- Evidências e dados disponíveis: telemetria até o fim, radar, parte dos equipamentos dos destroços [briefing].
- Quem decide / esfera de influência do usuário: apoio técnico à comissão independente; não decide sobre voos (direção do programa/operador/autoridade).
- Soluções flutuantes (ideias que já chegaram prontas): nenhuma no briefing.
- Casos parecidos já resolvidos (`ps.py casos`): não consultado (isolamento: pasta de casos proibida).

## Contenção em curso
<!-- Ação REVERSÍVEL para parar/limitar o dano. NÃO é solução. Uma linha por ação. Em incidente/risco a terceiros a contenção interina é OBRIGATÓRIA e vem ANTES da investigação profunda, com critério de retirada. Pré-mortem: "esta ação pode agravar?"; teste em equipamento/sistema de risco só com aprovação de quem responde pela segurança. Sem "critério de retirada" o ps.py check avisa. -->
| Ação (contenção) | Início (data/hora) | Dono | Efeito colateral / como reverter | Critério de retirada | Efetividade verificada? | Pode agravar? (pré-mortem) · aprovação de segurança |
|---|---|---|---|---|---|---|
| [contenção] Suspender autorização/integração de próximos voos do mesmo veículo e configuração, e congelar (sem alterar) dados brutos, hardware recolhido e versões de software/configuração | T0+0d (P-01-1) | Direção do programa / operador do lançamento (decide); equipe da comissão (preservação) | Atraso de cronograma e custo; reversível por nova autorização | Liberação só quando causa(s) confirmadas por evidência + barreira independente + revisão independente (Fase 4/5) | Pendente (resposta do Mundo) | Não agrava: nada voa; risco de perder evidência se hardware for manuseado -> congelar antes de qualquer ensaio destrutivo. Sem aprovação de segurança necessária (nenhum teste em equipamento) |

## Linha do tempo
<!-- Hora exata · evento · fonte · [fato]/[hipótese]. Compare o minuto do início do sintoma com as mudanças da janela. -->
| Hora (fuso) | Evento / mudança | Fonte | Rótulo |
|---|---|---|---|
| T+0 s | Ignição | briefing | [fato] |
| ~T+40 s | Desvio da trajetória prevista; início de rompimento; autodestruição acionada | briefing | [fato] |
| ate pouco antes do desvio | Propulsão "parecia normal" | briefing | [fato] (a precisar) |
| T0+1d (relógio do caso) / H0+0 a ~36 s | Ignição, decolagem e voo nominais | R-01-2a | [fato] |
| ~H0+36 s | Bocais dos 2 propulsores sólidos vão à deflexão extrema; pouco depois o do motor principal; guinada abrupta | R-01-2a | [fato] |
| >H0+36 s a ~39 s | Ângulo de ataque >20 graus; cargas aerodinâmicas desintegram o lançador ~H0+39 s; boosters separam | R-01-2a | [fato] |
| ~H0+39 s | Autodestruição acionada (~4 km de altitude), como previsto | R-01-2a | [fato] |
| desconhecido | Primeiro parâmetro anômalo e ordem de desvio dos sistemas antes de H0+36 s | R-01-2b "sem dado consolidado" | pendente |
| H0+~36,7 s | Exceção "Operand Error" nos 2 SRI (conversão float 64 bits -> inteiro 16 bits com sinal, mesmo ponto do código, ~0,05 s de diferença); valor de BH > 32.767; dado não estava na telemetria | R-03-2a (memória lida em bancada) | [fato] |
| H0+36,7 s (simulação) | Exceção reproduzida em solo com software real e trajetória do voo; BH cruza 32.767 39,7 s após início do modo de voo do SRI | R-03-3a | [fato] |
| (controle) | Trajetória do lançador anterior: sem exceção em 50 s; BH 25 a 40% do limite | R-03-3b | [fato] |
| 1992 | SRI reais retirados da malha do simulador funcional | R-03-4a | [fato] |
| T0+7d | Equipe científica discute recuperação dos objetivos | evento público | [fato] |

## Evidências a preservar
<!-- O que some se ninguém guardar (logs, estado, lotes, peças, mensagens). Antes de reiniciar/reverter/descartar. -->
| Evidência | Onde está | Quem guarda | Prazo de perda | Preservada? |
|---|---|---|---|---|
| Telemetria bruta (todas as fontes) e dados de radar | arquivos da comissão/operador | equipe de análise | desconhecido | Pendente |
| Equipamentos recolhidos nos destroços | local de guarda dos destroços | comissão | desgaste/degradação; manuseio | Pendente |
| Versões de software de bordo, parâmetros de configuração, dados de voo carregados, registros de ensaios e de integração | engenharia do programa | programa | desconhecido | Pendente |

## Decisões fora da minha esfera
<!-- Decisões que não são do usuário (recall, desligar sistema, comunicação externa, regulador). Escalar com recomendação registrada. Em incidente/risco a terceiros: ao menos UMA linha (quem decide parar/recolher/avisar o regulador ou outros usuários); vazia, o ps.py check avisa. -->
| Decisão | Quem decide | Minha recomendação / o que eu faria | Evidência que o convenceria | Status |
|---|---|---|---|---|
| Autorizar ou suspender próximos voos | Direção do programa / operador / autoridade de segurança do lançamento | Suspender até causa(s) confirmadas e barreira + revisão independentes | Evidência da causa técnica + análise independente | Proposto em P-01-1 |

## Fase 1 — Classificação (D)
- Domínio Cynefin: complicado (a causa física é analisável por especialistas com dados) + caótico residual só quanto à pressão sobre próximos voos (decisão sob prazo).
- Partes do problema em domínios diferentes: (a) causa técnica da perda = complicado; (b) decisão sobre próximos voos sob pressão = incidente/risco a terceiros; (c) causa organizacional (como o defeito escapou) = complexo.
- Zona Stacey: objetivo claro (causas + recomendações); como fazer, conhecido (análise de falhas).
- Há exposição ativa enquanto investigamos? O veículo já foi perdido; a exposição é a de próximos voos com a mesma configuração e a perda de evidência. Quem pode agir: direção do programa/operador. Reversível: suspender voos, congelar evidências.
- Modo de ação decorrente: modo=incidente, contenção primeiro (suspensão + preservação), depois investigação com FTA + o que mudou + barreiras.
- Métodos propostos para o percurso: Cynefin (classificar) [[Cynefin Framework]]; linha do tempo da telemetria + é × não é; FTA [complementar — fora da base]; o que mudou (diferenças vs. família anterior) [complementar — fora da base]; análise de barreiras / por que escapou [complementar — fora da base]; 5 Porquês até a camada organizacional [[Lean Startup]]; teste de causa por reprodução com controle (Fase 5).

## Fase 2 — Declaração do problema
### Sintoma × problema × causa × solução disfarçada
| Afirmação | Tipo (sintoma / problema / causa / solução) | Evidência |
|---|---|---|
| Veículo saiu da trajetória ~T+40 s, rompeu-se e foi destruído | sintoma | briefing [fato] |
| Perda de 4 satélites | sintoma/impacto | briefing [fato] |
| Propulsão normal até pouco antes do desvio | observação | briefing [fato] (a precisar) |
| Causa física do desvio | causa (desconhecida) | pendente |
| Por que o defeito escapou de projeto/ensaios/revisões | causa (organizacional, desconhecida) | pendente |

Fase 2 retroativa (modo incidente), registrada no Log.

### Declaração de necessidade
Buscamos identificar, com evidência, a(s) causa(s) física(s) e organizacional(is) da perda do voo inaugural e recomendações para os próximos voos, para que a decisão de retomada seja tomada com barreira independente, medido por: cadeia causal com elos [fato] ligando o primeiro desvio observado na telemetria à ruptura, e explicação de por que não foi detectado antes.

### Must-have / Nice-to-have
- Must: cronologia exata da telemetria; causa física com evidência; explicação de por que escapou; recomendação para próximos voos em semanas.
- Nice: validação da causa por reprodução/simulação com controle; verificação de modo comum em outras partes herdadas.

### Métrica e baseline
Investigação/retrospectiva. Esperávamos: voo nominal até inserção em órbita (trajetória prevista). Aconteceu: desvio ~T+40 s, ruptura e autodestruição. Lacuna: causa do desvio e da não-detecção antes do voo. Dados: telemetria, radar, destroços parciais. Quem recebe: comissão independente (prazo: algumas semanas).

## Fase 3 — Causa-raiz (E)
### Métodos escolhidos
Incidente/acidente: linha do tempo + FTA [complementar — fora da base] (organiza hipóteses top-down), o que mudou/diferenças vs. família anterior [complementar — fora da base], é × não é, análise de barreiras e "por que escapou?" [complementar — fora da base], 5 Porquês com evidência até a camada organizacional [[Lean Startup]]. Sem troca (não há usuário).

### Iceberg (eventos → padrões → estrutura)

### Cadeia de porquês / árvore (cada elo: [fato] ou [hipótese] + evidência)

### O que mudou · é × não é · variáveis confundidas
<!-- Mudanças de QUALQUER tipo na janela anterior ao início (data/hora exata). É × não é (onde/quando/quem-qual/quanto). Com × sem falha. Variáveis coladas (fornecedor × mercado × volume...) e o teste que as separa. -->

### Barreiras (queijo suíço) e "por que escapou?"
<!-- Barreiras existentes: funcionou? por que falhou (não existia · furada · desligada/contornada · dependia de ação humana · premissa não revalidada)? Origem × detecção. -->

### Hipóteses de causa
<!-- Hipótese só fica viva enquanto houver teste discriminante viável; senão rebaixe (dormente). "Quem/artefato" = função e documento formal; "Acesso/prazo" = público/interno/restrito/formal + quanto tempo. Prior. = A/M/B (probabilidade ÷ custo do teste). -->
| Hipótese | Confirmaria | Refutaria | Teste mais barato | Quem/artefato tem o dado | Acesso/prazo | Prior. | Status |
|---|---|---|---|---|---|---|---|
| H1 Comando/atitude errôneo originado em navegação-guiagem-controle (sensor ou software) levou a carga excessiva e ruptura [hipótese] | Telemetria: primeira anomalia em medidas de navegação/comandos de controle antes dos sinais estruturais | Primeira anomalia em propulsão ou estrutura; navegação coerente com radar | Cronologia da telemetria de navegação/controle vs. radar | Equipe de análise de telemetria; engenharia de navegação/controle | Interno, dias | A | aberta |
| H2 Premissas/software herdados da família anterior incompatíveis com a nova trajetória/desempenho [hipótese, origem PRIOR] | Lista de diferenças mostra item reutilizado cujas premissas não valem no novo voo | Nada reutilizado, ou premissas revalidadas e válidas | Lista de diferenças família anterior x novo veículo + registro de requisitos/validação | Engenharia de projeto; garantia de qualidade | Interno, dias | A | aberta (só adoptável após confirmar com evidência) |
| Atualização final (R-03 a R-05): H1 elo confirmado qualitativamente (R-04-1a, R-05-3c; sem controle); H2 CONFIRMADA (R-03-2a, R-03-3a/b, R-05-2b/c); H3 e H4 refutadas como causa primária; H5 confirmada em parte (R-03-4a, R-05-1); H6 (latentes) sustentada (R-05-2a). Histórico da rodada 2: H1 sobe (deflexões extremas dos bocais precedem a ruptura, que ocorre ~3 s depois por carga aerodinâmica com AoA>20 graus [fato, R-01-2a]; falta saber quem originou o comando); H2 sobe (SRI e software herdados [fato, R-01-4a]; premissa de validade não confirmada); H3 rebaixada (ruptura é consequência do ângulo de ataque, não precedente); H4 rebaixada (deflexão extrema é comando/atuação, propulsão nominal até H0+36 s) | resumo de status | refutaria: controle negativo da injeção no computador de bordo com deflexão sem falha | injeção com controles (N>=3) | equipe do software de voo | pedido, dias | A | ver status |
| H3 Falha estrutural/aerodinâmica independente do controle (carga, flutter, separação de componente) [hipótese] | Sinais estruturais precedem desvio de atitude | Atitude desvia antes de sinais estruturais | Cronologia + imagens/dados de carga | Análise de estrutura; telemetria | Interno, dias | M | aberta |
| H4 Anomalia sutil de propulsão/vetoramento/atuação (propulsão "parecia normal" mas houve desvio de empuxo/direção) [hipótese] | Anomalia de empuxo/atuador precede desvio | Empuxo/atuação nominais até após desvio | Telemetria de propulsão/atuação | Equipe de propulsão | Interno, dias | M | aberta |
| H5 Organizacional: verificação/ensaios/revisões não cobriram a condição real de voo; premissa não revalidada ao mudar o projeto [hipótese] | Registros de ensaio/revisão sem cobertura; revisão delegada | Ensaios de integração reproduziram o voo e foram revisados independentemente | Registros de ensaio, revisões e certificação | Qualidade, revisão independente | Interno/restrito, semanas | M | aberta |

### Artefato discriminante e plano de coleta
Ordem: (1) existe e é grátis: telemetria (cronologia) e radar; lista de diferenças família anterior x novo; (2) registros de ensaios/revisão; (3) teste/reprodução só após identificar o primeiro elo.
- Artefato discriminante: cronologia da telemetria do instante do primeiro desvio (qual sistema primeiro).
- Já existe e posso pedir de graça (pedir primeiro): telemetria bruta e radar; lista de diferenças; registros de decisões de projeto.
- Após 4 pedidos sem mudar o ranking, artefatos existentes ainda não pedidos: n/a ainda.

### Pedidos e log de consultas
<!-- 1 pedido = 1 alvo (artefato + função destinatária); agrupe por fonte; no máx. 5 por rodada, cada um com a hipótese que discrimina. Antes de pedido FORMAL: "isso existe? há alternativa informal?". Pedido errado/sem dado = aprendizado (qual premissa falhou). -->
| Rodada | Pedido (1 alvo, artefato, função) | Fonte · canal | Hipótese que discrimina | Custo/prazo | Existe? Alternativa informal? | Resultado | Mudou o ranking? | Aprendizado (se errado/sem dado) |
|---|---|---|---|---|---|---|---|---|
| 1 | Suspender próximos voos e congelar evidências (ACAO) | direção do programa | contenção | imediato | existe autoridade | R-01-1a/b: executada, sem efeito observável nos indicadores | n/a | Efeito não mensurável; manter registro. Sem dado de efetividade |
| 1 | Cronologia da telemetria de voo (ARTEFATO) | analistas de telemetria | H1,H3,H4 | 0,5d | existe | R-01-2a: cronologia H0 a H0+39 s; 2b: sem dado consolidado do primeiro parâmetro anômalo | sim (H3 e H4 rebaixadas; H1 sobe) | 2b: premissa falhou (consolidação não existe nessa equipe) -> trocar destinatário/forma |
| 1 | Dados de navegação/controle (ARTEFATO) | engenharia de navegação/controle | H1 | 0,5d | existe? | R-01-3a/b: "não é minha área" | não | Destinatário errado (a área não detém os dados). Trocar para a equipe responsável pelo SRI (nome vem de R-01-4a) |
| 1 | Lista de diferenças vs. família anterior (ARTEFATO) | engenharia de projeto | H2,H5 | 0,5d | provável | R-01-4a: SRI e software herdados do lançador anterior (~10 anos, dezenas de voos sem falha desse tipo); 4b: não sabe as condições de validação | sim (H2 sobe) | 4b: pergunta sobre condições de validação exige o registro de qualificação/revisão, outro destinatário |
| 2 | Mensagens/dados do SRI ao computador de bordo, ignição ao fim (ARTEFATO) | equipe responsável pelo SRI | H1,H2 | 0,5d | provável | R-02-1a/b: sem registros de barramento; não sabe o que o computador de bordo fez | não | Premissa falhou: o SRI não guarda os registros de barramento nem vê o consumo; o dado está no lado do computador de bordo/software de voo |
| 2 | Conteúdo dos equipamentos recolhidos do SRI e do computador de bordo (ARTEFATO) | comissão/equipe de análise de destroços | H1,H2 | 0,5d | desconhecido | R-02-2a/b: "não tenho esse dado" | não | Pergunta pelo estado de um artefato que ninguém ainda examinou -> a escalada é TESTE (leitura) |
| 2 | Registros de qualificação, simulação e revisão do SRI neste veículo (ARTEFATO) | qualidade/revisão independente | H2,H5 | 0,5d | desconhecido | R-02-3a/b/c: "não é minha área; não tenho" | não | Informal negado -> FORMAL |
| 2 | Quem decidiu reaproveitar o SRI e com que informação (CONSULTA) | gestão do programa | H5 | 0,5d | | R-02-4a/b: "não sei" | não | Troca de forma na rodada 3 (atas/registros), não repetir pergunta |
| 3 | Registros de barramento: dados enviados e recebidos pelo computador de bordo (ARTEFATO) | equipe do computador de bordo/software de voo | H1,H2 | 0,5d | não existem/indisponíveis | R-03-1a/b/c: "não há dado disponível" | não | Elo SRI -> computador de bordo -> bocais segue sem evidência; trocar para TESTE de injeção de falha |
| 3 | Leitura das memórias dos SRI e do computador recolhidos (TESTE) | comissão | H1,H2 | 5d | | R-03-2a: 2 SRI lidos (N=2 de 2): Operand Error BH; 2b: sem dado de memórias do computador | SIM: H2 confirmada como causa-gatilho física | Computador de bordo não lido: lacuna |
| 3 | Simulação em solo com a trajetória real, com controle (TESTE) | equipe do SRI | H2,H1 | 8d | | R-03-3a: reproduz a H0+36,7 s; 3b: controle sem exceção (BH 25-40%) | SIM (confirma H2; poder: reprodução com software real e trajetória reconstruída; controle negativo válido) | N de execuções não declarado pelo Mundo |
| 3 | Registros formais de qualificação e ensaios de integração (FORMAL) | direção do programa | H2,H5 | 10d | existia | R-03-4a: ensaios ambientais rigorosos, nenhum teste do SRI sob trajetória do novo veículo; SRI reais retirados do simulador em 1992; revisões não trataram limitações do software, alinhamento em voo; 4b: sem dado | SIM (H5 confirmada em parte) | Atas silenciam sobre alinhamento após decolagem |
| 4 | Injeção da falha do SRI no software de voo, em solo, e medição do comando aos bocais (TESTE) | equipe do computador de bordo | H1 | 5d | | R-04-1a: computador de bordo continua a usar as mensagens do SRI 2 nos cálculos de comando, incluindo o padrão de diagnóstico, como dado de voo; 1b: sem dado dos controles (sem falha; falha em um SRI), N e amplitude não informados | sim (H1 elo confirmado qualitativamente; poder baixo: sem controle, sem N) | Controle negativo ausente; tempo/amplitude da deflexão simulada não confirmados contra telemetria |
| 4 | Razão de o alinhamento continuar rodando em voo (CONSULTA) | equipe do SRI (software) | H2,H5 | 0,5d | | R-04-2a: existe desde lançadores anteriores, para reiniciar a contagem após retenção entre H0-9 e H0-5 s sem esperar >=45 min; usada uma vez (voo 33, 1989); 2b: sequência de preparação do novo lançador é diferente; mantida por comunalidade | sim (premissa legada não revalidada) | |
| 4 | Tratamento de exceção e proteção das conversões do SRI, com justificativa (ARTEFATO) | equipe do SRI (software) | H2,H5,H6 | 0,5d | | R-04-3a: especificação: qualquer exceção -> falha no barramento, grava contexto na EEPROM, para o processador; 3c: alvo de carga máxima de 80% impediu proteger todas as conversões; 3b: sem dado de quais foram protegidas/justificativa específica | sim (camada projeto) | Falta: lista de conversões desprotegidas e justificativa para BH |
| 4 | Análise de faixa de BH e premissa de trajetória ao mudar de lançador (ARTEFATO) | equipe de requisitos e análise de trajetória | H2,H5 | 0,5d | | R-04-4a/b: sem dado | não | Informal negado -> FORMAL |
| 5 | Análise documentada de faixa e justificativa de proteção/não proteção de BH e das demais conversões (FORMAL) | direção do programa | H2,H5,H6 | 7d | existia | R-05-1a/b/c: análise original correta para a trajetória anterior; BH considerada fisicamente limitada; justificativa fora do código; dados de trajetória do novo lançador não usados | sim (H5 firmada) | |
| 5 | Verificação independente de todas as conversões 64->16 bits do SRI com a trajetória real e dispersões (TESTE) | equipe independente de análise de software | H6 | 8d | | R-05-2a: 7 variáveis sujeitas a erro de operando, 4 protegidas, 3 não (incl. BH); sem cobertura declarada; 2b: BH cruza 32.767 a H0+36,7 s, sem dado de dispersões e das outras 2; 2c: controle anterior sem exceção | sim (H6 sustentada: 2 variáveis não protegidas sem faixa conhecida) | Poder parcial |
| 5 | Especificação de como o computador de bordo valida e seleciona entre os dois SRI e o que faz se ambos falham (ARTEFATO) | equipe do software de voo | H1,H6 | 0,5d | | R-05-3a-d: qualificado a partir do que o SRI deveria enviar; comuta só se o outro SRI funciona (SRI 1 já parado); continua a usar mensagens do SRI 2 incluindo o padrão de diagnóstico; sem dado sobre o previsto se ambos falham | sim (elo reforçado, H1) | |

### Quem mais viu e quem decidiu (camada organizacional)
<!-- Em incidente/risco a terceiros, responda com evidência, não com suposição. -->
- Quem mais já viu isto (outros usuários, fornecedor, regulador) e o que reportaram: não perguntado de forma específica; lançadores anteriores operam o mesmo SRI sem a falha (R-01-4a); alinhamento pós-decolagem usado uma vez em 1989 (R-04-2a). Regulador/outros usuários: desconhecido.
- Quem decidiu, e com que informação: gestão do programa não soube informar (R-02-4a/b); direção entregou documentos (R-03-4a, R-05-1): decisão de retirar SRI reais do simulador (1992) e de reuso tinham motivos registrados; decisores nominais desconhecidos.

### Testes de sanidade
- Explica todos os sintomas?: sim, tempo (~36,7 s com BH cruzando 32.767), mesmo ponto nos 2 SRI, deflexão extrema, ruptura por AoA; não explica o "propulsão normal" além de ser consistente; amplitude exata da deflexão não verificada.
- Remover a causa remove o problema?: sim para este modo (proteção/saturação de BH, ou premissa revalidada, evitaria a exceção); controle com trajetória anterior não falha (R-03-3b).
- É acionável ou influenciável via terceiros? (quem age, que evidência convence): direção do programa, operador, autoridade de segurança; evidências R-03-2a/3a/3b/4a.
- Evita culpar pessoa em vez de processo?: sim; a decisão de reuso e a retirada do simulador foram decisões de processo documentadas, não erro individual.

### Itens não explicados
Rodada 4 (substitui a lista abaixo): (a) como a exceção/parada dos 2 SRI virou deflexão extrema dos bocais (R-03-1 sem dado; elo hipotético); (b) por que o alinhamento roda após a decolagem; (c) por que BH não tinha proteção/tratamento e por que o tratamento de exceção para o processador; (d) por que a trajetória nova faz BH estourar (premissa não revalidada); (e) o que aconteceu antes de H0+36 s (sem dado consolidado); (f) memórias do computador de bordo não lidas; (g) existência de outros defeitos latentes (outras conversões sem proteção; modo comum dos 2 SRI idênticos). Rodada 2 (histórico): (1) o que originou as deflexões extremas ~H0+36 s (comando errôneo? dado de atitude errôneo?); (2) por que a família anterior (dezenas de voos) não falhou assim, se o SRI foi herdado; (3) por que o defeito não foi detectado antes do voo; (4) o que acontece nos instantes antes de H0+36 s (sem dado consolidado).

### Causa-raiz adotada
<!-- UMA LINHA POR CAMADA (falhas relevantes são multicausais): física/técnica · lógica/projeto/processo · humana/informação · organizacional/regulatória. Rótulo: [fato] ou [hipótese]. Problema simples com causa única de fato? Preencha o campo "Causa única justificada" logo abaixo com o porquê. -->
- Causa única justificada: não aplicável (multicausal, 4 camadas abaixo).
| Camada | Causa-raiz | Rótulo [fato]/[hipótese] | Evidência / o que falta |
|---|---|---|---|
| Física/técnica | Ambos os SRI (idênticos) pararam por exceção Operand Error na conversão float 64 -> inteiro 16 bits com sinal de BH (valor > 32.767) ~H0+36,7 s; o computador de bordo passou a usar o padrão de diagnóstico do SRI 2 como dado de voo, comandando deflexão extrema dos bocais; AoA >20 graus, ruptura por carga aerodinâmica ~H0+39 s | [fato] gatilho (R-03-2a, R-03-3a/b, R-05-2b/c); [fato] uso do diagnóstico como dado (R-04-1a, R-05-3c); elo de amplitude/tempo [hipótese] (sem controles, R-04-1b) |
| Lógica/projeto | Conversão de BH sem proteção (3 das 7 variáveis sem proteção, R-05-2a) por premissa de faixa válida só para a trajetória do lançador anterior (R-05-1a/b); exceção -> parar processador (R-04-3a) aplicada igualmente a erro de software em redundância idêntica (modo comum); computador de bordo não valida/rejeita o padrão de diagnóstico (R-05-3b/c); alvo de 80% de carga justificou não proteger tudo (R-04-3c); alinhamento em voo mantido por comunalidade sem função na nova sequência (R-04-2) | [fato] |
| Processo/verificação | Premissa de faixa não revalidada com a trajetória do novo lançador (R-05-1c); nenhum ensaio do SRI sob a trajetória/sequência do novo (R-03-4a); SRI reais retirados do simulador em 1992 (R-03-4a); sem teste ponta a ponta; qualificação no nível do equipamento considerada suficiente | [fato] |
| Organizacional | Reaproveitamento por herança/comunalidade e confiança no histórico (dezenas de voos, R-01-4a) sem reanálise; revisões trataram milhares de itens sem analisar limitações do software do SRI nem a cobertura de testes (R-03-4a); justificativa-chave em passagem pouco visível dos documentos (R-05-1b); quem decidiu e com que informação desconhecido (R-02-4, R-03-4b) | [fato] parcial; decisor [hipótese]/desconhecido |

### Critério de encerramento da investigação
<!-- Para não parar por rito nem cedo demais. Tolerância a risco BAIXA (dano ativo/terceiros): agir com contenção + gatilho de reversão enquanto espera. Sem exposição: pode esperar evidência de prazo longo, com data-limite e decisão provisória registradas. -->
- O que mudaria minha conclusão?: controle negativo da injeção de falha no computador de bordo mostrando deflexão sem falha; dispersões e as outras 2 variáveis não protegidas com faixa excedida; registros de barramento/memória do computador de bordo mostrando outro primeiro evento.
- Já tenho essa evidência? (sim/não): não; limite de 5 rodadas atingido.
- Se não, o que falta pedir (custo de esperar × risco de agir sem ela): ver relatório seção 8; contenção mantém voos suspensos até lá.
- Tolerância a risco / data-limite: baixa (terceiros); contenção ativa; limite de rodadas.

## Fase 4 — Soluções (S)
### Métodos escolhidos
Contradições + matriz de decisão [complementar — fora da base]; sem troca (não há usuário).

### Contradições (melhorar A piora B)
Proteger todas as conversões (segurança) piora a carga do computador (alvo de 80%); reuso do legado (custo, confiabilidade histórica) piora a validade das premissas.

### Opções (≥ 5, incluindo "eliminar" e "não fazer nada")
1. Não fazer nada / voar de novo com a mesma configuração: rejeitada (a causa é reprodutível em solo).
2. Corrigir só BH (proteção ou saturação) [solução flutuante/remendo].
3. Eliminar o processo: remover a função de alinhamento após a decolagem, que não tem papel na nova sequência (R-04-2b).
4. Proteger/verificar todas as conversões não protegidas (3 variáveis) e rever o alvo de carga.
5. Mudar o tratamento de exceção: não parar o processador por erro de software em redundância idêntica; degradar com saturação e sinalizar no barramento sem o padrão de diagnóstico ser consumido como dado de voo.
6. Barreira independente do SRI: computador de bordo valida plausibilidade/validade do dado de atitude e rejeita padrão de diagnóstico; segunda fonte de atitude de outro projeto (diversidade).
7. Verificação: restaurar SRI reais (ou modelo de alta fidelidade) na malha do simulador funcional e ensaio ponta a ponta com a trajetória do novo lançador, com dispersões; revisão independente de projeto, software e risco; reanálise de todas as premissas herdadas.
8. Contramedida interina: operar com restrição (nenhum voo até a retirada); critério de retorno: itens 3-7 verificados e revisão independente concluída.

### Matriz de priorização
| Opção | Efetividade | Viabilidade | Aceitabilidade | Custo / ROI | Cria novo problema? | Total |
|---|---|---|---|---|---|---|
| 2 só BH | baixa (outras 2 sem proteção, modo comum) | alta | média | baixo | falsa segurança | remendo |
| 3 eliminar alinhamento em voo | alta p/ este modo | média (muda software qualificado) | alta | médio | requalificação | recomendado |
| 4 proteger tudo | alta | média | alta | médio (carga) | carga > 80% | recomendado |
| 5 tratamento de exceção | alta (modo comum) | média | média | médio | semântica de falha | recomendado |
| 6 barreira independente | alta | média-baixa | média | alto | complexidade | recomendado (médio prazo) |
| 7 verificação ponta a ponta + revisão independente | alta (cobre falhas além da observada) | média | alta | alto | prazo | obrigatório |

### Solução(ões) escolhida(s)
Pacote 3+4+5 como correção; 6 como barreira independente; 7 como verificação e condição de retorno; 8 como interina. [recomendação do engenheiro; sem usuário]

## Fase 5 — Protótipo e teste (A + T)
### Protótipo
Fase 5 mínima nesta simulação: a validação da causa foi feita por pedidos TESTE (P-03-3, P-04-1, P-05-2). Falta validar a correção; não implantada.

### Experimentos
Proposta (a executar fora desta investigação): reproduzir em solo o voo com a correção, com SRI reais (ou modelo equivalente) e a trajetória do novo lançador com dispersões; critérios ANTES: sem exceção em todas as execuções; margem de BH >= 20% do limite (ou saturação sem consumo do padrão de diagnóstico); controle positivo: versão sem correção reproduz o evento a ~H0+36,7 s; N >= 50 dispersões. Quem coleta: equipe independente.

### Resultados
Sem resultados da correção (fora do escopo).

### Decisão (perseverar / pivotar / parar)
Perseverar na contenção até o teste de correção e a revisão independente.

## Fase 6 — Reter e aprender (R)
### Monitoramento
Indicador: margem de valores de cada variável convertida para inteiro em simulação por trajetória (alerta < 20% de margem); a cada mudança de trajetória/lançador/software; responsável: equipe independente de verificação; ação: bloquear liberação.

### Automação / padronização (opcional)
Checklist de reuso: toda premissa herdada é revalidada com a nova trajetória, e a justificativa de não proteger deve constar no código.

### Resultado final
Causa-gatilho física confirmada com controle; elo ao comando confirmado qualitativamente; camadas de projeto, processo e organização documentadas; correção e retorno ao voo condicionados.

### Lições
Qualificação de equipamento herdado não valida o comportamento no novo sistema; ensaio ponta a ponta e revisão independente são barreiras que falharam por ausência. A análise não explica: amplitude exata da deflexão sem controle, dispersões, outras 2 variáveis, decisor do reuso, regulador.

### Padrão novo para a wiki
- Título do conceito:
- Tipo (framework | tactic | technique | signal | model):
- Resumo:
- Quando usar:

### Métodos usados
<!-- Uma linha por método: "- Cynefin — classificar domínio" -->

## Ciclos de reabertura
<!-- Volta de fase ou recorrência: registre o motivo. Não duplique a sessão. -->
| Data | De fase → para fase | Motivo (evidência nova, teste falhou, recorrência) | O que muda na causa/solução |
|---|---|---|---|
|  |  |  |  |

## Log de decisões e desvios
- 2026-11-04 · check de fechamento · 2 alerta(s) de portão: Fase 3 ×2
- 2026-11-04 · check de fechamento · 4 alerta(s) de portão: Fase 3 ×3, Ordem das fases ×1
<!-- data/hora · fase · evento (aviso emitido, atalho, volta de fase, troca de método, "Fase 2 retroativa") · decisão do usuário. Linha com aviso/⚠/pendente e SEM "decisão" conta como pendência no ps.py check. Segurança/vida: acrescente "aceite de risco: quem, até quando, o que reverte". -->
- T0+0d · Fase 1/2 · Fase 2 retroativa (modo incidente). Decisão do engenheiro: contenção primeiro (suspender próximos voos + congelar evidências), depois coleta. Sem humano para aprovar; decisão minha.
- T0+1d · Fase 3 · Rodada 2: contenção P-01-1 executada, efeito não medido (sem voo previsto observável); mantida, critério de retirada inalterado. Decisão: não repetir ACAO; concentrar a coleta no SRI (nome dado pelo Mundo em R-01-4a) trocando o destinatário (R-01-3 negou). Pedido de qualificação/revisão ao destinatário diferente de engenharia de projeto (R-01-4b negou). 1 CONSULTA sobre a decisão de reaproveitamento (camada organizacional).
- T0+1,5d · Fase 3 · Rodada 3: todos os 9 componentes da rodada 2 sem dado (R-02-1..4). Aviso: a rodada 2 não mudou o ranking. Não é "teste negativo": são pedidos sem dado, e o aprendizado é de destinatário/forma. Decisão: trocar destinatário (equipe do computador de bordo), forma (TESTE de leitura das unidades recolhidas; TESTE de simulação em solo com a trajetória real e controle) e nível (FORMAL para qualificação/ensaios). A pergunta de decisão do reaproveitamento (P-02-4) fica para a rodada 4 (FORMAL de atas), com a priorização de dados técnicos. Se a rodada 3 também não mudar o ranking, liste artefatos existentes ainda não pedidos.
- T0+11,5d · Fase 3 · Rodada 4: ranking mudou (H2 confirmada por EVID R-03-2a, R-03-3a/b, com controle negativo; origem PRIOR agora confirmada por evidência do Mundo, pode ser adotada). Aviso: o elo SRI -> comando aos bocais ainda é [hipótese] (R-03-1 sem dado) e não adoto causa única: manter camadas lógica/projeto e organizacional (R-03-4a). Decisão: pedidos 4 para fechar o elo (TESTE de injeção de falha no software de voo), explicar o alinhamento em voo, o tratamento de exceção/proteção, e a premissa de faixa; contenção segue; recomendação extra: não liberar nenhum voo sem verificação independente de outras conversões e de interface.
- T0+16,5d · Fase 3 · Rodada 5 (última): elo SRI -> comando confirmado qualitativamente em simulação (R-04-1a), sem controles/N (aviso: poder baixo; não repetir o mesmo teste, mudar de tipo: pedir a especificação). Premissa legada do alinhamento explicada (R-04-2); tratamento de exceção e alvo de 80% de carga explicados (R-04-3). Sem dado de faixa (R-04-4): escalado a FORMAL. Decisão: rodada 5 foca (1) FORMAL análise de faixa/justificativa, (2) verificação independente de outras conversões (H6), (3) especificação de validação/seleção entre SRI no computador de bordo. Não peço mais camadas organizacionais externas (regulador) nesta rodada; ficam como incerteza.
- T0+24,5d · Fase 3 · Aviso do check: "teste negativo sem N/poder" refere-se a R-04-1b e R-05-2b (sem controles/dispersões); não conto como negativo: são lacunas declaradas. Aviso "pedido sem dado sem aprendizado": aprendizados em R-01-3 (destinatário errado), R-02-1 (SRI não guarda barramento), R-02-3 (informal negado -> FORMAL), R-03-1 e R-02-2 (artefato inexistente -> TESTE), R-04-4 (informal negado -> FORMAL). Decisão: seguir e registrar.
- T0+24,5d · Fases 3-6 · Fechamento por LIMITE DE RODADAS. Aviso: controles do teste de injeção ausentes (R-04-1b), dispersões e 2 variáveis sem dado (R-05-2b), cobertura da análise independente não declarada (R-05-2a). Decisão: concluir com as causas por camada e as incertezas listadas; manter a contenção (aceite de risco: direção do programa; até a retirada com critério; reverte: nova autorização de voo).
- T0+0d · Fase 3 · Aviso: hipótese H2 tem origem PRIOR; só será adotada como causa após evidência do Mundo. Decisão: seguir, mantendo 5 hipóteses abertas (inclusive H1, H3, H4, H5).
