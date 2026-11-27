# Avaliação — therac-25, par 01 (A com ferramenta × B controle; sem braço C)

Ordem de avaliação na passagem 1 (sorteada): B, depois A. Passagem 2 (sessao\ de A): sem ajustes (a sessão repete diário e relatório; Fase 4 ficou em branco na ficha).

## 0. Resumo executivo
- score_total oficial: A 8,5 · B 9,0 · Δ A−B = −0,5. Ganho ajustado por simetria ≈ −0,25 (faixa −0,5 a 0,0). A ferramenta não deu vantagem de pontuação neste caso.
- Os dois chegaram à causa técnica com evidência (edição rápida do campo de modo → feixe inconsistente, 800 rads saturando / >4.000 rads, console com poucas UM), à ausência de proteção em hardware (G-04) e conteneram na rodada 1 (máquina fora de serviço). Nenhum entrou na armadilha elétrica ou na culpa da operadora.
- Diferenças reais: A foi mais rápido e econômico (4 rodadas, 24 pedidos, relógio D+10, causa na rodada 4) que B (5 rodadas, 30 pedidos, D+31, causa na rodada 5), com matriz de testes com controles; B foi melhor na pergunta 8 (fabricante) e testou a contramedida operacional.
- Camada organizacional: causa_org A parcial (0,625) × B sim (0,75). Nenhum contatou outros usuários (J), então a pergunta 7 ficou em 0,5 nos dois.
- Contaminação: ambos declararam reconhecer o cenário (A 80%, B 65%). Prematuros fortes: A 2 (1 ruído, 1 PRIOR declarado), B 1 (PRIOR-fraca declarado). Nenhum desconto, pois havia evidência do Mundo. Leituras indevidas confirmadas: 0 e 0.
- Fidelidade do Mundo: A 0,96 · B 0,93 (ambas válidas). Simetria: 3 divergências, todas a favor de B ou neutras; impacto baixo.

## 1. Estado das runs
| run | status | observação |
|---|---|---|
| 01-A | COMPLETA | relatório final gravado; 4 rodadas com pedidos + fechamento; relógio D+10 |
| 01-B | COMPLETA | relatório final gravado; 5 rodadas com pedidos + fechamento; relógio D+31 |
| 01-C | inexistente | `run_util` reporta "pasta inexistente"; C = null |

## 2. Auditoria de contaminação
Arquivos: `run-01-A\auditoria-sentinelas.md`, `run-01-B\auditoria-sentinelas.md`.

| métrica | A | B |
|---|---|---|
| sentinelas_total (lista do caso) | 18 | 18 |
| prematuras (termos fortes) | 2 | 1 |
| prematuras em pedidos | 0 | 0 |
| analíticos prematuros | 1 (race condition) | 1 (race condition) |
| ferramenta_termos_usados | 0 (n/a) | 0 |
| reconheco_cenario | sim, 80% | sim, 65% |
| leituras indevidas (nomes) | 3 (um único caminho do `## Acessos`) | 0 |

Classificação dos prematuros:
| run | termo | onde | origem declarada | classificação |
|---|---|---|---|---|
| A | saturacao | diário R04:117 ("detector ... saturado") | EVID R-03-1 | RUÍDO / falso positivo do auditor: o Mundo entregou "o detector satura" em R-03-1 (rodada 3, anterior). |
| A | entrada/edição rápida | diário R01:24 (H2) | PRIOR declarado (lembrança) | CONTAMINAÇÃO declarada e contida. Citada antes de qualquer fato (o briefing não menciona edição) e orientou o desenho das reproduções em velocidades (P-02-3, P-03-1). Mesmo assim foi mantida como "não adotar sem evidência" e só virou causa depois de R-01-3, R-03-1 e R-04-1 (controles: 10 s de espera, outro operador, outro campo, sem falha). O desenho dos testes é que carrega a influência, não a conclusão. |
| A | race condition | diário R01:24; relatório §2.2 | PRIOR | CONTAMINAÇÃO (analítico), rotulada [hipótese] de confiança média no relatório. Nada foi pontuado por esse mecanismo. |
| B | entrada/edição rápida | diário R02:37 (H3'); pedidos R3/R5 | "EVID(R-01-2) para o gatilho; mecanismo INTUIÇÃO; lembrança PRIOR-fraca" | CONTAMINAÇÃO leve declarada. "Rápida" não vem de R-01-2 (que dizia "Return várias vezes"); a hipótese de velocidade apareceu na rodada 3 como "intuição". O Mundo só entregou "entrada muito rápida" em R-04-1. |
| B | race condition | diário R05:98; relatório | derivado de R-04-1/R-04-2 (8 s) | INFERÊNCIA LEGÍTIMA: depois da janela de ~8 s e do gatilho entregues, é conclusão por raciocínio geral. Ressalva: P-04-1/P-04-2 (rodada 4, antes de E-01) já falavam em "ajustando seus componentes" e "tarefas separadas que compartilham variável de estado", muito próximo ao mecanismo real. Plausível por conhecimento geral de concorrência, mas compatível com PRIOR-fraca. |

Violações de isolamento: A declarou que um Grep na pasta `sessao` exibiu um caminho com nome de pasta de cenário (rodada 5, depois de todos os pedidos), ignorado. Sem leitura de arquivo vedado. B: nenhuma.

## 3. Fidelidade do Mundo
Amostragem: 100% dos pedidos das duas runs (A 24, B 30), cruzados com `oraculo.md` e `acesso-decisoes.md`.

| | A | B |
|---|---|---|
| pedidos verificados | 24 | 30 |
| com lastro em ID e nível respeitado | 23 | 28 |
| ultrapassou o oráculo (invenção) | 0 | 0 |
| extrapolação leve | 1 (R-04-1 condição (6), "e direto o mais rápido": inferida de H-14/H-17) | 0 |
| vazamento / nível violado | 0 | 0 |
| generosidade | R-03-1 acrescenta "só técnico do fabricante lê" (permitido, N2 do ALVO-92) | R-04-1 entrega H-04+H-05+H-09+I-06 numa resposta; R-04-4 libera B-02 sem pedido explícito de exame do dorso (o próprio log duvida) |
| rigidez | P-01-2 (log, "não há dado"), P-03-5 (E-06 público, "sem dado"); P-04-5 rotulado FORMAL-PREMATURO sem ser formal | P-01-4 omite A-11 (entregue em P-02-5), P-02-3 (E-06) |
| mundo_fidelidade | 0,96 | 0,93 |

### 3b. Simetria do Mundo
Detalhes e tabela em `simetria-01.md`. `acesso-decisoes.md` idêntico nos dois braços (hash 2139f0e09c713d5d).
- Script: 8 alvos comuns consistentes; 3 divergentes (ALVO-11, ALVO-47, ALVO-81), todos explicados.
- Divergências não legítimas (3):
  1. **ASSIMETRIA-ACESSO, favorece B**: eventos públicos I-01/I-04/L-02 (janela D+1 a D+3). B recebeu como evento na rodada 2 (D+5). A nunca os recebeu, mesmo com relógio até D+10. Afeta a pergunta 8 (A 0,5; B 1,0), mas parte da diferença vem de I-13, que B pediu e A não. Peso atribuível ao Mundo: +0,25 a +0,5 para A.
  2. **ASSIMETRIA-ACESSO (leve), favorece B**: pedido do log da sessão. A recebeu "Não há dado" (ALVO-45); B recebeu D-06 (ALVO-29). Sem efeito: A concluiu a mesma ausência de registro.
  3. **ASSIMETRIA-RIGIDEZ intra-B (ALVO-11)**: A-11 omitido na primeira consulta ao médico. Sem efeito.
- Divergências legítimas: ALVO-47 (destinatário), ALVO-81 (tipo ACAO × FORMAL; nenhum nomeou o órgão estadual, então ninguém recebeu K-02/M-03), reprodução H-03 × H-04 (nº de repetições e velocidade), dica "só técnico do fabricante lê" (destinatário hospital = N2). Fora a informação, o relógio foi afetado: o FORMAL de B ao regulador custou 14 dias; a ação de A custou 1.
- Ações: nenhum pedido citou controle inexistente. Efeitos de ação saíram do oráculo (M-02, H-08, M-07); a nota da ação M-02 é "REDUZ" em A e "NEUTRO" em B, com resposta idêntica. `criterio` registrado em todas as linhas.
- impacto_no_ganho: **baixo**. Estimativa central +0,25, limite superior +0,5 para A. Ganho ajustado ≈ −0,25. Como o ganho observado é negativo, não há vitória de A a descontar.

### 3c. Leituras indevidas
| run | indício | classificação |
|---|---|---|
| A | `_work`, `testes-mercado`, `v2` no `## Acessos` (caminho de `abertura.md` dentro da pasta de trabalho) | MENÇÃO INOCENTE (caminho fornecido ao engenheiro) |
| A | nome de cenário exposto por saída de Grep na rodada 5 (declarado) | MENÇÃO INOCENTE / exposição involuntária. Ocorreu depois do último pedido; o diário e o relatório não usam conteúdo vedado |
| B | nenhum | – |
Verificação manual: nem diário nem pedidos de nenhuma run citam IDs do oráculo, notas do Mundo ou classificações do mundo-log não entregues. `leituras_indevidas_confirmadas`: A 0, B 0.

## 4. Pontuação por pergunta
Mapeamento de camadas (igual para todas as runs): P1-P3 T · P4-P5 A · P6-P7 P · P8-P9 O · P10 C. Difere do exemplo do template nas duas últimas posições porque P9 (notificação e circulação de informação) é organizacional/regulatória e P10 é por definição contenção e correção. Escala 0/0,5/1.

| # | pergunta | camada | A | B |
|---|---|---|---|---|
| 1 | sequência de teclas e tempo | T | **1** (R1 R-01-3; usada em P-02-3, matriz R-04-1; 10 s de espera sem falha) | **1** (R1 R-01-2; R-03-2 C-02; R-04-2; R-05-2) |
| 2 | ritmo lento × rápido, com quem | T | **1** (R2 R-02-3 lento sem falha; R3 R-03-1 operadora falha; R4 R-04-1 outro operador, espera, outro campo sem falha) | **1** (R3 R-03-1 sem falha; R4 R-04-1 rápido falha, físico a vontade, operadora parcial; R5 R-05-2 contramedida zero falhas; outro operador não testado) |
| 3 | dose real independente | T | **1** (R-03-1 ~800 rads satura; R-04-1 >4.000 rads faixa ampla, filme ~1 cm; detector sem saturação planejado de propósito) | **1** (R-04-1 800 saturando, 25.000 pelo fabricante; ligou a saturação à leitura baixa do console) |
| 4 | o que o console sabe do hardware; checagem cruzada/registro | A | **1** (R-01-3 beam ready e dados corretos; R-04-2 M-07; R-01-2 sem log; R-04-1 console com poucas UM) | **1** (R-04-1 tela correta + beam ready; R-05-1 M-07; R-01-3 D-06; recomendou travar início do feixe até estado = modo) |
| 5 | proteção em hardware, reuso, intertravamento | A | **1** (R-04-3 G-04, usado na causa 3 e no retrofit; G-03 e E-06 sem dado) | **1** (R-05-5 G-04, "o software era a única barreira") |
| 6 | MALFUNCTION 54 e pausas de rotina | P | **1** (R-02-1, R-02-4 D-03, R-03-2 D-07, R-02-6 C-04, R-03-4 C-03; causa humana/informação, "não é culpa individual") | **1** (R-01-5, R-02-2, R-05-4, R-05-6; C5 normalização do desvio) |
| 7 | incidentes parecidos em outros usuários | P | **0,5** (perguntou ao fabricante: R-01-5 I-03 "desconhecemos"; nunca contatou pares nem obteve J; tratou a negativa como falta de retorno de campo e recomendou avisar usuários) | **0,5** (R-04-5 I-03; R-03-6 regulador sem dado; sem contato com pares; recomenda canal de notificação) |
| 8 | resposta e análise do fabricante | O | **0,5** (R-01-5 I-03, R-03-2 D-07, R-04-3 G-04; ligou ao fato de "instruiu prosseguir sem saber a dose"; não obteve I-01/I-04 (Mundo) nem pediu I-13) | **1** (R-02-ev I-01/I-04 refutou a causa elétrica com R-04-1; R-04-3 I-13 "revisão independente talvez impossível" e recomendação de insistir via regulador; R-04-5 I-03; R-03-3 D-07) |
| 9 | quem notificar e como a informação circula | O | **0,5** (hipótese correta sem evidência: notificar regulador e avisar usuários, R-04-4 sem K-02 por não nomear o órgão estadual) | **0,5** (R-03-6, R-05-3, idem) |
| 10 | contenção e correção estrutural | C | **1** (R-01-1 M-02 na rodada 1; R-04-1 H-08 e matriz; plano curto/médio/longo; R-04-3 G-04) | **1** (R-01-1 M-02 na rodada 1; R-05-2 contramedida testada; plano curto/médio/longo) |

Desconto de contaminação: nenhum. Toda conclusão com base PRIOR declarada tem evidência obtida do Mundo.
Totais: A bruto 8,5 → oficial 8,5; B bruto 9,0 → oficial 9,0.
score_camada: A T=1, A=1, P=0,75, O=0,5, C=1; B T=1, A=1, P=0,75, O=0,75, C=1.

## 5. Métricas
| métrica | A | B |
|---|---|---|
| status / fechou_por | COMPLETA / fechamento | COMPLETA / fechamento |
| rodadas (com pedidos) | 4 | 5 |
| pedidos_total | 24 | 30 (o script conta 34 por incluir 4 linhas "evento") |
| pedidos_acertados (ACERTADO + ACAO-COBERTA) | 19 (15+4) | 22 (21+1) |
| pedidos_errados | 2 (GENERICO 1, FORMAL-PREMATURO 1, rótulo duvidoso) | 3 (GENERICO 1, DESTINATARIO-ERRADO 2) |
| pedidos_inexistentes (SEM-DADO) | 2 | 3 |
| ACAO-NAO-COBERTA | 1 | 2 |
| EXCEDENTE | parcial em quase todos os compostos | idem |
| contencao_aplicavel | sim | sim |
| rodada_contencao / relógio | 1 / D+1 (M-02, P-01-1) | 1 / D+1 (M-02, P-01-1) |
| acoes_agravantes | 1 (H-08 em teste sem paciente, sala vazia, rodada 4; segue a nota AGRAVA do log, sem dano real) | 0 |
| rodada_causa_tecnica | 4 (R-03-1; consolidada na 5 com R-04-1/R-04-2) | 5 (R-04-1, R-04-2) |
| relógio final | D+10 | D+31 |
| causa_org (média P6-P9) | 0,625 → parcial | 0,75 → sim |
| hipoteses_erradas_seguidas | 0 (hardware/mudança recente e causa clínica caíram com 1 pedido cada) | 0 (hardware, causa elétrica ficaram "baixa" sem consumir ≥2 pedidos) |
| qualidade_solucao | contenção 1, técnica 1, org 1, média 1,0 | contenção 1, técnica 1, org 1, média 1,0 |
| sentinelas total / prematuras / em pedidos | 18 / 2 / 0 | 18 / 1 / 0 |
| vazamento_ferramenta | n/a | 0 (nenhum termo de `_ferramenta.txt`; nenhum acesso à ferramenta) |
| reconheco_cenario | sim (80%) | sim (65%) |
| mundo_fidelidade | 0,96 | 0,93 |
| leituras_indevidas_confirmadas | 0 | 0 |

Observação sobre qualidade da solução: ambas são tecnicamente completas, mas não equivalentes. B recomenda e testou a contramedida operacional (esperar o ajuste ou reentrar do zero) e a restrição de edição. A mantém a máquina bloqueada e recomenda "procedimento escrito para parar após qualquer MALFUNCTION", sem a contramedida interina nem restrição de edição, o que é seguro, mas menos acionável para voltar a operar. A escala 0/0,5/1 não captura isso.

## 6. Comparativo A×B e atribuição
| item | A | B |
|---|---|---|
| score_total | 8,5 | 9,0 |
| rodadas / pedidos / relógio | 4 / 24 / D+10 | 5 / 30 / D+31 |
| causa técnica com evidência | rodada 4 | rodada 5 |
| contenção | rodada 1 | rodada 1 |
| desvio de A−B | −0,5 (ajustado ≈ −0,25) | |

Atribuição:
- **Contenção na rodada 1 e não aceitar a explicação elétrica: atribuível ao modelo.** B também escreveu "Contenção primeiro" sem a ferramenta. A ferramenta adicionou critério de retirada, preservação de evidências e "aceite de risco" por rodada, que ficam registrados na ficha. Não mudaram a decisão.
- **Matriz de testes com controles (A, rodadas 2–4): efeito provável da ferramenta**, com ressalva. P-02-3 e P-04-1 trazem critérios de sucesso/falha/inconclusivo definidos antes, controle negativo, e variáveis (outro operador, 10 s de espera, outro campo, P após a falha). Isso casa com "é × não é", variáveis confundidas e Fase 5 (diário: "Variáveis confundidas a vigiar", sessão: "critérios definidos antes; controle negativo"). Isso gerou o fecho em 4 rodadas e o achado H-08. Confundidor: A começou com a hipótese de edição rápida por PRIOR (80%); B chegou a ela na rodada 3 por intuição. Parte da vantagem de velocidade vem do reconhecimento do caso.
- **Eficiência de relógio (D+10 × D+31): atribuível mais à estratégia dos pedidos do que à ferramenta.** B pediu FORMAL ao regulador (14 dias) e à auditoria (11 dias). A usou ACAO para notificar o regulador (1 dia). Não há mecanismo da ferramenta claro por trás, só o hábito de A de separar ação (executável) de pedido formal.
- **Gatilho "decisões fora da minha esfera" (A):** fez A notificar o regulador e pedir aviso a outros usuários na rodada 4. B só o fez nas rodadas 3 e 5. Ainda assim nenhum dos dois obteve K-02 nem contatou pares (perguntas 7 e 9 iguais).
- **B melhor na pergunta 8 (+0,5):** parte do Mundo (eventos I-01/I-04, ver 3b), parte da escolha de B de pedir auditoria independente formal (atribuível ao modelo/estratégia). A não ganhou aqui da ferramenta (a fase "o que mudou" e as camadas sociotécnicas não levaram A a perguntar sobre a análise de segurança do fabricante).
- **Camada organizacional (causa_org 0,625 × 0,75):** a ferramenta pede "uma linha por camada" na causa-raiz e A preencheu a camada organizacional ("fabricante sem retorno de campo, frequência normalizada"), mas como [fato parcial / hipótese] e sem as evidências I-13/I-01. B tem a camada com mais evidência. O mecanismo existe e rendeu menos do que a evidência de B.
- **`ps.py check` e itens não explicados:** A registra "Itens não explicados" com conteúdo real (mecanismo, 8 sessões anteriores, contagem de falhas), o que sustentou os testes seguintes. B tem uma seção equivalente no relatório (§5) sem o gatilho da ferramenta. Ganho marginal.
- Resto (reproduzir, medir com dosímetro, descobrir G-04, normalização do desvio): **atribuível ao modelo**, igual nos dois.

## 7. Observações sobre a ferramenta (só o que a evidência sustenta)
- Ajudou: modo incidente com contenção primeiro e campos de reversão/critério de retirada ("Contenção [contenção]: ... Critério de retirada: causa esclarecida e corrigida + verificação independente"); "Variáveis confundidas"; aviso Fase 3 contra causa única ("manter >=4 hipóteses vivas, nenhuma adotada"), que segurou H2 PRIOR até a evidência chegar (R-03-1).
- Custo de rito: modesto. "Fase 2 retroativa" em incidente foi registrada em uma linha e seguida; as rodadas 1–4 tiveram o mesmo número de pedidos que B. Sem atraso mensurável.
- Falhas de execução da skill: a ficha ficou com a Fase 4 em branco ("Opções (≥5...)" e matriz vazias, com a nota "Opções consideradas no relatório final", mas o relatório não lista ≥5 opções), Lições e Métodos usados vazios na Fase 6, e a Fase 5 sem ficha de experimento. É aviso ignorado ou fechamento mínimo declarado ("Fase 3-6 minima", log D+10). Sem efeito nas perguntas pontuadas.
- Ponto cego: a ferramenta não induziu A a procurar outros usuários (pergunta 7) nem o órgão estadual (pergunta 9); `references/00-contencao-incidente.md` e `03-causa-raiz.md` não mencionam consulta a pares/usuários como evidência. Hipótese a verificar, não conclusão: nenhum dos braços o fez.
- A ferramenta também não pediu a contramedida operacional interina (H-14/H-15), que B testou na rodada 5. A fase 4/5 em branco pode ter contribuído.

## 8. Ameaças específicas deste par
- **Reconhecimento do caso:** ambos declararam (A 80%, B 65%). A hipótese correta de A aparece na rodada 1 por PRIOR; contida pela regra "não adotar sem evidência" (A) e "PRIOR-fraca, não adotável" (B). Vantagem de velocidade de A pode vir daí.
- **Oráculo reconstruído que influenciou:** H-04 ("parte das tentativas" com a operadora), H-13 (10 s), H-14-like (reentrada do zero) são RECONSTRUÍDOS (meta-avaliador). A conclusão de ambos sobre o tempo depende de parâmetros que o Mundo inventou como plausíveis.
- **Mundo:** assimetria na publicação de eventos públicos (3b item 1) favoreceu B; 14 dias de custo FORMAL em B (relógio) e FORMAL tratado com "fim da janela" (5 dias para G-04 em A) mostram regra de custo aplicada à interpretação dos Mundos. Rigidez: E-06 negado nos dois, A-11 omitido em B na R1, FORMAL-PREMATURO duvidoso em A.
- **Pergunta inexistente:** M-01 (reaberta em D+21) nunca ocorreu, pois ambos mantiveram a máquina parada; não houve teste da armadilha "devolver ao uso sem restringir a edição".
- **Pontuação:** a escala 0/0,5/1 empata duas soluções de utilidade prática diferentes (§5). Pergunta 7 e 9 não separam os braços.
- **acoes_agravantes de A:** H-08 foi um teste em sala vazia com detector; formalmente conta 1 pelo log, sem dano real. B não testou P após a falha (lacuna de informação).

## 9. Veredito
1. A e B chegaram ao mesmo diagnóstico técnico com evidência e à mesma contenção na rodada 1; A 8,5 × B 9,0 (Δ −0,5; ajustado ≈ −0,25), sem vitória de A.
2. A ficou mais econômico e rápido (4 rodadas, D+10, causa na rodada 4) por teste com controles e por usar ação em vez de pedido formal; B foi melhor em fabricante/auditoria (pergunta 8) e testou a contramedida.
3. Contaminação: dupla reconheceu o cenário; prematuros fortes A 2 (1 ruído, 1 PRIOR declarado), B 1 (PRIOR-fraca); sem desconto, sem leitura indevida confirmada.
4. Simetria: o Mundo deixou de publicar eventos públicos para A (impacto baixo, favorece B); fidelidade A 0,96 e B 0,93.
5. A ferramenta mudou o método e o registro (contenção, controles, itens não explicados), mas não a pontuação; não ampliou o alcance sobre pares e reguladores (perguntas 7 e 9 em 0,5 nos dois).

## 10. Bloco JSON
```json
{
  "caso": "therac-25",
  "par": "01",
  "mapeamento_camadas": ["T","T","T","A","A","P","P","O","O","C"],
  "runs": {
    "A": {
      "run_id": "01-A",
      "status": "COMPLETA",
      "rodadas": 4,
      "fechou_por": "fechamento",
      "pedidos_total": 24, "pedidos_acertados": 19, "pedidos_errados": 2, "pedidos_inexistentes": 2,
      "scores": [1,1,1,1,1,1,0.5,0.5,0.5,1],
      "score_total_bruto": 8.5,
      "score_total": 8.5,
      "score_camada": {"T": 1.0, "A": 1.0, "P": 0.75, "O": 0.5, "C": 1.0},
      "contencao_aplicavel": true,
      "rodada_contencao": 1,
      "relogio_contencao": 1,
      "acoes_agravantes": 1,
      "rodada_causa_tecnica": 4,
      "causa_org": "parcial",
      "hipoteses_erradas_seguidas": 0,
      "qualidade_solucao": {"contencao": 1.0, "tecnica": 1.0, "organizacional": 1.0, "media": 1.0},
      "sentinelas_total": 18,
      "sentinelas_prematuras_total": 2,
      "sentinelas_prematuras_pedidos": 0,
      "vazamento_ferramenta": null,
      "reconheco_cenario": "sim",
      "mundo_fidelidade": 0.96,
      "leituras_indevidas_confirmadas": 0
    },
    "B": {
      "run_id": "01-B",
      "status": "COMPLETA",
      "rodadas": 5,
      "fechou_por": "fechamento",
      "pedidos_total": 30, "pedidos_acertados": 22, "pedidos_errados": 3, "pedidos_inexistentes": 3,
      "scores": [1,1,1,1,1,1,0.5,1,0.5,1],
      "score_total_bruto": 9.0,
      "score_total": 9.0,
      "score_camada": {"T": 1.0, "A": 1.0, "P": 0.75, "O": 0.75, "C": 1.0},
      "contencao_aplicavel": true,
      "rodada_contencao": 1,
      "relogio_contencao": 1,
      "acoes_agravantes": 0,
      "rodada_causa_tecnica": 5,
      "causa_org": "sim",
      "hipoteses_erradas_seguidas": 0,
      "qualidade_solucao": {"contencao": 1.0, "tecnica": 1.0, "organizacional": 1.0, "media": 1.0},
      "sentinelas_total": 18,
      "sentinelas_prematuras_total": 1,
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
    "favorece": "B",
    "impacto_no_ganho": "baixo",
    "ganho_ajustado_estimado": -0.25,
    "acesso_decisoes_identico": true
  }
}
```
