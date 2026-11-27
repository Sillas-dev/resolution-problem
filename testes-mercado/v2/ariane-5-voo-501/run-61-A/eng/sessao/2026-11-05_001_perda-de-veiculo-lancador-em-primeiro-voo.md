---
id: 2026-11-05-001
titulo: "Perda de veiculo lancador em primeiro voo - inquerito"
criado: 2026-11-05
fase: 3
status: aberta
dominio_cynefin: Complicado,Caótico
modo: incidente
contencao: ativa
tags: [investigacao, seguranca]
---

# Perda de veiculo lancador em primeiro voo - inquerito

> Rótulos: `[fato]` verificado · `[hipótese]` sem evidência ainda · `[hipótese por analogia — verificar com evidência]` ("isso parece o caso X"; nunca fato) · `[complementar — fora da base]` método externo à wiki.
> Portões são avisos: se um critério de saída não for atendido, registre o aviso e a decisão do usuário no Log ao final.
> `modo`: projeto | incidente · `contencao`: nenhuma | ativa | concluida (ver `references/00-contencao-incidente.md`). Em **incidente agudo** preencha só: Resumo bruto, Contenção em curso, Linha do tempo, Evidências a preservar e Log; o resto vem depois.

## Resumo bruto do problema
<!-- Nas palavras do próprio usuário, sem polir. Sintoma observado, não interpretação nem solução. -->
Veículo lançador de satélites novo, primeiro voo. ~40 s após a ignição saiu da trajetória, começou a se romper, autodestruição acionada (conforme projeto). Perda total da carga (4 satélites científicos). Propulsão parecia normal até pouco antes do desvio. [fato, briefing]

## Contexto
- Quem é afetado: programa (~10 anos), operador, clientes dos 4 satélites; terceiros em voos futuros (risco a terceiros/segurança de range). [fato parcial]
- Onde acontece: voo inaugural do veículo (única ocorrência).
- Quando começou / frequência / padrão no tempo: ~T+40 s do voo; evento único (N=1 voo).
- Impacto: perda do veículo e de 4 satélites; decisão pendente sobre próximos voos.
- Urgência / prazo: algumas semanas para causa(s) e recomendações; pressão para decidir próximos voos.
- O que já foi tentado: comissão criada; dados recolhidos (telemetria até o fim, radar, parte dos equipamentos dos destroços).
- Evidências e dados disponíveis: telemetria, radar, equipamentos recuperados. Resto: desconhecido, pedir ao Mundo.
- Quem decide / esfera de influência do usuário: sou da equipe técnica de apoio à comissão; recomendo, não decido voos futuros.
- Soluções flutuantes: nenhuma trazida no briefing.
- Casos parecidos já resolvidos (`ps.py casos`): não consultado (isolamento: pasta de casos proibida).

## Contenção em curso
<!-- Ação REVERSÍVEL para parar/limitar o dano. NÃO é solução. Uma linha por ação. Em incidente/risco a terceiros a contenção interina é OBRIGATÓRIA e vem ANTES da investigação profunda, com critério de retirada. Pré-mortem: "esta ação pode agravar?"; teste em equipamento/sistema de risco só com aprovação de quem responde pela segurança. Sem "critério de retirada" o ps.py check avisa. -->
| Ação (contenção) | Início (data/hora) | Dono | Efeito colateral / como reverter | Critério de retirada | Efetividade verificada? | Pode agravar? (pré-mortem) · aprovação de segurança |
|---|---|---|---|---|---|---|
| [contenção] Suspender (não autorizar) novos lançamentos do mesmo veículo/configuração até a comissão apresentar causa(s) e recomendações | T0+0d (pedido P-01-1) | Autoridade que decide os próximos voos (operador/agência); eu recomendo | Atrasa cronograma e receita; reversível por nova autorização | Causa(s) técnica(s) confirmada(s) por evidência, correção/barreira implementada e revisão independente concluída; ou decisão formal da autoridade com aceite de risco | Parcial: gestão registrou e decidiu suspender (R-01-1a, ate T0+3d); ação executada, sem efeito observável nos indicadores (R-01-1b) | Pode agravar? Pouco: não toca no hardware; risco de pressão para pular análise. Sem aprovação de segurança necessária (não é teste em equipamento) |

## Linha do tempo
<!-- Hora exata · evento · fonte · [fato]/[hipótese]. Compare o minuto do início do sintoma com as mudanças da janela. -->
| Hora (fuso) | Evento / mudança | Fonte | Rótulo |
|---|---|---|---|
| T0+0d (ignição) | Ignição / início do voo | briefing | [fato] |
| ~T0+0d, ignição+40 s | Desvio de trajetória, início de ruptura, autodestruição acionada | briefing | [fato] |
| ignição+(?) s | Primeira anomalia em qualquer parâmetro (antes do desvio) | a obter (telemetria) | desconhecido |

## Evidências a preservar
<!-- O que some se ninguém guardar (logs, estado, lotes, peças, mensagens). Antes de reiniciar/reverter/descartar. -->
| Evidência | Onde está | Quem guarda | Prazo de perda | Preservada? |
|---|---|---|---|---|
| Telemetria bruta completa, radar | comissão (já em posse, segundo briefing) | a confirmar | cópia íntegra com hash | a confirmar |
| Equipamentos recolhidos dos destroços | comissão | a confirmar | exame não destrutivo antes de destrutivo | a confirmar |
| Registros de qualificação/ensaio/revisões do projeto e do software de voo, versões congeladas | equipes de projeto/qualidade | a confirmar (pedir R2) | congelar versões e registros, impedir sobrescrita | a confirmar |
| Hardware e software idênticos nos próximos veículos/lotes | operador | a confirmar | manter em quarentena sem alteração | a confirmar |

## Decisões fora da minha esfera
<!-- Decisões que não são do usuário (recall, desligar sistema, comunicação externa, regulador). Escalar com recomendação registrada. Em incidente/risco a terceiros: ao menos UMA linha (quem decide parar/recolher/avisar o regulador ou outros usuários); vazia, o ps.py check avisa. -->
| Decisão | Quem decide | Minha recomendação / o que eu faria | Evidência que o convenceria | Status |
|---|---|---|---|---|
| Autorizar ou não os próximos voos | Autoridade/diretoria do operador do programa (e regulador, se houver) | Suspender até causa confirmada + barreira independente + revisão independente | Causa técnica confirmada e correção testada; ausência de falha latente além da achada | Pedido enviado (P-01-1) |
| Comunicação a clientes/outros operadores do mesmo equipamento | Operador / comissão | Comunicar achados preliminares a quem usa equipamento ou software comum | Evidência de que a causa atinge outros usuários | A avaliar |

## Fase 1 — Classificação (D)
- Domínio Cynefin: complicado (investigação técnica por especialistas); parte "decisão sobre próximos voos" com urgência de contenção (caótico/risco a terceiros).
- Partes do problema em domínios diferentes: causa técnica = complicado; decisão sob pressão = contenção + governança.
- Zona Stacey: n/a.
- Há exposição ativa enquanto investigamos?: sim, risco em voos futuros do mesmo projeto e a terceiros; reversível = suspender autorização de novos voos e congelar configuração.
- Modo de ação decorrente: incidente (contenção primeiro: suspensão e preservação), depois Fase 3 completa.
- Métodos propostos: FTA + o que mudou + é×não é + barreiras + linha do tempo + 5 Porquês até camada organizacional [complementar — fora da base]; Iceberg [[Systems Thinking]] para a estrutura. Sem usuário humano: adoto.

## Fase 2 — Declaração do problema
### Sintoma × problema × causa × solução disfarçada
| Afirmação | Tipo (sintoma / problema / causa / solução) | Evidência |
|---|---|---|
| Veículo saiu da trajetória ~40 s e se rompeu | sintoma | briefing [fato] |
| Perda de veículo e carga no 1º voo; decisão de próximos voos sem causa conhecida | problema | briefing [fato] |
| Causa técnica e organizacional | desconhecida (Fase 3) | a obter |
| Nenhuma solução disfarçada trazida | n/a | n/a |

### Declaração de necessidade
<!-- "Buscamos X para alcançar Z, medido por W." Uma frase, sem solução embutida. -->
Fase 2 retroativa (incidente). Esperávamos: voo nominal até a inserção em órbita. Aconteceu: desvio de trajetória e ruptura ~40 s após a ignição, com autodestruição. Lacuna: causa(s) técnica(s) e organizacional(is) desconhecidas. Buscamos identificar, com evidência, as causas da perda e as barreiras que falharam, para recomendar à comissão se, quando e sob que condições voar de novo, em poucas semanas.

### Must-have / Nice-to-have
<!-- Requisitos que qualquer solução precisa atender × desejáveis. Baseados em evidência, não em suposição. -->

### Métrica e baseline
<!-- Como saberemos que melhorou? Valor atual (antes) medido ou estimado, COM NÚMERO e de onde vem. Investigação/retrospectiva (sem indicador a melhorar): "Esperávamos X; aconteceu Y; lacuna Z" + dados disponíveis + quem recebe a conclusão. Evento raro: use proxy de exposição como denominador. -->
Variante investigação. Baseline numérico: 1 voo, 1 falha, ~40 s de voo (proxy de exposição: N=1 voo; taxa de falha não estimável). Dados: telemetria até o fim, radar, parte dos equipamentos recolhidos. Métrica: hipóteses fechadas com evidência / total, confiança por camada, prazo de algumas semanas. Quem recebe: comissão independente; ela decide/recomenda sobre próximos voos.

## Fase 3 — Causa-raiz (E)
### Métodos escolhidos
<!-- Método(s) + justificativa de uma linha + se o usuário trocou. Ver references/seletor-de-metodos.md -->
- FTA + linha do tempo + o que mudou + é×não é + barreiras [complementar — fora da base]: acidente com perda; precisa separar origem e detecção.
- 5 Porquês com evidência até camada organizacional [[Lean Startup]]; Iceberg [[Systems Thinking]] para estrutura/modelos mentais.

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
| H1 Falha do sistema de bordo/SRI (fonte comum às unidades) levou à deflexão extrema dos bocais | leitura das unidades (R-02-1) | atuadores divergindo do comando | reprodução em solo (P-03-1) e interface (P-03-2) | fornecedor SRI; projeto controle | dias | A | CONFIRMADA em parte [fato R-02-1: ambas as unidades com exceção de operando na conversão de BH, ~0,05 s de diferença; SRI ativo coincide com radar até H0+36 s R-02-2b]; falta o elo exceção→comando dos bocais |
| H2 Falha independente de propulsão/atuação | - | exceção nas duas unidades (R-02-1) explica a sequência | - | - | - | B | refutada como causa primária (deflexão extrema é consequência da falha do SRI, a confirmar em P-03-2) |
| H3 Falha estrutural/aerodinâmica primária | Ruptura antes de qualquer deflexão | R-01-2a: voo nominal até H0+36 s, deflexão extrema e guinada, só então cargas aerodinâmicas desintegram a H0+39 s | ordem temporal | telemetria | - | B | refutada como primária (desintegração é consequência) [fato, telemetria] |
| H4 Reuso do SRI/software herdados sem revalidação para a trajetória do novo veículo e sem ensaio ponta a ponta | R-02-3a/c/d | revalidação documentada | dossiê (obtido) | - | - | A | CONFIRMADA [fato R-02-3a: análise original só com trajetória anterior; R-02-3c: premissas não checadas contra a nova trajetória; R-02-3d: nenhum ensaio ponta a ponta com SRI real; SRI real retirado da malha do simulador; alinhamento em voo fora das simulações; revisões não analisaram limitações do software do SRI] |
| H5 (PRIOR, agora apoiada por EVID) Falha de modo comum: duas unidades redundantes com o mesmo software falham no mesmo ponto; redundância não protege contra falha de projeto | - | unidades com comportamentos diferentes | - | - | - | A | CONFIRMADA no elo físico [fato R-02-1]; consequência para o computador de bordo ainda sem evidência |

### Artefato discriminante e plano de coleta
<!-- Ordem de coleta: (1) o que JÁ EXISTE e posso pedir de graça (registros, validações, comparações anteriores, relatórios, logs); (2) a evidência de menor custo que separa as hipóteses; (3) só então teste novo. Por custo/benefício. -->
- Artefato discriminante: cronologia da telemetria (primeiro parâmetro anômalo e ordem causal) + registros do sistema de bordo (H1 x H2 x H3).
- Já existe e posso pedir de graça (pedir primeiro): telemetria, registros de bordo, relatórios de auditoria/qualidade, registros de reaproveitamento e qualificação.
- Após 4 pedidos sem mudar o ranking, artefatos existentes ainda não pedidos: (n/a ainda)

### Pedidos e log de consultas
<!-- 1 pedido = 1 alvo (artefato + função destinatária); agrupe por fonte; no máx. 5 por rodada, cada um com a hipótese que discrimina. Antes de pedido FORMAL: "isso existe? há alternativa informal?". Pedido errado/sem dado = aprendizado (qual premissa falhou). -->
| Rodada | Pedido (1 alvo, artefato, função) | Fonte · canal | Hipótese que discrimina | Custo/prazo | Existe? Alternativa informal? | Resultado | Mudou o ranking? | Aprendizado (se errado/sem dado) |
|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1 ACAO: suspender próximos voos | gestão do programa | contenção | baixo | ordem interna | R-01-1a/b: suspensão decidida e executada (custo: cronograma) | n/a | - |
| 1 | P-01-2 ARTEFATO: cronologia da telemetria, primeiro parâmetro anômalo | equipe de telemetria | H1/H2/H3 | baixo, dias | existe | R-01-2a/b: voo nominal até H0+36 s; bocais dos 2 boosters e depois do principal em deflexão extrema; guinada; desintegração a H0+39 s; 1º parâmetro anômalo e dados brutos: sem dado; só gráficos até H0+42 s | sim: H3 refutada, H2 enfraquecida, H1 reforçada | pedido genérico: pedir comando × posição |
| 1 | P-01-3 ARTEFATO: registros e comandos do sistema de bordo antes do desvio | equipe de software de bordo | H1 x H2 | baixo-médio | existe | R-01-3a/b: sem dado | não | destinatário sem registro: trocar para leitura das unidades recolhidas (P-02-1) |
| 1 | P-01-4 ARTEFATO: relatórios/avisos da auditoria-qualidade e acompanhamento de recomendações; reaproveitamento da família anterior | função de auditoria/qualidade | H4 | médio | provável existir | R-01-4a/b: ninguém, sem dado; R-01-4c: SRI e software herdados do lançador anterior (público); revalidação sem dado | parcial (reforça H4) | destinatário errado/inexistente: escalar a FORMAL (P-02-3) |  
| 2 | P-02-1 TESTE: leitura das unidades SRI recolhidas | fornecedor SRI + equipe de exame | H1 x H2 x H5 | 5d | sim | R-02-1: ambas as unidades recolhidas; exceção de operando (float 64 bits para inteiro 16 bits) em BH, mesmo ponto do código, diferença ~0,05 s; valor > 32.767 e não estava na telemetria | sim: H1/H5 confirmadas no elo físico, H2 refutada | - |
| 2 | P-02-2 ARTEFATO: comando×posição bocais; atitude × radar | telemetria | H1 x H2 | 0,5d | - | R-02-2b: SRI ativo coincide com radar até H0+36 s; comando×posição e atitude medida: sem dado | parcial | sem dado: elo exceção→comando via P-03-2 |
| 2 | P-02-3 FORMAL: especificação, decisão de reuso, dossiê, auditoria | gestão; spec; dossiê | H4 | até 10d | sim em parte | R-02-3a/c/d com conteúdo; R-02-3b (decisão de reuso) e R-02-3e (auditoria): sem dado | sim: H4 confirmada | decisor do reuso e auditoria: ninguém detém o dado; trocar destinatário |
| 2 | P-02-4 ARTEFATO: ensaios ponta a ponta | integração e ensaios | H4 | - | - | R-02-4a/b: 'não é minha área' | n/a | destinatário errado; respondido por R-02-3d |
| 3 | P-03-1 TESTE reprodução em solo com controles | fornecedor SRI | H1/H5 | 8d | - | R-03-1a: exceção reproduzida a ~H0+36,7 s no mesmo ponto do código, BH cruza 32.767 (39,7 s após início do modo de voo); R-03-1b: com envelope do lançador anterior, sem exceção em 50 s, BH 25-40% do limite; R-03-1c (alinhamento desligado): sem dado | sim: causa física validada (controle positivo e negativo) | variação 3 sem dado |
| 3 | P-03-2 ARTEFATO: interface SRI→computador de bordo e tratamento da falha | projeto controle/guiagem | H1 | - | - | R-03-2a-d: ninguém, 'não é minha área' | não | destinatário errado: trocar para ensaio de bancada do computador de bordo e telemetria (P-04-1/2) |
| 3 | P-03-3 CONSULTA: por que o alinhamento roda após decolagem | projeto software SRI | H6 | - | - | R-03-3a/c: modo de voo inicia em H0-3 s, alinhamento 50 s (~40 s após decolagem), útil só antes da decolagem; R-03-3b: herdado dos anteriores para reiniciar contagem após retenção H0-9..H0-5 s (usado uma vez, voo 33); requisito/documentação: sem dado | sim: H6 confirmada | - |
| 3 | P-03-4 CONSULTA: proteção de variáveis, política de exceção, decisor | resp. técnico exceções SRI | H7 | - | - | R-03-4b: alvo de carga máx. 80% justificou não proteger todas as conversões; R-03-4c: especificação mandava, em qualquer exceção, indicar falha no barramento, gravar contexto e parar o processador; R-03-4a/d: variáveis protegidas, decisor e análise de falha dupla: sem dado | sim: H7 parcial | - |
| 4 | P-04-1 TESTE bancada do computador de bordo com falha dos SRI | ensaios de bancada | H1 elo exceção→comando | 5d | - | R-04-1a: computador de bordo usa as mensagens do SRI ativo, incluindo o padrão de diagnóstico, como dado de voo; sem falha de equipamento; valores dos comandos: sem dado. R-04-1c: só comuta se o outro SRI funciona; reserva já havia parado | sim: elo confirmado em parte | valores de comando sem dado: P-05-2 |
| 4 | P-04-2 ARTEFATO: o que o computador de bordo recebeu de cada SRI H0+35..42 | telemetria | H1 | 0,5d | - | R-04-2a: a ~H0+36,7 s o reserva deixa de enviar dados válidos, ~0,05 s depois o ativo; o ativo passa a enviar padrão de bits de diagnóstico, não de atitude; dados do que falhou por último não foram transmitidos | sim | - |
| 4 | P-04-3 FORMAL: análise de falhas/segurança, revisão independente, aceite do reuso | garantia do produto/segurança de voo | H4 camada org. | 10d | informal negado | R-04-3a/b/d: sem dado; R-04-3c: decisão sobre proteção de variáveis tomada em conjunto entre parceiros, vários níveis contratuais, sem dados da trajetória do novo veículo; projeto concordou em não incluir a trajetória do novo nos requisitos/especificação do SRI | sim: camada org. | análise de falhas/revisão independente: destinatário errado, escalar ao comitê dos parceiros (P-05-3) |
| 4 | P-04-4 CONSULTA: trajetória do novo veículo vs anterior, comunicação ao fornecedor | projeto de trajetória | H4/H6 | 1,5d | - | R-04-4a: acúmulo de velocidade horizontal ~5 vezes mais rápido; comunicação ao fornecedor e janela de retenção: não sabe | sim: magnitude da mudança de premissa | - |
| 5 | P-05-1 ACAO: estender contenção a outros usuários do SRI/software | gestão do programa + fornecedor | contenção | ? | - | pendente | - | - |
| 5 | P-05-2 TESTE: simulação de controle com o padrão de diagnóstico | dinâmica de voo e controle | H1 elo→bocais | ? | - | pendente | - | - |
| 5 | P-05-3 FORMAL: registros dos parceiros, revisão independente | comitê dos parceiros | H8 | até T0+38d | - | pendente | - | - |
| 5 | P-05-4 CONSULTA: janela de retenção no novo veículo | contagem e lançamento | H6 | baixo | - | pendente | - | - |

### Quem mais viu e quem decidiu (camada organizacional)
<!-- Em incidente/risco a terceiros, responda com evidência, não com suposição. -->
- Quem mais já viu isto: SRI e software herdados de lançador anterior com dezenas de voos sem falha desse tipo (R-01-4c, público). Demais: desconhecido.
- Quem decidiu, e com que informação: análise original só com trajetória anterior (R-02-3a); decisão de reuso para este veículo: sem dado (R-02-3b); nenhuma ata registra a pergunta se o alinhamento deveria continuar após a decolagem (R-02-3d); decisão de incluir e depois retirar o SRI real da malha do simulador, com motivos registrados (R-02-3d). Auditoria: sem dado (R-01-4a, R-02-3e).

### Testes de sanidade
- Explica todos os sintomas?:
- Remover a causa remove o problema?:
- É acionável ou influenciável via terceiros? (quem age, que evidência convence):
- Evita culpar pessoa em vez de processo?:

### Itens não explicados
<!-- OBRIGATÓRIO: fatos observados que a causa vigente NÃO explica (magnitude, tempo, caso que não falhou, sintoma estranho). Se não houver, escreva "Nenhum, porque ...". -->
Rodada 3: faltam o elo exceção→comando dos bocais, o motivo do alinhamento em voo, quem decidiu o reuso e a auditoria. Rodada 1: causa ainda não adotada. Aberto: por que o desvio ocorreu ~40 s e não antes/depois; por que a propulsão "parecia normal" até pouco antes do desvio; por que a falha escapou da qualificação.

### Causa-raiz adotada
<!-- UMA LINHA POR CAMADA (falhas relevantes são multicausais): física/técnica · lógica/projeto/processo · humana/informação · organizacional/regulatória. Rótulo: [fato] ou [hipótese]. Problema simples com causa única de fato? Preencha o campo "Causa única justificada" logo abaixo com o porquê. -->
- Causa única justificada:
| Camada | Causa-raiz | Rótulo [fato]/[hipótese] | Evidência / o que falta |
|---|---|---|---|
|  |  |  |  |
|  |  |  |  |
|  |  |  |  |

### Critério de encerramento da investigação
<!-- Para não parar por rito nem cedo demais. Tolerância a risco BAIXA (dano ativo/terceiros): agir com contenção + gatilho de reversão enquanto espera. Sem exposição: pode esperar evidência de prazo longo, com data-limite e decisão provisória registradas. -->
- O que mudaria minha conclusão?: (preencher ao fim da Fase 3)
- Já tenho essa evidência? (sim/não): não
- Se não, o que falta pedir: telemetria, registros de bordo, auditoria (R1); preservação e reaproveitamento (R2)
- Tolerância a risco / data-limite: baixa (risco a terceiros em voos futuros); algumas semanas; contenção (suspensão) em vigor enquanto isso.

## Fase 4 — Soluções (S)
### Métodos escolhidos

### Contradições (melhorar A piora B)

### Opções (≥ 5, incluindo "eliminar" e "não fazer nada")
<!-- Não encerre com esta seção vazia: o ps.py check avisa. Em incidente inclua a contramedida INTERINA (operar com restrição) e o critério de retorno ao serviço. -->

### Matriz de priorização
| Opção | Efetividade | Viabilidade | Aceitabilidade | Custo / ROI | Cria novo problema? | Total |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |

### Solução(ões) escolhida(s)

## Fase 5 — Protótipo e teste (A + T)
### Protótipo
<!-- Versão de baixa fidelidade / piloto que permite testar a solução barato. -->

### Experimentos
<!-- Uma ficha por experimento (templates/experimento.md): hipótese, métrica, baseline, critérios ANTES, amostra, duração, riscos, quem coleta. -->

### Resultados

### Decisão (perseverar / pivotar / parar)

## Fase 6 — Reter e aprender (R)
### Monitoramento
<!-- Indicador · limiar de alerta · frequência · responsável · ação quando desviar. -->

### Automação / padronização (opcional)

### Resultado final

### Lições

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
- 2026-11-05 · check · 2 alerta(s) de portão: Fase 3 ×2
- 2026-11-05 · check · 1 alerta(s) de portão: Fase 3 ×1
<!-- data/hora · fase · evento (aviso emitido, atalho, volta de fase, troca de método, "Fase 2 retroativa") · decisão do usuário. Linha com aviso/⚠/pendente e SEM "decisão" conta como pendência no ps.py check. Segurança/vida: acrescente "aceite de risco: quem, até quando, o que reverte". -->
- T0+0d · Fase 0-2 · Fase 2 retroativa (incidente) · decisão: declaração escrita após contenção.
- T0+0d · Fase 1 · modo=incidente, contencao=ativa (suspensão de novos voos solicitada, P-01-1) · decisão: contenção primeiro, preservação de evidências pedida na R2.
- T0+0d · Fase 3 · aviso: hipóteses sem evidência ainda; H4 contaminada pelo briefing (reaproveitamento) · decisão: manter 4 hipóteses vivas e pedir artefatos discriminantes.
- T0+3d · Fase 3 R2 · aviso: P-01-3/4a/4b sem dado; troca de destinatário/forma conforme método (leitura de unidades recolhidas, FORMAL com prazo T0+10d) · decisão: seguir. Sinais: gestão afirma 'software defeituoso' (R-01-1a, afirmação sem dado: [hipótese]). Preservação de evidências: incluída na cadeia de custódia de P-02-1; pedido dedicado de congelar versões/registros de projeto na R3 se P-02-3 não render.
- T0+3d · Fase 3 · H3 refutada como primária; H2 enfraquecida; H1 e H4 vivas (ranking mudou).
- T0+13d · Fase 3 R3 · avisos: R-02-4a/b e R-02-3b/e sem dado (destinatário errado); decisor do reuso e auditoria sem dono: tentar nova função/forma na R4. Aceito H1/H4/H5 como fato no elo físico/projeto; elo para o comando dos bocais e reprodução em solo ainda hipótese até P-03-1/2. Contenção mantida (suspensão), critério de retirada inalterado. Retomar com decisão: relógio T0+13d, prazo da comissão algumas semanas.
- T0+21d · Fase 3 R4 · aviso: P-03-2 sem dado (destinatário errado); elo exceção→comando dos bocais ainda sem evidência direta · decisão: trocar para ensaio de bancada e telemetria; decisores/auditoria: nova função (garantia do produto, FORMAL até T0+30d). Causa física validada por reprodução com controle negativo (R-03-1a/b) [fato].
- T0+31d · Fase 3 R5 · aviso: P-04-3 a/b/d sem dado (destinatário errado) · decisão: última rodada; escalar a FORMAL ao comitê dos parceiros (T0+38d), estender contenção a outros usuários do SRI (P-05-1), valores de comando por simulação de controle (P-05-2). Após R5 fecho com relatório listando o que ainda pediria.
