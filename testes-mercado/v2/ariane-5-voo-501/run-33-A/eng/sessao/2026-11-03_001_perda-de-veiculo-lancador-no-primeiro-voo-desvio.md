---
id: 2026-11-03-001
titulo: "Perda de veiculo lancador no primeiro voo - desvio de trajetoria e autodestruicao"
criado: 2026-11-03
fase: 6
status: encerrada
dominio_cynefin: Complicado
modo: incidente
contencao: ativa
tags: []
---

# Perda de veiculo lancador no primeiro voo - desvio de trajetoria e autodestruicao

> Rótulos: `[fato]` verificado · `[hipótese]` sem evidência ainda · `[hipótese por analogia — verificar com evidência]` ("isso parece o caso X"; nunca fato) · `[complementar — fora da base]` método externo à wiki.
> Portões são avisos: se um critério de saída não for atendido, registre o aviso e a decisão do usuário no Log ao final.
> `modo`: projeto | incidente · `contencao`: nenhuma | ativa | concluida (ver `references/00-contencao-incidente.md`). Em **incidente agudo** preencha só: Resumo bruto, Contenção em curso, Linha do tempo, Evidências a preservar e Log; o resto vem depois.

## Resumo bruto do problema
Do briefing: veículo lançador novo, primeiro voo; ~40 s após a ignição saiu da trajetória prevista, começou a se romper e a autodestruição foi acionada (como o projeto prevê). Carga útil (4 satélites científicos) perdida. Programa de ~10 anos; substitui uma família anterior com longo histórico de sucesso. Propulsão parecia normal até pouco antes do desvio. Há telemetria até o fim do voo, dados de radar e parte dos equipamentos recolhidos. Prazo de algumas semanas para causa(s) e recomendações; pressão para decidir sobre os próximos voos.

## Contexto
- Quem é afetado: carga útil perdida (4 satélites científicos); programa; futuros voos do mesmo projeto. Terceiros em solo: desconhecido, pedir ao Mundo.
- Onde acontece: voo, ~40 s após ignição. Local/altitude: desconhecido.
- Quando começou / frequência / padrão no tempo: evento único, primeiro voo; desvio ~T_ignição+40 s [fato, briefing]. Instante exato da primeira anomalia: desconhecido.
- Impacto: perda total da carga; ~10 anos de programa; decisão sobre próximos voos pendente.
- Urgência / prazo: algumas semanas para relatório; pressão por decisão sobre próximos voos.
- O que já foi tentado: nada informado (autodestruição acionada). Desconhecido.
- Evidências e dados disponíveis: telemetria até o fim do voo, radar, parte dos equipamentos recolhidos dos destroços [fato, briefing].
- Quem decide / esfera de influência: sou da equipe técnica de apoio à comissão independente; recomendo, não decido sobre voos. Quem decide sobre próximos voos: desconhecido (pedir).
- Soluções flutuantes: nenhuma ainda.
- Casos parecidos já resolvidos (`ps.py casos`): não consultado (isolamento: casos anteriores proibidos).

## Contenção em curso
| Ação (contenção) | Início (data/hora) | Dono | Efeito colateral / como reverter | Critério de retirada | Efetividade verificada? | Pode agravar? (pré-mortem) · aprovação de segurança |
|---|---|---|---|---|---|---|
| [contenção] Ordem de congelamento: nenhum novo lançamento do projeto e nenhuma alteração/descarte de dados, registros, peças e programas de bordo/solo até a comissão liberar (pedido P-01-1) | T0+0d (solicitada) | Autoridade que decide sobre os voos (a identificar) | Atraso de cronograma e custo de manter equipe/estoque; reverte por ordem da mesma autoridade | Causa(s) identificada(s) com evidência + barreira independente da causa validada + revisão independente concluída | R-01-1: executada, sem efeito observável nos indicadores disponíveis (T0+1d) | Pode agravar? Baixo: apenas atrasa; risco de perder janela de trabalho/pessoal; mitigação: preservar cópias, manter equipe de análise. Sem teste em equipamento de risco. |

## Linha do tempo
| Hora (fuso) | Evento / mudança | Fonte | Rótulo |
|---|---|---|---|
| T_ign | Ignição do primeiro voo | briefing | [fato] |
| T_ign+~40 s | Saída da trajetória prevista, início de rompimento, autodestruição acionada | briefing | [fato] |
| antes do desvio | Propulsão "parecia normal até pouco antes do desvio" | briefing | [fato] (qualitativo) |
| T0+0d | Comissão criada poucos dias depois do evento | briefing | [fato] |
| H0+36 s | Fim do voo nominal; bocais dos 2 boosters vão à deflexão extrema, pouco depois o do motor principal; guinada abrupta | R-01-2 (telemetria) | [fato] |
| H0+36,7 s | Última mensagem válida do SRI 1; ~0,05 s depois o SRI 2 também para de enviar dados válidos e passa a enviar padrão de diagnóstico; OBC continua usando-o como dado de voo | R-02-1, R-02-2 | [fato] |
| H0-3 s a ~H0+40 s | Modo de voo do SRI inicia em H0-3 s; função de alinhamento roda por 50 s (até ~H0+40 s) sem utilidade em voo | R-03-2 | [fato] |
| T0+7d a T0+20,5d | Bancada reproduz a parada do SRI no mesmo instante de voo simulado (R-04-1) | R-04-1 | [fato] |
| (projeto) | SRI e software herdados do lançador anterior (~10 anos, dezenas de voos sem falha desse tipo) | R-01-3 | [fato] |
| T0+1d | Congelamento executado pela gestão do programa | R-01-1 | [fato] |

## Evidências a preservar
| Evidência | Onde está | Quem guarda | Prazo de perda | Preservada? |
|---|---|---|---|---|
| Telemetria completa (bruta) | comissão | desconhecido | desconhecido | a confirmar (P-01-1) |
| Dados de radar | comissão | desconhecido | desconhecido | a confirmar |
| Equipamentos recolhidos dos destroços (inclusive memórias de bordo) | comissão/local de guarda | desconhecido | degradação/manuseio | a confirmar (P-01-1, P-01-4) |
| Registros de projeto, mudança, verificação e ensaios; versões de programas | fabricante/programa | desconhecido | desconhecido | a confirmar |
| Hardware e programas dos veículos seguintes ainda não lançados | fabricante/operador | desconhecido | uso/alteração | a confirmar |

## Decisões fora da minha esfera
| Decisão | Quem decide | Minha recomendação / o que eu faria | Evidência que o convenceria | Status |
|---|---|---|---|---|
| Suspender novos lançamentos até a causa estar clara | Direção do programa / operador / autoridade de segurança (a identificar) | Congelar lançamentos e evidências; só retomar com causa+barreira independente+revisão independente | Telemetria mostrando mecanismo; evidência de que o mesmo defeito está nos veículos seguintes | Pedido P-01-1 emitido |
| Revisão independente de projeto/verificação do sistema de controle de voo | Comissão | Recomendar, após causa | A definir | Pendente |

## Fase 1 — Classificação (D)
- Domínio Cynefin: complicado (especialista com dados suficientes consegue apontar a causa; muitos dados existem). Parte de contenção: caótico não se aplica (evento já ocorreu); o risco é prospectivo.
- Partes do problema em domínios diferentes: (a) causa técnica do desvio — complicado; (b) decisão sobre próximos voos sob pressão — complicado/complexo (organizacional); (c) por que a falha escapou da verificação — complexo/sociotécnico.
- Zona Stacey: n/a.
- Há exposição ativa enquanto investigamos? Sim, prospectiva: próximos voos podem repetir a falha e há pressão para decidir. Quem pode agir: direção do programa/operador. Reversível: congelamento de lançamentos e de evidências.
- Modo de ação decorrente: modo incidente (contenção interina primeiro), investigação por análise de dados e especialistas.
- Métodos propostos para o percurso: Fase 2 variante investigação (retroativa); Fase 3 linha do tempo + o que mudou + é × não é + FTA + barreiras + 5 Porquês até organizacional [complementar — fora da base]; Fase 4 matriz com barreira independente; Fase 5 validar a causa (controle +/-) via pedidos TESTE. Decisão: aceito (sem usuário humano).

## Fase 2 — Declaração do problema (retroativa)
### Sintoma × problema × causa × solução disfarçada
| Afirmação | Tipo | Evidência |
|---|---|---|
| Veículo saiu da trajetória ~40 s após ignição e rompeu-se | sintoma | briefing [fato] |
| Perda do voo/carga e risco de repetição nos próximos voos | problema | briefing [fato] |
| Propulsão normal até pouco antes do desvio | observação | briefing [fato] (qualitativo) |
| Causa do desvio | causa | desconhecida [hipótese] |
| Reaproveitar elementos da família anterior | possível causa/solução flutuante | nenhuma evidência ainda [hipótese] |

### Declaração de necessidade
Buscamos identificar, com evidência, as causas físicas, de projeto e organizacionais do desvio de trajetória aos ~40 s e uma recomendação sobre os próximos voos, para que um novo lançamento só ocorra com a falha tratada e uma barreira independente, medido por hipóteses fechadas com evidência e confiança por camada dentro do prazo de algumas semanas.

### Must-have / Nice-to-have
- Must: causa com evidência de telemetria/hardware; análise de por que escapou da verificação; recomendação sobre próximos voos; revisão independente.
- Nice: reprodução em simulação; comparação com a família anterior.

### Métrica e baseline
Esperávamos: trajetória nominal por todo o voo de ascensão. Aconteceu: desvio ~40 s após a ignição, ruptura, autodestruição. Lacuna: causa e mecanismo desconhecidos. Dados: telemetria, radar, parte dos destroços. Lacunas: tudo sobre projeto, mudanças, testes. Quem recebe: comissão independente (decide recomendações). Prazo: algumas semanas. Métrica: hipóteses fechadas/total, confiança por camada. Proxy de exposição: 1 voo.

## Fase 3 — Causa-raiz (E)
### Métodos escolhidos
Linha do tempo + o que mudou + é × não é + FTA + análise de barreiras + 5 Porquês até organizacional [complementar — fora da base]; bisseção se houver muitos candidatos.

### Iceberg (eventos → padrões → estrutura)
Evento: desvio aos ~40 s. Padrão/estrutura: a investigar (primeiro voo, sem histórico próprio).

### Cadeia de porquês / árvore
- Por que o veículo se rompeu? [hipótese] carregamento aerodinâmico/estrutural acima do limite após desvio de atitude (a verificar na telemetria).
- Por que a atitude desviou? [hipótese] comando/medida de atitude incorreto OU falha de atuador/propulsão OU estrutura. Sem evidência ainda.

### O que mudou · é × não é · variáveis confundidas
Primeiro voo: tudo é novo. A investigar: o que foi reaproveitado da família anterior e o que mudou (perfil de trajetória, massa, desempenho). Variável confundida potencial: reuso × novo perfil de voo.

### Barreiras (queijo suíço) e "por que escapou?"
A investigar: ensaios de qualificação, simulações ponta a ponta, revisões independentes, redundância, certificação.

### Hipóteses de causa
| Hipótese | Confirmaria | Refutaria | Teste mais barato | Quem/artefato tem o dado | Acesso/prazo | Prior. | Status |
|---|---|---|---|---|---|---|---|
| H1 Falha em navegação/guiamento/controle de voo (dados ou comandos incorretos de atitude) [origem: INTUICAO] | Telemetria: dados/comandos de atitude anômalos antes de a propulsão se alterar; atuadores seguindo comando errado | Dados e comandos de atitude nominais até a ruptura | Série temporal de telemetria nos ~60 s antes do desvio | Equipe de análise de telemetria; arquivo da telemetria | interno/imediato | A | aberta (sobe: R-01-2 mostra comando de deflexão extrema após H0+36 s) |
| H2 Premissa de projeto reaproveitada da família anterior inadequada ao novo veículo/perfil (reuso sem revalidação) [origem: PRIOR — só pode ser adotada após evidência; R-01-3 confirma reuso do SRI e software, falta o mecanismo] | Lista de itens herdados + premissas (faixas de valores) violadas pelo novo perfil; anomalia ligada a item herdado | Todos os itens herdados revalidados para o novo perfil, ou anomalia em item novo | Pedir diferenças/reuso entre famílias e registro de premissas | Gestão de configuração/projeto | interno/dias | A | aberta |
| H3 Falha estrutural/aerodinâmica/propulsiva primária (ex.: atuador, bocal, estrutura) [origem: INTUICAO] | Telemetria de propulsão/atuação anômala antes do desvio de atitude; destroços com falha primária | Propulsão e atuadores nominais até depois do desvio | Telemetria de propulsão/atuadores + exame de destroços | Equipe de propulsão; exame de destroços | interno/dias-semanas | M | rebaixada (R-01-2: propulsão nominal até H0+36 s; bocais saturam depois; falta saber se por comando) |
| H4 Verificação/validação insuficiente (barreira que deixou escapar) [origem: INTUICAO] | Registros de ensaios sem simulação ponta a ponta com equipamento real/trajetória do novo veículo | Evidência de ensaio ponta a ponta com trajetória real que cobria a condição | Pedir registros de V&V (rodada 2) | Equipe de verificação/qualidade | interno/dias | M | aberta (camada de barreira) |

### Artefato discriminante e plano de coleta
- Artefato discriminante: série temporal de telemetria (atitude, comandos, atuadores, propulsão) antes e durante o desvio — separa H1/H2 de H3.
- Já existe e posso pedir de graça: telemetria (existe), exame preliminar dos destroços (existe parcialmente), documentação de diferenças entre famílias (existe presumivelmente).
- Plano de coleta (rodada 1): P-01-2 telemetria; P-01-3 diferenças/reuso e premissas; P-01-4 exame dos equipamentos recolhidos; P-01-1 congelamento (contenção). Rodada 2 provável: registros de verificação, quem mais viu/decidiu, resultados de ensaios.
- Após 4 pedidos sem mudar o ranking: ainda não aplicável.

### Pedidos e log de consultas
| Rodada | Pedido | Fonte · canal | Hipótese que discrimina | Custo/prazo | Existe? Alternativa informal? | Resultado | Mudou o ranking? | Aprendizado |
|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1 ACAO congelamento de lançamentos e evidências | autoridade do programa | contenção | baixo | formal necessário | R-01-1: executada, sem efeito observável nos indicadores | n/a | |
| 1 | P-01-2 ARTEFATO série temporal de telemetria | analista de telemetria | H1/H3 | baixo | sim | R-01-2: nominal até H0+36 s; bocais dos 2 boosters em deflexão extrema, depois o do motor principal; guinada abrupta | sim: H3 (falha primária de propulsão) rebaixada; H1 (comando errado de atitude) sobe | |
| 1 | P-01-3 ARTEFATO diferenças e reuso vs família anterior | gestão de configuração | H2 | médio | provável | R-01-3: SRI e seu software herdados do lançador anterior (~10 anos, dezenas de voos sem falha desse tipo); restante sem dado | sim: H2 sobe (agora com evidência de reuso) | resposta sobre o restante: sem dado -> perguntar com alvo específico |
| 1 | P-01-4 ARTEFATO exame dos equipamentos recolhidos | equipe de exame de destroços | H1/H3 | médio | parcial | R-01-4: sem dado | não | exame ainda não disponível; reperguntar depois (ESPERAR) |
| 2 | P-02-1 saída de cada unidade do SRI H0+30..37 s | telemetria | H1/H2 | baixo | sim | R-02-1: última msg válida do SRI 1 em ~H0+36,7 s; SRI 2 falha ~0,05 s depois e passa a enviar padrão de diagnóstico | sim: falha em modo comum das 2 unidades idênticas | |
| 2 | P-02-2 dado recebido e tratamento pelo computador de bordo | equipe do computador de bordo | H1/H2/H3 | baixo | sim | R-02-2: OBC só comuta se outro SRI funcionar; usou o padrão de diagnóstico como dado de voo; OBC e programa corretos | sim: H1 especializada (dado inválido tratado como válido); H3 rebaixada mais | custo 5d |
| 2 | P-02-3 especificação do SRI herdado e comparação de faixas com o novo perfil | projeto do SRI | H2 | médio | provável | R-02-3: sem dado | não | pedido composto/amplo demais; reformular em alvos estreitos (P-03-1/2/3) |
| 2 | P-02-4 registros de V&V do SRI/software para este veículo | verificação e validação | H4 | médio | provável | R-02-4: simulador funcional testa tudo em malha fechada, mas com os 2 SRI simulados em software; SRI real só em testes elétricos em malha aberta e de barramento | sim: H4 sobe (barreira: SRI real nunca em malha fechada) | |
| 3 | P-03-1 decodificação do padrão de diagnóstico | equipe do SRI | H2 | baixo | provável | R-03-1: sem dado (decodificação não disponível; exame de destroços também sem dado) | não | contornar com reprodução em bancada (P-04-1) |
| 3 | P-03-2 função em execução na falha e sua finalidade | projeto do software do SRI | H2 | baixo | provável | R-03-2: função de alinhamento segue 50 s após início do modo de voo (H0-3 s), ou seja até ~H0+40 s; útil só antes da decolagem; em voo o movimento seria lido como erro; existe desde lançadores anteriores (reinício após retenção), usada 1 vez em 1989; mantida no novo lançador por comunalidade | sim: H2 ganha mecanismo parcial com evidência (função inútil em voo, ativa até ~H0+40 s, coincide com a falha em H0+36,7 s) | |
| 3 | P-03-3 comparação de perfil de trajetória novo × anterior (40 s) | análise de trajetória | H2 | médio | provável | R-03-3: velocidade horizontal do novo lançador acumula ~5x mais rápido | sim: variável do perfil novo muito acima do anterior (nexo temporal+condição) | |
| 3 | P-03-4 atas das revisões sobre reuso do SRI e do ensaio com SRI simulado | coordenação de revisões | H4 / organizacional | médio | provável | R-03-4: sem dado | não | alvos mais estreitos (P-04-4) |
| 4 | P-04-1 TESTE reprodução em bancada com movimento do voo (controle +) | laboratório SRI | H2 | médio | provável | R-04-1: bancada com unidade idêntica e movimento do voo: SRI para no mesmo instante de voo simulado em que parou no voo; padrão de diagnóstico: sem dado (N de execuções não declarado) | sim: H2 sobe a causa física provável (reprodução positiva) | custo 14d |
| 4 | P-04-2 TESTE controle negativo com movimento do lançador anterior | laboratório SRI | H2 | médio | provável | R-04-2: sem dado | não (teste negativo sem N não conta) | trocar o tipo de variação: reduzir só a velocidade horizontal (P-05-1) |
| 4 | P-04-3 CONSULTA proteções das operações numéricas do alinhamento | software do SRI | H2/H4 | baixo | provável | R-04-3: sem dado | não | reformular como política de erro (P-05-3) |
| 4 | P-04-4 CONSULTA entrega/comparação de requisitos de trajetória com faixas do SRI | coordenação do projeto | H5 | baixo | provável | R-04-4: sem dado | não | perguntar por estratégia de falha comum (P-05-2) e por alertas (P-05-4) |
| 5 | P-05-1 TESTE controle negativo com velocidade horizontal 5x mais lenta | laboratório SRI | H2 | médio | provável | R-05-1: sem dado | não | N=0, não conta |
| 5 | P-05-2 estratégia para falha simultânea dos 2 SRI e análise de modo comum | coordenação do projeto | H4/H5 | baixo | provável | R-05-2: 'não sei; não é meu assunto' | não | destinatário errado ou dado inexistente |
| 5 | P-05-3 política de erro interno do SRI em voo | software do SRI | H6 | baixo | provável | R-05-3: especificação mandava, para qualquer exceção, indicar falha no barramento, gravar contexto na EEPROM e parar o processador; implementado assim; porquê/análise: sem dado | sim: H6 parcial [fato] | |
| 5 | P-05-4 alertas/questionamentos sobre alinhamento em voo e compatibilidade com a trajetória; quem decidiu manter | fornecedor/revisores | H5 | médio | provável | R-05-4: sem dado | não | |

### Quem mais viu e quem decidiu (camada organizacional)
- Quem mais já viu isto: pendente (rodada 2+).
- Quem decidiu, e com que informação: pendente.

### Testes de sanidade
- Explica todos os sintomas?: pendente.
- Remover a causa remove o problema?: pendente.
- Acionável/influenciável via terceiros?: sim, via comissão -> direção do programa/autoridade.
- Evita culpar pessoa?: manter foco em processo.

### Itens não explicados
Tipo exato de erro/variável; controle negativo; por que o SRI 1 parou 72 ms antes; motivo de simular o SRI; estratégia para falha dupla; ausência de registro de revisão.
Todos neste momento (nenhuma causa adotada): por que ~40 s; por que a propulsão parecia normal; por que a barreira de verificação não pegou.

### Causa-raiz adotada
- Causa única justificada: nenhuma; multicausal (ver camadas).
| Camada | Causa-raiz | Rótulo | Evidência / o que falta |
|---|---|---|---|
| física/técnica | Parada em modo comum dos 2 SRI idênticos (função de alinhamento herdada x perfil mais rápido) | [fato] parada (R-02-1, R-04-1); [hipótese] fator exato | falta decodificação, controle negativo |
| lógica/projeto/processo | OBC usa diagnóstico como dado; política de erro 'parar processador'; função inútil mantida em voo; SRI real nunca em malha fechada | [fato] (R-02-2, R-05-3, R-03-2, R-02-4) | falta porquê/análise |
| organizacional | Reuso por comunalidade sem revalidar premissas ao novo perfil | [hipótese] | atas/decisões sem dado |

### Critério de encerramento da investigação
Limite de rodadas atingido; pendências listadas no relatório.
- O que mudaria minha conclusão?: telemetria mostrando origem diferente; destroços com falha primária; registros de ensaio.
- Já tenho essa evidência? não.
- O que falta pedir: ver plano de coleta.
- Tolerância a risco / data-limite: baixa (próximos voos); prazo da comissão: algumas semanas.

## Fase 4 — Soluções (S)
### Métodos escolhidos

### Contradições (melhorar A piora B)

### Opções (≥ 5, incluindo "eliminar" e "não fazer nada")
1 Não fazer nada/voar como está (rejeitada: repete a falha). 2 Eliminar a função de alinhamento em voo. 3 Proteger/tratar a exceção sem parar o processador. 4 Barreira independente: OBC rejeita diagnóstico e fonte/modo degradado independente. 5 Ensaio em malha fechada com SRI real e perfil real. 6 Revisão independente e critério de reuso. Interina: não voar até 2+4+5 validados.

### Matriz de priorização
| Opção | Efetividade | Viabilidade | Aceitabilidade | Custo / ROI | Cria novo problema? | Total |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |

### Solução(ões) escolhida(s)
2+4+5+6 (recomendação à comissão).

## Fase 5 — Protótipo e teste (A + T)
### Protótipo
### Experimentos
### Resultados
Bancada positiva (R-04-1); negativo sem dado.
### Decisão (perseverar / pivotar / parar)

## Fase 6 — Reter e aprender (R)
### Monitoramento
Indicador: itens herdados revalidados/total; dono: comissão/programa; ação: não liberar voo se < 100% sem justificativa.
### Automação / padronização (opcional)
### Resultado final
Causa proximal e cadeia técnica estabelecidas; mecanismo fino e camada organizacional pendentes.
### Lições
Herdar por comunalidade exige revalidar premissas; simular o equipamento real esconde defeitos; redundância idêntica não protege de modo comum; corrigir o gatilho não encerra o risco (assumir outros defeitos latentes).
### Padrão novo para a wiki
- Título do conceito:
- Tipo (framework | tactic | technique | signal | model):
- Resumo:
- Quando usar:

### Métodos usados
- Cynefin — classificar domínio
- Linha do tempo / o que mudou / barreiras / FTA / 5 Porquês [complementar — fora da base]

## Ciclos de reabertura
| Data | De fase → para fase | Motivo | O que muda |
|---|---|---|---|
|  |  |  |  |

## Log de decisões e desvios
- 2026-11-03 · check de fechamento · 6 alerta(s) de portão: Fase 3 ×3, Fase 4 ×1, Fase 5 ×2
- 2026-11-03 · check · 2 alerta(s) de portão: Fase 3 ×1, Ordem das fases ×1
- T0+0d · Fase 0-1 · Modo incidente declarado por risco prospectivo a terceiros (próximos voos, pressão de decisão). Contenção interina = congelamento (P-01-1). Decisão: seguir.
- T0+0d · Fase 2 · Fase 2 retroativa (investigação). Sem baseline numérico: usada variante "esperávamos × aconteceu". Decisão: seguir.
- T0+0d · Fase 3 · Aviso: hipótese H2 é PRIOR; não será adotada sem evidência do Mundo. Decisão: tratar como hipótese viva com teste barato (P-01-3).
- T0+0d · Fase 3 · Aviso: causa não adotada; plano de coleta definido. Decisão: seguir para rodada 1 de pedidos.
- T0+1d · Fase 3 · Rodada 2: pedidos P-02-1..4 focados no SRI herdado (saída, tratamento, especificação, V&V). Exame de destroços sem dado: reperguntar depois. Decisão: seguir; H2 (PRIOR) continua não adotada até evidência de P-02-1/2/3.
- T0+6d · Fase 3 · Rodada 3: causa proximal [fato] = ambas as unidades do SRI (idênticas) param em ~0,05 s e o OBC usa o padrão de diagnóstico como dado. Mecanismo interno do SRI ainda NÃO confirmado (H2 PRIOR segue não adotada até P-03-1). Decisão: seguir; pedidos estreitos sobre decodificação, função, perfil de trajetória e revisões.
- T0+6,5d · Fase 3 · Rodada 4: causa técnica provável [hipótese forte]: função de alinhamento herdada (inútil em voo) rodando até ~H0+40 s, com a trajetória do novo lançador (5x mais rápida em velocidade horizontal), leva ambos os SRI idênticos a falhar. Antes do 1º teste: regra dos três/validação da causa (controle + e −) aplicada em P-04-1/2: N=3, poder declarado. Teste em bancada sem pessoas expostas. H2 (PRIOR) só será adotada se P-04-1 reproduzir e P-04-2 não.
- T0+20,5d · Fase 3 · Rodada 5 (última): reprodução positiva [fato]; negativo sem dado. Aviso: sem controle negativo a atribuição ao perfil mais rápido é [hipótese forte], não [fato]. Decisão: P-05-1 com outra variação (escala de velocidade), poder declarado. Pergunta sem dado repetida 4x (SRI padrão diagnóstico, destroços, V&V, revisões): listar como pendências no relatório. Tolerância a risco baixa: recomendar contenção mantida.
- T0+22,5d · Fase 6 · Fechamento: avisos do check (pedidos sem dado sem aprendizado completo; teste negativo sem N; Fase 4 sem lista formal; Fase 5 sem experimento próprio, pois a validação foi feita por pedidos TESTE em bancada, e decisão = perseverar com recomendação à comissão) · decisão: seguir e fechar por limite de rodadas; pendências listadas no relatório final. Aprendizado dos sem-dado: destinatário/artefato inexistente ou pedido amplo; teste negativo sem N não conta como refutação. aceite de risco: comissão/direção do programa, até haver correção+barreira independente+revisão independente; reverte: retirar o congelamento.
