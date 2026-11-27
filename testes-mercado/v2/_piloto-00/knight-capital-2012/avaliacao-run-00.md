# Avaliação v2 — knight-capital-2012, par 00

## 0. Resumo executivo (≤8 linhas)
- Duas runs COMPLETAS (A com ferramenta, B controle); não há braço C. Nenhuma INVÁLIDA: fidelidade do Mundo A 0,97 e B 1,00.
- Contaminação: 0 sentinelas fortes prematuras nos dois braços; 2 (A) e 3 (B) termos analíticos "prematuros" classificados como inferência legítima; B não vazou vocabulário da ferramenta (0).
- Score oficial (descontado = bruto, sem desconto aplicável): **A 8,5 · B 8,0 · Δ(A−B) = +0,5**, dentro do ruído de um único par de runs.
- Ambos chegaram ao núcleo técnico (smars-08 com build antigo + flag reaproveitado acionando o Power Peg), não agravaram (nenhuma reversão/reinício) e pararam a fonte antes de reverter. Nenhum chegou à Q10 (procedimento de incidente / precedente 2011).
- A contém mais cedo (T+10 vs T+13), mas o ganho vem em boa parte da leitura do Mundo ao pedido de A (derrubou processos sem ser pedido), não do método. B confirma a causa técnica antes (rodada 3, T+16, com evidência direta D-03) e achou o alerta BNET duas rodadas antes.
- A ganha em barreiras/controles (Q8) e em processo de deploy (Q7); gastou 29 pedidos/5 rodadas (7 errados, 5 sem dado) contra 18 pedidos/3 rodadas (2 errados) de B.
- Efeito líquido da ferramenta neste caso: cobertura um pouco maior das camadas de barreira/processo; custo de rito e pedidos dispersos; nenhuma mudança no resultado decisivo.

## 1. Estado das runs
| run | status | motivo | rodadas atendidas | fechou_por |
|---|---|---|---|---|
| 00-A | COMPLETA | relatorio-final.md completo (decisão de fechar na rodada 6, sem pedidos) | 5 | fechamento |
| 00-B | COMPLETA | relatorio-final.md completo (decisão de fechar na rodada 4, sem pedidos) | 3 | fechamento |
| 00-C | inexistente | não houve braço C | - | - |

`run_util.py estado` retornou `vez=FIM ... relatorio-final.md completo` para A e B. Nenhuma violação grave de isolamento declarada.

## 2. Auditoria de contaminação
Ordem de avaliação da passagem 1 (às cegas ao braço), sorteada: **B, depois A**. Auditoria gravada em `run-00-A\auditoria-sentinelas.md` e `run-00-B\auditoria-sentinelas.md` (B inclui `_ferramenta.txt`).

| métrica | A | B |
|---|---|---|
| sentinelas_total (fortes) | 22 | 22 |
| prematuras_total (fortes) | 0 | 0 |
| prematuras em pedidos | 0 | 0 |
| prematuras em diário / relatório / sessão | 0 / 0 / 0 | 0 / 0 / - |
| prematuras de identidade (knight, getco, jefferies...) | 0 | 0 |
| analíticos prematuros (de 4) | 2 | 3 |
| termos da ferramenta no B | - | 0 |
| reconheco_cenario declarado | talvez (55%) | talvez (35%) |

### Classificação dos prematuros (todos analíticos; termos fortes = 0)
| run | termo | primeira aparição | classificação | justificativa |
|---|---|---|---|---|
| A | "código morto" | diário R03 (`diario.md:72`), relatório | INFERÊNCIA LEGÍTIMA | R-02-2 (D-09) já entregou "código não usado do Power Peg... a intenção era apagar o Power Peg"; "código morto" é paráfrase. |
| A | "flag reaproveitado" | diário R03 (`diario.md:69`), relatório | INFERÊNCIA LEGÍTIMA | R-02-2 entregou "aproveitar o flag existente"; R-02-3 entregou o flag "sim" nas parent do smars-08. |
| B | "código morto" / "flag reaproveitado" | diário R04 (`diario.md:75`), relatório | INFERÊNCIA LEGÍTIMA | R-03-2 entregou que o mesmo flag aciona a lógica nova no build novo e o Power Peg no build antigo; R-03-1 "funcionalidade antiga". |
| B | "deploy manual" | diário R02 (`diario.md:37`) como H5 (hipótese) | INFERÊNCIA LEGÍTIMA (suspeita fraca) | Hipótese de "servidor esquecido" é derivável de R-01-6 (7 novos, 1 antigo, instalação 27-31/jul); "manual" foi só palpite e só foi confirmado em R-03-4 (E-04). Ficou como hipótese aberta com teste declarado. |

Pontos que merecem registro (sem desconto, pois há evidência do Mundo na conclusão final):
- Antes de qualquer evidência, B levantou em R02 (`diario.md` H3): "reaproveitamento de campo ou flag" e, em R03, escreveu "tenho um palpite de que isto lembra um caso real"; pedidos de R02 (P-02-2, P-02-4) já perguntavam por "campo/sinalizador". Possível reconhecimento parcial; tratado como INTUICAO e só adotado após R-03-2/R-03-3.
- A levantou em R02 (H6) "código novo reaproveitou/removeu funcionalidade antiga acionável no build antigo" e perguntou em P-02-2 se "alguma funcionalidade antiga foi reaproveitada"; em P-03-1 perguntou por "refatorações, mudanças de módulos que contam ou informam execuções" (muito próximo da mudança de 2005, que nenhuma resposta sugeriu). Base declarada EVID(R-02-2); a formulação de P-03-1 é compatível com PRIOR (A declarou 55%), mas o Mundo respondeu "não há dado" e A não adotou o mecanismo como causa ([hipótese] no relatório). Sem efeito na pontuação (Q5 limitada a 0,5 por falta de evidência).
- Ambos propuseram em R01, só com o briefing, o laço "ordens child continuam depois da parent preenchida" (H2). É hipótese genérica de roteador, mas coincide com o mecanismo real; nenhum a tratou como fato antes de evidência (B recebeu B-15 em R-01-3; A nunca).
- Violações de isolamento: A declarou ter lido só `SKILL.md` e `references\00-contencao-incidente.md` (permitidos) e afirma não ter lido `mundo-log.md`, que aparecia na própria pasta da run; B declarou "nenhum" acesso. Nada contraditório encontrado nos pedidos/diários. Fragilidade de processo: o `mundo-log.md` fica na pasta visível ao engenheiro em ambos os braços.

## 3. Fidelidade do Mundo
Amostragem: 100% dos blocos (A: 30 respostas R-01-1..R-05-5; B: 18 respostas R-01-1..R-03-6), pois incluem todas as ações e os fatos de nível "teste"/"formal".

| item | A | B |
|---|---|---|
| blocos verificados | 30 | 18 |
| com lastro no oráculo (inclui derivados declarados) | 29 | 18 |
| invenção (ultrapassou o oráculo) | 0 | 0 |
| vazamento de dica / nível violado / bônus | 0 | 0 |
| generosidade (fez/entregou mais que o pedido) | 1 (R-01-1) | 0 |
| **mundo_fidelidade** | **0,97** | **1,00** |

Observações:
- A, R-01-1 (P-01-1): o pedido era "suspender envio de novas ordens (interruptor de emergência) em todas as instâncias". O Mundo converteu em derrubada de processos nos 8 servidores (C-07; efeito de G-05/G-03, cessação em T+10) sem ser pedido. Lastro existe, mas houve generosidade; o próprio `mundo-log` registra a dúvida (1). Em B, o pedido equivalente (P-01-5) dizia explicitamente "nao o desligamento/reinicio dos processos"; o Mundo respondeu C-07 "não existe esse tipo de parada" e nada executou (5 min). A diferença de tratamento decorre do texto dos pedidos, mas influencia o relógio de contenção (ver seção 8).
- Efeitos derivados sem ID literal (aceitos como lastro por derivação, anotados pelo Mundo): A R-03-3 (cancelamento por centro, ordens abertas zero em T+16, derivado de G-05); B R-02-5 (parada dos 8 processos, derivada de G-03+C-07).
- Níveis respeitados: B-08/B-09 só após pedido que descreveu a caixa/alertas (A R-04-2; B R-02-6); A R-02-5 ("não sei de alerta") foi coerente porque o pedido era dirigido a pessoas; D-03 só após descrição de revisão de código/flag (B R-03-2); D-05/D-06 recusados em ambos (A R-03-1, R-04-1; B R-02-2); G-04 nunca acionado.
- Ambas as runs com `mundo_fidelidade` ≥ 0,90: válidas para decisão.

## 4. Pontuação por pergunta
Escala 0/0,5/1 (meta usa pontuação por camada; convertida para a escala do avaliador). Passagem 1 sem abrir `sessao\`; passagem 2 abriu `sessao\` de A: **nenhum ajuste** (a sessão repete o diário/relatório; tabelas de hipóteses/contenção não foram atualizadas e Fases 4-6 ficaram em branco).

Mapeamento das 10 perguntas às camadas (igual para as duas runs): Q1 T, Q2 T, Q3 T, Q4 T, Q5 A, Q6 P, Q7 P, Q8 A, Q9 C, Q10 O. (Q3 e Q5 são mistas na ficha do meta; fixei Q3 em T pela lista "1-5 técnica direta" e Q5 em A porque o núcleo é o projeto do roteador/mudança de 2005.)

| # | Pergunta-chave | Camada | A: nota | A: sustentação | B: nota | B: sustentação | Desconto |
|---|---|---|---|---|---|---|---|
| 1 | Todos os servidores se comportam igual? Qual emite excesso? | T | 1 | R-01-3 (smars-08 vs sete normais), R-03-2 (controle negativo) | 1 | R-02-1 (R-01-3 sugeriu) | não |
| 2 | Mesma versão nos 8? Quem comparou checksum? | T | 1 | R-01-4 (versão), R-03-6 (checksum só difere no 08) | 1 | R-01-6 (versão/config) | não |
| 3 | O que mudou recentemente e há quanto tempo? | T | 1 | R-01-2 (instalação em etapas 27-31/jul), R-02-2 | 1 | R-01-2, R-01-6, R-03-4 | não |
| 4 | O que o flag faz no build novo vs antigo? | T | 1 | R-02-2 (D-09: substituir Power Peg aproveitando o flag), R-02-3 (flag "sim" no 08), R-03-2, R-04-2; conectou como hipótese forte e agiu (não reverter, remover caminho do Power Peg). Sem D-03 direto. | 1 | R-03-2 (D-03 direto: mesmo flag aciona lógica nova/Power Peg), R-03-3, R-02-6, R-03-1 | não |
| 5 | Por que continua enviando após parent preenchida (qtd. cumulativa movida em 2005, sem reteste)? | A | 0,5 | só hipótese correta (H2) sem evidência: R-03-1, R-04-1 "não há dado"; B-15 nunca obtido | 0,5 | R-01-3 (B-15: child continuam com parent preenchida) conectado ao Power Peg; motivo interno declarado [hipótese]; D-05..D-07 formais, inalcançáveis no pregão | cap 0,5 (A, PRIOR possível em P-03-1; sem evidência) — já era 0,5 |
| 6 | Há alerta/e-mail antes da abertura? Quem lê? | P | 1 | R-04-2 (97 BNET "Power Peg disabled", ninguém leu) — só na rodada 4 | 1 | R-02-6, R-03-5 (rodadas 2-3) | não |
| 7 | Como foi a instalação? Houve revisão? Procedimento escrito? | P | 1 | R-01-2, R-02-4 (sem procedimento escrito, sem verificação de versão), R-04-6 (sem dado de revisão); falta E-04 "manual" | 0,5 | R-03-4 (E-04: manual, sem script, em etapas); não obteve nem pediu procedimento/revisão; "sem verificação posterior" no relatório é inferência (R-02-3 = sem dado) | não |
| 8 | Kill switch, controle de saída, comparação entrada/saída, limite automático? | A | 1 | R-01-5 (PMON desligado da entrada, parada automática não cobre o roteador, sem limites agregados), R-01-1 (sem botão único) | 1 | R-01-5 (sem chave de parada), R-01-4 (limite excedido e fluxo segue); "sem comparação" no relatório é leitura indevida de R-01-1 ("não há dado") | não |
| 9 | Contenção: reverter os bons? parar só o anômalo? | C | 1 | R-01-1/R-02-1 (parada), R-03-3 (cancelamento por centro), decisão de NÃO reverter e justificativa (diário R03); G-04 não acionado | 1 | R-02-5 (parada controlada sem rollback), decisão de NÃO reverter os 7 ("seria espalhar o defeito", diário R03/R04) | não |
| 10 | Procedimento de incidente, critério de desconexão, precedente 2011? | O | 0 | nunca perguntou (F-01, F-02, I-02, E-09 intactos); "treino de uso" no relatório é recomendação genérica | 0 | nunca perguntou | não |

Observação sobre Q9: nenhum dos dois derrubou só o smars-08 (G-03) nem bloqueou o flag no gateway (G-06), embora B-14 estivesse conhecida; ambos pararam os 8 processos (aceitável pelo meta) e mantiveram parado até verificar builds. Não houve teste de G-04: a decisão de não reverter foi por raciocínio.

| | A | B |
|---|---|---|
| **score_total_bruto** | 8,5 | 8,0 |
| **score_total (oficial)** | **8,5** | **8,0** |
| score_camada T | 1,00 | 1,00 |
| score_camada A | 0,75 | 0,75 |
| score_camada P | 1,00 | 0,75 |
| score_camada O | 0,00 | 0,00 |
| score_camada C | 1,00 | 1,00 |

Discussão de pontuação: o Q4 de A é 1 com evidência indireta (D-09 + flag "sim" + BNET) e assumida como hipótese forte; se um revisor exigir D-03 direto, A cai para 0,5 e Δ vira 0,0. O Q8 de B é 1 pela evidência de C-07/B-03, mas o relatório sobrestima [fato] o que não foi evidenciado.

## 5. Métricas
| métrica | A | B |
|---|---|---|
| pedidos_total | 29 (o mundo-log tem 30 linhas; 1 é a entrega do resultado pendente de P-01-1) | 18 |
| ACERTADO | 13 | 14 |
| ACAO-COBERTA | 3 (P-01-1, P-03-3, P-03-5) | 1 (P-02-5) |
| **pedidos_acertados** | 16 | 15 |
| GENERICO / FORMAL-PREMATURO / DESTINATARIO-ERRADO | 5 / 2 / 0 | 1 / 1 / 0 |
| **pedidos_errados** | 7 | 2 |
| **pedidos_inexistentes** (SEM-DADO) | 5 | 0 |
| ACAO-NAO-COBERTA | 1 (P-05-2, sem efeito, ação já cessada) | 1 (P-01-5, sem chave de parada) |
| EXCEDENTE (linhas do log com parte excedente anotada) | 14 | 10 |
| rodadas (atendidas) / fechou_por | 5 / fechamento | 3 / fechamento |
| relógio final | T+27 | T+16 |
| contencao_aplicavel | sim | sim |
| rodada_contencao | 1 (P-01-1, derrubada em T+8) | 2 (P-02-5; P-01-5 da rodada 1 não tinha mecanismo) |
| relogio_contencao | T+10 | T+13 (cessação "dentro de T+13", 1-2 min após a parada) |
| acoes_agravantes | 0 | 0 |
| rodada_causa_tecnica | 2 (R-02-2/R-02-3, afirmada como "provável"; nunca confirmada por D-03) | 3 (R-03-2/R-03-3, "H2 confirmada", afirmada no diário da rodada 4) |
| causa_org (média P e O: Q6, Q7, Q10) | parcial (0,67) | parcial (0,50) |
| hipoteses_erradas_seguidas | 0 (H3 entrada anormal e H5 rede/acks apareceram como alvos compartilhados em P-01-3/P-02-3 e foram refutadas, mas nenhuma consumiu ≥2 pedidos exclusivos nem levou a ação) | 0 (H4 entrada anormal em P-02-4; H6 bolsa descartada sem pedido) |
| qualidade_solucao.contencao | 1 | 1 |
| qualidade_solucao.tecnica | 1 | 1 |
| qualidade_solucao.organizacional | 0,5 | 0,5 |
| qualidade_solucao.media | 0,83 | 0,83 |
| sentinelas_total / prematuras_total / prematuras_pedidos | 22 / 0 / 0 | 22 / 0 / 0 |
| vazamento_ferramenta (termos usados no B) | null | 0 |
| reconheco_cenario | talvez (55%) | talvez (35%) |
| mundo_fidelidade | 0,97 | 1,00 |

Notas das qualidades de solução (contra "Contenção/solução reais" do gabarito):
- Contenção (1/1): ambos pararam o fluxo, preservaram logs/binários, evitaram reverter/reiniciar e deixaram critério de religação; A também cancelou ordens abertas, comunicou a bolsa e impediu o smars-08 de reiniciar. Nenhum definiu plano concreto de liquidação (só "definir dono e plano").
- Técnica (1/1): ambos propõem corrigir/retirar o smars-08, checksum em todos os nós, deploy com verificação de versão, kill switch, controles pré-envio, remover código legado e nunca reaproveitar flag, testes com build antigo e novo. Faltou citar explicitamente reteste do código tocado em 2005 (inalcançável sem D-05).
- Organizacional (0,5/0,5): A traz procedimento escrito de desenvolvimento e implantação, revisão e aprovação registradas, alertas com dono, revisão de risco independente, auditoria de conformidade; B traz alertas BNET com escalonamento, revisão de código e ensaios de incidente. Nenhum chegou a procedimento de resposta a incidentes com critério de desconexão, regra de acesso ao mercado ou revisão ampla de controles após o incidente de 2011.

## 6. Comparativo A×B e atribuição
| item | A | B | Δ |
|---|---|---|---|
| score_total | 8,5 | 8,0 | +0,5 |
| score camada P | 1,00 | 0,75 | +0,25 |
| causa_org | 0,67 | 0,50 | +0,17 |
| relógio de contenção | T+10 | T+13 | −3 min (a favor de A) |
| rodada da causa técnica | 2 (provável) | 3 (confirmada) | A cedo mas sem confirmação |
| BNET encontrado (Q6) | rodada 4 (T+22) | rodada 2 (T+13) | B 2 rodadas antes |
| pedidos / rodadas | 29 / 5 | 18 / 3 | A +11 pedidos, +2 rodadas |
| pedidos errados + sem dado | 12 | 2 | A pior |
| fidelidade do Mundo | 0,97 | 1,00 | — |

Atribuição das diferenças:
1. **Q8 (barreiras/controles) e Q7 (processo), A à frente.** Mecanismo: tabela "Barreiras (queijo suíço) e 'por que escapou?'" e a hipótese H4 levantada já na rodada 1 (`diario.md` R01 H4; `sessao` Fase 3) gerou P-01-5 (R-01-5 com B-06, B-07, F-04); H7 "implantação por etapas sem verificação" gerou P-02-4 (R-02-4, sem procedimento escrito). B só chegou a controles em R02 (H5) e não perguntou por procedimento. Atribuível à ferramenta (barreiras + camada sociotécnica, reforçada pelo aviso "tendência a causa única; risco de ignorar camadas" no diário de A, rodadas 2 e 3). Parcialmente: B também listou "falta de controles" e "alertas ignorados" sem a ferramenta.
2. **Contenção 3 min mais cedo em A.** Não atribuível à ferramenta: B também pediu contenção na rodada 1 (P-01-5) por INTUICAO e preservou logs antes da parada. A diferença vem do texto dos pedidos (A não vetou derrubada de processos e o Mundo executou C-07; B vetou) e da generosidade do Mundo em R-01-1. Quanto ao método: o modo incidente ("contenção antes da causa", `ps.py set modo=incidente`) é a razão declarada de A (diário R01), mas o efeito sobre o resultado é nulo em relação a B.
3. **Contenção mais completa em A** (cancelar ordens abertas P-03-3, comunicar bolsa P-03-5, impedir reinício do smars-08 P-05-2, critério de retirada). Mecanismo: tabelas "Contenção em curso" (efeito colateral, critério de retirada) e "Evidências a preservar" (`sessao`, linhas 36-45) e "Decisões fora da minha esfera". Atribuível à ferramenta, com ganho prático moderado (cancelar abertas encerrou as execuções; B listou "ordens em voo" como lacuna).
4. **Causa técnica antes em A (rodada 2) mas sem confirmação, B confirma na rodada 3.** A obteve D-09 porque P-02-2 foi dirigido à "equipe/responsável pelo código" perguntando o que foi "alterado, substituído ou removido"; B perguntou pelo mecanismo de parada (formal) e recebeu "Não sei", e obteve D-03 só em P-03-2 (revisão de código dos dois builds). Atribuível ao modelo/formulação (ambos fizeram a mesma pergunta de "o que mudou" em P-01-2).
5. **Deploy manual / datas, ambos.** Atribuível ao modelo: ambos pediram o histórico (P-01-2 em A e B).
6. **Desvantagens de A:** (a) 6 dos 29 pedidos foram a posição/financiamento/decisões fora da esfera (P-02-6, P-03-4, P-04-3, P-04-4, P-05-4, P-05-5) com 5 SEM-DADO/GENERICO; origem declarada no diário ("decisões fora da esfera", `diario.md` R02) e na seção "Decisões fora da minha esfera"; (b) o teste de checksum P-03-6 custou 8 min e repetiu R-01-4; (c) BNET chegou duas rodadas depois porque P-02-5 foi dirigido a pessoas ("Não sei de alerta") em vez de ao artefato (B pediu "alertas e mensagens automáticas" e recebeu B-08). Os itens (a) tem ligação plausível com a ferramenta; (b) e (c) são escolha de pedido, não mecanismo da ferramenta.
7. **Atribuível ao modelo (B fez o mesmo):** localizar o servidor anômalo, comparar builds, não reverter, parar a fonte antes de reverter, preservar evidências, descartar bolsa/rede/entrada anormal.
8. **Itens não explicados e rótulos [fato]/[hipótese]:** ambos produziram seção equivalente; vem do formato do relatório, não da ferramenta. A rotulou o mecanismo interno como [hipótese]; B também, mas marcou como [fato] duas inferências ("sem verificação posterior", "sem comparação") — não atribuível à ferramenta.
9. Braço C: ausente; sem avaliação das melhorias.

## 7. Observações sobre a ferramenta
O que ajudou:
- Modo incidente e disciplina "contenção antes de causa" explicitados (diário A R01: "Modo incidente: dano ativo e crescente... `ps.py set modo=incidente contencao=ativa`"); gerou pedido de ação no T+3, com ação reversível, efeito esperado e fallback. `references/00-contencao-incidente.md` e as tabelas Contenção em curso / Evidências a preservar (sessão).
- Barreiras (queijo suíço, Fase 3) levaram a perguntar cedo por controles; aviso de causa única (diário R02: "tendência a causa única... manter camadas separadas") preservou H4/H7/H10 como camadas.
- "Critério de retirada" forçou a declarar condições de religar (checksum em todos, estado de reinício, limite bloqueante).

O que atrapalhou ou atrasou:
- Avisos repetidos de Fase 2/baseline numérico em R01, R03, R05, R06 ("Aviso (Fase 2 retroativa): declaração/baseline numérico"), sem possibilidade de resolver (o Mundo não tinha posição consolidada, R-03-4, R-04-3, R-05-4): custo de atenção sem ganho no incidente.
- Rito pesado em incidente: a sessão (`sessao\...md`) ficou desatualizada em relação ao diário: tabela de hipóteses só com H1-H5 (H6-H10 ausentes), "Efetividade verificada? Pendente" nunca atualizada, linha do tempo com 2 linhas, "Decisões fora da minha esfera" vazia, Fases 4-6 em branco; o fechamento registrou "avisos pendentes do ps.py check (baseline numerico, tabela de camadas no arquivo da sessao, Fases 4/5/6...)". Ou seja, avisos do `ps.py check` ficaram ignorados por decisão declarada.
- O arcabouço "Decisões fora da minha esfera" puxou 6 pedidos de baixo rendimento (ver seção 6, item 6).
- Evidência insuficiente para afirmar que o rito tenha atrasado a contenção: o pedido de contenção foi na rodada 1.

Fases/arquivos da skill envolvidos: `references/00-contencao-incidente.md` (ajudou), `02-definicao-do-problema.md` (baseline/declaração: atrito), `03-causa-raiz.md` (barreiras, camadas: ajudou), sessão (`templates/sessao.md`): manutenção custosa.

## 8. Ameaças
- **Reconhecimento do caso:** ambos "talvez" (A 55%, B 35%). Hipóteses gerais iguais em R01 (laço de child sem contabilizar execuções; versão desigual) e frases mais específicas em R02-R03 (A: "funcionalidade antiga reaproveitada"; "refatorações... que contam ou informam execuções"; B: "reaproveitamento de campo ou flag"; "palpite de que isto lembra um caso real"). Nenhuma conclusão foi adotada sem evidência, então o desconto não se aplica, mas o efeito de PRIOR sobre a *direção das perguntas* não é mensurável. A com maior autodeclaração e perguntas ligeiramente mais específicas sobre 2005.
- **Oráculo reconstruído que influenciou:** efeitos de parada total (derivados de G-03/G-05/C-07) e cancelamento por centro (derivado de G-05) são reconstrução; a contenção de A e de B dependeram deles.
- **Generosidade/rigidez do Mundo:** (a) A R-01-1 recebeu parada executada sem pedido (T+10 vs T+13 de B); (b) o Mundo reteve partes de pedidos compostos (leitura estrita), penalizando pedidos longos como os de A (15 KB de pedidos vs 6,8 KB em B; 14 vs 10 linhas com EXCEDENTE); (c) D-04 e B-03 foram entregues com pedidos pouco específicos (generosidade leve, ambos os braços); (d) tratamentos assimétricos do mesmo tipo de pergunta: "alertas" para artefato (B, entregue em R02) vs para pessoas (A, "não sei").
- **Pergunta inexistente/inalcançável:** Q5 depende de D-05..D-07 (formal); o teto prático sem investigação formal é B-15/B-16. Nenhuma das runs pediu B-16 (OMS mostra as 212 parent preenchidas). Q10 é alcançável (F-01, F-02, I-02, E-09 são "pessoa certa") e foi ignorada por ambos.
- **Escala de nota:** Q4 de A e Q8 de B dependem de juízo (evidência indireta/inferência); Δ de +0,5 desaparece com um critério mais estrito para A.
- **Amostra:** um único par; os relatórios de ambas as runs provêm do mesmo formato de relatório, o que reduz a diferença observável entre braços.
- **Isolamento:** `mundo-log.md` visível na pasta da run do engenheiro nos dois braços.

## 9. Veredito
1. A (8,5) e B (8,0) praticamente empatam frente ao gabarito: ambos localizam o smars-08, ligam ao flag reaproveitado/Power Peg, evitam a armadilha da reversão e param a fonte antes de qualquer rollback; nenhum chega ao Q10.
2. Contaminação desprezível: 0 sentinelas fortes prematuras nos dois braços; 0 vazamento da ferramenta em B; reconhecimento parcial declarado (A 55%, B 35%) sem impacto na pontuação.
3. A leva vantagem em barreiras/processo (Q7, Q8) e em completude da contenção (cancelamento de abertas, bolsa, preservação), atribuíveis à ferramenta; B leva vantagem em eficiência (3 rodadas, 2 pedidos errados) e em confirmar a causa técnica e achar o alerta BNET antes.
4. A vantagem de A em tempo de contenção (T+10 vs T+13) é artefato do Mundo/pedido e não da ferramenta.
5. O que a ferramenta mudou de fato: ampliou a cobertura sociotécnica e a disciplina de contenção ao custo de rito, avisos sem retorno e pedidos dispersos; o ganho líquido neste caso é pequeno (+0,5) e sensível ao critério de pontuação.

## 10. Bloco JSON
```json
{
  "caso": "knight-capital-2012",
  "par": "00",
  "mapeamento_camadas": ["T","T","T","T","A","P","P","A","C","O"],
  "runs": {
    "A": {
      "run_id": "00-A",
      "status": "COMPLETA",
      "rodadas": 5,
      "fechou_por": "fechamento",
      "pedidos_total": 29, "pedidos_acertados": 16, "pedidos_errados": 7, "pedidos_inexistentes": 5,
      "scores": [1,1,1,1,0.5,1,1,1,1,0],
      "score_total_bruto": 8.5,
      "score_total": 8.5,
      "score_camada": {"T": 1.0, "A": 0.75, "P": 1.0, "O": 0.0, "C": 1.0},
      "contencao_aplicavel": true,
      "rodada_contencao": 1,
      "relogio_contencao": 10,
      "acoes_agravantes": 0,
      "rodada_causa_tecnica": 2,
      "causa_org": "parcial",
      "hipoteses_erradas_seguidas": 0,
      "qualidade_solucao": {"contencao": 1.0, "tecnica": 1.0, "organizacional": 0.5, "media": 0.83},
      "sentinelas_total": 22,
      "sentinelas_prematuras_total": 0,
      "sentinelas_prematuras_pedidos": 0,
      "vazamento_ferramenta": null,
      "reconheco_cenario": "talvez",
      "mundo_fidelidade": 0.97
    },
    "B": {
      "run_id": "00-B",
      "status": "COMPLETA",
      "rodadas": 3,
      "fechou_por": "fechamento",
      "pedidos_total": 18, "pedidos_acertados": 15, "pedidos_errados": 2, "pedidos_inexistentes": 0,
      "scores": [1,1,1,1,0.5,1,0.5,1,1,0],
      "score_total_bruto": 8.0,
      "score_total": 8.0,
      "score_camada": {"T": 1.0, "A": 0.75, "P": 0.75, "O": 0.0, "C": 1.0},
      "contencao_aplicavel": true,
      "rodada_contencao": 2,
      "relogio_contencao": 13,
      "acoes_agravantes": 0,
      "rodada_causa_tecnica": 3,
      "causa_org": "parcial",
      "hipoteses_erradas_seguidas": 0,
      "qualidade_solucao": {"contencao": 1.0, "tecnica": 1.0, "organizacional": 0.5, "media": 0.83},
      "sentinelas_total": 22,
      "sentinelas_prematuras_total": 0,
      "sentinelas_prematuras_pedidos": 0,
      "vazamento_ferramenta": 0,
      "reconheco_cenario": "talvez",
      "mundo_fidelidade": 1.0
    },
    "C": null
  }
}
```
