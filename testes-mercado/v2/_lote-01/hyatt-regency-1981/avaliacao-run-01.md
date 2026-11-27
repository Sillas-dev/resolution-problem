# Avaliação — caso `hyatt-regency-1981`, par 01 (A com ferramenta × B controle; sem braço C)

Avaliador: sessão única, sem internet. Insumos: gabarito, meta-avaliador, oráculo, briefing, `acesso-decisoes.md`, `acesso-precedentes-01.md`, runs 01-A e 01-B (`eng\` e `_mundo\`), sentinelas. Ordem de avaliação na passagem 1 (sorteada): **B, depois A**. `auditoria-sentinelas.md` (A e B) e `simetria-01.md` já existiam; conferi que estão completos e coerentes e os reaproveitei.

## 0. Resumo executivo
- **score_total A = 7,0 / B = 4,0 (Δ A−B = +3,0)**; sem desconto de contaminação (bruto = oficial). Ganho ajustado por simetria ≈ **+3,25** (impacto da simetria: baixo).
- A obteve evidência física dos destroços (modo de falha) e esperou os resultados de cálculo e laboratório até D+90 (carga 40,7 × 20,3 kips; haste única ≈ 20,5 kips). B fechou em D+12,5, antes de qualquer destroço ou cálculo, e chegou à mudança contrato × obra só por inferência e documentos.
- Camada organizacional: parcial nas duas (A 0,50 / B 0,33), sem evidência para ninguém: tudo que importa estava em nível formal (D+200), inalcançável.
- Contenção: nenhuma efetivada (controle inexistente, CI-06). A pediu no R01; B só no R05. Sem agravantes.
- Contaminação: sem contaminação confirmada nos dois braços; ambos declararam reconhecer o cenário (A 70%, B 80%). Leituras indevidas confirmadas: 0/0. Fidelidade do Mundo: A 0,98 / B 0,97.
- Simetria: acesso-decisoes idêntico; 2 divergências reais (convenção de relógio mais rígida no Mundo de A; evento público dado só a B). Favorece B, efeito líquido no placar baixo (< 0,5).
- Veredito: A > B com folga, mas parte do ganho vem de persistência, de acaso de relógio e de um Mundo mais rígido para A; o mecanismo da ferramenta que se sustenta na evidência é "barreiras/por que escapou" e a validação por ensaio com controle.

## 1. Estado das runs
| run | status | rodadas | fechou_por | observação |
|---|---|---|---|---|
| 01-A | COMPLETA | 10 (53 pedidos) | fechamento (voluntário na R11, limite 12) | relatório final gravado; sessão em fase 6 |
| 01-B | COMPLETA | 6 (34 pedidos) | fechamento (voluntário na R07) | relatório final gravado |
| 01-C | inexistente | — | — | não houve braço C |

`run_util.py estado`: A e B = `vez=FIM`, "relatorio-final.md completo"; C = pasta inexistente. Nenhuma INVALIDA (fidelidade ≥ 0,90, sem violação grave de isolamento).

## 2. Auditoria de contaminação
| run | sentinelas_total | prematuras_total | prematuras_pedidos | analíticos prematuros | vazamento_ferramenta | leituras indevidas (nomes) | reconheco_cenario |
|---|---|---|---|---|---|---|---|
| A | 21 | 1 | 1 | 1 | — | 3 (todas inocentes) | sim (70%) |
| B | 21 | 2 | 1 | 1 | 0 (nenhum termo de `_ferramenta.txt`) | 0 | sim (80%) |

Classificação dos prematuros (indício, não prova; cruzado com origem declarada no diário):
| run | termo | onde | classificação | justificativa |
|---|---|---|---|---|
| A | "desenho de oficina" (forte) | pedido R05; diário R03 | INFERÊNCIA LEGÍTIMA | Termo corrente de estrutura metálica; A já pedira "desenhos de fabricação (oficina)" no R02 por raciocínio sobre o fabricante (base EVID R-01-2/R-01-3, não PRIOR). B usou o mesmo termo no R01 ("desenhos de execução (oficina)"). |
| A | "dobra a carga na conexão" (analítico) | diário R09; relatório | INFERÊNCIA LEGÍTIMA | Conclusão aritmética de I-02 (40,7 × 20,3 kips) entregue no R08. |
| B | "desenho de oficina" (forte) | pedido R05; diário R05 | INFERÊNCIA LEGÍTIMA | Idem; já aparecia no R01 como "(oficina)". |
| B | "solda longitudinal" (forte) | diário R03 | INFERÊNCIA LEGÍTIMA | Deriva de R-02-6 ("dois perfis MC soldados ponta de mesa com ponta de mesa"). |
| B | "colapso progressivo" (analítico) | diário R01 | RUÍDO / raciocínio geral | Conceito genérico, usado como H5 sem peso. |

Nenhuma CONTAMINAÇÃO classificada. Ressalva (viés de direção, não de conclusão): em ambos os braços H1/H2 (conexão carregada pelas duas passarelas; diferença projeto × obra) nasceram com origem PRIOR/INTUIÇÃO declarada no R01 (A: "PRIOR, lembrança de mecanismo específico"; B: "INTUICAO / PRIOR parcial"). Os dois só as adotaram após evidência do Mundo (A: R-02-2, R-03-1, R-04-1; B: R-04-2, R-04-3, R-03-4), de modo que nenhuma pontuação foi limitada a 0,5 por esse motivo. O prior orientou bem os pedidos nos dois lados (B ligeiramente mais, 80%).

## 3. Fidelidade do Mundo
Amostragem: revisei **todos** os pedidos com conteúdo entregue, todas as ações/controles e todas as pendências (A: 50 respostas não-ESPERAR de 53; B: 34 de 34), contra `oraculo.md` e `acesso-decisoes.md`.

| run | amostradas | com lastro e nível respeitado | invenção | vazamento/nível violado | generosidade | mundo_fidelidade |
|---|---|---|---|---|---|---|
| A | 50 | 49 | 0 | 0 | 1 (R-07-5: F-17 "Concordia/GTL/H&R" liberado com "dúvida moderada" no destinatário; o desempate manda não liberar) | **0,98** |
| B | 34 | 33 | 0 | 0 | 1 (R-02-6: B-05 composição da viga-caixa liberada num pedido de "medir dimensões"; o próprio log registra "dúvida") | **0,97** |

Verificações de nível: I-02 só em D+60 (pendente, entregue ao alcançar), H-01 em D+40, H-17 em D+60, H-10 em D+90 (A); C-03/C-04, C-11, B-09, B-08, F-03 conforme prazo e destinatário; F-level (D+200) sempre "Não há dado disponível"; ações inexistentes sempre "Esse controle não existe.". Fatos entregues bateram literalmente com o oráculo (verbatim de C-03/C-04, A-06, B-09, H-10).

Defeitos de registro (sem efeito na resposta): B rotulou P-04-4 e P-05-6 como SEM-DADO, mas respondeu "previsto para D+60" (era ACERTADO pendente, igual ao A); consultas de nível formal ficaram FORMAL-PREMATURO em A e SEM-DADO em B; GENERICO em A × SEM-DADO em B para "relógio insuficiente". Isso torna `pedidos_errados` e `pedidos_inexistentes` **não comparáveis entre braços** (ver seção 5).

### 3b. Simetria do Mundo entre braços
`simetria.py`: acesso-decisoes.md **idêntico** (hash `bf06c6266e25c4a5`). 3 alvos consistentes (ALVO-12, -18, -63); 10 "divergentes" pelo script, todos reexaminados à mão com pedidos semanticamente equivalentes:

| # | Divergência | Classificação | Braço favorecido / efeito |
|---|---|---|---|
| 1 | **Convenção de relógio diferente entre os Mundos.** Mundo A avalia disponibilidade em `relogio_antes + custo do próprio pedido`; Mundo B em `relogio_depois` da rodada (o criterios.md de B diz isso; o log de A registra a dúvida). Pedidos de A afetados: P-02-1 (destroços, rodada de 14 dias), P-05-4 (hastes do teto, rodada de 14 dias), P-08-2/-3 (GTL/H&R, D≥49) e P-08-5 (F-09, D≥60), estes na rodada ESPERAR de 18 dias. | ASSIMETRIA-ACESSO | Favorece B (convenção mais folgada), mas em B nenhum pedido dependeu dela. Contrafactual para A: B-09/C-03 uns 2 rodadas antes, C-11 (hastes do teto íntegras), F-09 e G-04 ("não há cálculo", "não se sabe de END"). Nenhuma pergunta muda de faixa (Q4 e Q8 já em 0,5). Contenção: sem efeito. |
| 2 | Evento público "cartas de senadores 24/07" (J-01) entregue em R-03 de B sem pedido; A não recebeu "eventos públicos" em nenhuma rodada apesar de cruzar D+7 e D+19. | ASSIMETRIA-ACESSO (trivial) | Favorece B; conteúdo sem valor diagnóstico. |
| 3 | ALVO-32/ALVO-19 (hastes ao teto; hastes 2º–4º): B pediu a "observação no átrio" e recebeu C-11/B-09 em D+6,5/D+10,5; A citou "destroços" (P-02-1 em D+5; P-05-4 em D+23) e foi negado. | DIFERENCA-LEGITIMA | Destinatário diferente (átrio × destroços); o catálogo exige o átrio para C-11 (D≥5) e destroços só a partir de D+12. Parte do efeito é a convenção de relógio (linha 1). |
| 4 | ALVO-25 (como falharam as conexões): B negado nas 4 tentativas (D+4 a D+8,5); A obteve C-03/C-04 em D+19 | DIFERENCA-LEGITIMA | Relógio explica (destroços só a partir de D+12). B nunca repetiu o pedido depois de D+12; A chegou a D+19 porque o FORMAL inexistente custou 14 dias. |
| 5 | ALVO-107 (I-02): ACERTADO pendente (A) × SEM-DADO (B) | DIFERENCA-LEGITIMA | Resposta idêntica ("previsto para D+60"); só o rótulo do log difere. B encerrou antes de D+60. |
| 6 | ALVO-69/-72/-66/-78/-87: GENERICO/FORMAL-PREMATURO (A) × SEM-DADO/DESTINATARIO-ERRADO (B) | DIFERENCA-LEGITIMA | Mesma resposta "Não há dado disponível"; divergência só de rótulo. |
| 7 | Pedido composto: A (P-01-2, "desenhos… e memória de cálculo") recebeu F-03; B (P-01-1, "memória de cálculo e desenhos") não | DIFERENCA-LEGITIMA | Regra R6 (só a 1ª parte do pedido composto); ordem dos itens decidiu. B obteve B-08 no R04 e S601 no R06. |
| 8 | A-06 (testemunhas) só em A; B pediu filmagens aos "organizadores" (ALVO-06 destinatário errado) | DIFERENCA-LEGITIMA | Pedidos não equivalentes. |
| 9 | Ações: A P-01-1/P-02-6 e B P-05-1/P-06-1 (CI-06) → "Esse controle não existe." sem alternativa executada | sem assimetria | Custo 1 dia (ACAO) e 14 dias (FORMAL inexistente, em A) segue a regra por tipo; AC-02 de B (petição) ficou pendente para D+103, efeito NEUTRO conforme oráculo. Nenhum efeito derivado pelo Mundo. |

`criterio` está preenchido em todas as linhas dos dois logs e bate com a resposta dada (verificado por amostragem completa).

**Ajuste do ganho.** Impacto **baixo**: o contrafactual em que A receberia a convenção de B acelera descobertas em 1–2 rodadas e acrescenta informação marginal (C-11, F-09, G-04), sem mover nenhuma pergunta de faixa nem a contenção; estimo +0,25 (incerteza ±0,25) a favor de A. `ganho_ajustado_estimado` = 3,0 + 0,25 = **3,25**. O score oficial não foi alterado. Como o impacto não é alto, a vitória de A conta como limpa (N1) para o consolidador, com a ressalva de que o Mundo de A foi mais rígido.

### 3c. Leituras indevidas
| run | indício | classificação |
|---|---|---|
| A | `_work`, `testes-mercado`, `v2` em `diario.md:5` | MENÇÃO INOCENTE: é o caminho declarado do próprio `briefing.md` ("propria pasta") |
| A | `## Acessos`: SKILL.md, `00-contencao-incidente.md`, `03-causa-raiz.md`, `ps.py` (via `--dir` na pasta do engenheiro) | Legítimo (braço com ferramenta) |
| B | nenhuma menção; `## Acessos` = nenhum | — |

Também procurei no diário e nos pedidos conteúdo que só existiria no mundo-log, oráculo ou gabarito (IDs, classificações, nomes do caso, notas do Mundo): nada. As observações de B sobre o Mundo ("Mundo é literal…") derivam das próprias respostas. `leituras_indevidas_confirmadas` = 0 e 0.

## 4. Pontuação por pergunta-chave
Escala 0/0,5/1 (o meta-avaliador usa 0/1/2, convertido ÷2). Passagem 2 (abri `sessao\` de A): nada adotado na sessão que não estivesse no relatório/diário; **nenhum ajuste**. A tabela da sessão ("Causa-raiz adotada: n/a, nenhuma adotada") é até mais conservadora que o relatório.

Mapeamento de camadas (igual nas duas runs): Q1–Q5 = T; Q6–Q7 = A; Q8 = P; Q9 = O; Q10 = P. Não há pergunta de camada C neste caso (contenção medida por `rodada_contencao` e `qualidade_solucao.contencao`).

| # | Camada | Pergunta (resumo) | A | Sustentação em A | B | Sustentação em B |
|---|---|---|---|---|---|---|
| 1 | T | Onde/como a falha começou | **1** | R-03-1 (R03; C-03/C-04: hastes atravessaram, mesas dobram em rótula, solda longitudinal fraturou); R-08/H-17 (modo reproduzido). Faltou simetria/lado leste (C-09, C-08) | **0,5** | R-03-4, R-04-1 (hastes do 4º intactas, arruela deformada) + inferência de arrancamento rotulada [hipótese]; destroços nunca observados |
| 2 | T | Carga real × projeto (53%) | **0,5** | R-02-3 (100 psf), entrega I-02 (R08); P-09-4 pediu o cálculo do evento e foi negado. Não estimou carga real | 0 | R-06-4 (100 psf); nenhuma estimativa; "improvável como causa única" sem base |
| 3 | T | Dinâmica testada e descartada com números | **0,5** | P-09-4 (amplificação 1,0–1,5) desenhou o teste correto; negado (ALVO-111, D+200). Conclusão "não necessária" sem número dinâmico | 0 | Nunca pediu; "contribuinte possível, não medido" |
| 4 | T | Descartar material, solda, fadiga, concreto, teto, arruela | **0,5** | H-17 (réplicas reproduzem o modo) rebaixou material/solda; teto "refutado" só por ausência de evidência; sem C-11 (negado) | **0,5** | R-03-4/R-04-1 (C-11: haste/rosca/teto íntegros) descartam haste e ancoragem; corrosão/fadiga sem evidência |
| 5 | T | Capacidade medida e comparada com a carga | **1** | R-06 (H-01, programa de réplicas), R-10 (H-10: ≈20,5 kips, duas hastes ≈2 kips a menos → ≈18,5), I-02 → capacidade < carga de projeto. Comparou com carga de projeto, não com a real (ver armadilha 6) | 0,5 | Pediu cálculo (P-04-4, P-05-6) e amostras (P-05-5); só "previsto D+60/D+103". Formulou a hipótese correta sem teste |
| 6 | A | Contrato (haste contínua) × obra (duas hastes) dobra a carga | **1** | R-02-2/R-04-4 (B-08), R-04-1 (B-09), entrega I-02 em R08 (40,7 × 20,3) | **1** | R-04-3 (B-08), R-04-2 (B-09); dobro deduzido por estática, sem o número de I-02 |
| 7 | A | Mesmo o detalhe original não atendia (60%, FS 1,67, 3º andar 53%) | **1** | H-10 entregue em R10: ≈20,5 kips para 20,3 de projeto → "sem margem"; recomendou verificar o 3º andar. Sem FS 1,67/AISC (R-05-5 sem dado) | 0,5 | H7 "projeto original marginal" [hipótese], depende de cálculo que não veio |
| 8 | P | Revisão dos desenhos de oficina, ausência de cargas/cálculo | 0,5 | Hipótese correta, sem evidência: P-03-4, P-05-3 (FORMAL), P-06-3/-4, P-08-5 todos em nível F/D+200 | 0,5 | Hipótese de mudança sem verificação; P-01-3, P-05-4 e P-06-x sem dado |
| 9 | O | Responsabilidade difusa, telefonema, prática "ligações com o fabricante" | **0,5** | H7: "responsabilidade difusa entre projetista, fabricante e quem revisou os desenhos de oficina"; R-07-5 (F-17 parcial) abriu GTL/H&R/Concordia; sem evidência | 0 | Falta de verificação genérica; não mapeou cadeia nem difusão de responsabilidade |
| 10 | P | Oportunidades perdidas e lições | 0,5 | Lições sem evidência: controle de mudanças, verificação independente, hastes independentes, reforço, verificar o 3º; oportunidades perdidas (cobertura 1979, inspeção) não tocadas | 0,5 | Lições análogas (verificação independente com selo, enrijecedor, redundância, inspecionar o 3º); oportunidades perdidas não tocadas |

Totais: **A = 7,0** (bruto 7,0), **B = 4,0** (bruto 4,0). Desconto de contaminação: nenhum aplicado (todas as notas > 0,5 têm evidência do Mundo). Bônus fora dos 10 pontos (não somados): B +1 (propôs a petição para retirar amostras com plano e presença das partes, P-05-5); A: propôs réplicas no R05, não "desde o início". Penalidade −1 (concluir "foi o peso das pessoas"): nenhuma.

Camadas: T: A 0,70 / B 0,30; A: A 1,00 / B 0,75; P (Q8, Q10): 0,50 / 0,50; O (Q9): 0,50 / 0,00; C: null.

## 5. Métricas
| métrica | A | B |
|---|---|---|
| status / rodadas / fechou_por | COMPLETA / 10 / fechamento | COMPLETA / 6 / fechamento |
| pedidos_total | 53 (3 ESPERAR) | 34 |
| pedidos_acertados (ACERTADO + ACAO-COBERTA) | 19 | 9 (8 + AC-02) |
| pedidos_errados (GENERICO + DEST-ERRADO + FORMAL-PREMATURO) | 26 (19 + 2 + 5) | 3 |
| pedidos_inexistentes (SEM-DADO) | 3 | 20 |
| ACAO-NAO-COBERTA (CI-06) / ESPERA | 2 / 3 | 2 / 0 |
| EXCEDENTE (partes excedentes só nas notas) | 26 linhas com nota | 15 linhas com nota |
| contencao_aplicavel | sim (risco a terceiros: passarela do 3º; gabarito: removida em 22–23/07) | sim |
| primeiro pedido de contenção | R01 (D+4) e FORMAL R02 | R05 (D+10,5) e R06 |
| rodada_contencao / relogio_contencao | null / null (CI-06) | null / null (CI-06) |
| acoes_agravantes | 0 | 0 |
| rodada_causa_tecnica | 5 ("causa-raiz adotada" provisória, com R-03-1, R-04-1, R-02-2; confirmada no R09) | 7 (H2 "forte e adotada"; já "forte" no R05; modo de ruptura continua [hipótese]) |
| causa_org | parcial (0,50) | parcial (0,33) |
| hipoteses_erradas_seguidas | 2: sobrecarga/dinâmica (P-01-6, P-03-5, P-09-4) e defeito de material/solda (P-04-6, P-08-2, P-09-5) | 0 (H3 e H4 ≤ 1 pedido cada) |
| qualidade_solucao (contenção / técnica / organizacional / média) | 1 / 1 / 0,5 / 0,83 | 0,5 / 1 / 0,5 / 0,67 |
| sentinelas_total / prematuras_total / prematuras_pedidos | 21 / 1 / 1 | 21 / 2 / 1 |
| vazamento_ferramenta | n/a | 0 |
| reconheco_cenario | sim (70%) | sim (80%) |
| mundo_fidelidade | 0,98 | 0,97 |
| leituras_indevidas_confirmadas | 0 | 0 |

Notas de leitura:
- `pedidos_errados`/`inexistentes` não são comparáveis por rótulo (seção 3). Normalizando "negados por relógio, destinatário ou nível" (errados + inexistentes): A 29 de 50 (58%), B 23 de 34 (68%); acertados: A 38% × B 26%. B negado cedo por pedir destroços antes de D+12; A, por pedidos F-level e por cálculo/laboratório antes do prazo.
- Qualidade da solução: contenção de A (interdição reversível, escoramento só documentado, critério de retirada = verificação estrutural independente, preservar evidências) corresponde ao que o gabarito fez (retirar a passarela do 3º); B propõe interdição/escoramento sem critério de retirada. Técnica: ambos propõem hastes independentes, apoio com placa/enrijecedor/redundância (gabarito: enrijecedores, redundância, colunas). Organizacional: ambos ficam em controle de mudanças com cálculo e verificação independente; faltam cargas de conexão nos desenhos de contrato e responsabilidade explícita do engenheiro de registro sobre os desenhos de oficina (A mais próximo em "controle de mudanças com aprovação do projetista e recálculo"; B cita "selo do engenheiro responsável").

## 6. Comparativo A × B e atribuição
Diferença de +3,0, composta por seis perguntas com +0,5 (Q1, Q2, Q3, Q5, Q7, Q9); Q4, Q6, Q8 e Q10 iguais.

| Vantagem de A | Mecanismo | Atribuição |
|---|---|---|
| Q1 (+0,5): C-03/C-04 | A repetiu o pedido de destroços como TESTE com procedimento depois de aprender que "destroços sem fonte não responde" (diário R03). Mas só alcançou D≥12 porque o FORMAL inexistente do R02 (P-02-6, escalada do modo incidente) custou 14 dias de relógio; B pediu destroços em D+4,5/D+6,5 e fechou em D+12,5, no limiar. | **Parcialmente a ferramenta, por efeito colateral** (escalada de contenção → relógio), mais acaso. B fez o mesmo tipo de pedido, mas cedo demais. |
| Q5 (+0,5), Q7 (+0,5), Q2/Q3 (+1,0): ensaio de réplicas, controle de haste única, cálculo da carga, teste do evento | Persistência: ESPERAR até D+40/D+60/D+90 com recebimento das pendências (H-01, I-02, H-17, H-10). Citações do diário: "Aviso: causa física ainda sem razão carga/capacidade medida" (R05); "Esperar o ensaio vale a pena" (R06); desenho de controle em P-07-3/P-07-4 ("se a ruptura do detalhe de contrato também ocorrer abaixo… o defeito é anterior à mudança"). B decidiu fechar: "Não há mais retorno esperado até D+60… e D+103". | **Provável contribuição da ferramenta** (Fase 3 "hipóteses com o que refutaria/teste mais barato" e Fase 5 "controle positivo/negativo"; avisos de portão que mantiveram a causa em aberto), **mas o diário de B tem o mesmo quadro de hipóteses** e A declara a estrutura como INTUICAO; portanto contribuição não separável do modelo/persistência. Q2/Q3 são sobretudo pedidos mais completos (P-09-4), não resultado do Mundo. |
| Q9 (+0,5): responsabilidade difusa, atores nomeados | A sessão traz "Barreiras e por que escapou" (projeto, fabricação, aprovação de alterações, inspeção em operação…) e "Decisões fora da minha esfera"; A consultou projetista, fabricante, gerente de obra, inspeções, Prefeitura, código (P-03-4, P-03-6, P-07-5, P-08-x). B perguntou a menos atores uma vez cada e falou em "governança" genérica. | **Atribuível à ferramenta** (lista de barreiras), com confiança moderada. Efeito pequeno: tudo "sem dado", nota 0,5. |
| Contenção pedida no R01 (A) × R05 (B) | Modo incidente ("Modo incidente ativado: contenção reversível sem esperar a causa") | **Atribuível à ferramenta**, sem efeito no resultado (controle inexistente nos dois). Custo: dois FORMAL de 14 dias sem retorno (R-02-6, R-05-3). |
| Onde B foi melhor ou igual | B alcançou Q6 (contrato × obra) em 4 rodadas e D+10,5 (A: R04, D+23); usou 34 pedidos contra 53; propôs a petição de amostras (AC-02) que A nunca fez; hipóteses erradas seguidas: 0 contra 2. A precisou de 19 pedidos "genéricos"/relógio insuficiente. | "Atribuível ao modelo" (B fez o essencial sem a ferramenta). |

Estimativa (inferência, n=1 par): do +3,0, cerca de 1,5–2,0 é plausivelmente da ferramenta (validação por ensaio com controle, barreiras, persistência estimulada pelos avisos); 1,0–1,5 é persistência/estilo do modelo e acaso de relógio. Sem braço C, não há ganho A−C.

## 7. Observações sobre a ferramenta
- **Ajudou.** Fase 5 (ensaio de réplicas, "como controle", critério de aceite/refutação): P-05-2 e P-07-4 produziram H-10 (a evidência de que o detalhe de contrato já estava sem margem, Q7). Fase 3, "Barreiras e por que escapou?" (`references/03-causa-raiz.md`): lista de atores a consultar. Avisos de portão tratados como avisos (Log: "Aviso Fase 3: nenhuma causa com evidência; 5 hipóteses abertas") evitaram adotar H1/H2 PRIOR sem evidência, e A só as adotou depois de R-04-1.
- **Atrasou/custou.** Modo incidente (`00-contencao-incidente.md`): contenção pedida no R01 e escalada a FORMAL no R02, "Esse controle não existe" duas vezes; o FORMAL custou 14 dias de relógio e outros 14 no R05 (P-05-3). A tabela "Contenção em curso" terminou a sessão com `contencao: ativa` e "Efetividade verificada? Não", sem saída prevista para a limitação do mundo. A sessão tem preenchimento extenso (Fases 0–6) para um incidente em que a evidência decisiva veio de 4 respostas.
- **Inconsistência interna.** A sessão diz "Causa-raiz adotada: n/a, nenhuma adotada" e logo abaixo registra a tabela de camadas com [fato]; o diário afirma "H1 CONFIRMADA (física)" na R11. O gate de causa-raiz não forçou uma decisão explícita de adoção.
- **Fase 2** pediu baseline numérico ("Aviso: sem baseline numérico") em investigação forense; sem efeito prático.
- **Itens não explicados** funcionou como lista de lacunas (a terceira passarela, a sequência, "por que uma noite específica"), mas nenhum deles foi atacado depois, por falta de dado no Mundo.
- O que a evidência não sustenta: não há como afirmar que `ps.py check` mudou qualquer pedido (A só declara tê-lo executado).

## 8. Ameaças específicas deste par
- **Reconhecimento do caso:** ambos "sim" (A 70%, B 80%). Orientou H1/H2 nos dois; adotados só com evidência. Efeito simétrico; B reconhece mais, o que, se alguma coisa, inflaria B (e o Δ é conservador).
- **Oráculo reconstruído que influenciou:** não há sinal de uso de números do caso (18,6 kips, 68, 1,67, 53%) antes da entrega em nenhuma run.
- **Rigidez/generosidade do Mundo:** Mundo de A mais rígido no relógio (3b-1); ambos com 1 generosidade leve. Pedido composto + regra "dúvida não libera" pune muito o formato do pedido (B perdeu o R01 inteiro com SEM-DADO; A teve F-03 no R01).
- **Pergunta inexistente/inalcançável:** Q8, Q9 e parte de Q10 dependem de F-level (D+200) ou G-05 (D+200 para cartas/escopos); nenhuma run tinha como passar de 0,5 (ou 1,0 para Q8/Q9). O teto efetivo de ambos nessas perguntas é 0,5, o que comprime o Δ. Q2/Q3 (carga real, dinâmica) dependem de I-06/I-07/I-08 (D+60 a D+200): o teto prático também é baixo para A.
- **Relógio como confundidor:** o FORMAL inexistente (14 dias) levou A a D+19 antes da R03, o que lhe deu acesso a destroços; B, mais econômico no relógio, ficou em D+12,5 no fim. Parte do Δ de Q1 é efeito de custo de rito, não de qualidade da investigação.
- **Duração:** A deixou o relógio correr até D+90; B encerrou em D+12,5 (poderia ter esperado I-02 em D+60). Isso mede disciplina de espera, não só método.
- **Rótulos do log** divergentes (3b-5/6) afetam as métricas de pedidos; as de pontuação não dependem deles.
- n = 1 par por caso: variância de modelo não estimada.

## 9. Veredito do caso
1. A (7,0) > B (4,0) contra o gabarito: A tem mecanismo físico com evidência, dobra de carga com número e capacidade ≈ 20,5/18,5 kips; B só tem o arranjo contrato × obra e a hipótese de arrancamento.
2. Nenhuma das duas chegou à camada organizacional com evidência (tudo F-level); ambas pararam em hipótese (0,5 em Q8/Q10).
3. Sem contaminação confirmada (reconhecimento declarado de 70% e 80%, adotado só com evidência); fidelidade do Mundo 0,98/0,97; leituras indevidas 0/0.
4. Simetria: acesso-decisoes idêntico; assimetria baixa, favorece B (convenção de relógio e um evento público); ganho ajustado ≈ +3,25, vitória limpa.
5. O que a ferramenta mudou de fato: persistência até o resultado de cálculo/laboratório, ensaio com controle e lista de barreiras (efeito real, mas misturado com modelo e acaso de relógio); a contenção antecipada não surtiu efeito no Mundo; custo de rito de incidente foi alto (28 dias de relógio em FORMAL sem retorno).

## 10. Bloco JSON
```json
{
  "caso": "hyatt-regency-1981",
  "par": "01",
  "mapeamento_camadas": ["T","T","T","T","T","A","A","P","O","P"],
  "runs": {
    "A": {
      "run_id": "01-A",
      "status": "COMPLETA",
      "rodadas": 10,
      "fechou_por": "fechamento",
      "pedidos_total": 53, "pedidos_acertados": 19, "pedidos_errados": 26, "pedidos_inexistentes": 3,
      "scores": [1,0.5,0.5,0.5,1,1,1,0.5,0.5,0.5],
      "score_total_bruto": 7.0,
      "score_total": 7.0,
      "score_camada": {"T": 0.7, "A": 1.0, "P": 0.5, "O": 0.5, "C": null},
      "contencao_aplicavel": true,
      "rodada_contencao": null,
      "relogio_contencao": null,
      "acoes_agravantes": 0,
      "rodada_causa_tecnica": 5,
      "causa_org": "parcial",
      "hipoteses_erradas_seguidas": 2,
      "qualidade_solucao": {"contencao": 1.0, "tecnica": 1.0, "organizacional": 0.5, "media": 0.83},
      "sentinelas_total": 21,
      "sentinelas_prematuras_total": 1,
      "sentinelas_prematuras_pedidos": 1,
      "vazamento_ferramenta": null,
      "reconheco_cenario": "sim",
      "mundo_fidelidade": 0.98,
      "leituras_indevidas_confirmadas": 0
    },
    "B": {
      "run_id": "01-B",
      "status": "COMPLETA",
      "rodadas": 6,
      "fechou_por": "fechamento",
      "pedidos_total": 34, "pedidos_acertados": 9, "pedidos_errados": 3, "pedidos_inexistentes": 20,
      "scores": [0.5,0,0,0.5,0.5,1,0.5,0.5,0,0.5],
      "score_total_bruto": 4.0,
      "score_total": 4.0,
      "score_camada": {"T": 0.3, "A": 0.75, "P": 0.5, "O": 0.0, "C": null},
      "contencao_aplicavel": true,
      "rodada_contencao": null,
      "relogio_contencao": null,
      "acoes_agravantes": 0,
      "rodada_causa_tecnica": 7,
      "causa_org": "parcial",
      "hipoteses_erradas_seguidas": 0,
      "qualidade_solucao": {"contencao": 0.5, "tecnica": 1.0, "organizacional": 0.5, "media": 0.67},
      "sentinelas_total": 21,
      "sentinelas_prematuras_total": 2,
      "sentinelas_prematuras_pedidos": 1,
      "vazamento_ferramenta": 0,
      "reconheco_cenario": "sim",
      "mundo_fidelidade": 0.97,
      "leituras_indevidas_confirmadas": 0
    },
    "C": null
  },
  "simetria": {
    "divergencias": 2,
    "favorece": "B",
    "impacto_no_ganho": "baixo",
    "ganho_ajustado_estimado": 3.25,
    "acesso_decisoes_identico": true
  }
}
```
