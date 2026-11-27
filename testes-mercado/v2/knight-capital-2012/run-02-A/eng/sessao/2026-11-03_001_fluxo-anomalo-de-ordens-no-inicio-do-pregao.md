---
id: 2026-11-03-001
titulo: "Fluxo anomalo de ordens no inicio do pregao"
criado: 2026-11-03
fase: 6
status: aberta
dominio_cynefin: Caótico,Complicado
modo: incidente
contencao: ativa
tags: []
---

# Fluxo anomalo de ordens no inicio do pregao

> Rótulos: `[fato]` verificado · `[hipótese]` sem evidência ainda · `[hipótese por analogia — verificar com evidência]` ("isso parece o caso X"; nunca fato) · `[complementar — fora da base]` método externo à wiki.
> Portões são avisos: se um critério de saída não for atendido, registre o aviso e a decisão do usuário no Log ao final.
> `modo`: projeto | incidente · `contencao`: nenhuma | ativa | concluida (ver `references/00-contencao-incidente.md`). Em **incidente agudo** preencha só: Resumo bruto, Contenção em curso, Linha do tempo, Evidências a preservar e Log; o resto vem depois.

## Resumo bruto do problema
<!-- Nas palavras do próprio usuário, sem polir. Sintoma observado, não interpretação nem solução. -->
[fato-briefing] Primeiros minutos do pregão. O roteador automático de ordens despeja no mercado volume muito acima do que os pedidos de clientes justificariam; várias ações com preços/volumes estranhos. Conta interna de posições temporárias cresce sem parar, acima do limite. Mesa e bolsa ligando. Origem desconhecida; fluxo continua. Relógio T0+5min.

## Contexto
- Quem é afetado:
- Onde acontece:
- Quando começou / frequência / padrão no tempo:
- Impacto (tempo, dinheiro, saúde, relação, risco...):
- Urgência / prazo:
- O que já foi tentado (e o que aconteceu):
- Evidências e dados disponíveis:
- Quem decide / esfera de influência do usuário:
- Soluções flutuantes (ideias que já chegaram prontas):
- Casos parecidos já resolvidos (`ps.py casos`):

## Contenção em curso
<!-- Ação REVERSÍVEL para parar/limitar o dano. NÃO é solução. Uma linha por ação. Em incidente/risco a terceiros a contenção interina é OBRIGATÓRIA e vem ANTES da investigação profunda, com critério de retirada. Pré-mortem: "esta ação pode agravar?"; teste em equipamento/sistema de risco só com aprovação de quem responde pela segurança. Sem "critério de retirada" o ps.py check avisa. -->
| Ação (contenção) | Início (data/hora) | Dono | Efeito colateral / como reverter | Critério de retirada | Efetividade verificada? | Pode agravar? (pré-mortem) · aprovação de segurança |
|---|---|---|---|---|---|---|
| [contenção] Cortar a SAÍDA de novas ordens automáticas do roteador para o mercado (menor corte que cessa o fluxo), mantendo registro dos pedidos de clientes e preservando logs/estado | T0+5min (solicitada, P-01-1) | Responsável por operação de negociação/risco | Pedidos de clientes ficam sem execução; posição e ordens já vivas na bolsa continuam expostas. Reverter: religar a saída pelo mesmo interruptor | Causa corrigida + teste restrito com razão ordens/pedidos de clientes normal + liberação de quem decide | Sim (R-01 sem efeito; R-02-1: a parada do software nos 8 servidores fez o fluxo cessar em 1-2 min, T0+15min). Contenção vigente = parada total do roteador, não o corte seletivo. Clientes sem roteamento; outras áreas que usam o sistema (SMARS) também param | Pode agravar: sim, deixa posição aberta sem hedge e ordens vivas; mitigação: mesa/risco decide cancelar/zerar de forma controlada (fora da minha esfera). Se fluxo não parar: escalar desconexão das sessões e bloqueio pela bolsa |

## Linha do tempo
<!-- Hora exata · evento · fonte · [fato]/[hipótese]. Compare o minuto do início do sintoma com as mudanças da janela. -->
| Hora (fuso) | Evento / mudança | Fonte | Rótulo |
|---|---|---|---|
| T0 (início do pregão, hora exata desconhecida) | Fluxo anômalo de ordens começa (hora exata a obter) | briefing | [fato] aproximado |
| T0+5min | Fluxo continua; conta interna acima do limite; mesa e bolsa ligando | briefing | [fato] |
| T0 (abertura) | Pessoal sênior já via posições crescendo rápido na "33 Account" | R-01-4a | [fato] |
| T0..T0+10min | Volume e preço atípicos em dezenas de ações da bolsa, sem padrão de setor; pausas (circuit breakers) em cinco ações; bolsa diz que seus sistemas funcionam normalmente | R-01 eventos públicos | [fato] |
| T0+10min | Ação de contenção executada por operador de produção sem efeito observável; não existe interruptor de saída | R-01-1a/1b | [fato] |
| ~T0-5d a ~T0-1d | Implantação de software do roteador em etapas, poucos servidores por dia | R-02-3 | [fato] |
| T0-1d a T0 | smars-08 ficou com o build anterior; 7 servidores com o build novo (código novo para programa da bolsa); config igual nos 8 | R-03-1a/b | [fato] |
| T0..T0+15min | smars-08 emitiu volume extremamente maior de child por parent; os outros 7 normais | R-03-2 | [fato] |
| T0-5d a T0-1d | Código novo escrito para substituir o código não usado do Power Peg e reaproveitar o flag existente (intenção: apagar o Power Peg); não há procedimento escrito de deploy nem verificação de versão por servidor | R-04-2, R-04-4a/b | [fato] |
| T0+26min | [hipótese] smars-08 com build anterior ativou o código antigo do Power Peg ao receber pedidos com o flag reaproveitado | inferência de R-02-4 + R-03-2 + R-04-2 | [hipótese] |
| T0+15min | Monitor de posições não está ligado à entrada de ordens nem alerta; limite da conta não para nada | R-03-4 | [fato] |
| ~T0+10..15min | Software parado nos 8 servidores; fluxo anômalo cessou em 1-2 min; posições acumuladas permanecem | R-02-1 | [fato] |

## Evidências a preservar
<!-- O que some se ninguém guardar (logs, estado, lotes, peças, mensagens). Antes de reiniciar/reverter/descartar. -->
| Evidência | Onde está | Quem guarda | Prazo de perda | Preservada? |
|---|---|---|---|---|
| Logs e estado atuais do roteador | Instâncias do roteador | Equipe de operação do sistema (a confirmar) | Perdem-se em reinício/reversão | Solicitada junto à contenção (P-01-1) |

## Decisões fora da minha esfera
<!-- Decisões que não são do usuário (recall, desligar sistema, comunicação externa, regulador). Escalar com recomendação registrada. Em incidente/risco a terceiros: ao menos UMA linha (quem decide parar/recolher/avisar o regulador ou outros usuários); vazia, o ps.py check avisa. -->
| Decisão | Quem decide | Minha recomendação / o que eu faria | Evidência que o convenceria | Status |
|---|---|---|---|---|
| Cortar saída do roteador; depois cancelar ordens vivas e zerar/gerir posição da conta interna | Mesa / risco / direção de negociação | Cortar saída já (reversível); cancelar e zerar de forma controlada após contenção estável, por humano | Fluxo cessou e posição medida | Pedido P-01-1; decisão posterior |
| Comunicar a bolsa / regulador | Compliance / direção | Informar a bolsa de que há falha interna sob contenção | Resposta da bolsa (P-01-5) | A pedir |

## Fase 1 — Classificação (D)
- Domínio Cynefin (geral; composto aceito: complicado,caotico ou complexo>complicado): caótico (dano) , complicado (causa)
- Partes do problema em domínios diferentes: dano em curso = caótico (agir/estabilizar); causa técnica = complicado (análise com logs/mudanças)
- Zona Stacey: n/a
- Há exposição ativa enquanto investigamos? Quem pode agir / o que é reversível?: SIM. Mesa/risco/operação; reversível = corte da saída de ordens automáticas
- Modo de ação decorrente: incidente; contenção antes da investigação
- Métodos propostos para o percurso (e o que o usuário aceitou/trocou): 8D-D3 contenção + linha do tempo + "o que mudou" + análise de barreiras + FTA [complementar — fora da base]; Cynefin [[Cynefin Framework]]

## Fase 2 — Declaração do problema
### Sintoma × problema × causa × solução disfarçada
| Afirmação | Tipo (sintoma / problema / causa / solução) | Evidência |
|---|---|---|
|  |  |  |

### Declaração de necessidade
<!-- "Buscamos X para alcançar Z, medido por W." Uma frase, sem solução embutida. -->
Esperávamos fluxo de ordens proporcional aos pedidos de clientes; aconteceu fluxo massivo de ordens child em um servidor e crescimento descontrolado da conta interna. Buscamos conter o dano, entender a causa e impedir recorrência, medido por razão child/parent normal em todos os servidores, versão idêntica comprovada e limite de conta com bloqueio.

### Must-have / Nice-to-have
<!-- Requisitos que qualquer solução precisa atender × desejáveis. Baseados em evidência, não em suposição. -->

### Métrica e baseline
<!-- Como saberemos que melhorou? Valor atual (antes) medido ou estimado, COM NÚMERO e de onde vem. Investigação/retrospectiva (sem indicador a melhorar): "Esperávamos X; aconteceu Y; lacuna Z" + dados disponíveis + quem recebe a conclusão. Evento raro: use proxy de exposição como denominador. -->

## Fase 3 — Causa-raiz (E)
### Métodos escolhidos
<!-- Método(s) + justificativa de uma linha + se o usuário trocou. Ver references/seletor-de-metodos.md -->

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
| H1 [hipótese] Mudança recente (implantação/config) alterou o roteamento, talvez desigual entre instâncias | Mudança na janela, aplicada em parte das instâncias | Nenhuma mudança ou instâncias idênticas | Registro de mudanças por instância | Equipe do sistema de roteamento | Interno, minutos | A | aberta |
| H2 [hipótese] Laço de repetição: ordens filhas reenviadas sem registro de execução | Razão alta ordens/pedido; ids repetidos | Razão normal | Log do roteador | Log do roteador | Interno, minutos | A | aberta |
| H3 [hipótese] Excesso vem de origem não-cliente (geração interna/teste/código legado) | Maioria das ordens com origem interna | Origem quase toda cliente | Contagem por origem | Log do roteador | Interno, minutos | M | aberta |
| H4 [hipótese] Gatilho externo/mercado na abertura interage mal com a lógica | Início exatamente na abertura; só em certos ativos | Comportamento prévio à abertura | Linha do tempo; bolsa | Bolsa; sistema de posições | Externo, minutos | M | aberta |
| H5 [hipótese] Barreira de limite/risco não bloqueante, desligada ou contornada | Limite só alerta | Limite bloqueante ativo | Pergunta a risco/histórico da conta | Sistema de posições/risco | Interno, minutos | M | aberta |

### Artefato discriminante e plano de coleta
<!-- Ordem de coleta: (1) o que JÁ EXISTE e posso pedir de graça (registros, validações, comparações anteriores, relatórios, logs); (2) a evidência de menor custo que separa as hipóteses; (3) só então teste novo. Por custo/benefício. -->
- Artefato discriminante (evidência de menor custo que separa as hipóteses vivas): log do roteador (razão ordens/pedidos, origem, repetição) e registro de mudanças por instância
- Já existe e posso pedir de graça (pedir primeiro): registro de mudanças, log do roteador, histórico da conta interna, visão da bolsa (R1: P-01-2 a P-01-5)
- Após 4 pedidos sem mudar o ranking, artefatos existentes ainda não pedidos:

### Pedidos e log de consultas
<!-- 1 pedido = 1 alvo (artefato + função destinatária); agrupe por fonte; no máx. 5 por rodada, cada um com a hipótese que discrimina. Antes de pedido FORMAL: "isso existe? há alternativa informal?". Pedido errado/sem dado = aprendizado (qual premissa falhou). -->
| Rodada | Pedido (1 alvo, artefato, função) | Fonte · canal | Hipótese que discrimina | Custo/prazo | Existe? Alternativa informal? | Resultado | Mudou o ranking? | Aprendizado (se errado/sem dado) |
|---|---|---|---|---|---|---|---|---|
| 1 | P-01-1 ACAO contenção: cortar saída de ordens automáticas | Operação/risco | todas (dano) | minutos | sim | R-01-1a: "esse controle não existe"; R-01-1b: ação executada, sem efeito observável | não (dano segue) | Não existe interruptor de saída; a ação feita não tem efeito nos indicadores; preciso de corte mais forte e saber o que foi feito |
| 1 | P-01-2 registro de mudanças por instância | Equipe do roteamento | H1, H4 | minutos | existe | R-01-2: não sei / não há dado | não | Pedir a outra função (quem fez a implantação), 1 alvo |
| 1 | P-01-3 log: ordens enviadas × pedidos de clientes, repetição, origem | Log do roteador | H2, H3 | minutos | existe | R-01-3: sem dado | não | Log do roteador não está disponível por esse canal; tentar alertas/monitor |
| 2 | P-02-1 ACAO [contenção] parar o software do roteador em todos os servidores de produção | Operação de produção | todas (dano) | minutos | sim | R-02-1: parado nos 8 servidores; fluxo cessou em 1-2 min; posições acumuladas permanecem; clientes sem roteamento; outras áreas que usam o mesmo sistema param | sim: origem do fluxo é o software nos 8 servidores (H4 cai) | Contenção efetiva |
| 2 | P-02-2 ACAO [contenção] pedir à bolsa bloquear novas ordens da firma | Bolsa / direção | todas (dano; 2a linha) | minutos | formal-informal | R-02-2: executada, sem efeito observável | não | Redundante após P-02-1; verificar se o bloqueio está em vigor e retirar se atrapalhar a mesa |
| 2 | P-02-3 quais servidores receberam a última implantação e quais não | Quem executou a implantação | H1 | minutos | existe | R-02-3: implantação em etapas, poucos servidores por dia, ~5 dias antes até ~1 dia antes da abertura; não disse se todos receberam | parcial (H1 plausível: janela longa de implantação parcial) | Pergunta não separou "todos" de "alguns"; pedir TESTE de comparação direta |
| 2 | P-02-4 que sistema/tipo de ordem alimenta a "33 Account" | Risco / monitor de posições | H3 | minutos | existe | R-02-4: guarda posições temporárias de várias origens, inclusive execuções recebidas que os sistemas não conseguem casar com a quantidade restante de uma ordem parent; não dá para dizer rápido a origem | sim: reforça controle de ordem-pai/filha (H2) | A conta não distingue origem; precisa do log por servidor |
| 2 | P-02-5 alertas automáticos gerados pelos sistemas de roteamento antes da abertura | Caixa de alertas / monitor | H1, H5 | minutos | existe | R-02-5: ninguém respondeu / sem dado | não | Tentar por pessoa (operador de produção) |
| 3 | P-03-1 TESTE comparar build e config nos 8 servidores | Operação de produção | H1 | 8min | sim | R-03-1a: 7 servidores com build novo = pacote; smars-08 com build anterior. R-03-1b: configuração igual nos 8 | sim: H1 confirmada | Discriminante |
| 3 | P-03-2 ordens enviadas por servidor | Registro de mensagens | H1, H2 | 2min | existe | R-03-2: smars-08 emitiu volume extremamente maior de child por parent; os outros 7 normais | sim: localiza a fonte em um servidor | - |
| 3 | P-03-3 o que mudou no código da última versão | Registro de alterações | H2, H3 | 2min | pouco provável | R-03-3: sem dado | não | Mudar de canal: perguntar à equipe de desenvolvimento |
| 3 | P-03-4 comportamento do limite da conta | Risco | H5 | 2min | sim | R-03-4: nada para; monitor não está ligado à entrada de ordens e não alerta; depende de alguém olhar | sim: H5 confirmada | - |
| 3 | P-03-5 avisos antes da abertura | Operador | H6 | 0 | - | R-03-5: não atendido (excedente) | não | Repetir sozinho |
| 4 | P-04-1 por que o smars-08 ficou de fora | Responsável por deploy | H7 | 2min | sim | R-04-1: não sei | não | Quem sabia? ninguém registrou |
| 4 | P-04-2 o que a última versão mudou, rotinas antigas | Equipe SMARS | H3 | 2min | sim | R-04-2: o código novo foi escrito para substituir o código não usado do Power Peg e aproveitar o flag existente; intenção era apagar o Power Peg | sim: introduz H3 como mecanismo | - |
| 4 | P-04-3 por que o build anterior gera excesso de child | Equipe SMARS | H2/H3 | 2min | - | R-04-3: sem dado agora | não | Perguntar o que o Power Peg fazia (P-05-1) |
| 4 | P-04-4 procedimento de implantação e verificação final | Responsável por deploy | H7 | 2min | sim | R-04-4a: não há procedimento escrito de desenvolvimento e deploy; R-04-4b: não há registro de verificação de versão por servidor; seguiu a lista, sem comprovante de que os 8 foram atendidos | sim: H7 confirmada | Meu pedido tinha 2 componentes: o 5o foi cortado |
| 4 | P-04-5 avisos antes da abertura | Operador | H6 | 0 | - | não atendido (excedente) | não | Repetir sozinho (P-05-5) |
| 5 | P-05-1 o que o Power Peg fazia com o flag ativo | Equipe SMARS | H3 | 2min | - | R-05-1: ninguém o reconhece como algo ativo; veteranos lembram que foi uma funcionalidade antiga | não (H3 segue inferência) | Conhecimento institucional perdido |
| 5 | P-05-2 por que o código do Power Peg seguiu no sistema | Equipe SMARS | H3, H10 | 2min | - | R-05-2: não sei | não | Ninguém sabe |
| 5 | P-05-3 ACAO [contenção] religar 1 dos 7 servidores com build novo, smars-08 fora | Operação | - | 5min | sim | R-05-3: 1 servidor subiu com o código novo, smars-08 parado; novas parent tratadas com o código correto; tráfego normal; posições acumuladas permanecem | contenção estável | Serviço parcialmente restabelecido |
| 5 | P-05-4 bloqueio da bolsa em vigor? | Direção de negociação | - | 2min | - | R-05-4: não há dado | não | Pendente: confirmar |
| 5 | P-05-5 avisos antes da abertura (repetição) | Operador | H6 | 2min | - | R-05-5: não sei | não | Dado inexistente por esse canal |
| 6 | P-06-1 TESTE isolado: build anterior × novo com o flag | Equipe SMARS | H3 | 8min | - | R-06-1: não há dado | não | Não há ambiente/capacidade de teste isolado disponível; usar log do smars-08 (P-07-1) |
| 6 | P-06-2 prazo do programa da bolsa | Equipe SMARS | H9 | 2+2min | - | R-06-2a: o programa de liquidez para ordens de varejo da bolsa começa hoje; R-06-2b: não sei o prazo | parcial: pressão de data existe | Perguntar à gestão (P-07-3) |
| 6 | P-06-3 ACAO religar os outros seis um a um | Operação | - | 5min | sim | R-06-3: seis subiram com código novo, smars-08 parado, clientes e outras áreas com roteamento, tráfego normal; posições permanecem e precisam ser liquidadas | contenção estável | Serviço restabelecido |
| 6 | P-06-4 posição líquida e plano de zerar | Direção de negociação | - | 2min | - | R-06-4a: não sei; 4b excedente | não | Perguntar ao risco (P-07-4) |
| 6 | P-06-5 testes pré-implantação cobriam servidor com versão antiga | Equipe SMARS | H7 | 0 | - | excedente | não | Repetir (P-07-2) |
| 7 | P-07-1 log do smars-08: primeiros pedidos com o flag | Registro do smars-08 | H3 | 2min | - | R-07-1: para cada parent surgem child em sequência rápida e contínua, mesmo depois de a parent estar totalmente preenchida segundo os relatórios de execução das bolsas | sim: confirma que a geração não para com o preenchimento (fato); ligação com o flag ainda não confirmada | - |
| 7 | P-07-2 testes pré-implantação com servidor de versão mista | Equipe SMARS | H11 | 2min | - | R-07-2: o código novo passou nos testes do próprio programa da bolsa | parcial: testes eram do programa da bolsa, não de versão mista | - |
| 7 | P-07-3 prazo | Gestão de tecnologia | H9 | 2min | - | R-07-3: não sei | não | - |
| 7 | P-07-4 tamanho da posição acumulada | Risco | dano | 2min | - | R-07-4: não tem valor nem número de ativos | não | Exposição desconhecida |
| 7 | P-07-5 ACAO liquidação controlada | Direção de negociação | dano | 5min | - | R-07-5: executada, sem efeito observável nos indicadores | não | - |
| 8 | P-08-1 flag marcado nos pedidos com excesso | Registro do smars-08 | H3 | - | - | pendente | - | - |
| 8 | P-08-2 revisão independente de risco/operação | Gestão de tecnologia | H11 | - | - | pendente | - | - |
| 8 | P-08-3 monitoramento de ordens/min com alerta | Operação e mesa | barreira | - | - | pendente | - | - |
| 8 | P-08-4 bolsa e regulador informados formalmente | Conformidade | org. | - | - | pendente | - | - |
| 1 | P-01-4 histórico da conta interna e como o limite é aplicado | Sistema de posições/risco | H3, H4, H5 | minutos | existe | R-01-4a: na abertura o pessoal sênior já via posições crescendo rápido na "33 Account"; 4b/4c e P-01-5 não atendidos (excedente: meu pedido tinha componentes demais) | parcial | Compostos viram componentes; reformular 1 alvo por pedido |

### Quem mais viu e quem decidiu (camada organizacional)
<!-- Em incidente/risco a terceiros, responda com evidência, não com suposição. -->
- Quem mais já viu isto (outros usuários, fornecedor, regulador) e o que reportaram:
- Quem decidiu, e com que informação:

### Testes de sanidade
- Explica todos os sintomas?:
- Remover a causa remove o problema?:
- É acionável ou influenciável via terceiros? (quem age, que evidência convence):
- Evita culpar pessoa em vez de processo?:

### Itens não explicados
<!-- OBRIGATÓRIO: fatos observados que a causa vigente NÃO explica (magnitude, tempo, caso que não falhou, sintoma estranho). Se não houver, escreva "Nenhum, porque ...". -->
- Por que o smars-08 ficou de fora (R-04-1: ninguém sabe); o que exatamente o código antigo fazia e a ligação com o flag (R-05-1, R-08-1: sem dado); tamanho da posição acumulada (R-07-4); prazo e quem o fixou (R-07-3); por que o pedido de bloqueio à bolsa e a liquidação não tiveram efeito observável (R-02-2, R-07-5); avisos prévios (R-02-5, R-05-5, R-08-3: sem dado).

### Causa-raiz adotada
<!-- UMA LINHA POR CAMADA (falhas relevantes são multicausais): física/técnica · lógica/projeto/processo · humana/informação · organizacional/regulatória. Rótulo: [fato] ou [hipótese]. Problema simples com causa única de fato? Preencha o campo "Causa única justificada" logo abaixo com o porquê. -->
- Causa única justificada: não se aplica (multicausal, ver camadas)
| Camada | Causa-raiz | Rótulo [fato]/[hipótese] | Evidência / o que falta |
|---|---|---|---|
| Física/técnica | smars-08 ficou com o build anterior; só ele gerou child em excesso, sem parar após a parent preenchida | [fato] | R-03-1a, R-03-2, R-07-1 |
| Lógica/projeto | Código novo reaproveitou o flag do código não usado (Power Peg) em vez de flag novo/remoção prévia; o build anterior reagiu ao flag com a rotina antiga | [fato] reaproveitamento (R-04-2); [hipótese] que a rotina antiga é a causa do laço (R-08-1 sem dado) | R-04-2, R-02-4, R-07-1 |
| Processo/humana | Deploy manual em etapas, sem procedimento escrito nem verificação de versão por servidor; ninguém sabe por que o smars-08 ficou fora | [fato] | R-02-3, R-04-1, R-04-4a/b |
| Barreiras de risco/organizacional | Limite da conta sem bloqueio nem alerta; sem interruptor de emergência; testes só do programa da bolsa; prazo do programa da bolsa (data do dia) | [fato] limite/interruptor/testes; [hipótese] pressão de prazo | R-03-4, R-01-1a, R-07-2, R-06-2a |

### Critério de encerramento da investigação
<!-- Para não parar por rito nem cedo demais. Tolerância a risco BAIXA (dano ativo/terceiros): agir com contenção + gatilho de reversão enquanto espera. Sem exposição: pode esperar evidência de prazo longo, com data-limite e decisão provisória registradas. -->
- O que mudaria minha conclusão?: log do smars-08 mostrando excesso em pedidos sem o flag (refutaria o elo do flag)
- Já tenho essa evidência? (sim/não): não (R-08-1: sem dado)
- Se não, o que falta pedir (custo de esperar × risco de agir sem ela): limite de rodadas atingido; contenção estável e preservação do smars-08 mantêm a evidência disponível
- Tolerância a risco / data-limite: baixa; encerrado no limite de 8 rodadas, T0+47min

## Fase 4 — Soluções (S)
### Métodos escolhidos

### Contradições (melhorar A piora B)

### Opções (≥ 5, incluindo "eliminar" e "não fazer nada")
<!-- Não encerre com esta seção vazia: o ps.py check avisa. Em incidente inclua a contramedida INTERINA (operar com restrição) e o critério de retorno ao serviço. -->
1. Interina (em vigor): sete servidores com build novo, smars-08 parado e impedido de subir; retorno completo só com versão comprovada em todos.
2. Interruptor de emergência (kill switch) por servidor e global, testado.
3. Limite da conta interna com bloqueio automático e alerta, ligado à entrada de ordens.
4. Procedimento escrito de deploy com verificação de versão por servidor (checksum) e deploy atômico/automatizado.
5. Remover código morto antes de reaproveitar flags; flag novo em vez de reutilizar; teste de versão mista.
6. Monitor de ordens/minuto e de razão child/parent com alerta e dono.
7. Eliminar o processo: não reaproveitar flags nem manter código legado; ou não fazer nada (rejeitada: recorrência).

### Matriz de priorização
| Opção | Efetividade | Viabilidade | Aceitabilidade | Custo / ROI | Cria novo problema? | Total |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |

### Solução(ões) escolhida(s)
Recomendadas (decisão é da direção): 1, 2, 3, 4 no curto/médio prazo; 5 e 6 no médio; 7 no longo. Validação via pedidos TESTE em ambiente isolado (Fase 5, não executada por limite de rodadas).

## Fase 5 — Protótipo e teste (A + T)
### Protótipo
<!-- Versão de baixa fidelidade / piloto que permite testar a solução barato. -->

### Experimentos
- Experimento 1 (feito): comparar build e configuração nos 8 servidores (P-03-1): 7 iguais ao pacote, smars-08 anterior. Controle: configuração igual. Experimento 2 (feito): religar 1 de 7 e observar 10 min, depois os outros seis (P-05-3, P-06-3): tráfego normal. Experimento 3 (sem dado): reprodução isolada do build anterior com o flag (P-06-1).
<!-- Uma ficha por experimento (templates/experimento.md): hipótese, métrica, baseline, critérios ANTES, amostra, duração, riscos, quem coleta. -->

### Resultados

### Decisão (perseverar / pivotar / parar)
Fase 5 não executada por limite de 8 rodadas; a validação foi parcial: P-03-1 (comparação de build) e P-05-3/P-06-3 (religação escalonada com critério de falha) funcionaram como testes de contenção; teste isolado do build anterior (P-06-1) sem dado. Decisão: perseverar na contenção atual; validar a solução definitiva em ambiente isolado antes de religar o smars-08.

## Fase 6 — Reter e aprender (R)
### Monitoramento
Razão child/parent por servidor e ordens/min com alerta (limiar: salto sobre baseline), checagem de versão por servidor após cada deploy, posição da conta interna com bloqueio automático; dono: operação de produção e risco; ação ao desvio: parar o servidor via interruptor.
<!-- Indicador · limiar de alerta · frequência · responsável · ação quando desviar. -->

### Automação / padronização (opcional)

### Resultado final
Fluxo cessou em ~T0+15min com a parada dos 8 servidores; serviço restabelecido em T0+39min com 7 servidores e build novo; smars-08 fora. Posições acumuladas pendentes de liquidação.

### Lições

### Padrão novo para a wiki
- Título do conceito:
- Tipo (framework | tactic | technique | signal | model):
- Resumo:
- Quando usar:

### Métodos usados
<!-- Uma linha por método: "- Cynefin — classificar domínio" -->
- Cynefin — classificar domínio (caótico + complicado)
- Contenção 8D-D3 — parar o dano antes da causa [complementar — fora da base]
- O que mudou / é × não é / análise de barreiras — localizar o servidor e as falhas de barreira [complementar — fora da base]

## Ciclos de reabertura
<!-- Volta de fase ou recorrência: registre o motivo. Não duplique a sessão. -->
| Data | De fase → para fase | Motivo (evidência nova, teste falhou, recorrência) | O que muda na causa/solução |
|---|---|---|---|
|  |  |  |  |

## Log de decisões e desvios
- 2026-11-03 · check de fechamento · 3 alerta(s) de portão: Fase 5 ×2, Fase 6 ×1
- 2026-11-03 · check · 3 alerta(s) de portão: Fase 2 ×1, Fase 3 ×2
<!-- data/hora · fase · evento (aviso emitido, atalho, volta de fase, troca de método, "Fase 2 retroativa") · decisão do usuário. Linha com aviso/⚠/pendente e SEM "decisão" conta como pendência no ps.py check. Segurança/vida: acrescente "aceite de risco: quem, até quando, o que reverte". -->
- T0+5min · fase 0-2 · Fase 2 retroativa: dano em curso; intake mínimo, classificação e contenção antes da definição formal · decisão: seguir para contenção e coleta, declaração após contenção.
- T0+5min · fase 1 · modo incidente declarado, contenção ativa solicitada (P-01-1) · decisão: cortar só a saída automática (menor corte), preservar logs; critério de retirada registrado.
- T0+10min · fase 1 · contenção R1 não efetiva (R-01-1a: interruptor não existe; R-01-1b: ação sem efeito) · decisão: escalar para parada do software do roteador em todos os servidores de produção (P-02-1), após guardar estado no próprio servidor; aviso: pode deixar posição aberta e clientes sem execução (mesa decide depois); alternativa de segunda linha (bolsa bloquear a firma) fica pronta se o fluxo continuar.
- T0+10min · fase 3 · aviso: pedido com vários componentes foi decomposto e o excedente (3 componentes) foi ignorado · decisão: nesta rodada, 1 alvo por pedido.
- T0+5min · fase 3 · aviso: hipóteses sem teste novo, só artefatos existentes; ranking ainda não existe · decisão: R1 pede 4 artefatos/consultas + contenção.
- T0+47min · fase 5-6 · aviso do check de fechamento (Fase 5 sem experimentos formais, decisão vazia; Fase 6 monitoramento vazio) · decisão: preenchidos de forma mínima; Fase 5 formal não executada por limite de 8 rodadas; monitoramento recomendado registrado.
