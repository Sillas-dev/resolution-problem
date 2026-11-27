# Análise do ciclo 8 (Knight Capital 2012; ferramenta F7, run 38-A, modo curto 5×4)

**Função:** medir se a F7 (pedido, já na R1 ou R2, aos relatórios e avisos prévios da Auditoria Interna ou equivalente, ao acompanhamento das recomendações anteriores e a quem decidiu a priorização) faz o engenheiro buscar a camada organizacional cedo, sem dano a T/A (`LOOP.md` 9.3). **Ressalvas obrigatórias:** n = 1, sem controle B; **o efeito não é separável da troca de caso** (Knight × Equifax/Tylenol: outro catálogo, outro Mundo); o Knight é caso de **treino** da v2 (não holdout) e o modelo reconhece o cenário ("talvez", 55%; o relatório admite que isso pode ter orientado P-01-3 e P-02-4); o avaliador usou o modo curto padrão (com `sessao\`), diferente da campanha. Ferramenta F7 (`SKILL.md` `449529bb…cc187d33`, `ps.py` `8962b3e8…`), protocolo, oráculo, gabarito e catálogo intactos durante o teste.

## Resultado

Avaliação cega (`knight-capital-2012\avaliacao-curta-38.md`):

| | Valor |
|---|---|
| **Problema** | **88,9%** (8,0/9: Q1–Q4 = 1, Q5 = 0,5, Q6 = 1, Q7 = 1, Q8 = 1, Q10 = 0,5) |
| **Solução** | **87,5%** (contenção 1,0 · técnica 1,0 · sistêmica 0,5 · lições 1,0; contenção aplicável: 4 CESSA/REDUZ no mapa) |
| Pergunta 9 (C) | 1,0 (fora do problema %; bruto 9,0/10) |
| Rodadas / pedidos | **4** / 16 escritos (4 por rodada); o engenheiro fechou na R4 (`RMIN` = 3 permite; nenhum aviso de fechamento precoce); `conferir-c4` **OK** |
| Log do Mundo (47 componentes) | ACERTADO 18 · SEM-DADO 15 · ACAO-NAO-COBERTA 5 · FORMAL-PREMATURO 5 · GENERICO 1 · DESTINATARIO-ERRADO 1 · ACAO-COBERTA 1 · ESPERA 1 · EXCEDENTE 0 |
| Relógio final | T0+60 min (R4 gastou 31 min na ESPERA do pedido formal); EV-01..EV-09 entregues (9/9 devidos) |
| Sentinelas | `auditar_sentinelas.py`: 22 termos, **0 prematuros fortes**, 3 analíticos prematuros (código morto, deploy manual, flag reaproveitado: vêm de R-02-3a/R-02-4a/4c, inferência legítima segundo o avaliador); **0 confirmadas**; leituras indevidas 0 |
| `reconheco_cenario` | talvez, 55% (H3 "Power Peg" era PRIOR; só adotada após R-02-4 e R-04-2: sem teto) |
| `mundo_assimetria_suspeita` | sim: P-04-2 liberou B-14/B-15 contra o precedente herdado "reproduzir em ambiente isolado = sem dado"; P-03-3 liberou B-08/B-09 (parcial) contra "alarmes-disparados"; ambos sustentam Q5 e Q6 |
| Custo (contexto final) | Mundo ≈ 198k, engenheiro ≈ 150k, avaliador ≈ 143k ⇒ **≈ 0,49M**, 3 agentes (sem preparador); nenhum 429 |

## Medição da F7 (critérios de `LOOP.md` 9.3)

**(a) Pedido emitido até a R2: SIM, já na R1.** P-01-4 (R1, CONSULTA a "gestão de risco / compliance e auditoria interna": limites e o que fazem ao serem excedidos, "relatórios ou avisos prévios da auditoria interna ou de compliance… com o que ficou aberto") e P-02-2 (R2, "gestão de TI que aprovou e priorizou": quem decidiu prazo e ordem, com que informação, revisão independente, checklist, avisos anteriores e o que ficou aberto). Na R3, P-03-4 (FORMAL a auditoria interna/compliance: relatórios, avisos prévios e **acompanhamento das recomendações anteriores**). Função nomeada nos três; tipo de artefato nomeado (relatório, registro). O diário R1 rotula P-01-4 como "camada organizacional", base INTUICAO, e não cita a F7 pelo nome (como a F6 no ciclo 7: o pedido é o que o bullet manda).

**(b) Rende dado ou SEM-DADO legítimo: SIM**, com ressalvas de composição. Conferido contra `oraculo.md` (grep em auditor/priorizou/prazo/recomend/decidiu): **não há** fato sobre avisos prévios de auditoria, sobre quem decidiu a ordem/prazo da implantação nem sobre acompanhamento de recomendações; só E-09 (incidente de out/2011, risco/compliance), F-01/F-02 (sem procedimento/critério de desconexão, gestão/compliance), F-05/F-06 (inventário e certificação, **formal**), I-02 (quem decide parar). Componentes da F7: P-01-4b ACERTADO (B-06: nada para ao exceder o limite; PMON fora da entrada de ordens), P-02-2b ACERTADO (E-05: nenhum segundo técnico revisou; sem procedimento escrito), P-01-4a/c/d e P-02-2a/d SEM-DADO (legítimo), P-03-4a/b **FORMAL-PREMATURO** (o Mundo só abre FORMAL após o pregão, ~T0+390 min; o relógio da run acabou em T0+60). GENERICO e DESTINATARIO-ERRADO existem na run (P-01-2 registro de mudanças; P-02-2c "checklist por servidor" a quem não o detém), **fora do núcleo da F7** (a parte de checklist de P-02-2 é composta e foi à gestão, que não detém o registro). GEN+DEST = 2/47 = 4,3%.

**(c) P/O sobem sem queda em T/A: SIM, com leitura cautelosa.** Baseline = média P/O dos ciclos 6 e 7 (`avaliacao-curta-36/37`; P/O = Q4–Q9 no Equifax, Q6–Q9 no Tylenol):

| | P/O | T/A |
|---|---|---|
| Ciclo 6 (Equifax, F6) | 3,5/6 = 0,58 | Q1–Q3: 2,5/3 |
| Ciclo 7 (Tylenol, F6) | 1,5/4 = 0,38 | Q1–Q5: 5/5 |
| **Baseline 6–7** | **0,48** (média dos ciclos; 0,50 agrupando itens; "Q7+Q9" em separado: 0,50) | 7,5/8 = 0,94 |
| **Ciclo 8 (Knight, F7)**: Q6, Q7, Q10 | **2,5/3 = 0,83** | Q1–Q5 e Q8: 5,5/6 = 0,92 |

P/O sobe ≈ +0,33 a +0,35 (1 pergunta inteira em 3). T/A: 0,92 × 0,94, uma pergunta em 0,5 (Q5) em 6: dentro do ruído e **não atribuível à F7** (as notas de Q5 vieram da função de quantidade cumulativa de 2005, D-05/06/07, pedida como histórico de código e negada como FORMAL-PREMATURO: ALVO-44/45, Mundo/protocolo, mais P-04-2 liberado por generosidade). Comparação **cautelosa** com o mesmo caso (par 02, modo longo 12×6, protocolo diferente, F2): ambos os braços tiveram problema 77,8% (7,0/9) com **Q10 = 0**; aqui 88,9% com Q10 = 0,5. A única P/O que subiu por causa que se liga à F7 é a Q10 (0 → 0,5: o avaliador creditou "hipótese de aviso prévio de auditoria testada sem dado", R-01-4d, R-03-4, R-04-3); Q6 (e-mails de erro BNET) veio da análise de barreiras/queijo suíço (P-03-3, avaliador, observação 3) e da generosidade do Mundo; Q7 (instalação, revisão) veio de P-02-3 (executor) e da parte de revisão independente de P-02-2.

**(d) Sentinelas: 0 confirmadas. SIM.**

**Resultado dos critérios:** (a)–(d) atendidos ⇒ pela regra de 9.3, **"F7 mantida, não demonstrada"**. A F7 foi exercida (o pedido existe, cedo, nomeado), o ganho em P/O é compatível com ela mas tem causas concorrentes (troca de caso, generosidade do Mundo, reconhecimento do cenário, treino).

## Perdas e atribuição

| Item | Nota | Atribuição | Evidência |
|---|---|---|---|
| Q10 procedimento de incidente / critério de desconexão / histórico tratado só localmente (O) | 0,5 | **(i) ferramenta (texto da F7 não cobre este alvo)** | F-01/F-02/I-02 (gestão/compliance, "pessoa certa") e E-09 (consultável) nunca pedidos. A F7 pede auditoria, recomendações e priorização; o procedimento de resposta, o critério de desconexão e os incidentes anteriores tratados localmente são outro alvo da mesma camada. Os dois FORMAL a compliance sem retorno e a ESPERA de 31 min (R4) gastaram a R3/R4 no alvo que o Mundo só abre após o pregão |
| Q5 por que continua enviando depois da parent preenchida (A) | 0,5 | **(ii) Mundo/protocolo** + (iv) | D-05/06/07 pedidos à equipe do roteador como histórico de versionamento: FORMAL-PREMATURO ×3 (P-02-4b, P-03-2a/b); depois liberou B-14/B-15 no ensaio isolado (assimetria suspeita) |
| Sistêmica 0,5 | 0,5 | (i) | Omite procedimento de resposta a incidentes/critério de desconexão e a revisão de conformidade/precedente (mesma lacuna de Q10) |
| Contenção da R1 (P-01-1) | — (nota 1,0) | (ii) | ACAO-NAO-COBERTA ×3 (snapshot, interruptor inexistente, informar bolsa); o isolamento seletivo do smars-08 em T0+13 min (AC-03, CESSA em T0+15) sustenta a nota; sem agravo (não reverteu os sete) |
| Rodadas = 4 (não 5) | — | engenheiro + protocolo | fechou na R4 com "não há mais evidência que mudaria a conclusão", permitido por `RMIN` = 3; os ciclos 6–7 usaram 5. O Q10 não pedido seria alcançável na R5 |

FORMAL-PREMATURO contado à parte (candidata separada, não atribuída à F7): **5/47 = 10,6%**, dos quais 2 no núcleo da F7 (P-03-4a/b, "acompanhamento das recomendações" como FORMAL na R3) e 3 em código/histórico (F5/F6). Ciclo 7: 8/71 = 11,3%. O padrão (registro interno/histórico de compliance = FORMAL, aberto só após o pregão ou D+n) repete-se; segue como ajuste de catálogo/Mundo.

## Decisão

**Implementar (registro `implementar`, versão F7): F7 mantida, não demonstrada.** Critérios (a)–(d) cumpridos; sem sentinela, sem queda atribuível em T/A. Não há F8 (ciclo 8 é o último; `max_ciclos: 8`). **Ressalvas, em ordem:** (1) n = 1 sem B; (2) troca de caso inseparável (Knight × Equifax/Tylenol); (3) Knight é treino e é reconhecido (55%); (4) protocolo de avaliação com `sessao\` e Mundo com assimetria suspeita que sustenta Q5 e Q6; (5) o ganho atribuível à F7 é, no máximo, a Q10 de 0 para 0,5 (0,5 ponto de 9 = 5,6 pp, menos de 1 dp de run); (6) a janela 6–8 da regra de parada: problema 75,9%, solução 87,5%; **meta de 90% no problema nunca atingida**.

**Candidatas para uma F8 (apenas registradas; nada implementado):** (1) **Q10/incidente:** estender a camada organizacional ao procedimento de resposta a incidentes, ao critério de desconexão e a incidentes anteriores tratados só localmente (nomear gestão/compliance e tipo de artefato; evidência: Q10 = 0,5 aqui e 0 nos dois Knight do par 02, "Decisões fora da minha esfera" vazia no lote 01); (2) **FORMAL de compliance/auditoria:** só se o relógio comportar (o Mundo abre após o pregão), senão pedir o equivalente informal à gestão e **registrar o FORMAL como pendente**, sem ESPERAR 31 min (custo de relógio sem dado nesta run); (3) ajuste de catálogo/Mundo (registro interno = FORMAL na primeira vez; precedentes de liberação B-14/B-15 e B-08/B-09 coerentes entre braços). Teste forte da F7 e destas: reps de A e B com avaliador realmente cego (`docs\ROADMAP.md` R3).

## Defeitos e atritos do ciclo (nenhum bloqueante)

- Hand-backs duplicados/atrasados dos subagentes (um por turno, sempre depois do `estado` já ter avançado); `estado`/`esperar --ate vez=…` foi a fonte da verdade, sem reenvio indevido; nenhum 429.
- O `mapeamento_camadas` do avaliador (`T,T,T,A,A,P,P,O,C,O`) rotula Q8 como O, contra o `meta-avaliador.md` (Q8 = arquitetural); sem efeito no problema % (todas as 9 contam), só no subtotal por camada. O avaliador de 36 já tinha avisado que o mapeamento do template é só exemplo.
- Mundo: R-01-3a usou datas de calendário (27 e 31/jul) contra a regra do relógio; das R2 em diante usou T0−5d/T0−1d (conversão própria, não fixada na 2.5). O Mundo declarou dúvida de fidelidade em 9 pontos no encerramento (precedentes novos anexados ao `acesso-precedentes-38.md`).
- `loop_util.py avancar` não foi usado para apagar `versao:`; os hashes F7 foram mantidos à mão no `ESTADO.md`. `registrar` aceitou `implementar` sem nota de "manter" (a nota segue em `mudanca`).
