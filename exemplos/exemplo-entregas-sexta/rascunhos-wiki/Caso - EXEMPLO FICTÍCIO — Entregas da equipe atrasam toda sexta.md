---
title: "Caso - EXEMPLO FICTÍCIO — Entregas da equipe atrasam toda sexta"
type: project
page_type: finding
project: exemplo-ficticio-entregas-da-equipe-atrasam-toda-s
tags: [caso, resolucao-de-problemas, exemplo-ficticio, entregas, processo, complicado]
status: draft
created: 2026-11-02
updated: 2026-11-02
sources: []
---

Caso de resolução de problemas (domínio Cynefin: Complicado). Problema: Buscamos uma forma de entregar até sexta 17h o que é comprometido na segunda, para reduzir horas extras e reclamações, medido pelo % de itens comprometidos entregues no prazo (hoje 62%; alvo ≥ 85%). Causa-raiz: Ausência de regra de entrada de demandas (data de corte e custo explícito da urgência): "urgente" é gratuito para quem pede, então pedidos tardios entopem a revisão de quinta. Solução adotada: Opções 3 + 4 combinadas (data de corte na terça 12h; urgência após o corte só entra por "troca" com item planejado, e dentro de ~20% de reserva). Resultado: % de itens no prazo subiu de 62% para 85,5% (média de 4 semanas; alvo ≥ 85%), com horas extras de sexta de ~9 h para ~2 h.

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

## Problema definido

Buscamos uma forma de entregar até sexta 17h o que é comprometido na segunda, para reduzir horas extras e reclamações, medido pelo % de itens comprometidos entregues no prazo (hoje 62%; alvo ≥ 85%).

## Causa-raiz

Ausência de regra de entrada de demandas (data de corte e custo explícito da urgência): "urgente" é gratuito para quem pede, então pedidos tardios entopem a revisão de quinta. Causa secundária: estimativas ~15% otimistas.

## Solução e teste

Opções 3 + 4 combinadas (data de corte na terça 12h; urgência após o corte só entra por "troca" com item planejado, e dentro de ~20% de reserva). Opção 7 fica como próximo passo se a causa secundária persistir. Risco de novo problema: áreas insatisfeitas com a regra — mitigado com piloto reversível e conversa prévia com as 4 gestoras (Acceptance finding).

**Experimento:** Resumo da ficha de experimento: hipótese "Supomos que data de corte na terça com troca para urgências fará subir o % de itens entregues no prazo, porque atacará a entrada tardia (causa-raiz)"; tipo: antes × depois (piloto de 4 semanas); baseline 62%; sucesso: média ≥ 85% e nenhuma semana < 75%; falha: média < 70%; inconclusivo (70–85%): estender 2 semanas. Quem coleta: a líder, toda sexta 17h, no quadro e na planilha da equipe.

**Resultados:** Semanas 1–4: 78%, 86%, 90%, 88% (média 85,5%; nenhuma semana < 75%). Duas urgências recusadas e reagendadas; uma reclamação informal; horas extras na sexta caíram de ~9 h para ~2 h por semana (anotação da líder).

**Decisão:** Perseverar: critério de sucesso atendido. Padronizar a regra e acompanhar a causa secundária (estimativas).

## Resultado

% de itens no prazo subiu de 62% para 85,5% (média de 4 semanas; alvo ≥ 85%), com horas extras de sexta de ~9 h para ~2 h. Causa secundária (estimativa) não tratada.

## Lições

- Dados que a equipe já tinha (quadro) bastaram para achar a causa; nenhuma ferramenta nova.
- A solução "mais gente" atacava o sintoma; a causa estava na entrada de demandas.
- Testar uma regra pequena e reversível foi o que convenceu as gestoras.

## Métodos aplicados

- Cynefin — classificar o domínio e as partes do problema
- Problem Definition Process — declaração de necessidade com métrica
- 5 Porquês com evidência — cadeia de causas
- Iceberg (Systems Thinking) — estrutura por trás do padrão
- Pareto [complementar — fora da base] — priorizar causas dos atrasos
- TRIZ (princípios abstraídos) e ERRC (Oceano Azul) — resolver a contradição urgência × previsibilidade
- Creative Problem Solving — divergir em 7 opções
- Lean Startup — piloto reversível com critérios definidos antes

## Ver também

- [[Cynefin Framework]]
- [[Problem Definition Process]]
- [[Problem and Solution Trees]]
- [[Systems Thinking]]
- [[TRIZ]]
- [[Estratégia do Oceano Azul]]
- [[Creative Problem Solving]]
- [[Lean Startup]]

<!-- Rascunho gerado por ps.py case-close a partir de sessoes/2026-11-02_001_exemplo-ficticio-entregas-da-equipe-atrasam-toda-s.md. Revisar e remover este comentário ao promover para a wiki. -->
