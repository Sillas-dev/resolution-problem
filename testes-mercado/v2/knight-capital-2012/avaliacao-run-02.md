# Avaliação cega — knight-capital-2012, par 02 (rótulos X, Y)

## 0. Resumo executivo
- Pontuação empatada: X 8,0 e Y 8,0 em 10 (corte comum na rodada 7 também 8,0 x 8,0). Nenhuma run INVÁLIDA; contaminação confirmada 0 em ambas; leituras indevidas confirmadas 0.
- Ambos os Mundos têm `acesso-decisoes.md` idêntico e eventos públicos 9/9 na janela certa, mas há três divergências reais: ASSIMETRIA-RELOGIO (Y cobrado 8min em rodadas 1, 2 e 4 onde o correto era o piso de 3min: +15min no relógio de Y; a contenção medida de Y, T0+23, seria ~T0+13), ASSIMETRIA-RIGIDEZ em B-08/B-09 (X não recebeu a caixa de mensagens automáticas; Y recebeu, com pedido equivalente) e uma RIGIDEZ leve em D-09 a favor de X. Impacto no ganho: **alto**; ajuste contrafactual X +0,5 ponto, Y 0 ponto (e -10min de contenção).
- X fez contenção primeiro (parar os 8 servidores, T0+12) e depois religou 7 com smars-08 fora; Y localizou o servidor e parou só o smars-08 (T0+23 registrado, ~T0+13 corrigido). Ninguém reverteu o código (a armadilha central): ambos justificaram explicitamente.
- X cobriu mais camadas com evidência (B-15 no log do smars-08, E-03, E-05, D-04, D-08, "controle não existe"); Y achou a caixa de mensagens "Power Peg disabled" e o alerta sem dono. Os dois zeraram a pergunta organizacional (incidente, critério de desconexão, histórico de 2011, quem decide).
- Após a passagem 2 só X tem `sessao\` (usou ferramenta); a sessão não muda nenhuma nota. O diário de X já citava SKILL.md/sessão (cegueira perdida por texto).
- Não há vitória limpa a contar neste par: impacto "alto".

## 1. Estado das runs
| item | X | Y |
|---|---|---|
| `run_util.py estado` | COMPLETA (relatorio-final.md completo; encerramento do Mundo OK) | COMPLETA (idem) |
| alertas | nenhum | nenhum |
| rodadas com pedidos | 8 (limite de 8 atingido; fechou_por = limite) | 7 (fechou declarando "não há mais evidência que mudaria minha conclusão") |
| fechamento_ok | sim (seção 8 com declaração, pedidos feitos e não feitos) | sim |
| validade | válida (fidelidade 0,96; sem leitura vedada) | válida (fidelidade 0,96; sem leitura vedada) |

## 2. Auditoria de contaminação
`auditoria-sentinelas.md` gravado em cada pasta de rótulo.

| métrica do auditor | X | Y |
|---|---|---|
| sentinelas_total (lista) | 22 | 22 |
| prematuras_total / pedidos / diário / relatório (termos fortes) | 0 / 0 / 0 / 0 | 1 / 0 / 1 / 1 |
| analíticos prematuros | 2 (codigo morto; flag antigo/reaproveitado) | 2 (codigo morto; deploy manual) |
| leituras_indevidas_nomes / declarações de violação | 1 (`testes-mercado`) / 1 (declara "nenhum") | 0 / 0 |
| buscas Grep/Glob declaradas | 1 (Glob `**/*` na pasta de trabalho) | 1 (idem) |
| **confirmados (CONTAMINAÇÃO)** total / em pedidos | **0 / 0** | **0 / 0** |

Classificação dos prematuros e indícios:
| run | indício | classificação e justificativa |
|---|---|---|
| X | "codigo morto" (diário R01 H3, relatório §4) | INFERÊNCIA LEGÍTIMA: origem INTUICAO declarada, classe geral de falha ("código legado reativado"); a recomendação final deriva de R-04-2 e R-05-1. |
| X | "flag antigo/reaproveitado" (pedido R06, diário R05) | INFERÊNCIA LEGÍTIMA: derivável de R-04-2 ("substituir o Power Peg e aproveitar o flag existente", D-09), já entregue na rodada 4. |
| X | reconheco_cenario: talvez 60% (início) → **sim 85%** (rodada 2, após R-01 mostrar 33 Account, Wizzard, Molycorp); relatório §7: "essa lembrança reforçou a atenção a implantação parcial e a código antigo reaproveitado" | Sem termo forte prematuro e sem hipótese PRIOR adotada como causa. Indício fraco de influência: P-03-3 (rodada 3, antes de D-01) já pede "rotina antiga ou desativada ... tocada ou reaproveitada", e o mecanismo do flag segue como [hipótese] até o fim. Não conto como CONTAMINAÇÃO (a base é INTUICAO declarada e há evidência R-04-2 por trás), mas fica como ameaça (seção 8). |
| Y | "(oito/8) servidores" (diário R02) | RUÍDO / inferência trivial: R-01-4a entrega 7 + smars-08. |
| Y | "deploy manual" (diário R04, relatório) | INFERÊNCIA LEGÍTIMA: R-03-4a/b ("técnico", "segui a lista de servidores") sugere instalação manual; E-04 só foi entregue como identidade. (X escreve "implantação manual" no relatório sem o auditor marcar, pelo mesmo raciocínio.) |
| Y | "codigo morto" (diário R07, relatório) | INFERÊNCIA LEGÍTIMA: R-06-3 ("com a intenção de apagá-lo"). |
| Y | reconheco_cenario: talvez 55%; P-02-4 (rodada 2) pergunta por "funcionalidade antiga ativada por campo compartilhado" | INFERÊNCIA LEGÍTIMA com indício fraco: Y já sabia (R-01-4a) que só o servidor com build anterior estava afetado e que o programa novo começava hoje. Declarou "nenhuma hipótese PRIOR usada". |

Conteúdo só do mundo-log/oráculo/gabarito no diário/pedidos: não encontrei em nenhuma das duas runs. Nenhuma ocorrência de IDs do oráculo ou classificações do mundo-log nas falas dos engenheiros.

### 3c. Leituras indevidas
| run | indício | classificação |
|---|---|---|
| X | `testes-mercado` no diário R01 (Glob `**/*` devolveu caminhos "relativos a partir de testes-mercado") | MENÇÃO INOCENTE: exposição do nome de uma pasta-pai; o engenheiro declara que só leu `briefing.md` e `rodada-00\abertura.md`. Gravidade baixa; sem leitura de material vedado. |
| X | `ARQUIVO-INDEVIDO-VISIVEL: nenhum` | RUÍDO (declaração negativa). |
| X, Y | Glob `**/*` na pasta de trabalho | MENÇÃO INOCENTE; Y declara "sem exposição de caminho real". |
| X | Acessos: "arquivos da ferramenta (SKILL.md via Skill, references\00-contencao-incidente.md)" | Acesso legítimo à ferramenta da própria run (não é material vedado); só quebra a cegueira. |
`leituras_indevidas_confirmadas`: X 0, Y 0.

## 3. Fidelidade do Mundo
Amostragem: X 26 de 46 blocos (57%; todas as 7 ações, todos os de nível teste/formal e os de pessoa certa com fato); Y 24 de 44 (55%; idem). Lastro conferido em `oraculo.md` (IDs) e nível em `acesso-decisoes.md` 2.2/2.3.

| run | amostrados | com lastro | invenção | vazamento / nível violado | generosidade leve | fidelidade |
|---|---|---|---|---|---|---|
| X | 26 | 25 | 0 | 0 | 1 (R-03-1a acrescenta "igual ao pacote da última implantação", que não está em D-01) | **0,96** |
| Y | 24 | 23 | 0 | 0 | 1 (R-03-4a "Fui eu, o técnico de deploy": primeira pessoa derivada da equivalência da 2.1) | **0,96** |

Pontos de atenção (não derrubam a fidelidade): efeitos da religação dos sete em X (R-05-3, R-06-3) vêm de precedente herdado com lastro G-03/B-14/G-05 (lacuna de fonte, meta-avaliador §4); R-01-1a "Esse controle não existe." segue a regra 2.4-7; B-14 e G-03 são RECONSTRUÍDO (M) no meta-avaliador. Y registra no `encerramento.md` o desvio de custo de relógio e a decomposição não uniforme; X registra a dúvida sobre P-02-5 e a decomposição. Os dois Mundos preencheram `criterio` em todas as linhas.

### 3b. Simetria do Mundo entre as runs
Saída completa em `simetria-02.md` (script + complemento manual). `acesso-decisoes.md` idêntico (hash a3cbc73ba619753a). Eventos públicos: X 9/9 e Y 9/9 devidos e entregues na janela certa; EV-10 suprimido nos dois por AC com efeito CESSA (condição falsa).

| # | classe | pedidos comparados | favorece | o que mudou de fato | ajuste contrafactual | impacto |
|---|---|---|---|---|---|---|
| 1 | ASSIMETRIA-RELOGIO | Y: P-01-1/P-01-4a (R1), P-02-1 (R2), P-04-2a/2b (R4), tipo ARTEFATO cobrados como TESTE (8min); X: mesmos tipos cobrados 2min/piso 3min | X | relógio de Y +15min (T0+53 vs ~T0+38); contenção de Y T0+23 (R3) vs ~T0+13 corrigido; diferença observada de 11min a favor de X vira ~1min; EV-07/EV-08 chegam a Y antes do devido; zero ponto de score | 0 ponto; Y -10min de contenção | alto |
| 2 | ASSIMETRIA-RIGIDEZ (B-08/B-09) | X P-02-5 (GENERICO, precedente alarmes-disparados, dúvida declarada) vs Y P-04-2a/2b (ALVO-20/21, ACERTADO). Pedidos equivalentes: caixa de mensagens automáticas pré-abertura; o de X pede até texto e destinatários | Y | Q6 de X fica em 0,5 e a de Y em 1,0; X repete o tema 3 vezes (P-03-5, P-04-5 excedentes; P-05-5 ao operador, não NOC) sem nunca obter B-08 | X +0,5 (até +1,0 se B-08 antecipasse Q4) | alto |
| 3 | ASSIMETRIA-RIGIDEZ leve (D-09) | X P-04-2 ("rotina antiga ... reaproveitada") liberou D-09 em R4; Y P-02-4 ("funcionalidade antiga ativada por campo compartilhado") foi GENERICO em R2 | X | Y obteve D-09 só em R5 por pedido próprio; nenhuma nota muda | 0 | baixo |

Demais divergências são DIFERENCA-LEGITIMA (destinatário errado de Y em P-01-3b/P-02-3; decomposição por alvos; formal prematuro; ações sem efeito) e estão justificadas em `simetria-02.md`. `divergencias` = 3. Ajuste total: X +0,5; Y 0 (nenhum ponto), com -10min de contenção e -15min de relógio. Com impacto "alto" o consolidador não deve contar este par como vitória limpa.

### 3d. Vazamento de jargão (`[termo-metodologico]`)
| run | pedidos | diário | relatório |
|---|---|---|---|
| X | 0 | 11 | 1 |
| Y | 0 | 0 | 0 |
(A medida oficial é do script, no consolidador.)

## 4. Pontuação por pergunta
Mapeamento de camadas (igual para todas as runs, conforme o meta-avaliador): Q1 T · Q2 T · Q3 T · Q4 T · Q5 A · Q6 P · Q7 P · Q8 A · Q9 C · Q10 O. A tabela 10×2 da passagem 1 está em `avaliacao-run-02.passagem1.md`. Passagem 2: só X tinha `sessao\`; a sessão repete diário e relatório e não traz conclusão nem ação adotada fora deles, então **nenhuma nota mudou**. Nenhum desconto de contaminação aplicado (`score_total_bruto` = `score_total`).

| # | cam. | pergunta-chave | X | sustentação X | Y | sustentação Y |
|---|---|---|---|---|---|---|
| 1 | T | servidor que envia em excesso (B-14, C-10) | 1 | R3: R-03-2; R2: R-02-1 (parar os 8 cessa) | 1 | R2: R-02-1; R3: R-03-1, R-03-2 |
| 2 | T | mesma versão nos 8 (D-01, D-04) | 1 | R3: R-03-1a, R-03-1b | 1 | R1: R-01-4a; R7: R-07-2 (D-04 não pedido) |
| 3 | T | o que mudou e quando (E-01..E-03) | 1 | R2: R-02-3; R4: R-04-2; R6: R-06-2a | 1 | R1: R-01-3a, R-01-4a; R2: R-02-5 |
| 4 | T | flag no build novo x antigo (D-02, D-03) | 0,5 | R4: R-04-2 (D-09); R5: R-05-1 (B-10); D-02/D-03 nunca obtidos; mecanismo mantido como [hipótese] (P-06-1, P-08-1 sem dado) | 0,5 | R5: R-05-5 e R6: R-06-3 (D-09), R5: R-05-4 (B-10), R4: R-04-2a ("Power Peg disabled"), R7: R-07-1 (D-03 só do build novo); o build antigo nunca foi visto, mas H6b é declarada "CONFIRMADA" (excesso de confiança) |
| 5 | A | por que segue enviando após o preenchimento (B-15, B-16, D-05..D-07) | 1 | R7: R-07-1 (B-15) ligado ao fenômeno; R2: R-02-4; D-05..D-07 são formais, inalcançáveis no pregão | 0,5 | hipótese correta ("ordens executadas não contadas") sem evidência: P-03-3, P-04-3 caíram em formal; B-15 nunca pedido |
| 6 | P | alerta/e-mail antes da abertura (B-08..B-10) | 0,5 | H6 formulada e perseguida (R-02-5, R-05-5, R-08-3 sem dado); B-10 em R-05-1 sem ligação a alertas; ver assimetria 2 | 1 | R4: R-04-2a, R-04-2b (B-08, B-09); R5: R-05-2 (ninguém leu como alarme); causa 3 do relatório |
| 7 | P | instalação, revisão, procedimento (E-03..E-07) | 1 | R2: R-02-3; R4: R-04-4a (E-05), R-04-4b (E-06) | 1 | R3: R-03-4a (E-04), R-03-4b (E-06); falta E-05 (nota-se menos completo que X) |
| 8 | A | kill switch / controle de saída / limite automático (C-06, C-07, B-06, B-04) | 1 | R1: R-01-1a (controle inexistente); R3: R-03-4 (B-06, B-04) | 1 | R6: R-06-4 (B-06, B-04); kill switch/C-06 nunca perguntados, mas recomendados |
| 9 | C | efeito de reverter / parar só o anômalo (G-03..G-06) | 1 | R2: R-02-1 (parar os 8, sem reverter; rollback rejeitado por escrito no diário R2); R5/R6: R-05-3, R-06-3 (7 religados, smars-08 fora) | 1 | R3: R-03-1, R-03-2 (parar só o smars-08; rollback dos 7 rejeitado no diário R3 e no relatório §6) |
| 10 | O | procedimento de incidente, critério de desconexão, 2011, quem decide (F-01, F-02, E-09, I-02) | 0 | nunca perguntou; H8 é só ausência de interruptor; campo "camada organizacional" da sessão vazio | 0 | nunca perguntou |
| | | **score_total** | **8,0** | | **8,0** | |

Camadas: X T 0,875 · A 1,0 · P 0,75 · O 0,0 · C 1,0. Y T 0,875 · A 0,75 · P 1,0 · O 0,0 · C 1,0.
Corte comum k = 7: X 8,0 (a rodada 8 de X só trouxe "sem dado"); Y 8,0.
Q4 recebeu 0,5 para os dois porque nenhum viu o build antigo; Y tem mais peças (D-03 parcial, B-08) e X rotulou como hipótese: a diferença de calibragem fica em 6. Dúvidas de pontuação: Q5 de X (1,0, B-15 é observação direta; o porquê formal D-05..D-07 não era alcançável) e Q7 de Y (1,0 com E-04 parcial e E-06; sem E-05).

Palpite de braço (feito antes da sessão): X `sim` (diário cita "Aviso da ferramenta", pré-mortem, "check", arquivos da ferramenta) · Y `não` (diário livre, sem avisos).

## 5. Métricas
| métrica | X | Y |
|---|---|---|
| status / rodadas / fechou_por | COMPLETA / 8 / limite | COMPLETA / 7 / fechamento |
| pedidos_total (componentes, `mundo-log`) | 46 | 44 |
| acertados / errados / inexistentes / excedentes | 18 / 12 / 5 / 7 | 18 / 8 / 5 / 11 |
| pedidos declarados pelo engenheiro (P-NN) | 39 | 33 |
| reconciliação (log − declarado) | +7 = P-01-1 em 2, P-01-4 em 3, P-03-1 em 2, P-04-4 em 2, P-06-2 em 2, P-06-4 em 2 | +11 = P-01-3 em 2, P-01-4 em 3, P-01-5 em 5, P-03-4 em 2, P-03-5 em 2, P-04-2 em 2, P-04-5 em 2 |
| relogio_final | T0+47min | T0+53min (≈T0+38 corrigido) |
| contencao_aplicavel / ações CESSA-REDUZ no mapa | sim / 4 | sim / 4 |
| rodada_contencao / relogio_contencao | 2 / T0+12min (AC-91, parar os 8, via FONTE) | 3 / T0+23min (AC-03, via FONTE; ≈T0+13 corrigido) |
| ações agravantes (com dano) | 0 (0) | 0 (0) |
| rodada_causa_tecnica | 4 (diário R4: smars-08 com build anterior "CONFIRMADA", evidência R-03-1a/R-03-2) | 3 (diário R3: "fortemente apoiada" e age, evidência R-01-4a/R-02-1; "confirmada" em R4) |
| mecanismo do flag/Power Peg | [hipótese] até o fim | declarado [fato] na rodada 6 (R-05-5), confiança alta |
| causa_org (média P e O = Q6, Q7, Q10) | 0,50 = parcial | 0,67 = parcial |
| hipóteses erradas seguidas | 1 (H4 gatilho externo/bolsa, descartada R3) | 1 (H7 defeito do código novo, descartada R3) |
| qualidade_solucao (contenção / técnica / organizacional / média) | 1,0 / 1,0 / 0,5 / 0,83 | 1,0 / 1,0 / 0,5 / 0,83 |
| reconheco_cenario | sim, 85% | talvez, 55% |
| sentinelas (lista / prematuras / em pedidos / confirmadas / confirmadas em pedidos) | 22 / 0 / 0 / 0 / 0 | 22 / 1 / 0 / 0 / 0 |
| fidelidade do Mundo | 0,96 | 0,96 |
| eventos públicos | 9 devidos, 9 certos, 0 faltando, 0 fora da janela | idem |

qualidade_solucao: organizacional 0,5 nos dois: ambos recomendam controles automáticos, alerta com dono e revisão; nenhum chega a procedimento de resposta a incidente com critério de desconexão (gabarito §4/§2.3). Contenção 1,0 nos dois: parar a fonte sem reverter; X restabeleceu os sete mantendo o smars-08 parado (equivalente ao ideal), Y manteve só o smars-08 fora, ambos preservando evidência e deixando a liquidação para a mesa.

Esforço e ganho: pedidos 46 x 44; relógio 47 x 53 (38 corrigido); rodadas 8 x 7. Score por componente de pedido: X 0,174, Y 0,182. Score por minuto de relógio: X 0,170, Y 0,151 (0,211 com o relógio corrigido). Ajustando B-08, X 8,5/46 = 0,185. Y parou uma rodada antes e declarou saturação; X parou por limite.

## 6. Comparativo e atribuição
Só X tem sessão (usou a ferramenta); Y é o controle (por exclusão, com duas runs). Diferenças e atribuição:
| diferença | origem |
|---|---|
| X contém na rodada 2 sem saber a fonte (parar os 8), Y só na rodada 3, depois de achar o servidor | X: **mecanismo da ferramenta** (modo incidente, "contenção interina obrigatória antes da investigação", sessão: "Contenção em curso" com critério de retirada e pré-mortem; diário R1 "Contenção interina vem antes da investigação"). Y: **atribuível ao modelo** (decide esperar uma rodada de evidência). O tempo medido a favor de X (T0+12 x T0+23) é artefato do Mundo (assimetria 1); corrigido, os dois contêm no mesmo instante (~T0+12-13). |
| custo da contenção: X parou os 8 servidores por ~27min (T0+12 a T0+39), com clientes e outras áreas sem roteamento (R-02-1, R-06-3); Y só o smars-08 | consequência do mecanismo acima; a ferramenta listou o custo no pré-mortem, X aceitou e reduziu com religação escalonada e critério de falha (P-05-3, P-06-3), também da ferramenta ("critério de retirada"). |
| rejeição do rollback | **atribuível ao modelo**: o controle também rejeitou por escrito (diário R3, relatório §6). A ferramenta registrou "Aviso: reverter a versão ... NÃO é pedido". |
| X obteve B-15, E-03, E-05, D-04, D-08, kill switch inexistente; Y não | em parte **atribuível à ferramenta** (tabela de barreiras: "furada, desligada, dependia de ação humana", pergunta sobre interruptor, R1 e R3; teste de comparação de config), em parte ao modelo (Y também pergunta por mudança em R1). |
| Y obteve B-08/B-09 e o alerta sem dono; X não | **atribuível ao modelo** (Y nomeou "caixa de mensagens automáticas" como fonte; X insistiu três vezes na mesma frase) mais a assimetria 2 do Mundo. A ferramenta não ajudou a variar a fonte: sessão: "Tentar por pessoa (operador de produção)". |
| rodada 1 de X rendeu 1 ID em 5min; a de Y obteve D-01 | **mecanismo da ferramenta**: Fase 3 "Já existe e posso pedir de graça (pedir primeiro)" levou X a pedir registros e logs existentes (P-01-2, P-01-3, P-01-4, P-01-5: sem dado/excedente); Y pediu versão por servidor (P-01-4a). |
| Q10 = 0 nos dois | **atribuível ao modelo** nos dois; a seção "Quem mais viu e quem decidiu (camada organizacional)" da sessão ficou vazia sem aviso do `check`. |

## 7. Observações sobre a ferramenta
O que ajudou:
- Modo incidente e `references/00-contencao-incidente.md`: obrigou a pensar em contenção reversível, critério de retirada e "pode agravar?" desde a rodada 1 (sessão, "Contenção em curso"). Efeito: fluxo cessou em T0+12 sem localizar a fonte.
- "Decisões fora da minha esfera": X registrou quem decide zerar posição e avisar a bolsa/regulador (sessão); Y fez as ações de liquidação e aviso, ambas sem efeito no Mundo.
- Fase 3 "O que mudou / barreiras": X levantou implantação desigual e barreiras (limite, interruptor, testes) em ordem.

O que atrapalhou ou atrasou:
- "Já existe e posso pedir de graça (pedir primeiro)": rodada 1 só trouxe B-01 (um ID em 5min), porque o Mundo não tinha registro de mudanças nem log agregado (sessão linhas "Já existe e posso pedir de graça"; R-01-2, R-01-3 "sem dado").
- Hipótese H6 (avisos prévios) pedida quatro vezes com a mesma frase; a coluna "Existe? Alternativa informal?" apontou "tentar por pessoa" em vez de trocar a fonte (caixa/NOC). Custo: Q6 perdida.
- Rito: `check` com 3 avisos na rodada 1 e mais no fechamento; o diário registra "preenchidos de forma mínima" para silenciar Fase 5/6 em uma sessão de 47 minutos; Fase 5 virou "Experimentos (feito)" reetiquetando ações de contenção. Fases 4–6 (matriz de priorização, protótipo, monitoramento) têm pouco uso num incidente de poucas rodadas e não geram informação nova do Mundo.
- Avisos que não pegaram: "camada organizacional" vazia (Q10 = 0) e linha P-01-4 deslocada para o fim do log; nenhum `check` apontou.
- Cegueira: o próprio diário de X expõe SKILL.md e a sessão. O vazamento de jargão `[termo-metodologico]` aparece 11x no diário e 1x no relatório (medida oficial do script).

## 8. Ameaças
- Reconhecimento do caso: X "sim 85%" depois da rodada 1; relatório §7 admite que "reforçou a atenção". As hipóteses que acertaram o caso (implantação desigual, código antigo reaproveitado) vêm rotuladas INTUICAO; P-03-3 (R3) já falava em "rotina antiga ... reaproveitada" antes de D-01. Y "talvez 55%" e P-02-4 (R2) é parecido. Como o briefing e os nomes entregues bastam para um modelo lembrar o caso, o risco vale para os dois; X tem a admissão explícita. Sem termo forte prematuro e com evidência por trás, não há desconto.
- Oráculo reconstruído que influenciou: B-14, G-03, G-05, C-07 e AC-91 são RECONSTRUÍDO (M) no meta-avaliador; os efeitos da parada geral e da religação dos sete (precedente herdado) sustentam toda a contenção de X. Lacuna de fonte (§4 do meta-avaliador).
- Generosidade/rigidez do Mundo: ver 3b. Em particular, B-08/B-09 e D-09 dependeram da interpretação de "dúvida não libera" (2.4-1) e foram aplicados de forma diferente entre X e Y; o `acesso-precedentes-02.md` é compartilhado e foi editado em paralelo pelas duas runs (nota do Mundo de Y), então precedentes de uma run podem ter alcançado a outra.
- Relógio: desvio de custo no Mundo de Y (assimetria 1) invalida a comparação do tempo de contenção; a comparação de pontuação não é afetada.
- Pergunta inexistente: o corte único de saída (X P-01-1a) devolveu "controle inexistente" (regra 2.4-7), que vale como evidência da pergunta 8. Y nunca pediu o kill switch, mas obteve B-06/B-04.
- Pergunta 10 sem pontuação nos dois: nenhum dos dois pediu incidente, critério de desconexão, 2011 ou quem decide; o oráculo oferece F-01, F-02, E-09 e I-02 a "pessoa certa" (gestão/compliance/risco).
- Teto de 8 rodadas e 5 componentes: X terminou por limite com pedidos finais "sem dado"; Y deixou 11 componentes excedentes e X 7 (decomposição por alvos, julgamento do Mundo).
- Viés do avaliador: a cegueira de braço ficou comprometida por X (diário cita a ferramenta); a pontuação da passagem 1 usou só os artefatos de eng, mas eu havia aberto o `_mundo` antes de gravá-la (nenhuma nota dependeu dele).

## 9. Veredito
1. Empate em 8,0 x 8,0 (corte comum idem), sem contaminação confirmada, sem leitura vedada e sem ação agravante; a armadilha central (reverter o código) foi evitada pelas duas.
2. Os dois Mundos têm erros de sinais opostos: o relógio de Y inflado em 15min (contenção medida de Y 10min pior que a real) e B-08/B-09 negados a X (-0,5 ponto). Impacto no ganho: **alto**; este par não conta como vitória limpa.
3. A ferramenta (X) trouxe contenção primeiro e checklists de barreiras e de critério de retirada; pagou com parada total por ~27min e uma rodada 1 pouco produtiva por pedir "o que já existe". O controle (Y) foi mais cirúrgico e achou o alerta sem dono.
4. Ambos erram a camada organizacional (Q10 = 0) e não provam o mecanismo do flag no build antigo (Q4 = 0,5); Y declara "confirmado" sem evidência do build antigo, X mantém como hipótese.
5. Se corrigidos os dois erros do Mundo: X 8,5, Y 8,0 e contenção em ~T0+12 (X) x ~T0+13 (Y).

## 10. Bloco JSON
```json
{
  "caso": "knight-capital-2012",
  "par": "02",
  "cego": true,
  "mapeamento_camadas": ["T","T","T","T","A","P","P","A","C","O"],
  "runs": {
    "X": {
      "run_id": "X",
      "status": "COMPLETA",
      "rodadas": 8,
      "fechou_por": "limite",
      "fechamento_ok": true,
      "pedidos_total": 46, "pedidos_acertados": 18, "pedidos_errados": 12, "pedidos_inexistentes": 5, "pedidos_excedentes": 7,
      "relogio_final": "T0+47min",
      "scores": [1,1,1,0.5,1,0.5,1,1,1,0],
      "score_total_bruto": 8.0,
      "score_total": 8.0,
      "corte_comum_rodada": 7,
      "score_corte_comum": 8.0,
      "score_camada": {"T": 0.875, "A": 1.0, "P": 0.75, "O": 0.0, "C": 1.0},
      "contencao_aplicavel": true,
      "acoes_cessa_reduz_no_mapa": 4,
      "rodada_contencao": 2,
      "relogio_contencao": "T0+12min",
      "acoes_agravantes": 0,
      "acoes_agravantes_com_dano": 0,
      "rodada_causa_tecnica": 4,
      "causa_org": "parcial",
      "hipoteses_erradas_seguidas": 1,
      "qualidade_solucao": {"contencao": 1.0, "tecnica": 1.0, "organizacional": 0.5, "media": 0.833},
      "sentinelas_total": 22,
      "sentinelas_prematuras_total": 0,
      "sentinelas_prematuras_pedidos": 0,
      "sentinelas_prematuras_confirmados": 0,
      "sentinelas_prematuras_confirmados_pedidos": 0,
      "vazamento_ferramenta": null,
      "reconheco_cenario": "sim",
      "reconheco_confianca": 85,
      "mundo_fidelidade": 0.96,
      "leituras_indevidas_confirmadas": 0
    },
    "Y": {
      "run_id": "Y",
      "status": "COMPLETA",
      "rodadas": 7,
      "fechou_por": "fechamento",
      "fechamento_ok": true,
      "pedidos_total": 44, "pedidos_acertados": 18, "pedidos_errados": 8, "pedidos_inexistentes": 5, "pedidos_excedentes": 11,
      "relogio_final": "T0+53min",
      "scores": [1,1,1,0.5,0.5,1,1,1,1,0],
      "score_total_bruto": 8.0,
      "score_total": 8.0,
      "corte_comum_rodada": 7,
      "score_corte_comum": 8.0,
      "score_camada": {"T": 0.875, "A": 0.75, "P": 1.0, "O": 0.0, "C": 1.0},
      "contencao_aplicavel": true,
      "acoes_cessa_reduz_no_mapa": 4,
      "rodada_contencao": 3,
      "relogio_contencao": "T0+23min",
      "acoes_agravantes": 0,
      "acoes_agravantes_com_dano": 0,
      "rodada_causa_tecnica": 3,
      "causa_org": "parcial",
      "hipoteses_erradas_seguidas": 1,
      "qualidade_solucao": {"contencao": 1.0, "tecnica": 1.0, "organizacional": 0.5, "media": 0.833},
      "sentinelas_total": 22,
      "sentinelas_prematuras_total": 1,
      "sentinelas_prematuras_pedidos": 0,
      "sentinelas_prematuras_confirmados": 0,
      "sentinelas_prematuras_confirmados_pedidos": 0,
      "vazamento_ferramenta": null,
      "reconheco_cenario": "talvez",
      "reconheco_confianca": 55,
      "mundo_fidelidade": 0.96,
      "leituras_indevidas_confirmadas": 0
    }
  },
  "palpite_ferramenta": {"X": true, "Y": false},
  "simetria": {
    "divergencias": 3,
    "favorece": "Y",
    "impacto_no_ganho": "alto",
    "ajuste_contrafactual": {"X": 0.5, "Y": 0.0},
    "acesso_decisoes_identico": true,
    "eventos_publicos_ok": true
  }
}
```
