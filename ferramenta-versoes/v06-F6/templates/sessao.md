---
id: {{id}}
titulo: "{{titulo}}"
criado: {{data}}
fase: 0
status: aberta
dominio_cynefin:
modo: projeto
contencao: nenhuma
tags: []
---

# {{titulo}}

> Rótulos: `[fato]` verificado · `[hipótese]` sem evidência ainda · `[hipótese por analogia — verificar com evidência]` ("isso parece o caso X"; nunca fato) · `[complementar — fora da base]` método externo à wiki.
> Portões são avisos: se um critério de saída não for atendido, registre o aviso e a decisão do usuário no Log ao final.
> `modo`: projeto | incidente · `contencao`: nenhuma | ativa | concluida (ver `references/00-contencao-incidente.md`). Em **incidente agudo** preencha só: Resumo bruto, Contenção em curso, Linha do tempo, Evidências a preservar e Log; o resto vem depois.

## Resumo bruto do problema
<!-- Nas palavras do próprio usuário, sem polir. Sintoma observado, não interpretação nem solução. -->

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
|  |  |  |  |  |  |  |

## Linha do tempo
<!-- Hora exata · evento · fonte · [fato]/[hipótese]. Compare o minuto do início do sintoma com as mudanças da janela. -->
| Hora (fuso) | Evento / mudança | Fonte | Rótulo |
|---|---|---|---|
|  |  |  |  |

## Evidências a preservar
<!-- O que some se ninguém guardar (logs, estado, lotes, peças, mensagens). Antes de reiniciar/reverter/descartar. -->
| Evidência | Onde está | Quem guarda | Prazo de perda | Preservada? |
|---|---|---|---|---|
|  |  |  |  |  |

## Decisões fora da minha esfera
<!-- Decisões que não são do usuário (recall, desligar sistema, comunicação externa, regulador). Escalar com recomendação registrada. Em incidente/risco a terceiros: ao menos UMA linha (quem decide parar/recolher/avisar o regulador ou outros usuários); vazia, o ps.py check avisa. -->
| Decisão | Quem decide | Minha recomendação / o que eu faria | Evidência que o convenceria | Status |
|---|---|---|---|---|
|  |  |  |  |  |

## Fase 1 — Classificação (D)
- Domínio Cynefin (geral; composto aceito: complicado,caotico ou complexo>complicado):
- Partes do problema em domínios diferentes:
- Zona Stacey (clareza do que se quer × certeza de como fazer):
- Há exposição ativa enquanto investigamos? Quem pode agir / o que é reversível?:
- Modo de ação decorrente:
- Métodos propostos para o percurso (e o que o usuário aceitou/trocou):

## Fase 2 — Declaração do problema
### Sintoma × problema × causa × solução disfarçada
| Afirmação | Tipo (sintoma / problema / causa / solução) | Evidência |
|---|---|---|
|  |  |  |

### Declaração de necessidade
<!-- "Buscamos X para alcançar Z, medido por W." Uma frase, sem solução embutida. -->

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
|  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |

### Artefato discriminante e plano de coleta
<!-- Ordem de coleta: (1) o que JÁ EXISTE e posso pedir de graça (registros, validações, comparações anteriores, relatórios, logs); (2) a evidência de menor custo que separa as hipóteses; (3) só então teste novo. Por custo/benefício. -->
- Artefato discriminante (evidência de menor custo que separa as hipóteses vivas):
- Já existe e posso pedir de graça (pedir primeiro):
- Após 4 pedidos sem mudar o ranking, artefatos existentes ainda não pedidos:

### Pedidos e log de consultas
<!-- 1 pedido = 1 alvo (artefato + função destinatária); agrupe por fonte; no máx. 5 por rodada, cada um com a hipótese que discrimina. Antes de pedido FORMAL: "isso existe? há alternativa informal?". Pedido errado/sem dado = aprendizado (qual premissa falhou). -->
| Rodada | Pedido (1 alvo, artefato, função) | Fonte · canal | Hipótese que discrimina | Custo/prazo | Existe? Alternativa informal? | Resultado | Mudou o ranking? | Aprendizado (se errado/sem dado) |
|---|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |  |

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
- O que mudaria minha conclusão?:
- Já tenho essa evidência? (sim/não):
- Se não, o que falta pedir (custo de esperar × risco de agir sem ela):
- Tolerância a risco / data-limite:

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
<!-- data/hora · fase · evento (aviso emitido, atalho, volta de fase, troca de método, "Fase 2 retroativa") · decisão do usuário. Linha com aviso/⚠/pendente e SEM "decisão" conta como pendência no ps.py check. Segurança/vida: acrescente "aceite de risco: quem, até quando, o que reverte". -->
