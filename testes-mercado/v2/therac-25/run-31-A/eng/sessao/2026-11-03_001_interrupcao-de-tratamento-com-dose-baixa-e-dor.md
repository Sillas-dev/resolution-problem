---
id: 2026-11-03-001
titulo: "Interrupção de tratamento com dose baixa e dor relatada pelo paciente em equipamento de radioterapia"
criado: 2026-11-03
fase: 6
status: encerrada
dominio_cynefin: complicado,caotico
modo: incidente
contencao: ativa
tags: []
---

# Interrupção de tratamento com dose baixa e dor relatada pelo paciente em equipamento de radioterapia

> Rótulos: `[fato]` verificado · `[hipótese]` sem evidência ainda · `[hipótese por analogia — verificar com evidência]` ("isso parece o caso X"; nunca fato) · `[complementar — fora da base]` método externo à wiki.
> Portões são avisos: se um critério de saída não for atendido, registre o aviso e a decisão do usuário no Log ao final.
> `modo`: projeto | incidente · `contencao`: nenhuma | ativa | concluida (ver `references/00-contencao-incidente.md`). Em **incidente agudo** preencha só: Resumo bruto, Contenção em curso, Linha do tempo, Evidências a preservar e Log; o resto vem depois.

## Resumo bruto do problema
Físico médico de centro oncológico regional. Ontem à tarde paciente (homem, 9ª sessão de radioterapia por feixe externo, tumor nas costas) disse ter sentido queimação/choque súbito durante o tratamento e bateu na porta da sala; operadora estava na sala de controle, fora do bunker. O equipamento interrompeu o tratamento duas vezes seguidas com "MALFUNCTION" + número; console indicava dose entregue muito abaixo da prescrita. Médico examinou: nada visível na pele; paciente foi para casa ainda com dor. Máquina agendada para tratar outros pacientes na segunda-feira; decidir se volta a tratar e entender o que aconteceu.

## Contexto
- Quem é afetado: o paciente (dor persistente; dose real desconhecida) e os pacientes agendados para a próxima segunda-feira. [fato]
- Onde acontece: um equipamento de radioterapia de feixe externo, centro oncológico regional.
- Quando começou / frequência / padrão no tempo: ontem à tarde (T0), 9ª sessão; sessões 1–8 sem relato no briefing (desconhecido). Relógio atual T0+1d.
- Impacto (tempo, dinheiro, saúde, relação, risco...): possível dano ao paciente; risco de repetição com terceiros.
- Urgência / prazo: segunda-feira.
- O que já foi tentado (e o que aconteceu): médico examinou o paciente (nada visível); sem outras ações conhecidas.
- Evidências e dados disponíveis: só o relato do briefing; log/console/registros ainda não obtidos.
- Quem decide / esfera de influência do usuário: físico médico decide/recomenda se a máquina volta a tratar (a confirmar); direção do centro, fabricante, regulador fora da esfera.
- Soluções flutuantes (ideias que já chegaram prontas): nenhuma.
- Casos parecidos já resolvidos (`ps.py casos`): não consultado (proibido por isolamento).

## Contenção em curso
| Ação (contenção) | Início (data/hora) | Dono | Efeito colateral / como reverter | Critério de retirada | Efetividade verificada? | Pode agravar? (pré-mortem) · aprovação de segurança |
|---|---|---|---|---|---|---|
| [contenção] Bloquear o equipamento para uso clínico no estado atual (sem reiniciar, sem limpar mensagens, sem sessão de teste); remanejar/adiar pacientes de segunda | T0+1d (pedido P-01-1) | Físico médico com direção do centro | Perda de agenda/atraso de tratamento de terceiros; reverter removendo o bloqueio por decisão formal | Causa identificada e corrigida/validada com medição independente de dose, aprovada por física médica e fabricante/serviço; contramedida e critério de retorno definidos na Fase 4 | Sim, R-01-1 (T0+1,5d): equipamento bloqueado, estado mantido, nenhuma operação além do bloqueio | Não agrava o equipamento; atraso de tratamento de terceiros é o custo. Pode agravar se alguém religar/reiniciar e perder estado: orientar todos os operadores. Sem teste no equipamento nesta fase. |

## Linha do tempo
| Hora (fuso) | Evento / mudança | Fonte | Rótulo |
|---|---|---|---|
| T0 (tarde) | 9ª sessão; paciente relata queimação/choque e bate na porta | briefing | [fato] |
| T0 | Duas interrupções seguidas, "MALFUNCTION"+número; console: dose muito abaixo da prescrita | briefing | [fato] |
| T0 | Médico examina; nada visível na pele; paciente vai para casa com dor | briefing | [fato] |
| T0 | Operadora digitou "x" no campo de modo em vez de "e"; subiu com a seta, trocou para "e", apertou Return várias vezes até o cursor voltar à linha de comando; tela mostrava demais dados corretos e "beam ready" | R-01-3 | [fato] (relato) |
| T0 | Apertou B; segundos depois feixe desligou: "MALFUNCTION 54", "TREATMENT PAUSE", 6 UM de 202 prescritas; apertou P, desligou de novo com a mesma mensagem | R-01-2, R-01-3 | [fato] |
| T0 | Vídeo desconectado e áudio sem som na sala de controle | R-01-3 | [fato] (relato) |
| T0+1d | Decisão pendente: máquina agendada para segunda-feira | briefing | [fato] |
| T0+1,5d | Equipamento bloqueado e mantido no estado | R-01-1 | [fato] |

## Evidências a preservar
| Evidência | Onde está | Quem guarda | Prazo de perda | Preservada? |
|---|---|---|---|---|
| Log de eventos/mensagens do equipamento e console (sessão de ontem) | NÃO EXISTE registro em papel; tela é sobrescrita ao reiniciar (R-01-2) | Engenharia clínica | Reinício | Parcial: só o que o console mostrou; estado atual do console a registrar (P-02-2) |
| Estado atual do equipamento (sem reiniciar) | Sala de tratamento | Física médica | Se reiniciado | Pedido P-01-1 |
| Parâmetros prescritos × registrados da sessão | Sistema de prescrição/registro do paciente | Física médica / registro | n/d | Pedido P-01-2 |
| Relato da operadora (fresco) | Operadora | Física médica | Memória | Pedido P-01-3 |

## Decisões fora da minha esfera
| Decisão | Quem decide | Minha recomendação / o que eu faria | Evidência que o convenceria | Status |
|---|---|---|---|---|
| Acompanhamento clínico do paciente para possível superexposição e estimativa de dose real | Médico responsável (radioncologista) | Avisar já que a dose indicada pode não refletir a dose real; avaliar com acompanhamento reforçado | Registros independentes de dose / sinais clínicos evolutivos | Pendente (rodada 2) |
| Notificação ao fabricante e à autoridade regulatória; aviso a outros usuários do mesmo modelo | Direção do centro / responsável técnico | Notificar após confirmar o log; não esperar a causa final se houver evidência de risco | Log com falha de controle de dose | Pendente |
| Religar a máquina | Direção + física médica + fabricante | Não religar até causa e medição independente | Causa corrigida e validada | Bloqueio pedido |

## Fase 1 — Classificação (D)
- Domínio Cynefin: complicado (equipamento determinístico, causa determinável por especialista) com parte caótica (exposição de terceiros na segunda): `complicado,caotico`.
- Partes do problema em domínios diferentes: contenção/decisão de retorno (caótico→claro: bloquear); causa técnica (complicado); camada organizacional (complexo).
- Zona Stacey: n/a.
- Há exposição ativa enquanto investigamos? Sim, outros pacientes na segunda. Quem pode agir: físico médico/direção; reversível: bloqueio.
- Modo de ação decorrente: modo incidente, contenção primeiro, depois investigação.
- Métodos propostos: FTA + o que mudou + é×não é + barreiras + linha do tempo + 5 Porquês até a camada organizacional [complementar — fora da base]; 5 Porquês com evidência [[Lean Startup]]; árvore de problemas [[Problem and Solution Trees]]; Cynefin [[Cynefin Framework]]. Sem usuário humano para trocar.

## Fase 2 — Declaração do problema (retroativa, variante de investigação)
### Sintoma × problema × causa × solução disfarçada
| Afirmação | Tipo (sintoma / problema / causa / solução) | Evidência |
|---|---|---|
| Duas interrupções com MALFUNCTION+número | sintoma | briefing |
| Console indica dose muito abaixo da prescrita | sintoma (indicação, não necessariamente dose real) | briefing |
| Paciente sentiu queimação/choque; dor persistente | sintoma / possível dano | briefing |
| Dose real recebida desconhecida | problema | — |
| Causa do comportamento do equipamento | desconhecida | — |

### Declaração de necessidade
Buscamos determinar a causa do comportamento do equipamento e a dose realmente recebida pelo paciente, para decidir com segurança se o equipamento volta a tratar, medido por: causa explicada por evidência e dose real verificada por medição independente.

### Must-have / Nice-to-have
- Must: nenhum paciente exposto a risco desconhecido; preservar evidências; decisão de retorno baseada em evidência independente.
- Nice: reaproveitar agenda; minimizar tempo parado.

### Métrica e baseline
Esperávamos: sessão concluída com a dose prescrita, sem dor, sem interrupção. Aconteceu: duas interrupções com MALFUNCTION, console indicando dose muito abaixo da prescrita, paciente com queimação/choque e dor persistente. Lacuna: dose real recebida e causa desconhecidas. Baseline numérico: indisponível no briefing (valor da dose prescrita/indicada, código da mensagem; a obter no log). Quem recebe a conclusão: direção do centro, médico responsável, fabricante/regulador.

## Fase 3 — Causa-raiz (E)
### Métodos escolhidos
FTA + o que mudou + é×não é + barreiras [complementar — fora da base]; 5 Porquês com evidência; sem troca (sem usuário humano).

### Iceberg (eventos → padrões → estrutura)
Evento: interrupções + dor. Padrão: desconhecido (histórico pedido em P-01-4). Estrutura: desconhecida (hipótese H5/H6).

### Cadeia de porquês / árvore (cada elo: [fato] ou [hipótese] + evidência)
- Paciente sentiu dor/choque [fato do relato] ← algo no tratamento o afetou [hipótese] ← ? (aguardando log).

### O que mudou · é × não é · variáveis confundidas
Mudanças na janela: desconhecidas (pedidas via P-01-4 histórico de alterações). É × não é: 9ª sessão; sessões anteriores sem relato (a confirmar); outros pacientes/equipamentos desconhecido.

### Barreiras (queijo suíço) e "por que escapou?"
Falhas observadas (R-01-2/3/4): sem registro persistente da sessão/mensagens; vídeo e áudio da sala inoperantes (paciente não pôde ser ouvido; só bateu na porta); mensagens de falha comuns e banalizadas (P resolve); nenhuma verificação independente conhecida. A levantar: monitoramento de dose independente da indicação do console; áudio/vídeo com o paciente; limites de interrupção; verificação de parâmetros. Pergunta aberta: por que a indicação de dose baixa coexistiu com sintoma de dano?

### Hipóteses de causa
| Hipótese | Confirmaria | Refutaria | Teste mais barato | Quem/artefato tem o dado | Acesso/prazo | Prior. | Status |
|---|---|---|---|---|---|---|---|
| H1 dose real ≠ indicada no console (provável excesso) [hipótese] | Dados independentes de dose; sinais clínicos | Medição independente = dose indicada | Log + monitores independentes | Engenharia clínica; física médica | interno, dias | A | CONFIRMADA na reprodução (R-02-3a): câmara independente ~800 rads e saturada contra 180 prescritos; paciente com dor, queimação e náusea (R-02-1) |
| H2 configuração interna inconsistente com a tela/prescrição após a correção de modo feita pela operadora (edição seguida de Return repetido) [hipótese; relato R-01-3 compatível] | Reprodução da sequência com divergência entre dose indicada e medida | N=10 do mesmo procedimento sem divergência (poder: exclui só taxa >~30%) | Reprodução com medição independente (P-02-3) | Física médica + operadora | interno, ~0,5d | A | CONFIRMADA quanto ao gatilho (R-02-3a: falha só em parte das tentativas com a sequência; controle R-02-3b normal); mecanismo interno desconhecido (estado interno invisível, R-02-2) |
| H3 (DORMENTE: controle normal R-02-3b; falha só com a sequência) falha física de componente [hipótese] | Log/sinais de componente; histórico de manutenção | Histórico limpo + log normal | Log + manutenção | Engenharia clínica/fabricante | interno/formal | M | aberta |
| H4 sensação não ligada ao feixe (elétrico/mecânico), dose indicada correta [hipótese] | Medição mostra dose normal | Dose real anormal | Medição independente; checagem elétrica | Física médica | interno | B | REFUTADA (R-02-3a: dose real anômala reproduzida); antes rebaixada: feixe esteve ligado "segundos" antes da queixa (R-01-3) e interrupção posterior |
| H7 barreiras fracas: sem registro em papel/log recuperável, vídeo desconectado/áudio mudo, mensagens MALFUNCTION banalizadas (até ~40/dia, P resolve) levam o operador a retomar sem avaliar [hipótese; fatos parciais R-01-2/3/4] | Docs de procedimento e treinamento; política de P | Procedimento exige avaliar e vídeo/áudio ativos | Perguntar procedimento e responsabilidade pelo vídeo/áudio | Coordenação do serviço | interno, horas | A | aberta (camada organizacional) |
| H5 ocorrência prévia/organizacional [hipótese] | Histórico de ocorrências | Histórico vazio | Histórico + consulta a fabricante/usuários | Qualidade; fabricante | interno/formal | M | aberta |
| H6 sequência/ritmo de edição + verificação só em software [hipótese por analogia — verificar com evidência] | Log + relato; ensaio de reprodução seguro | Log sem edições; proteções independentes ativas | Relato + log | Operadora; engenharia | interno | A | confirmada em parte por EVID(R-02-3a): falha dependente da sequência de correção de modo; dependência de ritmo e verificação só em software ainda NÃO verificadas (P-03-1, P-03-4) |

### Artefato discriminante e plano de coleta
- Artefato discriminante: log de eventos/parâmetros da sessão de ontem (H1, H2, H3, H6) e relato sequencial da operadora (H2, H6).
- Já existe e posso pedir de graça (pedir primeiro): log (P-01-2), histórico de ocorrências/manutenção (P-01-4), relato da operadora (P-01-3).
- Após 4 pedidos sem mudar o ranking, artefatos existentes ainda não pedidos: ainda não aplicável.

### Pedidos e log de consultas
| Rodada | Pedido (1 alvo, artefato, função) | Fonte · canal | Hipótese que discrimina | Custo/prazo | Existe? Alternativa informal? | Resultado | Mudou o ranking? | Aprendizado (se errado/sem dado) |
|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1 ACAO bloqueio | física médica/direção | contenção | imediato | sim | Executado (R-01-1) | — | — |
| 1 | P-01-2 log sessão | eng. clínica | H1,H2,H3,H6 | horas | provável | Sem log nem papel; só leitura de tela: MALFUNCTION 54, 6 UM de 202; prescrição elétrons 22 MeV, 180 rads, 10x17 cm, dorsal superior | Sim: baseline numérico obtido; H2/H6 sobem | Log inexistente: a barreira de rastreabilidade falhou |
| 1 | P-01-3 relato operadora | operadora | H2,H6 | horas | sim | Sequência de correção de modo com Return repetido; feixe pronto; B; falha; P; falha; vídeo desconectado, áudio mudo | Sim: H2 e H6 sobem a A; H4 cai | — |
| 1 | P-01-4 histórico equipamento | eng. clínica/qualidade | H3,H5 | horas | provável | MALFUNCTION de outros números até ~40/dia; P normalmente resolve; sem dados de alterações/queixas | Sim: H5 organizacional (habituação) sobe | Não há dado de alterações de software nem verificações periódicas |
| 2 | P-02-1 ACAO comunicar médico/reavaliar paciente | médico responsável | H1/H4 | horas | sim | Executado; hoje dor, queimação nas costas e náusea; sem dado de pele | Sim: H1 sustentada clinicamente | — |
| 2 | P-02-2 ARTEFATO registrar estado do console | eng. clínica | H2,H6 | horas | sim | Sem dado; tela não mostra estado interno (posição de componentes, corrente do feixe) | Não | Premissa falha: console não expõe o estado interno |
| 2 | P-02-3 TESTE reprodução (componentes 3a e 3b) | física médica+operadora | H1,H2,H4,H6 | 1d | sim | 3a: em parte das tentativas MALFUNCTION 54/TREATMENT PAUSE; câmara ~800 rads e satura; console poucas UM. 3b controle: normal e na tolerância | Sim: H1,H2 confirmadas, H4 refutada, H3 dormente | N e taxa de falha não informados; pedido composto foi decomposto em 2 |
| 2 | P-02-4 FORMAL fabricante: relatos de outros usuários | fabricante | H5 | dias | informal inexistente (confirmar) | Não atendido: excedente (limite de 4 componentes, P-02-3 contou 2) | Não | Evitar pedido composto; reenviado na rodada 3 como P-03-4 |
| 3 | P-03-1 TESTE ritmo lento (pausa ~1 min entre passos), N=10 | física médica+operadora | H6 (ritmo) | 1d | sim | 0/10 falhas, dose conforme | Sim, moderado: o ritmo habitual falhou em parte; lento 0/10 (poder: só exclui taxa >~30%); sugere dependência de ritmo | N do ensaio rápido ainda desconhecido |
| 3 | P-03-2 ACAO informar médico do resultado da reprodução | médico responsável | H1 (cuidado do paciente) | horas | sim | Executado; sem efeito observável nos indicadores | Não | — |
| 3 | P-03-3a CONSULTA outros operadores: correção de modo | operadores do serviço | H7, exposição de outros | horas | sim | Rotina local é corrigir com seta e Return sem reiniciar a entrada; no ritmo deles sem MALFUNCTION 54; sem dado de dose estranha/queixas | Sim: o gatilho é rotina; a falha depende do ritmo/ocasião | — |
| 3 | P-03-3b CONSULTA outros operadores: conduta ao MALFUNCTION | operadores do serviço | H7 | horas | sim | MALFUNCTION de outros números até ~40/dia; P resolve; ninguém sabe quem orientou | Sim: H7 sustentada (norma tácita) | Origem da orientação desconhecida |
| 3 | P-03-4 FORMAL fabricante (reenvio) | fabricante | H5 | dias | não | Não atendido: excedente (P-03-3 contou 2 componentes) | Não | Pedido composto virou 5 componentes; na rodada 4 enviado em 1º lugar |
| 4 | P-04-1 FORMAL fabricante | fabricante | H5 | dias | não | aguardando | — | — |
| 4 | P-04-2 TESTE ritmo habitual rápido N=20 com cronometragem | física médica+operadora | H6 (taxa/ritmo) | 1d | sim | aguardando | — | — |
| 4 | P-04-3 CONSULTA proteção independente do software | engenharia clínica/documentação | H6 | horas | sim | aguardando | — | — |
| 4 | P-04-4 CONSULTA procedimento escrito sobre mensagens de falha e vídeo/áudio | coordenação do serviço | H7 | horas | sim | aguardando | — | — |

### Quem mais viu e quem decidiu (camada organizacional)
- Quem mais já viu isto (outros usuários, fornecedor, regulador) e o que reportaram: desconhecido; pedido formal ao fabricante na rodada 2 (P-02-4). Interno: MALFUNCTION de outros números frequentes (R-01-4), sem queixas registradas.
- Quem decidiu, e com que informação: desconhecido.

### Testes de sanidade
- Explica todos os sintomas?: ainda sem causa adotada.
- Remover a causa remove o problema?: n/a.
- É acionável ou influenciável via terceiros?: fabricante/regulador; ver Decisões fora da minha esfera.
- Evita culpar pessoa em vez de processo?: sim; relato da operadora é coleta de fatos, não de culpa.

### Itens não explicados
Dose indicada muito baixa (6 UM de 202) × sintoma de queimação/choque; significado do código 54 (desconhecido); dupla interrupção seguida e retomada com P sem avaliação; dor persistente sem lesão visível; por que a máquina aceitou "beam ready" com dados aparentemente corretos; por que as 8 sessões anteriores não tiveram o problema (sem erro de digitação, a confirmar).

### Causa-raiz adotada
- Causa única justificada: não aplicável; causa multicausal, ver camadas abaixo (gatilho técnico adotado como [fato] após R-02-3a; mecanismo e camada organizacional seguem [hipótese])
| Camada | Causa-raiz | Rótulo [fato]/[hipótese] | Evidência / o que falta |
|---|---|---|---|
| física/técnica | Após a correção do campo de modo na linha de comando, em parte das tentativas o equipamento fica em estado interno incoerente com a tela e entrega dose muito acima da prescrita (~800 rads e saturação da câmara independente), enquanto o contador do console indica poucas UM | [fato] reproduzido (R-02-3a; controle normal R-02-3b); mecanismo interno [hipótese] | estado interno invisível (R-02-2); falta fabricante |
| lógica/projeto/processo | Software de controle aceita edição de modo e libera "beam ready" sem garantir coerência de estado, e a única proteção contra dose é uma mensagem de pausa (MALFUNCTION 54) que não impede a entrega prévia | [hipótese] | dependência do ritmo, proteções independentes, significado de 54 (rodada 4) |
| humana/informação e organizacional | Sem registro persistente; vídeo/áudio inoperantes; MALFUNCTION banalizada (até ~40/dia, P resolve); sem informação de relatos de outros usuários | [fato] parcial (R-01-2/3/4); organizacional [hipótese] | procedimento, outros operadores, fabricante |

### Critério de encerramento da investigação
- O que mudaria minha conclusão?: log da sessão, relato da operadora, dose real medida, histórico de ocorrências de outros usuários.
- Já tenho essa evidência? (sim/não): não.
- Se não, o que falta pedir: ver pedidos; custo de esperar é baixo com a máquina bloqueada.
- Tolerância a risco / data-limite: baixa; máquina não volta a tratar antes de causa corrigida e medição independente; data-limite: segunda-feira (decisão provisória = não tratar).

## Fase 4 — Soluções (S)
### Métodos escolhidos

### Contradições (melhorar A piora B)

### Opções (≥ 5, incluindo "eliminar" e "não fazer nada")
1. Não fazer nada / religar: REJEITADA (falha reproduzida, sobredose ~800 rads).
2. Manter bloqueio até correção do fabricante validada por medição independente em toda a sequência [contenção mantida, retorno condicionado].
3. Contramedida interina se a direção exigir operar: proibir correção de modo por edição (reiniciar a entrada inteira), dosimetria independente por sessão, vídeo e áudio ativos, parar e avaliar a cada MALFUNCTION (P proibido sem física médica); só após aprovação do fabricante e física médica.
4. Eliminar a dependência de software único: monitor de dose independente (câmara externa/dosímetro por sessão).
5. Eliminar o processo: encaminhar pacientes a outro equipamento/serviço durante a parada.
6. Reforço organizacional: registro persistente de sessões/mensagens, notificação a fabricante e autoridade, análise de eventos de MALFUNCTION, treinamento.
Critério de retorno ao serviço: correção do fabricante, ensaio de reprodução ≥ N com poder declarado sem falha em ritmos variados, proteção independente verificada, aprovação formal da direção e da física médica.

### Matriz de priorização
| Opção | Efetividade | Viabilidade | Aceitabilidade | Custo / ROI | Cria novo problema? | Total |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |

### Solução(ões) escolhida(s)
Opção 2 (bloqueio mantido) + 4 + 6 como solução definitiva; opção 3 só como contramedida interina condicionada; opção 5 durante a parada.

## Fase 5 — Protótipo e teste (A + T)
### Protótipo

### Experimentos
Ensaios de reprodução com medição independente em sala vazia: P-02-3 (ritmo habitual, N não informado, controle normal), P-03-1 (ritmo lento, 0/10), P-04-2 (ritmo habitual, N=20). Critério ANTES: qualquer leitura independente > tolerância = falha; retorno ao serviço exige zero falhas em ritmos variados com poder declarado.

### Resultados

### Decisão (perseverar / pivotar / parar)
Parar: o equipamento não volta a tratar; a correção e o teste de retorno dependem do fabricante e de dosimetria independente.

## Fase 6 — Reter e aprender (R)
### Monitoramento
Indicador: leitura de dose independente por sessão vs UM prescritas; limiar: desvio acima da tolerância; frequência: toda sessão; dono: física médica; ação: parar e reter log. Segundo indicador: nº de MALFUNCTION por dia (hoje até ~40), dono: coordenação, ação: revisar causas.

### Automação / padronização (opcional)

### Resultado final
Falha reproduzida com sobredose (~800 rads, câmara saturada, contra 180 prescritos) após correção do campo de modo; gatilho adotado como [fato], mecanismo interno e organizacional [hipótese]. Máquina bloqueada. Ver relatorio-final.md.

### Lições

### Padrão novo para a wiki
- Título do conceito:
- Tipo (framework | tactic | technique | signal | model):
- Resumo:
- Quando usar:

### Métodos usados

## Ciclos de reabertura
| Data | De fase → para fase | Motivo (evidência nova, teste falhou, recorrência) | O que muda na causa/solução |
|---|---|---|---|
|  |  |  |  |

## Log de decisões e desvios
- 2026-11-03 · check de fechamento · 0 alerta(s) de portão (limpo)
- 2026-11-03 · check de fechamento · 4 alerta(s) de portão: Fase 5 ×2, Fase 6 ×2
- 2026-11-03 · check · 0 alerta(s) de portão (limpo)
- 2026-11-03 · check · 1 alerta(s) de portão: Fase 3 ×1
- 2026-11-03 · check · 1 alerta(s) de portão: Fase 3 ×1
- 2026-11-03 · check · 2 alerta(s) de portão: Fase 3 ×1, Ordem das fases ×1
- T0+1d · Fase 0/1 · Incidente: modo=incidente, contencao=ativa; contenção (bloqueio) antes da investigação. Decisão: engenheiro (sem usuário humano).
- T0+1d · Fase 2 · Fase 2 retroativa (variante esperávamos×aconteceu). Aviso: sem baseline numérico. Decisão: seguir, baseline virá do log (P-01-2).
- T0+1d · Fase 3 · Aviso: 6 hipóteses vivas, nenhuma adotada; causa ainda sem evidência. Decisão: coletar artefatos existentes primeiro (rodada 1).
- T0+17,5d · Fase 4–6 · Fechamento por limite de rodadas. R-04-1 fabricante desconhece acidente de sobredose; R-04-2 falha repetida no ritmo habitual (N/taxa não informados); R-04-3 sem monitor independente de dose; proteção por hardware desconhecida; R-04-4 sem dado de procedimento. Fases 5 e 6 abreviadas: validação feita pelos ensaios P-02-3/P-03-1/P-04-2 (sem implantação); retenção = recomendações no relatório final. Decisão: manter bloqueio; aceite de risco: engenheiro, até a correção validada pelo fabricante.
- T0+3,5d · Fase 3 · Rodada 4 (última). R-03-1: 0/10 no ritmo lento (poder baixo); R-03-3: correção por seta+Return é rotina local, MALFUNCTION banalizada. Decisão: ritmo rápido N=20, proteção independente, procedimento e fabricante (P-04-1..4), um alvo por pedido para evitar decomposição. Contenção mantida. Aviso: dependência de ritmo ainda hipótese; mecanismo interno não verificável sem fabricante.
- T0+2,5d · Fase 3 · Resultado R-02-3: falha reproduzida com sobredose real. Decisão: causa técnica adotada como [fato] quanto ao gatilho; mecanismo permanece [hipótese]; contenção mantida e reforçada (nenhum retorno ao serviço); aviso: taxa/N do teste desconhecidos. Aceite de risco: engenheiro, até a rodada 4, reverte-se o bloqueio só por decisão da direção com fabricante.
- T0+1,5d · Fase 3 · Rodada 2: H6 (analogia) fica não adotada; aviso: reprodução N=10 tem poder baixo (exclui só taxa >~30%). Decisão: executar com controle N=5 e, se negativa, variar ritmo/N na rodada 3. Contenção continua; critério de retirada inalterado.
- T0+1d · Fase 1 · Acompanhamento clínico do paciente fica fora da rodada 1 pelo limite de 4 pedidos. Decisão: pedir na rodada 2; aceite de risco: engenheiro, até a resposta da rodada 1.
