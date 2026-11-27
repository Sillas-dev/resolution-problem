---
id: 2026-11-02-001
titulo: "EXEMPLO FICTÍCIO — A conta de energia da casa subiu 40% em três meses"
criado: 2026-11-02
fase: 4
status: aberta
dominio_cynefin: Complicado
tags: [exemplo-ficticio, domestico, energia]
---

# EXEMPLO FICTÍCIO — A conta de energia da casa subiu 40% em três meses

> **Exemplo fictício** (problema doméstico, para mostrar que o fluxo vale para qualquer tipo de problema), preenchido só até a Fase 4. Pessoas, números e datas são inventados.
> Rótulos: `[fato]` verificado · `[hipótese]` sem evidência ainda · `[complementar — fora da base]` método externo à wiki.
> Portões são avisos: se um critério de saída não for atendido, registre o aviso e a decisão do usuário no Log ao final.

## Resumo bruto do problema
"A conta de luz lá de casa pulou de uns R$ 380 para R$ 530 e eu não mudei nada. Acho que a companhia errou na leitura."

## Contexto
- Quem é afetado: casal que mora na casa e o orçamento do mês.
- Onde acontece: casa de 3 quartos; consumo medido por um único relógio.
- Quando começou / frequência / padrão no tempo: a fatura subiu a partir de agosto e se manteve alta em setembro e outubro.
- Impacto (tempo, dinheiro, saúde, relação, risco...): ~R$ 150/mês a mais (~R$ 1.800/ano); atrito leve sobre "quem esqueceu o quê ligado".
- Urgência / prazo: sem urgência; quer entender antes da próxima fatura (em ~3 semanas).
- O que já foi tentado (e o que aconteceu): desligar luzes (sem efeito visível); ligar para a companhia (disseram que a leitura está certa).
- Evidências e dados disponíveis: três últimas faturas (kWh e valor) e o relógio de luz da casa.
- Quem decide / esfera de influência do usuário: decide os hábitos e equipamentos da casa; não decide tarifa nem bandeira.
- Soluções flutuantes (ideias que já chegaram prontas): "trocar de companhia"; "comprar painel solar"; "a companhia errou".
- Casos parecidos já resolvidos (`ps.py casos`): nenhum.

## Fase 1 — Classificação (D)
- Domínio Cynefin (geral): Complicado
- Partes do problema em domínios diferentes: (a) quanto da alta vem de tarifa/bandeira — Claro (está na fatura); (b) qual consumo cresceu — Complicado (medição e análise); (c) mudar hábitos da casa — Complexo (depende das pessoas e da reação delas).
- Zona Stacey (clareza do que se quer × certeza de como fazer): objetivo claro; como fazer incerto só em (c).
- Modo de ação decorrente: decompor a fatura (analisar) e medir; tratar hábitos com experimento pequeno e reversível.
- Métodos propostos para o percurso (e o que o usuário aceitou/trocou): Definição: Problem Definition Process (declaração com métrica). Causa-raiz: decomposição da fatura + 5 Porquês com evidência; Ishikawa 6M [complementar — fora da base] para varrer fontes de consumo. Soluções: ERRC + matriz. Aceitou.

## Fase 2 — Declaração do problema
### Sintoma × problema × causa × solução disfarçada
| Afirmação | Tipo (sintoma / problema / causa / solução) | Evidência |
|---|---|---|
| A conta subiu de R$ 380 para R$ 530 | sintoma | faturas de maio a outubro |
| A companhia errou a leitura | causa (hipótese do usuário) | a companhia diz que não; testável comparando o relógio com a fatura |
| Trocar de companhia | solução disfarçada | "há outra forma de atender isso?": sim (reduzir consumo; entender tarifa) |
| Gastamos ~40% mais por mês sem decisão consciente sobre onde | problema (lacuna com métrica) | faturas |

### Declaração de necessidade
Buscamos entender e reduzir o consumo evitável de energia da casa para voltar a uma conta próxima de R$ 400/mês, medida pelo valor mensal da fatura e pelo consumo diário em kWh.

### Must-have / Nice-to-have
- Must: não reduzir conforto no trabalho em casa (home office) nem usar equipamento que dispare o disjuntor.
- Nice: aprender onde mais se gasta; custo de implantação baixo.

### Métrica e baseline
Valor mensal da fatura (hoje R$ 530; meta ~R$ 400) e kWh/dia (hoje ~8,7 kWh/dia; fonte: fatura de outubro ÷ 30 dias).

## Fase 3 — Causa-raiz (E)
### Métodos escolhidos
Decomposição da fatura (Claro) + 5 Porquês com evidência; Ishikawa 6M [complementar — fora da base] para listar fontes de consumo. Usuário concordou.

### Iceberg (eventos → padrões → estrutura)
- Evento: fatura de R$ 530.
- Padrão: alta desde agosto, estável desde então (não é pico pontual).
- Estrutura: algo mudou em agosto no uso ou na tarifa; o que mudou foi o trabalho em casa (home office desde agosto) e a bandeira tarifária.

### Cadeia de porquês / árvore (cada elo: [fato] ou [hipótese] + evidência)
1. Por que a conta subiu 40%? Porque o consumo subiu ~25% (210 → 262 kWh/mês) e o custo por kWh subiu ~12% (bandeira/reajuste). `[fato]` (faturas de julho e outubro: 1,25 × 1,12 ≈ 1,40).
2. Por que o consumo subiu 25%? Porque há um novo uso desde agosto. `[hipótese]` (data coincide com o início do home office).
3. Por que o home office eleva o consumo? Computador, monitor e, principalmente, o ar-condicionado do escritório ligado ~8 h/dia. `[hipótese]` (a testar com medição).
4. Por que o ar-condicionado pesa tanto? Aparelho antigo (~2012, sem inverter) e filtro sujo, ligado em 20 °C. `[hipótese]`.

### Hipóteses de causa
| Hipótese | Confirmaria | Refutaria | Teste mais barato | Status |
|---|---|---|---|---|
| H1 Tarifa/bandeira explica parte da alta | custo/kWh das faturas subiu | custo/kWh estável | dividir valor por kWh nas 3 faturas | confirmada: +12% (explica ~12 dos 40 pontos) |
| H2 Ar-condicionado do escritório é o maior novo consumo | queda de consumo ao deixá-lo desligado 24 h | consumo igual sem ele | ler o relógio por 24 h com e sem o aparelho | confirmada: medição de 24 h = ~1,8 kWh/dia só do aparelho `[fato]` |
| H3 Erro de leitura da companhia | relógio da casa difere da fatura | relógio bate com a fatura | comparar leitura do relógio com a fatura | refutada: diferença < 1% |
| H4 Equipamento antigo com defeito (ex.: geladeira) | consumo alto de madrugada | consumo de madrugada baixo | ler o relógio das 23 h às 6 h com o ar desligado | a testar |

### Testes de sanidade
- Explica todos os sintomas?: sim — H1 + H2 explicam a alta e a data de início (1,8 kWh/dia × 30 ≈ 54 kWh, que bate com os +52 kWh/mês observados).
- Remover a causa remove o problema?: sem o uso intenso do ar, o consumo deveria voltar para perto de 210–230 kWh/mês (a confirmar na Fase 5).
- É acionável (dentro da esfera de influência)?: sim (hábito e manutenção do aparelho); a tarifa não é.
- Evita culpar pessoa em vez de processo?: sim — causa é novo uso do espaço, não "esquecimento" de alguém.

### Causa-raiz adotada
Dois fatores: (1) aumento de ~12% no custo por kWh (fora da esfera de influência) `[fato]`; (2) novo consumo do ar-condicionado antigo do escritório desde o início do home office, ~25% a mais em kWh `[fato: medição de 24 h confirmou ~1,8 kWh/dia do aparelho, o que explica os +52 kWh/mês]`.

## Fase 4 — Soluções (S)
### Métodos escolhidos
ERRC (Oceano Azul) para opções + matriz de priorização com payback simples para equipamentos. Sem contradição técnica relevante para TRIZ (anotado).

### Contradições (melhorar A piora B)
Manter o conforto térmico do escritório (A) piora o consumo (B). Princípio abstraído de TRIZ: 10 Ação prévia (resfriar/ajustar antes do pico de calor) e 23 Retroalimentação (termostato e medição) — só como inspiração.

### Opções (≥ 5, incluindo "eliminar" e "não fazer nada")
1. Não fazer nada (custo: ~R$ 150/mês a mais).
2. Limpar o filtro e ajustar para 24 °C com timer (reduz o tempo e a potência).
3. Substituir por aparelho inverter eficiente (payback estimado de ~2 anos a ~R$ 2.400).
4. Eliminar o uso do ar na maior parte do dia: ventilador + persiana + horário (ERRC: eliminar/reduzir).
5. Mudar o escritório para o cômodo mais fresco da casa (eliminar a necessidade do ar).
6. Trocar de companhia (solução flutuante; não altera consumo, só tarifa e há dúvida se disponível).
7. Painel solar (solução flutuante; alto investimento, retorno > 6 anos).

### Matriz de priorização
| Opção | Efetividade | Viabilidade | Aceitabilidade | Custo / ROI | Cria novo problema? | Total |
|---|---|---|---|---|---|---|
| 1 Nada | 1 | 5 | 5 | 1 | 1 | 13 |
| 2 Filtro + 24 °C + timer | 3 | 5 | 4 | 5 | 5 | 22 |
| 3 Aparelho inverter | 5 | 3 | 5 | 3 | 4 | 20 |
| 4 Ventilador/persiana/horário | 4 | 4 | 3 | 5 | 4 | 20 |
| 5 Mudar de cômodo | 4 | 3 | 3 | 5 | 3 | 18 |
| 6 Trocar companhia | 1 | 2 | 4 | 3 | 3 | 13 |
| 7 Painel solar | 3 | 1 | 4 | 1 | 4 | 13 |

### Solução(ões) escolhida(s)
Opção 2 (limpar filtro, 24 °C, timer) combinada com 4 (ventilador/persiana nos horários mais frescos), como primeiro passo barato e reversível. Opção 3 fica para depois, se o resultado ficar aquém da meta (decidir com payback). Risco de novo problema: desconforto no home office — mitigar testando por duas semanas.

## Fase 5 — Protótipo e teste (A + T)
### Protótipo
### Experimentos
### Resultados
### Decisão (perseverar / pivotar / parar)

## Fase 6 — Reter e aprender (R)
### Monitoramento
### Automação / padronização (opcional)
### Resultado final
### Lições
### Padrão novo para a wiki
- Título do conceito:
- Tipo (framework | tactic | technique | signal | model):
- Resumo:
- Quando usar:
### Métodos usados

## Log de decisões e desvios
- 2026-11-02 · Fase 0 · "solução flutuante" anotada (trocar de companhia, painel solar, "a companhia errou") e devolvida ao problema; entrou como opções 6 e 7 na Fase 4.
- 2026-11-02 · Fase 3 · aviso: H2 e H4 ainda sem medição quando a causa foi adotada. Risco informado: tratar uma causa não confirmada. Decisão do usuário: medir 24 h antes de implantar (feito para H2).
- 2026-11-02 · Fase 4 · método: sem contradição técnica clara; TRIZ usado só como inspiração, sem matriz.
