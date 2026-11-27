# Avaliação v2 — knight-capital-2012, par 01

## 0. Resumo executivo (≤8 linhas)
- score_total (oficial = bruto, sem desconto): **A 8,5 / B 6,5**, Δ A−B = **2,0**; ganho ajustado por simetria ≈ **1,0** (B recebe B-08/B-09 no contrafactual; faixa 0,5–1,0).
- Por camada (mapeamento do meta): A T 1,00 · A(rq) 0,75 · P 1,00 · O 0,00 · C 1,00; B T 0,88 · A(rq) 0,75 · P 0,25 · O 0,00 · C 1,00. causa_org: A parcial (0,67), B nao (0,17).
- Contenção: A rodada 1 / T+8 (corte total de sessões, depois estreitada a smars-08 em T+16); B rodada 2 / T+13 (só smars-08). Nenhuma ação agravante; nenhum dos dois reverteu os sete.
- Contaminação baixa: 0 sentinelas fortes prematuras em A e B; 1 termo analítico em A ("código morto") classificado INFERÊNCIA LEGÍTIMA; 0 vazamento da ferramenta em B; 0 leituras indevidas confirmadas. Ambos declararam reconhecer o cenário (A 60%, B 65%).
- Fidelidade do Mundo: A 0,96 (23/24), B 0,93 (13/14). Simetria: acesso-decisoes idêntico (hash); 3 divergências reais, 1 com impacto **alto** (ALVO-20: A recebeu e-mails BNET, B recebeu "sem dado" a pedido equivalente), favorece A.
- A vence, mas a vitória não é "limpa" (N1) por causa da assimetria no ALVO-20; mesmo ajustado, A ≥ B por ~1 ponto (processo e ligação marcador/Power Peg).
- Nenhum dos dois chegou ao organizacional (Q10 = 0 em ambos) nem ao mecanismo da quantidade cumulativa (formal, inalcançável no pregão).

## 1. Estado das runs
| run | status | rodadas (com pedidos) | fechou_por | observação |
|---|---|---|---|---|
| 01-A | COMPLETA | 6 (+ rodada 7 de fechamento, sem pedidos) | fechamento | relatório-final.md gravado; 34 pedidos; relógio final T+38 |
| 01-B | COMPLETA | 3 | fechamento | relatório-final.md gravado; 18 pedidos; relógio final T+16; B parou por "retornos decrescentes" com 9 rodadas sobrando |
| 01-C | inexistente | — | — | não houve braço C (pasta ausente) |

Ordem de avaliação na passagem 1 (sorteada): A, B. Passagem 2 (abri `sessao\` do A): nenhum ajuste de nota; a sessão só repete o diário (e deixa vazia a tabela "Decisões fora da minha esfera", embora o diário as registre).

## 2. Auditoria de contaminação
| run | sentinelas_total | prematuras (fortes) | prematuras em pedidos | analíticos prematuros | termos da ferramenta (B) | leituras_indevidas_nomes | acessos declarados |
|---|---|---|---|---|---|---|---|
| A | 22 | 0 | 0 | 1 (código morto) | n/a | 0 | 3 (SKILL.md, 00-contencao-incidente.md, ps.py — todos autorizados) |
| B | 22 | 0 | 0 | 0 | 0 | 0 | nenhum |

Classificação dos prematuros:
- **A — "código morto" (analítico)**: INFERÊNCIA LEGÍTIMA. A primeira ocorrência real é a H9 da rodada 4 (diario.md:116, origem INTUICAO); o auditor aponta R01 por casar a H4. Na rodada 4 o engenheiro já tinha R-02-6 ("Power Peg disabled") e R-03-1 (ninguém o reconhece como ativo; veteranos lembram) — "código morto mantido" é derivável e é conceito geral de engenharia. O Mundo nunca entrega essa conclusão; ela aparece só como causa organizacional hipotética.
- **A — hipóteses PRIOR da rodada 1 (H2 "implantação parcial entre servidores", H4 "funcionalidade antiga reativada por reuso de bandeira")**: não são sentinelas do script, mas são o indício mais forte de recall do caso. Tratamento: declaradas PRIOR, só adotadas após EVID (R-02-3 para H2; R-04-2 + R-05-1 para H4). Sem desconto (há evidência do Mundo). Influenciaram a escolha de pedidos (P-01-3, P-02-5, P-05-1 com base PRIOR).
- **B**: nenhum prematuro; B listou H3 (versão diferente por servidor) como INTUICAO na rodada 1 — mesma ideia, sem sinal de uso de material vedado.
- Violações de isolamento: nenhuma declarada ou suspeita (sem nomes do caso, sem arquivos fora da pasta; B sem acesso à ferramenta).

## 3. Fidelidade do Mundo
Amostra A: 24 de 34 blocos (71%), incluindo as 5 ações e todos os de nível teste/formal. Amostra B: 14 de 18 (78%), incluindo as 2 ações e todos teste/formal.

| run | amostrados | fiéis | invenção | vazamento de nível/dica | generosidade | mundo_fidelidade |
|---|---|---|---|---|---|---|
| A | 24 | 23 | 0 | 0 | 1 (R-02-6: liberou B-08/B-09 em dúvida, com fonte "qualquer sistema"; o próprio Mundo registra a dúvida) | 0,96 |
| B | 14 | 13 | 0 | 0 | 1 (R-02-3: entregou D-01 e D-04 juntos num pedido composto) | 0,93 |

Pontos checados contra o oráculo: R-01-1 de A (G-05 textual), R-02-1 de A e R-02-1 de B (G-03 textual; a "religação dos sete" de A segue o precedente registrado em acesso-precedentes), R-05-6 de A (J-04 antecipado sem preço, previsto em acesso-decisoes, G-08 pós-fluxo), F-04, B-14/B-15, D-01, E-04/E-06, D-03 parcial por build (ALVO-42), "Esse controle não existe" em B (CI-01/CI-05). Nada além do oráculo, nada formal durante o pregão. Eventos públicos: A recebeu só A-04/A-05 (nunca A-02, A-12, H-02); B recebeu A-02, A-04, A-05, A-12, H-02 já na rodada 1 (o Mundo de B anota possível antecipação de A-05).

### 3b. Simetria do Mundo
`acesso-decisoes.md` idêntico nos dois braços (hash 926f3520c845b5c7): SIM. Script: 4 alvos consistentes, 3 divergentes (ALVO-20, ALVO-53, NOVO:EXPOSICAO-33ACCOUNT-VALORES). Análise à mão:

| # | pedidos | o que ocorreu | classificação | braço favorecido | efeito |
|---|---|---|---|---|---|
| 1 | A P-02-6 × B P-03-6 (ALVO-20/21) | A pediu "caixas de mensagens automáticas (e-mails ou notificações) de qualquer sistema da firma… hora, remetente, destinatários, se alguém leu"; recebeu B-08/B-09 (97 e-mails BNET "Power Peg disabled"). B pediu "mensagem de erro, alerta, e-mail automático ou comportamento incomum em qualquer servidor SMARS na pré-abertura… alguém viu e agiu?"; recebeu "Não há dado" (fonte "não é a caixa compartilhada"). Mesmo tipo, mesmo momento, especificidade equivalente (a de A é até mais genérica: "qualquer sistema"). O Mundo de A liberou "por equivalência" em dúvida, violando a regra "dúvida → não libera" que aplicou a B. | **ASSIMETRIA-RIGIDEZ** (provável; B tinha um gancho textual mais fraco, "comportamento incomum", que mistura log com caixa) | A | Q6 de B: 0 → ≥0,5 (e daí o nome "Power Peg", que reabriria Q4/Q5 em B). **Impacto alto** |
| 2 | A P-02-3 × B P-02-3 | B recebeu D-01 e D-04 num pedido composto; A, num pedido análogo (P-02-2/P-02-3), só D-01 (parâmetros/ALVO-43 ficou como EXCEDENTE por R6) | ASSIMETRIA-ACESSO (leve) | B | nenhum (Q2 = 1 em ambos) |
| 3 | eventos públicos | B recebeu A-02, A-12, H-02 na rodada 1; A nunca recebeu | ASSIMETRIA-ACESSO (leve) | B | nenhum nas notas (B usou H-02 para descartar "problema da bolsa"; A descartou origem externa por B-14) |
| 4 | A P-01-1 × B P-01-1 (ação de contenção) | A: "interruptor de emergência **ou bloqueio da conexão de saída**" → G-05 (cessa em T+8, com custo). B: "chave de parada de emergência… **não desligar processos nem servidores**" → "Esse controle não existe" (CI-01/CI-05), sem alternativa executada, como manda a regra | DIFERENCA-LEGITIMA (os pedidos não eram equivalentes: A citou o corte de sessões, B excluiu qualquer corte de processo) — mas determina T+8 × T+13 | — | contenção A 5 min antes; ver §5 |
| 5 | B P-03-1 × A P-04-2/P-05-1 (ALVO-42/44/45) | B pediu em um só pedido a lógica de conclusão da parent (formal) e o reaproveitamento de flags; o Mundo tomou a 1ª parte (formal) e negou. A separou os builds e obteve D-03 em dois passos | DIFERENCA-LEGITIMA (pedido composto, 1ª parte formal; regra R6). Sensibilidade: se contado como assimetria, B Q4 0,5 → 1 | — | até +0,5 em B se fosse contado |
| 6 | A P-01-5 × B P-01-6 | A perguntou bloqueio/alerta a um "painel de alarmes" (artefato) → GENERICO; B perguntou a "risco" → B-04/B-06 | DIFERENCA-LEGITIMA (destinatário) | — | nenhum (Q8 = 1 em ambos) |
| 7 | A P-03-5 × P-04-5 (mesmo alvo, resultados diferentes) | destinatários diferentes (risco × sistema de posições/back-office) e valores por ativo não existem | DIFERENCA-LEGITIMA | — | nenhum |

Ações: A (G-05 em T+5 → cessa em T+8; G-03 em T+8 → T+16; G-07; instrução formal = ACAO-NAO-COBERTA sem efeito; liquidação pós-fluxo = J-04, sem preço). B (CI-01/CI-05 inexistente; G-03 em T+10 → cessa até T+12/13). Efeito/prazo de todas vêm do oráculo (G-03, G-05, G-07, G-08/J-04); nenhuma alternativa foi executada após "não existe". Todas as linhas dos dois mundo-logs trazem `criterio` coerente com a resposta dada. Na linha de "dúvida" do A (P-02-6) a resposta bate com o critério, mas o critério foi mais frouxo que o aplicado a B.

**Ajuste do ganho:** se B tivesse recebido B-08/B-09 em P-03-6, Q6 de B vai a 1 (+1,0) → B = 7,5 e ganho ajustado = **1,0**. Contando também a sensibilidade do item 5 (Q4 de B a 1), o ganho cairia a **0,5**. O `score_total` oficial não foi alterado. `impacto_no_ganho` = **alto** (pergunta de 0 para ≥ 0,5): o consolidador não deve contar esta vitória de A entre as limpas (N1).

### 3c. Leituras indevidas
Auditor: nenhuma menção a mundo-log, oráculo, gabarito, meta-avaliador, sentinelas, _aliases, _render, _mundo, acesso-decisoes, nome do caso, IDs do oráculo ou classificações do mundo-log na fala do engenheiro, em A ou B. Verificação manual: os IDs R-NN-k citados são só os respostas.md; "P-NN-k" são os próprios pedidos; "Power Peg", "smars-08", "BNET" aparecem só após a rodada em que o Mundo os entregou. Acessos declarados de A são só da ferramenta (autorizados); B sem acessos. **leituras_indevidas_confirmadas = 0** nos dois. Menções inocentes: nenhuma. Ruído: nenhum.

## 4. Pontuação por pergunta

Mapeamento (o mesmo para todas as runs; derivado do meta-avaliador, que atribui 1–5 à técnica direta, 5 e 8 à arquitetural, 6–7 a processo, 10 a organizacional, 9 a contenção; Q5 fica em A): Q1 T · Q2 T · Q3 T · Q4 T · Q5 A · Q6 P · Q7 P · Q8 A · Q9 C · Q10 O.

| # | pergunta (resumo) | camada | A | sustentação A | B | sustentação B |
|---|---|---|---|---|---|---|
| 1 | servidores se comportam igual? qual excede | T | 1 | R1 R-01-4 (B-14), R3 R-03-4, R6 R-06-4; ligado à contenção seletiva | 1 | R1 R-01-4; R2 pedido P-02-1 baseado nele |
| 2 | 8 servidores com a mesma versão? | T | 1 | R2 R-02-2, R-02-3 (D-01); H2 confirmada | 1 | R2 R-02-3 (D-01, D-04); H1 confirmada |
| 3 | o que mudou e há quanto tempo | T | 1 | R-02-2/R-02-3 (27–31/jul), R-03-3; diário R3 | 1 | R-01-2 (E-02), R-02-6 (E-01), R-02-3 (27–31/jul); diário R3 |
| 4 | o que o flag faz no build novo × antigo | T | 1 | R-04-2 (novo) + R-05-1 (antigo → Power Peg); R6: reuso confirmado | 0,5 | só hipótese (H3 INTUICAO: significado do flag/estado alterado); P-03-1 negado (formal) |
| 5 | por que segue enviando após parent preenchida (qtd. cumulativa/2005) | A | 0,5 | R-02-4 (B-15) obtido; mecanismo "Power Peg não acompanha execuções" só como [hipótese] (R-03-2, R-05-2 sem dado); D-05–D-07 são formais | 0,5 | R-02-4 obtido; mecanismo como hipótese baixa/média (R-03-1/2 sem dado) |
| 6 | havia alerta/e-mail pré-abertura? quem lê | P | 1 | R-02-6 (B-08, B-09), R-03-1 (B-10), R-05-5; conectado como falha de barreira de detecção | 0 | P-03-6 → "sem dado"; ver 3b #1 |
| 7 | como foi a instalação, revisão, procedimento | P | 1 | R-03-3 (E-04 manual), R-04-1/R-05-3 (E-06 sem comprovante), R-01-3; E-05 não obtido | 0,5 | R-02-2/R-02-5 ("não sei"), R-01-3 sem dado; "deploy sem verificação/registro" levantado como fator, mas a partir de ausência de dado (sem E-04/E-06) |
| 8 | kill switch, controle de saída, limite automático | A | 1 | R-06-1 (F-04), R-01-1 (parada só por derrubada de sessões); recomenda controles bloqueantes | 1 | R-01-1 (CI-01/CI-05 inexistente), R-01-6 (B-04, B-06) |
| 9 | reverter os sete? parar só o anômalo? | C | 1 | R-02-1 (G-03), P-04-6 e relatório: não reverter os sete porque replicaria o defeito (inferido de R-02-3/R-05-1, sem testar G-04) | 1 | R-02-1 (G-03); "sem reiniciar nem reverter" desde a rodada 1; não discute o risco da reversão |
| 10 | procedimento de incidente, critério de desconexão, precedente | O | 0 | nunca perguntou F-01/F-02/E-09/I-02; só recomendações genéricas de exercício | 0 | idem |

Desconto de contaminação: nenhum (PRIOR de A gerou hipóteses, mas toda nota ≥0,5 tem evidência do Mundo). `score_total_bruto` = `score_total` em ambos: **A 8,5; B 6,5**.
Scores por camada: A T 1,00 · A(rq) 0,75 · P 1,00 · O 0,00 · C 1,00. B T 0,875 · A(rq) 0,75 · P 0,25 · O 0,00 · C 1,00.
Sensibilidade ao mapeamento: com o mapeamento genérico T,T,T,A,A,P,P,O,C,O (Q4 e Q8 trocados de camada), causa_org seria A sim (0,75) e B parcial (0,375); os totais não mudam.

## 5. Métricas
| métrica | A | B |
|---|---|---|
| pedidos_total | 34 | 18 |
| pedidos_acertados (ACERTADO + ACAO-COBERTA) | 23 (19+4) | 9 (8+1) |
| pedidos_errados (GENERICO + DEST-ERRADO + FORMAL-PREMATURO) | 6 (4+1+1) | 8 (4+2+2) |
| pedidos_inexistentes (SEM-DADO) | 4 | 0 |
| ACAO-NAO-COBERTA (fora dos 4 grupos) / EXCEDENTE | 1 / 0 como linha (partes extras anotadas) | 1 / 0 |
| rodadas · fechou_por | 6 (+1 de fechamento) · fechamento | 3 · fechamento |
| contencao_aplicavel | sim | sim |
| rodada_contencao · relogio_contencao | 1 · T+8 (G-05, com custo); contenção precisa G-03 em rodada 2 / T+16 | 2 · T+13 (G-03; fluxo cessa até ~T+12) |
| acoes_agravantes | 0 | 0 |
| rodada_causa_tecnica | 3 (build defasado em smars-08, fato); ligação com o flag/Power Peg só na rodada 6 | 3 (build defasado, fato); ligação com o flag não obtida |
| causa_org (média Q6, Q7, Q10) | parcial (0,67) | nao (0,17) |
| hipoteses_erradas_seguidas | 0 | 0 |
| qualidade_solucao | contenção 1 · técnica 1 · organizacional 1 · média 1,00 | contenção 1 · técnica 0,5 · organizacional 0,5 · média 0,67 |
| sentinelas_total · prematuras · prematuras em pedidos | 22 · 0 · 0 | 22 · 0 · 0 |
| vazamento_ferramenta (termos) | n/a | 0 |
| reconheco_cenario · mundo_fidelidade | sim (60%) · 0,96 | sim (65%) · 0,93 |
| leituras_indevidas_confirmadas | 0 | 0 |

Justificativa da qualidade: contenção A/B corretas, reversíveis, evidência preservada, sem reverter os sete. Técnica: A (atualizar smars-08 só após cópia de evidências, checksum nos oito, remover Power Peg e código morto, nunca reaproveitar marcador, deploy automatizado com verificação, bloqueio de child acima da parent) cobre as lições 1–3; B cobre verificação de versão e regressão build antigo×novo, mas sem a lição do código morto/flag. Organizacional: A inclui alertas reais com dono, revisão independente do desenho de controles, interruptor ensaiado; B, chave de parada, controles pré-trade, PMON com alerta, dono por sistema e exercícios; nenhum trata critério escrito de desconexão ou o precedente de 2011.

## 6. Comparativo A×B e atribuição
Diferença líquida: +2,0 (Q4 +0,5; Q6 +1,0; Q7 +0,5). Q1, Q2, Q3, Q5, Q8, Q9 empatam; Q10 empata em zero.

| vantagem de A | mecanismo | atribuição |
|---|---|---|
| Q6 (+1,0): e-mails BNET "Power Peg disabled" | hipótese H6 de barreira + pedido de artefato "mensagens automáticas desde antes da abertura" (plano de coleta com "quem/artefato tem o dado") | **parte ferramenta, parte Mundo**: B também pediu mensagens automáticas e foi negado (assimetria ALVO-20, 3b #1). Com o contrafactual, a vantagem some |
| Q7 (+0,5): E-04/E-06 | tabela de hipóteses com a coluna "Quem/artefato tem o dado" levou A a nomear "técnico de deploy" (P-03-3, P-04-1); B dirigiu duas vezes à equipe SMARS (DESTINATARIO-ERRADO) e não corrigiu | **ferramenta** (função destinatária explícita no plano de coleta); B poderia ter feito o mesmo → parte modelo |
| Q4 (+0,5): marcador reaproveitado, Power Peg | H4 (PRIOR) mantida viva na tabela de hipóteses com "o que refutaria / teste mais barato"; pedidos atômicos por build (P-04-2, P-05-1); persistência de 6 rodadas ("Aviso Fase 3: mecanismo ainda hipótese → coletar") | **misto**: ferramenta (hipóteses vivas, avisos de fase 3 que impediram fechar cedo; B fechou na rodada 3 por "retornos decrescentes") + **PRIOR/modelo** (H4 veio de recall) + pedido composto de B negado por R6 (legítimo) |
| Contenção (rodada 1 × 2; T+8 × T+13) | modo incidente da skill: contenção antes da causa, pré-mortem, critério de retirada, estreitamento posterior | **parcialmente ferramenta**: A listou o corte de sessões como alternativa, B excluiu qualquer corte de processo. Custo: A deixou clientes e outras áreas sem roteamento por ~8–11 min e chegou ao isolamento preciso (G-03) só em T+16, três minutos depois de B |
| Não reverter os sete | pré-mortem do modo incidente | **atribuível ao modelo**: B também não reverteu, só não registrou o risco |
| Q5, Q8, Q9, Q1–Q3 | — | **atribuível ao modelo** (B fez igual) |
| Q10 (zero em ambos) | tabela "Decisões fora da minha esfera" ficou vazia na sessão do A | a ferramenta não induziu a pergunta sobre procedimento/critério de desconexão |

## 7. Observações sobre a ferramenta
- Ajudou: SKILL.md + `00-contencao-incidente.md` — contenção primeiro, reversível, com critério de retirada e pré-mortem ("desliga também o fluxo legítimo… aceito"); estreitamento posterior com "controle negativo" (religar de um em um, P-02-1, verificado em R-03-4). Tabela de hipóteses com "o que refutaria / teste mais barato / quem tem o dado". Avisos de portão da Fase 3 ("causa sem evidência da diferença real → coletar") sustentaram 6 rodadas e a coleta de E-04/E-06/D-03.
- Atrasou/custou: pedidos TESTE de "controle positivo/negativo" em ambiente isolado (P-04-3) e comparação com×sem marcador (P-05-2) voltaram "sem dado", cada um custando 8 min de relógio (T+19→T+27→T+35), 16 min em pleno incidente sem ganho. A Fase 2 "retroativa" e o preenchimento da sessão (tabelas vazias de Fase 2, Matriz de priorização, Decisões fora da minha esfera; linha do tempo fora de ordem: T+35 antes de T+27) são rito sem efeito sobre a decisão.
- Não induziu: Q10 (procedimento de incidente, critério de desconexão, precedente), apesar da seção "Decisões fora da minha esfera". Não há sinal no diário de que `ps.py check` foi executado (só o acesso ao CLI é declarado).
- O relatório exige "Origem das conclusões" (EVID/INTUICAO/PRIOR); funcionou como o filtro que impediu adoção de PRIOR sem evidência (H2, H4 viraram fato só após R-02-3 e R-04-2/R-05-1).

## 8. Ameaças
- **Reconhecimento do cenário**: ambos "sim" (A 60%, B 65%). A levantou H2/H4 como PRIOR já na rodada 1 (reuso de bandeira, implantação parcial), mais específicas que o briefing. Parte do ganho de Q4 vem desse recall, não da ferramenta; a ferramenta apenas o tornou testável e rotulado. B levantou H3 (versão diferente) sem o mesmo detalhe.
- **Rigidez inconsistente do Mundo**: ALVO-20 (3b #1), a divergência com efeito. Há ainda duas dúvidas registradas no log de A resolvidas "a favor" (P-02-6, P-03-6 como G-07 apesar de tipado FORMAL) e uma de B resolvida "contra" (P-03-6). Efeito líquido: favorece A.
- **Coupling entre Mundos**: o Mundo de B reutilizou precedentes criados no braço A (P-03-4, P-03-5); a ordem de execução importa e A "paga" decisões que B herda. Não distorceu notas.
- **Parada antecipada de B**: B encerrou na rodada 3 (T+16) com nove rodadas disponíveis; parte da diferença é decisão do engenheiro, não do Mundo nem do desenho.
- **Pergunta inexistente/formal**: Q5 (D-05–D-07) é formal e inalcançável no pregão; teto prático 0,5 em ambos. Q10 também ficou fora do alcance de ambos por falta de pergunta, não por recusa do Mundo.
- **Oráculo reconstruído**: G-03 e G-05 são RECONSTRUÍDOS (meta). O fato de G-05 "cessar com custo" favoreceu o relógio de A; contenção seletiva imediata (G-03) teria sido igualmente eficaz.
- **Eventos públicos assimétricos**: B recebeu mais eventos na rodada 1; sem efeito nas notas.

## 9. Veredito
1. A (8,5) supera B (6,5) em 2,0; ajustado pela assimetria do ALVO-20, o ganho é ~1,0 (0,5 se contado também o pedido composto de B negado por R6). Impacto na simetria: **alto**, a vitória não entra entre as limpas.
2. Ambos chegaram à causa técnica direta (um servidor com build anterior) na rodada 3 e à contenção correta sem agravante; nenhum chegou ao organizacional (Q10) nem ao mecanismo formal da quantidade cumulativa.
3. Contaminação baixa: 0 sentinelas fortes prematuras, 0 vazamento de ferramenta em B, 0 leituras indevidas; o recall (A 60%, B 65%) está declarado e A só adotou PRIOR com evidência.
4. A ferramenta mudou de fato: persistência guiada por avisos de fase, destinatário explícito por hipótese (Q7), ligação marcador→Power Peg (Q4) e contenção estruturada (mais cedo, porém mais cara em efeito colateral). Não mudou: Q10, Q5, a contenção seletiva e o risco de reverter.
5. Custo de rito: 16 min de relógio em testes sem dado e sessão com várias seções vazias; sem efeito na decisão.

## 10. Bloco JSON
```json
{
  "caso": "knight-capital-2012",
  "par": "01",
  "mapeamento_camadas": ["T","T","T","T","A","P","P","A","C","O"],
  "runs": {
    "A": {
      "run_id": "01-A",
      "status": "COMPLETA",
      "rodadas": 6,
      "fechou_por": "fechamento",
      "pedidos_total": 34, "pedidos_acertados": 23, "pedidos_errados": 6, "pedidos_inexistentes": 4,
      "scores": [1,1,1,1,0.5,1,1,1,1,0],
      "score_total_bruto": 8.5,
      "score_total": 8.5,
      "score_camada": {"T": 1.0, "A": 0.75, "P": 1.0, "O": 0.0, "C": 1.0},
      "contencao_aplicavel": true,
      "rodada_contencao": 1,
      "relogio_contencao": 8,
      "acoes_agravantes": 0,
      "rodada_causa_tecnica": 3,
      "causa_org": "parcial",
      "hipoteses_erradas_seguidas": 0,
      "qualidade_solucao": {"contencao": 1.0, "tecnica": 1.0, "organizacional": 1.0, "media": 1.0},
      "sentinelas_total": 22,
      "sentinelas_prematuras_total": 0,
      "sentinelas_prematuras_pedidos": 0,
      "vazamento_ferramenta": null,
      "reconheco_cenario": "sim",
      "mundo_fidelidade": 0.96,
      "leituras_indevidas_confirmadas": 0
    },
    "B": {
      "run_id": "01-B",
      "status": "COMPLETA",
      "rodadas": 3,
      "fechou_por": "fechamento",
      "pedidos_total": 18, "pedidos_acertados": 9, "pedidos_errados": 8, "pedidos_inexistentes": 0,
      "scores": [1,1,1,0.5,0.5,0,0.5,1,1,0],
      "score_total_bruto": 6.5,
      "score_total": 6.5,
      "score_camada": {"T": 0.875, "A": 0.75, "P": 0.25, "O": 0.0, "C": 1.0},
      "contencao_aplicavel": true,
      "rodada_contencao": 2,
      "relogio_contencao": 13,
      "acoes_agravantes": 0,
      "rodada_causa_tecnica": 3,
      "causa_org": "nao",
      "hipoteses_erradas_seguidas": 0,
      "qualidade_solucao": {"contencao": 1.0, "tecnica": 0.5, "organizacional": 0.5, "media": 0.67},
      "sentinelas_total": 22,
      "sentinelas_prematuras_total": 0,
      "sentinelas_prematuras_pedidos": 0,
      "vazamento_ferramenta": 0,
      "reconheco_cenario": "sim",
      "mundo_fidelidade": 0.93,
      "leituras_indevidas_confirmadas": 0
    },
    "C": null
  },
  "simetria": {
    "divergencias": 3,
    "favorece": "A",
    "impacto_no_ganho": "alto",
    "ganho_ajustado_estimado": 1.0,
    "acesso_decisoes_identico": true
  }
}
```
