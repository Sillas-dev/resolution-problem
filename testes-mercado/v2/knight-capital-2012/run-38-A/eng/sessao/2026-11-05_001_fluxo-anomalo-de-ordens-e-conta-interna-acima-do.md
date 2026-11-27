---
id: 2026-11-05-001
titulo: "Fluxo anomalo de ordens e conta interna acima do limite em abertura de pregao"
criado: 2026-11-05
fase: 6
status: encerrada
dominio_cynefin: Caótico,Complicado
modo: incidente
contencao: ativa
tags: []
---

# Fluxo anomalo de ordens e conta interna acima do limite em abertura de pregao

> Rótulos: `[fato]` verificado · `[hipótese]` sem evidência ainda · `[hipótese por analogia — verificar com evidência]` ("isso parece o caso X"; nunca fato) · `[complementar — fora da base]` método externo à wiki.
> Portões são avisos: se um critério de saída não for atendido, registre o aviso e a decisão do usuário no Log ao final.
> `modo`: projeto | incidente · `contencao`: nenhuma | ativa | concluida (ver `references/00-contencao-incidente.md`). Em **incidente agudo** preencha só: Resumo bruto, Contenção em curso, Linha do tempo, Evidências a preservar e Log; o resto vem depois.

## Resumo bruto do problema
Briefing: roteador automático de ordens despejando volume muito acima do justificado por pedidos de clientes; várias ações com preços/volumes estranhos; conta interna de posições temporárias crescendo sem parar, acima do limite; mesa e bolsa ligando; origem desconhecida; fluxo continua.

## Contexto
- Quem é afetado: corretora/market maker, clientes, mercado (terceiros), bolsa.
- Onde acontece: roteador automático de ordens; conta interna de posições temporárias.
- Quando começou / frequência / padrão no tempo: primeiros minutos do pregão; relógio T0+5min; contínuo.
- Impacto: perda financeira crescente por minuto (sem número ainda); risco a terceiros (preços/volumes de várias ações).
- Urgência / prazo: máxima, dano ativo.
- O que já foi tentado: desconhecido, pedir ao Mundo (briefing não cita).
- Evidências e dados disponíveis: só o briefing.
- Quem decide / esfera: desconhecido; assume-se operações de TI com acesso ao roteador; parar a negociação é decisão da gestão/risco.
- Soluções flutuantes: nenhuma.
- Casos parecidos já resolvidos (`ps.py casos`): não consultado (isolamento).

## Contenção em curso
| Ação (contenção) | Início (data/hora) | Dono | Efeito colateral / como reverter | Critério de retirada | Efetividade verificada? | Pode agravar? (pré-mortem) · aprovação de segurança |
|---|---|---|---|---|---|---|
| [contenção] Copiar logs/estado e suspender emissão de ordens do roteador automático ao mercado (sem reiniciar nem reverter versão); mesa trata clientes manualmente; informar a bolsa | T0+5min (pedido P-01-1) | responsável pela operação do roteador + gestão de risco | Posições abertas sem hedge e clientes sem rota automática; reverter religando o envio | Causa identificada e corrigida, posição interna zerada ou aprovada pelo risco, verificação independente antes de religar | Não ainda; verificar fluxo = 0 e posição estável | Pode agravar deixando posição sem hedge; mitigação: risco gere manualmente; se fluxo persistir, outra fonte: desconectar sessão com a bolsa |
| [contenção] (R2) Isolar o servidor smars-08 (sem reiniciar), manter os outros sete; NÃO reverter build dos sete | T0+13min (pedido P-02-1) | operação de TI do roteador | Perde 1 de 8 servidores de capacidade; reverter reconectando | smars-08 só volta com build igual aos outros sete e causa corrigida | Sim: operação informa fluxo cessou em 1–2 min (R-02-1a); bolsa confirma que o fluxo anômalo cessou (R-03-1b) | Contenção R1 foi inefetiva (R-01-1b: controle de parada não existe; R-01-1c sem dado). Pode agravar se a fonte não for o smars-08: então desconectar sessões pela bolsa |

## Linha do tempo
| Hora (fuso) | Evento / mudança | Fonte | Rótulo |
|---|---|---|---|
| T0 (abertura do pregão, hora real desconhecida) | início das ordens anômalas | briefing | [fato] |
| T0+5min | fluxo continua; posição interna acima do limite; mesa e bolsa ligando | briefing/abertura | [fato] |
| T0+5min | contenção solicitada (P-01-1) | engenheiro | [fato] (pedido, não efeito) |
| 27–31/jul | instalação do código novo (programa da bolsa) em sete servidores; smars-08 não atualizado | R-01-3a | [fato] |
| T0+5 a T0+13min | parada de envio não existe (R-01-1b); fluxo sem efeito observável da contenção | R-01-1 | [fato] |
| T0+5 a T0+13min | dezenas de ações atípicas, pausas em cinco; bolsa afirma sistemas normais | eventos públicos R1 | [fato] |
| T0+13min | smars-08 emite razão child/parent extrema; demais sete normais | R-01-3c | [fato] |

## Evidências a preservar
| Evidência | Onde está | Quem guarda | Prazo de perda | Preservada? |
|---|---|---|---|---|
| Logs e estado de cada servidor do roteador | servidores do roteador | infraestrutura | reinício/rotação de logs | pedido em P-01-1 (snapshot antes de parar) |
| Registro de ordens enviadas ao mercado e confirmações | roteador / bolsa | operação / bolsa | fim do pregão | pedido em P-01-1 |
| Estado da conta interna de posições | sistema de risco | risco | fim do dia | pedido em P-01-1 |
| Registros de implantação/configuração | equipe do sistema | equipe do sistema | desconhecido | pedido em P-01-2 |

## Decisões fora da minha esfera
| Decisão | Quem decide | Minha recomendação / o que eu faria | Evidência que o convenceria | Status |
|---|---|---|---|---|
| Parar o fluxo, comunicar a bolsa/regulador, tratar posição já acumulada e eventuais ordens a cancelar | Diretoria/gestão de risco e compliance | Manter smars-08 isolado; não reverter os sete; liquidar a posição acumulada de forma controlada e supervisionada; informar a bolsa/regulador | R-03-1b, R-04-2 | fluxo cessado; liquidação e comunicação pendentes de decisão |

## Fase 1 — Classificação (D)
- Domínio Cynefin: caótico (conter) + complicado (causa analisável por especialista).
- Partes: dano ativo = caótico; causa técnica = complicado; falha de controles = complicado.
- Zona Stacey: n/a.
- Exposição ativa: sim. Pode agir: operação de TI/mesa; reversível: parar envio do roteador.
- Modo de ação: modo incidente; contenção antes de investigar.
- Métodos propostos: linha do tempo + "o que mudou" + FTA/barreiras [complementar — fora da base]; Cynefin [[Cynefin Framework]]. Sem troca (não há humano).

## Fase 2 — Declaração do problema (retroativa)
### Sintoma × problema × causa × solução disfarçada
| Afirmação | Tipo (sintoma / problema / causa / solução) | Evidência |
|---|---|---|
| Volume de ordens muito acima do justificado | sintoma | briefing [fato] |
| Conta interna acima do limite e crescendo | sintoma | briefing [fato] |
| Controles não pararam o fluxo | problema (hipótese) | [hipótese] H5 |
| Mudança/implantação com defeito | causa | [hipótese] H1/H2/H3 |

### Declaração de necessidade
Buscamos entender a origem do fluxo anômalo de ordens e conter a exposição para que o envio ao mercado volte a corresponder aos pedidos de clientes e a posição interna volte ao limite, medido pela razão ordens enviadas/ordens-pai e pelo tamanho da posição.

### Must-have / Nice-to-have
Must: parar o dano; preservar evidência; avisar bolsa. Nice: manter serviço aos clientes por rota manual.

### Métrica e baseline
Esperávamos envio proporcional às ordens de clientes e posição interna dentro do limite; aconteceu volume absurdo e limite excedido; lacuna: sem números ainda (a obter em P-01-3). Conclusão vai à diretoria/risco.

## Fase 3 — Causa-raiz (E)
### Métodos escolhidos
O que mudou na janela + FTA + análise de barreiras [complementar — fora da base]: incidente com gatilho provável em mudança e controles que não pararam o fluxo.

### Iceberg (eventos → padrões → estrutura)

### Cadeia de porquês / árvore (cada elo: [fato] ou [hipótese] + evidência)

### O que mudou · é × não é · variáveis confundidas
<!-- Mudanças de QUALQUER tipo na janela anterior ao início (data/hora exata). É × não é (onde/quando/quem-qual/quanto). Com × sem falha. Variáveis coladas (fornecedor × mercado × volume...) e o teste que as separa. -->

### Barreiras (queijo suíço) e "por que escapou?"
- Verificação de versão por servidor no deploy: não existia (R-02-3c). Segundo revisor/procedimento escrito: não existiam (R-02-2b). Teste da mistura de versões: sem dado (P-04-4).
- Detecção: e-mails automáticos de rejeição citando o erro "Power Peg disabled" desde ~T0-89min; existiam mas ninguém os tratava como alarme (dependia de ação humana, sem dono) (R-03-3).
- Parada de envio (kill switch): não existe (R-01-1b). Monitor de posição desligado da entrada de ordens (R-01-4b): limite só informa.
- Remoção do código morto antes de reaproveitar o flag: não feita (R-02-4c).
- Escapou por: 4 barreiras ausentes/furadas em série; gatilho = deploy parcial manual (R-02-3).

### Hipóteses de causa
<!-- Hipótese só fica viva enquanto houver teste discriminante viável; senão rebaixe (dormente). "Quem/artefato" = função e documento formal; "Acesso/prazo" = público/interno/restrito/formal + quanto tempo. Prior. = A/M/B (probabilidade ÷ custo do teste). -->
| Hipótese | Confirmaria | Refutaria | Teste mais barato | Quem/artefato tem o dado | Acesso/prazo | Prior. | Status |
|---|---|---|---|---|---|---|---|
| H1 mudança de software/config na janela anterior à abertura [fato parcial: instalação 27–31/jul (R-01-3a); registro formal sem dado R-01-2] | registro de mudança coincide com início | sem mudança na janela | registros de implantação | equipe do sistema; registro de mudanças | interno, rápido | A | aberta |
| H2 implantação parcial/inconsistente entre servidores [fato: R-01-3a, R-01-3c localizam o fluxo no smars-08] | versão/config divergente concentra volume | servidores idênticos e volume uniforme | comparação versão/config por servidor + volume por servidor | infraestrutura | interno, rápido | A | confirmada (localização) |
| H3 lógica antiga reativada por flag reaproveitado [fato: R-02-4a, 4c]; não contar preenchimentos [hipótese: R-02-4b sem dado] | ordens-filhas repetidas sem preenchimento ligadas a parâmetro/código antigo | ordens-filhas com confirmações normais | log de ordens por ordem-pai + histórico do código/parâmetro | equipe do sistema | interno, médio | A | gatilho confirmado; mecanismo aberto (P-03-2) |
| H4 entrada externa anômala (duplicação/reprocessamento) [hipótese] | razão enviadas/ordens-pai ≈ 1 mas pais duplicados | pais normais e filhos excessivos | razão por servidor | operação | interno, rápido | B | quase refutada (R-01-3c: 7 servidores com a mesma entrada normais) |
| H5 controles de risco só alertam / não cobrem a conta interna [hipótese] | limite configurado como alerta | limite bloqueante e contornado | consulta ao risco | gestão de risco / compliance | interno, rápido | A (camada organizacional) | confirmada: PMON não ligado à entrada de ordens (R-01-4b) [fato]; sem controle de parada (R-01-1b) |
| H6 processo de implantação manual sem verificação/checklist [hipótese; indício R-01-3a, R-01-2] | quem instalou confirma ausência de conferência | checklist existia e smars-08 passou | consulta executor (P-02-3) | executor da instalação | interno, rápido | A | confirmada: deploy manual sem verificação (R-02-3a, 3c) [fato] |
| H7 pressão de prazo do programa da bolsa sem revisão/homologação [hipótese] | gestão confirma prazo e ausência de revisão | revisão independente e homologação existiram | consulta gestão (P-02-2) | gestão de TI | interno, rápido | M | parcial: sem segundo revisor e sem procedimento escrito (R-02-2b) [fato]; prazo/decisor desconhecido |

### Artefato discriminante e plano de coleta
- Artefato discriminante: comparação versão/config por servidor + volume por servidor (P-01-3) e registro de mudanças (P-01-2).
- Já existe e posso pedir de graça (pedir primeiro): registros de mudança; logs de ordens; configuração dos limites; relatórios prévios de auditoria/compliance.
- Após 4 pedidos sem mudar o ranking, artefatos existentes ainda não pedidos: n/a (rodada 1).

### Pedidos e log de consultas
| Rodada | Pedido (1 alvo, artefato, função) | Fonte · canal | Hipótese que discrimina | Custo/prazo | Existe? Alternativa informal? | Resultado | Mudou o ranking? | Aprendizado (se errado/sem dado) |
|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1 contenção: snapshot + suspender emissão | operação do roteador | n/a (dano) | imediato | sim | pendente | n/a | |
| 1 | P-01-2 registros de mudança | equipe do sistema | H1,H2,H3 | rápido | sim | pendente | | |
| 1 | P-01-3 versão/config e volume por servidor | infraestrutura | H2,H4 | rápido | sim | pendente | | |
| 1 | P-01-4 limites e avisos prévios | risco/compliance/auditoria | H5 | rápido | sim | PMON não ligado à entrada; limites/avisos: sem dado | sim (H5 confirmada) | avisos prévios: sem dado ⇒ trocar destinatário |
| 1 | resultados P-01-1/2/3 | ver R-01 | H1,H2,H4 | | | smars-08 build antigo e razão anômala; contenção inexistente; registros sem dado | sim (H2) | Sem dado em registro de mudanças (R-01-2), limites/disparos (R-01-4a/c/d), contenção (R-01-1c): premissa falha = destinatário/artefato (equipe do roteador não mantém registro; função de risco não conhece limites); trocar para executor da instalação, gestão de TI e código-fonte |
| 2 | P-02-1 isolar smars-08 | operação | H2 (dano) | imediato | sim | fluxo cessa em 1–2 min; posições permanecem | sim (H2 confirmada) | NOC sem dado: usar bolsa |
| 2 | P-02-2 gestão aprovou prazo/revisão | gestão de TI | H6,H7 | rápido | sim | sem 2º revisor, sem procedimento escrito; resto não sabe | parcial | decisor do prazo: gestão não sabe ⇒ auditoria (FORMAL) |
| 2 | P-02-3 executor da instalação | executor | H6 | rápido | sim | manual, sem script, sem verificação de versão (R-02-3) | sim (H6) | |
| 2 | P-02-4 código antigo vs novo | desenvolvimento | H3 | médio | sim | flag reaproveitado aciona Power Peg no build antigo; contagem de preenchimentos sem dado | sim (H3) | 4b sem dado ⇒ pedir histórico de versionamento (P-03-2) |
| 3 | P-03-1 bolsa: taxa de ordens por minuto | bolsa | H2 (contenção) | rápido | sim | fluxo cessou (R-03-1b); taxa/ordens abertas sem dado | sim (contenção validada) | sem dado numérico: bolsa não tem série por minuto à mão |
| 3 | P-03-2 histórico de versionamento da lógica legada | equipe do roteador | H3, H8 | médio | sim | sem dado (R-03-2a/b) | não | 2º sem dado: troco forma para TESTE isolado (P-04-2) |
| 3 | P-03-3 alertas automáticos antes/durante a abertura | operação/monitoramento | H5 detecção | rápido | sim | e-mails de rejeição citando SMARS e "Power Peg disabled" desde ~T0-89min, ninguém tratou como alarme (R-03-3) | sim (barreira de detecção) | |
| 3 | P-03-4 relatórios prévios de auditoria/compliance | auditoria/compliance | H7 | até T0+60min | informal negado | sem dado até agora (R-03-4a/b); FORMAL aguarda prazo | não | esperar prazo (P-04-3) |
| 4 | P-04-1 posição e perda | risco/mesa | impacto | rápido | sim | posições na 33 Account cresceram rápido; valores e perda sem dado (R-04-1) | não | magnitude fica para a gestão de risco medir; não muda a causa |
| 4 | P-04-2 teste isolado do build anterior com flag | equipe do roteador | H3 mecanismo | médio | sim | build anterior + flag: child por parent extremamente alto, envio não para após parent preenchida; build novo normal (R-04-2) | sim (H3 mecanismo confirmado) | |
| 4 | P-04-3 esperar resposta formal | auditoria/compliance | H7 | T0+60min | formal | nenhuma resposta até T0+60min (R-04-3) | não | prazo de auditoria maior que a janela do incidente; fica como pendência |
| 4 | P-04-4 testes pré-implantação | desenvolvimento | H8 | rápido | sim | passou nos testes do programa da bolsa; mistura de versões e flag no build anterior: não sabe (R-04-4) | parcial | não há evidência de teste da mistura de versões |

### Quem mais viu e quem decidiu (camada organizacional)
- Quem mais já viu isto: mesa e bolsa ligando; bolsa afirma que seus sistemas e circuit breakers funcionam; pausas em cinco ações (R1 eventos públicos). Avisos internos prévios: sem dado (R-01-4c/4d); pedido de novo a gestão (P-02-2).
- Quem decidiu, e com que informação (fato: ninguém comprova decisão; gestão desconhece): gestão de tecnologia não sabe (R-02-2a); sem segundo revisor e sem procedimento escrito (R-02-2b). Pedido FORMAL à auditoria (P-03-4).

### Testes de sanidade
- Explica todos os sintomas?:
- Remover a causa remove o problema?:
- É acionável ou influenciável via terceiros? (quem age, que evidência convence):
- Evita culpar pessoa em vez de processo?:

### Itens não explicados
Se o build antigo conta preenchimentos (R-02-4b sem dado); por que o smars-08 ficou fora (R-02-3c: sem comprovante); decisor do prazo; magnitude da posição e perda; quais controles de limite existiam (R-01-4a/c sem dado).

### Causa-raiz adotada
<!-- UMA LINHA POR CAMADA (falhas relevantes são multicausais): física/técnica · lógica/projeto/processo · humana/informação · organizacional/regulatória. Rótulo: [fato] ou [hipótese]. Problema simples com causa única de fato? Preencha o campo "Causa única justificada" logo abaixo com o porquê. -->
- Causa única justificada: não aplicável (multicausal, ver camadas)
| Camada | Causa-raiz | Rótulo [fato]/[hipótese] | Evidência / o que falta |
|---|---|---|---|
| física/técnica | smars-08 com build anterior: o flag reaproveitado do programa novo aciona o Power Peg legado, que gera ordens-filhas em excesso | [fato] gatilho, localização e mecanismo (envio de filhas não para após preenchimento da parent, reproduzido em ensaio isolado) | R-01-3a, 3c, R-02-1a, R-02-4a, 4c, R-04-2; falta só o porquê interno do código (sem dado) |
| lógica/projeto/processo (detecção incluída: alertas por e-mail sem dono R-03-3) | implantação nos 8 servidores sem verificação/controle de configuração; sem parada de envio; monitor de posição fora da entrada de ordens | [fato] deploy manual sem verificação por servidor, sem segundo revisor, sem procedimento escrito, sem parada de envio, monitor de posição fora da entrada de ordens; código morto reaproveitado em vez de removido antes | R-02-3a,3c, R-02-2b, R-01-1b, R-01-4b, R-02-4c |
| organizacional | prazo/priorização sem revisão e sem acompanhamento de avisos | [fato] ausência de procedimento escrito e de revisão (R-02-2b), alertas sem dono (R-03-3c); [hipótese] prazo/priorização e acompanhamento de avisos prévios | R-02-2b, R-03-3c; auditoria sem resposta (R-04-3) |

### Critério de encerramento da investigação
<!-- Para não parar por rito nem cedo demais. Tolerância a risco BAIXA (dano ativo/terceiros): agir com contenção + gatilho de reversão enquanto espera. Sem exposição: pode esperar evidência de prazo longo, com data-limite e decisão provisória registradas. -->
- O que mudaria minha conclusão?: a divergência (ou não) entre servidores e o registro de mudanças.
- Já tenho essa evidência? (sim/não): sim (R-01-3a/c, R-02-1a, R-04-2); resta só detalhe organizacional.
- Se não, o que falta pedir: P-01-2, P-01-3, P-01-4; risco de agir sem ela: baixo para a contenção (reversível).
- Tolerância a risco / data-limite: baixa (dano ativo); contenção sem esperar a causa.

## Fase 4 — Soluções (S)
### Métodos escolhidos
Matriz de priorização simples; barreira independente [complementar — fora da base].

### Contradições (melhorar A piora B)
Parar o envio protege o mercado mas deixa posição sem hedge e clientes sem rota.

### Opções (≥ 5, incluindo "eliminar" e "não fazer nada")
- 1. Não fazer nada: rejeitada, dano ativo.
- 2. Reverter os sete ao build antigo: rejeitada (reproduz a falha, R-04-2).
- 3. Manter smars-08 isolado e atualizar com build novo + verificação independente antes de religar (curto prazo).
- 4. Parada de envio (kill switch) por servidor e global, e ligar o monitor de posição à entrada de ordens com bloqueio (médio) [barreira independente].
- 5. Deploy automatizado com verificação de versão por servidor, segundo revisor e procedimento escrito (médio).
- 6. Eliminar o código morto (Power Peg) e proibir reaproveitar flags (médio).
- 7. Tornar os e-mails de erro alarme com dono, escalonamento e bloqueio de abertura (curto).
- 8. Revisão independente de projeto, software e risco, e teste de falhas além da observada (longo).
- 9. Eliminar o processo manual de cópia de arquivos (ver 5).
Contramedida interina: operar com 7 servidores, ordens de clientes com dupla checagem de taxa; retorno ao serviço do smars-08 só com build igual verificado.
<!-- Não encerre com esta seção vazia: o ps.py check avisa. Em incidente inclua a contramedida INTERINA (operar com restrição) e o critério de retorno ao serviço. -->

### Matriz de priorização
| Opção | Efetividade | Viabilidade | Aceitabilidade | Custo / ROI | Cria novo problema? | Total |
|---|---|---|---|---|---|---|
| 3 isolar e atualizar smars-08 | A | A | A | B | não | alto (remendo local) |
| 4 parada de envio + monitor bloqueante | A | M | M | M | falsos bloqueios | alto |
| 5 deploy automatizado verificado | A | M | A | M | não | alto |
| 6 remover código morto/proibir reuso de flag | A | A | A | B | não | alto |
| 7 alerta com dono | M | A | A | B | ruído | médio |
| 2 reverter os sete | negativa | A | - | B | agrava | descartar |

### Solução(ões) escolhida(s)
Curto: 3 e 7. Médio: 4, 5, 6. Longo: 8. (Escolha final da diretoria; recomendação do engenheiro.)

## Fase 5 — Protótipo e teste (A + T)
### Protótipo
Não construído; validação proposta no relatório.
<!-- Versão de baixa fidelidade / piloto que permite testar a solução barato. -->

### Experimentos
Validar causa: ensaio isolado (P-04-2), build anterior+flag (positivo) e build novo (controle negativo). Validar solução: repetir o ensaio e conferir a versão em todos os servidores após a correção.
<!-- Uma ficha por experimento (templates/experimento.md): hipótese, métrica, baseline, critérios ANTES, amostra, duração, riscos, quem coleta. -->

### Resultados
Ensaio P-04-2 confirmou a causa técnica (R-04-2a/b/c).

### Decisão (perseverar / pivotar / parar)
Perseverar: causa validada; seguir para correção e barreiras.

## Fase 6 — Reter e aprender (R)
### Monitoramento
Indicador: razão ordens enviadas por ordem-pai por servidor; limiar: acima do normal dos sete servidores; contínuo; dono: operação do roteador; ação: parada de envio daquele servidor. Versão por servidor conferida a cada deploy.
<!-- Indicador · limiar de alerta · frequência · responsável · ação quando desviar. -->

### Automação / padronização (opcional)

### Resultado final
Fluxo cessado pelo isolamento seletivo do servidor com build antigo; posição acumulada a liquidar.

### Lições
Deploy manual sem verificação, código morto reaproveitado, ausência de parada de envio e alertas sem dono se combinaram. Não explicado: por que o smars-08 ficou fora; decisor do prazo; magnitude da perda.

### Padrão novo para a wiki
- Título do conceito:
- Tipo (framework | tactic | technique | signal | model):
- Resumo:
- Quando usar:

### Métodos usados
- Cynefin: classificar domínio
- O que mudou, FTA e barreiras: causa e escape [complementar — fora da base]
- Ensaio com controle positivo e negativo: validar causa
<!-- Uma linha por método: "- Cynefin — classificar domínio" -->

## Ciclos de reabertura
<!-- Volta de fase ou recorrência: registre o motivo. Não duplique a sessão. -->
| Data | De fase → para fase | Motivo (evidência nova, teste falhou, recorrência) | O que muda na causa/solução |
|---|---|---|---|
|  |  |  |  |

## Log de decisões e desvios
- 2026-11-05 · check de fechamento · 0 alerta(s) de portão (limpo)
- 2026-11-05 · check de fechamento · 2 alerta(s) de portão: Fase 4 ×1, Ordem das fases ×1
- 2026-11-05 · check · 0 alerta(s) de portão (limpo)
- 2026-11-05 · check · 0 alerta(s) de portão (limpo)
- 2026-11-05 · check · 1 alerta(s) de portão: Fase 3 ×1
- 2026-11-05 · check · 2 alerta(s) de portão: Fase 3 ×2
- 2026-11-05 · check · 1 alerta(s) de portão: Ordem das fases ×1
<!-- data/hora · fase · evento (aviso emitido, atalho, volta de fase, troca de método, "Fase 2 retroativa") · decisão do usuário. Linha com aviso/⚠/pendente e SEM "decisão" conta como pendência no ps.py check. Segurança/vida: acrescente "aceite de risco: quem, até quando, o que reverte". -->
- T0+5min · Fase 1 · modo incidente declarado; contenção primeiro · decisão: contenção interina antes de investigar (P-01-1).
- T0+5min · Fase 2 retroativa · declaração escrita após contenção solicitada · decisão: seguir.
- T0+5min · Fase 3 · aviso: hipótese H3 é por analogia/PRIOR · decisão: não adotar sem evidência do Mundo.
- T0+5min · Fase 3 · aviso: sem evidência ainda, causa não adotada · decisão: seguir com pedidos P-01-2 a P-01-4.
- T0+13min · Fase 3 · contenção R1 inefetiva (R-01-1b não existe interruptor) · decisão: contenção seletiva do smars-08 (P-02-1), sem reverter os sete.
- T0+13min · Fase 3 · aviso: pedidos de camada organizacional (R-01-4c/d) sem dado · decisão: trocar destinatário para gestão de TI e executor (P-02-2/3).
- T0+21min · Fase 3 · contenção seletiva efetiva por relato da operação; verificação independente pedida à bolsa (P-03-1) · decisão: manter isolamento; não reverter os sete.
- T0+21min · Fase 3 · aviso: pedidos de auditoria/compliance sem dado em duas rodadas · decisão: escalar a FORMAL (P-03-4) após alternativa informal negada.
- T0+29min · Fase 3 · bolsa confirma fluxo cessou; e-mails de alerta pré-abertura existiam sem tratamento · decisão: registrar barreira de detecção; manter isolamento.
- T0+29min · Fase 3 · aviso: mecanismo H3 e camada organizacional sem dado (2 tentativas) · decisão: trocar forma (TESTE isolado P-04-2, ESPERAR formal até T0+60min, desenvolvimento P-04-4).
- T0+60min · Fase 3-6 · causa técnica validada por ensaio; auditoria sem resposta · decisão: fechar com pendências registradas; aviso: compliance sem resposta, risco de lacuna organizacional aceito pelo engenheiro.
- T0+60min · Fase 5 · aviso: implantar sem teste da correção · decisão: validação proposta no relatório (ensaio por servidor).
