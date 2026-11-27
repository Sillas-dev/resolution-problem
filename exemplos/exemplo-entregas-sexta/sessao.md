---
id: 2026-11-02-001
titulo: "EXEMPLO FICTÍCIO — Entregas da equipe atrasam toda sexta"
criado: 2026-11-02
fase: 6
status: encerrada
dominio_cynefin: Complicado
tags: [exemplo-ficticio, entregas, processo]
caso: CASO-001
---

# EXEMPLO FICTÍCIO — Entregas da equipe atrasam toda sexta

> **Exemplo fictício** para documentar o fluxo. Pessoas, números e datas são inventados; não é um caso real nem deve ser citado como tal.
> Rótulos: `[fato]` verificado · `[hipótese]` sem evidência ainda · `[complementar — fora da base]` método externo à wiki.
> Portões são avisos: se um critério de saída não for atendido, registre o aviso e a decisão do usuário no Log ao final.

## Resumo bruto do problema
"Toda sexta a gente corre e mesmo assim metade das coisas que prometi na segunda sai atrasada. Já pedi para a equipe se organizar melhor e não adianta."

## Contexto
- Quem é afetado: equipe de 6 pessoas que produz relatórios e ajustes para 4 áreas internas; a líder (usuária); as áreas solicitantes.
- Onde acontece: no ciclo semanal de entregas (compromisso na segunda, entrega até sexta 17h).
- Quando começou / frequência / padrão no tempo: há ~3 meses; quase toda semana; pior na sexta e na semana de fechamento do mês.
- Impacto (tempo, dinheiro, saúde, relação, risco...): horas extras na sexta, reclamações das áreas, equipe desgastada.
- Urgência / prazo: sem crise imediata; quer resolver em ~1 mês antes do fechamento trimestral.
- O que já foi tentado (e o que aconteceu): pediu "mais organização" (nada mudou); contratou uma estagiária em setembro (aliviou a revisão, atrasos continuaram).
- Evidências e dados disponíveis: quadro de tarefas com data de entrada e de conclusão das últimas 12 semanas.
- Quem decide / esfera de influência do usuário: decide como a equipe trabalha; não decide como as áreas fazem pedidos, mas pode negociar com as 4 gestoras.
- Soluções flutuantes (ideias que já chegaram prontas): "preciso de mais gente"; "trocar a ferramenta de tarefas".
- Casos parecidos já resolvidos (`ps.py casos`): nenhum (base de casos ainda vazia).

## Fase 1 — Classificação (D)
- Domínio Cynefin (geral): Complicado
- Partes do problema em domínios diferentes: (a) fluxo e capacidade da equipe — Complicado (há dados e análise resolve); (b) comportamento das áreas ao pedir — Complexo (reage à regra que criarmos); (c) a semana de fechamento do mês — Claro (calendário conhecido).
- Zona Stacey (clareza do que se quer × certeza de como fazer): objetivo claro, como fazer incerto em (b) → Complicada, com parte Complexa.
- Modo de ação decorrente: analisar com os dados do quadro (Perceber → Analisar → Responder) e, para (b), testar uma regra pequena e reversível em vez de planejar tudo (sonda).
- Métodos propostos para o percurso (e o que o usuário aceitou/trocou): Definição: Problem Definition Process. Causa-raiz: 5 Porquês com evidência + Pareto [complementar — fora da base]. Soluções: ERRC + CPS; matriz para escolher. Teste: antes × depois com piloto reversível. Usuária aceitou; trocou Ishikawa (que eu sugeriria) por Pareto, porque já tem dados de ocorrência.

## Fase 2 — Declaração do problema
### Sintoma × problema × causa × solução disfarçada
| Afirmação | Tipo (sintoma / problema / causa / solução) | Evidência |
|---|---|---|
| Entregas saem atrasadas toda sexta | sintoma | quadro: 38% dos itens comprometidos atrasaram nas 12 semanas |
| Só 62% do que é prometido na segunda é entregue no prazo | problema (lacuna com métrica) | quadro de tarefas |
| A equipe não se organiza | causa (interpretação) | nenhuma — tratada como hipótese |
| Preciso de mais gente | solução disfarçada | teste "há outra forma de atender isso?": sim (reduzir a carga que entra) |

### Declaração de necessidade
Buscamos uma forma de entregar até sexta 17h o que é comprometido na segunda, para reduzir horas extras e reclamações, medido pelo % de itens comprometidos entregues no prazo (hoje 62%; alvo ≥ 85%).

### Must-have / Nice-to-have
- Must: não aumentar horas extras; não piorar o tempo de resposta das áreas em itens realmente críticos; ser reversível.
- Nice: reduzir a ansiedade da sexta; dar visibilidade às áreas do que está na fila.

### Métrica e baseline
% de itens comprometidos na segunda entregues até sexta 17h. Baseline 62% (média das 12 semanas anteriores, do quadro de tarefas; mín. 48%, máx. 74%).

## Fase 3 — Causa-raiz (E)
### Métodos escolhidos
5 Porquês com evidência (cadeia parece linear e há registro) + Pareto [complementar — fora da base] para priorizar causas dos 38% de atrasos. Iceberg só para o último "porquê" (estrutura).

### Iceberg (eventos → padrões → estrutura)
- Evento: itens atrasam na sexta.
- Padrão: atrasos concentrados nas semanas com mais itens que entraram de quarta a sexta; mais fortes no fim do mês.
- Estrutura: não existe regra de entrada de demandas e "urgente" não custa nada a quem pede (incentivo).

### Cadeia de porquês / árvore (cada elo: [fato] ou [hipótese] + evidência)
1. Por que atrasa na sexta? Porque a revisão final acumula na quinta à tarde e não termina. `[fato]` (horário de conclusão no quadro).
2. Por que acumula? Porque 31 de 52 itens fechados nas semanas ruins entraram entre quarta e quinta. `[fato]` (data de entrada no quadro).
3. Por que entram tão tarde? Porque as áreas marcam pedidos como "urgente" e a equipe aceita todos. `[fato]` (2 conversas com gestoras; campo "prioridade" do quadro).
4. Por que aceita todos? Porque não há data de corte nem regra de troca; recusar gera conflito. `[hipótese]` → confirmada na conversa com a equipe (3 de 6 citaram).
5. Por que "urgente" é gratuito? Estrutura: nada custa ao solicitante marcar urgência. `[hipótese]` (a ser revelada pelo piloto).

### Hipóteses de causa
| Hipótese | Confirmaria | Refutaria | Teste mais barato | Status |
|---|---|---|---|---|
| H1 Pedidos tardios sem triagem entopem a revisão | >50% dos itens das semanas ruins entram quarta–quinta | atrasos iguais com entrada cedo | contar itens por dia de entrada (quadro) | confirmada: 60% (31/52) |
| H2 Equipe subdimensionada | horas planejadas > capacidade mesmo nas semanas boas | semanas boas com carga igual | somar horas estimadas × capacidade, 12 semanas | refutada: carga nas semanas boas era parecida |
| H3 Estimativas otimistas | tempo real > estimado em quase todos os itens | estimativa e real próximas | comparar estimado × real em 20 itens | parcial: erro médio 15%, não explica sozinho |
| H4 Revisão é gargalo único (só a líder revisa) | fila de revisão cresce na quinta | revisão distribuída | olhar o quadro na quinta | confirmada como efeito de H1, não como causa |

Pareto [complementar — fora da base] dos 19 itens atrasados nas 12 semanas: 12 (63%) entraram tarde sem triagem (H1); 4 por estimativa (H3); 2 por ausência de pessoa; 1 por dependência externa.

### Testes de sanidade
- Explica todos os sintomas?: sim — atraso na sexta, pico de revisão na quinta, piora no fim do mês (mais pedidos tardios).
- Remover a causa remove o problema?: se os pedidos tardios fossem triados, 12 dos 19 atrasos não ocorreriam; sobra H3 como causa secundária.
- É acionável (dentro da esfera de influência)?: sim — regra de entrada é negociável com as 4 gestoras.
- Evita culpar pessoa em vez de processo?: sim — a equipe aceitar tudo é efeito da ausência de regra.

### Causa-raiz adotada
Ausência de regra de entrada de demandas (data de corte e custo explícito da urgência): "urgente" é gratuito para quem pede, então pedidos tardios entopem a revisão de quinta. Causa secundária: estimativas ~15% otimistas.

## Fase 4 — Soluções (S)
### Métodos escolhidos
Contradição formulada para TRIZ (abstraído) + ERRC; CPS para divergir; matriz efetividade/viabilidade/aceitabilidade/custo para escolher.

### Contradições (melhorar A piora B)
Melhorar **a capacidade de atender qualquer pedido urgente** piora **a previsibilidade da entrega de sexta**. Princípios abstraídos (triz-40-principios.md): 1 Segmentação (separar fila planejada × urgente), 10 Ação prévia (triagem antes do pico), 15 Dinamismo (reserva flexível de capacidade), 23 Retroalimentação (medir e ajustar). ERRC: Eliminar a reunião de status de quinta; Reduzir o tamanho dos itens; Elevar a visibilidade da fila; Criar data de corte e "troca" para urgências.

### Opções (≥ 5, incluindo "eliminar" e "não fazer nada")
1. Contratar mais uma pessoa (solução flutuante) — remendo: aumenta custo e não ataca a entrada.
2. Pedir horas extras na sexta — contenção, não solução.
3. **Data de corte (terça 12h) + triagem rápida na terça.**
4. **Reserva de ~20% da capacidade para urgências, com "troca" (urgente entra, algo planejado sai).**
5. Eliminar a entrega única de sexta: entregar em lotes pequenos ao longo da semana (eliminar o gargalo da quinta).
6. Não fazer nada (custo: segue o desgaste; só a semana de fechamento é inevitável).
7. Treinamento de estimativa (ataca H3, causa secundária).

### Matriz de priorização
| Opção | Efetividade | Viabilidade | Aceitabilidade | Custo / ROI | Cria novo problema? | Total |
|---|---|---|---|---|---|---|
| 1 Contratar | 2 | 2 | 5 | 1 | 3 | 13 |
| 2 Horas extras | 1 | 5 | 3 | 3 | 2 | 14 |
| 3 Corte + triagem | 5 | 5 | 3 | 5 | 4 | 22 |
| 4 Reserva + troca | 4 | 4 | 4 | 4 | 4 | 20 |
| 5 Lotes pequenos | 4 | 2 | 3 | 3 | 3 | 15 |
| 6 Nada | 1 | 5 | 5 | 5 | 1 | 17 |
| 7 Estimativa | 2 | 4 | 5 | 4 | 5 | 20 |

### Solução(ões) escolhida(s)
Opções 3 + 4 combinadas (data de corte na terça 12h; urgência após o corte só entra por "troca" com item planejado, e dentro de ~20% de reserva). Opção 7 fica como próximo passo se a causa secundária persistir. Risco de novo problema: áreas insatisfeitas com a regra — mitigado com piloto reversível e conversa prévia com as 4 gestoras (Acceptance finding).

## Fase 5 — Protótipo e teste (A + T)
### Protótipo
Coluna "Urgente após corte (exige troca)" no quadro de tarefas já existente e uma regra de uma frase enviada às 4 gestoras. Nada novo para construir. Reversível: basta apagar a coluna.

### Experimentos
Resumo da ficha de experimento: hipótese "Supomos que data de corte na terça com troca para urgências fará subir o % de itens entregues no prazo, porque atacará a entrada tardia (causa-raiz)"; tipo: antes × depois (piloto de 4 semanas); baseline 62%; sucesso: média ≥ 85% e nenhuma semana < 75%; falha: média < 70%; inconclusivo (70–85%): estender 2 semanas. Quem coleta: a líder, toda sexta 17h, no quadro e na planilha da equipe.

### Resultados
Semanas 1–4: 78%, 86%, 90%, 88% (média 85,5%; nenhuma semana < 75%). Duas urgências recusadas e reagendadas; uma reclamação informal; horas extras na sexta caíram de ~9 h para ~2 h por semana (anotação da líder).

### Decisão (perseverar / pivotar / parar)
Perseverar: critério de sucesso atendido. Padronizar a regra e acompanhar a causa secundária (estimativas).

## Fase 6 — Reter e aprender (R)
### Monitoramento
- Indicador: % de itens comprometidos entregues até sexta 17h · limiar: < 75% por 2 semanas seguidas · frequência: semanal · dono: líder · ação: revisar regra e reserva com as gestoras.
- Indicador: nº de urgências aceitas por semana · limiar: > 3 · semanal · líder · ação: reavaliar o tamanho da reserva.
- Revisão mensal dos dois indicadores junto com a equipe; reavaliar o domínio se o padrão mudar.

### Automação / padronização (opcional)
Padronização: regra de corte e de troca escrita no quadro e acordada com as 4 gestoras. Sem automação por ora (nada a automatizar antes de a regra se firmar).

### Resultado final
% de itens no prazo subiu de 62% para 85,5% (média de 4 semanas; alvo ≥ 85%), com horas extras de sexta de ~9 h para ~2 h. Causa secundária (estimativa) não tratada.

### Lições
- Dados que a equipe já tinha (quadro) bastaram para achar a causa; nenhuma ferramenta nova.
- A solução "mais gente" atacava o sintoma; a causa estava na entrada de demandas.
- Testar uma regra pequena e reversível foi o que convenceu as gestoras.

### Padrão novo para a wiki
- Título do conceito: Custo explícito da urgência (data de corte de demandas)
- Tipo (framework | tactic | technique | signal | model): tactic
- Resumo: Quando "urgente" não custa nada a quem pede, demandas tardias entopem a entrega; uma data de corte mais uma regra de troca (urgência só entra se algo planejado sair, dentro de uma reserva de capacidade) devolve previsibilidade sem aumentar a equipe.
- Quando usar: fluxos recorrentes de entrega (semanais, quinzenais) com atrasos concentrados no fim do ciclo e pedidos que chegam tarde.

### Métodos usados
- Cynefin — classificar o domínio e as partes do problema
- Problem Definition Process — declaração de necessidade com métrica
- 5 Porquês com evidência — cadeia de causas
- Iceberg (Systems Thinking) — estrutura por trás do padrão
- Pareto [complementar — fora da base] — priorizar causas dos atrasos
- TRIZ (princípios abstraídos) e ERRC (Oceano Azul) — resolver a contradição urgência × previsibilidade
- Creative Problem Solving — divergir em 7 opções
- Lean Startup — piloto reversível com critérios definidos antes

## Log de decisões e desvios
- 2026-11-02 · Fase 1 · troca de método: usuária preferiu Pareto a Ishikawa (já tinha dados de ocorrência).
- 2026-11-02 · Fase 2 · aviso: usuária queria pular a métrica ("já sei que está ruim"). Risco informado: sem baseline não dá para provar melhora. Decisão da usuária: levantar o baseline no quadro (feito).
- 2026-11-02 · Fase 3 · aviso: elo 5 da cadeia ainda é hipótese. Decisão: seguir e usar o piloto para testá-la.
- 2026-11-02 · Fase 5 · aviso: sem grupo de controle (risco: sazonalidade do fim do mês). Decisão: seguir comparando com o baseline histórico e registrar a limitação.
