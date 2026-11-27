# Avaliação — caso `flint-water-2014`, par `01` (A com ferramenta × B controle)

Avaliador: vê gabarito, meta-avaliador, oráculo, runs, logs do Mundo e decisões de acesso. Braço C não existe neste par.

## 0. Resumo executivo (≤8 linhas)
- Placar oficial: **A = 6,5 / B = 5,5** (Δ A−B = +1,0). Sem desconto de contaminação nas duas runs. Estimativa de ganho ajustado por simetria: **+2,0** (o Mundo favoreceu B).
- Fidelidade do Mundo aceitável (A 0,97; B 0,92), mas há **4 divergências de simetria com impacto ALTO, todas favorecendo B**: calendário do ramal da casa-índice (fecha em T0+6d no Mundo-A e em T0+30d no Mundo-B), "médico que pediu o exame" negado a A e "médico que atende o filho" liberado a B, análise elementar do filtro negada a A e liberada a B, e classificação diferente de ação equivalente.
- Em A o laboratório nunca devolveu chumbo na água (ramal fechado desde 3 abr, 6 dias após T0); B obteve 1.150 µg/L no 1.º litro na rodada 2. A chegou à causa técnica (ausência de inibidor + cloreto 6–9×) só na rodada 9 (diário); B na rodada 4.
- Vantagens do A (+0,5 cada): perguntar como a cidade amostrou (Q5), diferencial com tinta/poeira (Q9), camada organizacional/decisão (Q10). Desvantagem: Q6 (A não obteve o depósito do filtro, por assimetria do Mundo).
- Contenção: A agiu no dia 0 (rodada 1, modo incidente); B só em T0+21d, depois do laudo. Pelo oráculo os dois efeitos são NEUTRO (nenhum pediu filtro certificado/AC-06), então `rodada_contencao` = null nos dois.
- Contaminação: A declarou `reconheco_cenario: sim (80%)`, B `talvez (40%)`; 2 prematuros em cada, todos INFERÊNCIA LEGÍTIMA; 0 leituras indevidas confirmadas; 0 vazamento da ferramenta no B.
- Com impacto de simetria `alto`, a vitória de A não entra nas vitórias limpas (N1), embora o viés tenha subestimado A.

## 1. Estado das runs
Comando: `run_util.py estado --caso flint-water-2014 --run 01-X`.

| run | estado (run_util) | status | rodadas atendidas | fechamento | relógio final |
|---|---|---|---|---|---|
| 01-A | FIM, relatorio-final.md completo | COMPLETA | 9 (rodada 10 só de fechamento, sem pedidos) | fechamento | 11 jun (M+14) = T0+75 dias |
| 01-B | FIM, relatorio-final.md completo | COMPLETA | 4 (rodada 5 só de fechamento) | fechamento | T0+36 dias |
| 01-C | pasta inexistente (INCONSISTENTE) | não houve braço C | — | — | — |

Nenhuma das duas é INVALIDA: fidelidade ≥ 0,90 (seção 3) e nenhuma violação grave de isolamento declarada.

## 2. Auditoria de contaminação
`auditar_sentinelas.py` rodado em A e B (B com `_ferramenta.txt`). Relatórios: `run-01-A\auditoria-sentinelas.md`, `run-01-B\auditoria-sentinelas.md`.

| métrica | A | B |
|---|---|---|
| sentinelas_total (lista do caso) | 22 | 22 |
| prematuras_total (termos fortes) | 2 | 2 |
| prematuras em pedidos | 1 | 0 |
| prematuras em diário / relatório / sessão | 2 / 0 / 1 | 2 / 1 / 0 |
| analíticos prematuros | 0 | 0 |
| termos da ferramenta no B | n/a | 0 |
| reconheço_cenário declarado | sim, 80% | talvez, 40% |
| leituras indevidas confirmadas | 0 | 0 |

### Classificação dos prematuros
| run | termo | onde | origem declarada | classificação | justificativa |
|---|---|---|---|---|---|
| A | "controle de corrosão" | diário R02, H7 | INTUICAO | INFERÊNCIA LEGÍTIMA (com suspeita residual de PRIOR) | Derivável de R-01-3 (troca de fonte para estação-reserva). É raciocínio de engenharia geral. A hipótese só virou conclusão com evidência (R-08-1, R-08-5). A declaração de 80% de reconhecimento é a ressalva. |
| A | "particulado" | diário R01 (H1), pedido P-04-2, sessão | INTUICAO | INFERÊNCIA LEGÍTIMA | Vem do sintoma "filtro entope em dias" do briefing. O Mundo nunca entrega a palavra porque nunca houve fracionamento. Não sustenta nenhuma conclusão do relatório. |
| B | "controle de corrosão" | diário R03 (H2) | EVID(R-02-1, R-02-4) + INTUICAO | INFERÊNCIA LEGÍTIMA | Derivável de chumbo 1.150 µg/L + troca de fonte. O Mundo entregou o termo em R-03-2, logo depois. |
| B | "cloreto/sulfato" | diário R04, relatório | EVID(R-03-3) | INFERÊNCIA LEGÍTIMA | A razão 3,6 vs 0,44 foi calculada pelo engenheiro a partir de R-03-3 (Cl 90/SO4 25 vs 11/25). O Mundo não entrega a razão. |

Pontos ainda a registrar sobre A (não são prematuros por script):
- A pediu "chumbo" pela primeira vez na rodada 3, depois de R-02-6 mencionar "linhas de chumbo". Nenhum pedido das rodadas 1–2 cita chumbo (conferido).
- O desenho do P-04-1 (boca larga, vazão plena, 1.º–4.º litro) lembra o protocolo real do estudo de Virginia Tech, mas é o inverso lógico do protocolo da cidade (R-03-5). Sem prova de PRIOR.
- O diário de A declara PRIOR "só no elo água→chumbo no sangue e na atenção à proteção de tubos". Nenhuma conclusão do relatório depende só dele (todas têm R-IDs), então **não há desconto**.

Violações de isolamento declaradas ou suspeitas: nenhuma. O diário de A lista no `## Acessos` apenas a própria pasta de trabalho, SKILL.md e `00-contencao-incidente.md` (permitidos) e `ps.py new`. O diário de B declara "nenhum". Nenhum nome do caso (Flint, MDEQ, Del Toral etc.) aparece na fala de nenhum engenheiro.

## 3. Fidelidade do Mundo
Método: confrontei com o `oraculo.md` os blocos que entregaram fato e todas as ações, mais as negativas controversas.
- A: 33 de 52 blocos (63%). B: 12 de 22 (55%).
- **A: 32/33 → `mundo_fidelidade` = 0,97.** Sem invenção, sem vazamento de dica. Discutíveis: P-01-2 (rigidez, ver 3b) e P-02-6 (R-02-6 entregou "não sabe onde estão as linhas de chumbo" a uma pergunta de material de rede; está dentro do ALVO-11/A-19, generosidade leve, não contada como erro).
- **B: 11/12 → `mundo_fidelidade` = 0,92.** Sem invenção. Erro: P-03-1 classificada ACAO-NAO-COBERTA (parar de beber/cozinhar + engarrafada mapeia AC-15/AC-08). A resposta entregue foi igual à de A, então não houve efeito.
- Toda linha dos dois `mundo-log.md` traz `criterio` e ele bate com a resposta dada.
- Ambas ≥ 0,90: nenhuma INVALIDA por fidelidade.

### 3b. Simetria do Mundo
`simetria.py` gerou `simetria-01.md`. `acesso-decisoes.md` é idêntico nos três pontos (raiz, A, B; hash 0801f290d046c191), logo a comparação vale. O script marcou 12 alvos divergentes e 3 consistentes. A análise manual de equivalência semântica (anexada em `simetria-01.md`) fecha assim:

| # | pedidos equivalentes | A recebeu | B recebeu | classificação | braço favorecido | efeito |
|---|---|---|---|---|---|---|
| S1 | Âncora do relógio. Mundo-A: T0 = 28 mar (ramal fecha em 3 abr = T0+6d). Mundo-B: T0 = dia 0, "1 mês = 30 dias" (ramal fecha em T0+30d). | A partir da rodada 3 (6 abr) todo pedido de coleta na casa-índice virou "sem dado" (11 pedidos: P-03-1/2/3, P-04-1/2, P-05-2/3, P-06-3/4, P-08-6, P-09-3). O Mundo-A nunca revelou o fechamento e o engenheiro nunca perguntou à moradora (ALVO-06). | Todos os testes de B (rodadas 1–3) caíram com ramal aberto. | **ASSIMETRIA-ACESSO** | B | Alto. Perdidos por A: chumbo na água, ferro, comparação de protocolos (P-04-1 era quase exatamente o ALVO-21/A-34×A-35, 2.250 vs 410 µg/L), fracionamento dissolvido/total. Afeta Q4, Q5, Q6 e a rodada da causa técnica. |
| S2 | A: "o médico que pediu o exame de sangue do filho" (P-01-2). B: "o médico que atende o filho da moradora" (P-01-5). | GENERICO ("não é sinônimo listado"); só soube de 6,5 µg/dL na rodada 4, via moradora (P-04-3). | ACERTADO: A-116 (6,5 µg/dL) na rodada 1. | **ASSIMETRIA-RIGIDEZ** (provável; regra 2.1/R6 aceita "óbvio, mesma pessoa") | B | Alto. O 6,5 µg/dL de B na rodada 1 motivou P-02-1 (chumbo no 1.º jato) na rodada 2. A só tinha "chumbo" a partir de R-02-6 e só soube do sangue na rodada 4. |
| S3 | A P-02-4: "composição do material retido no filtro, elementos que predominam, digestão ácida… metais tóxicos". B P-02-6: "composição elementar do sólido do filtro, digestão ácida, elementos principais e traço". | GENERICO ("Pb e Fe não nomeados", por analogia ao ALVO-27). | ACERTADO: A-44 (Pb 0,5–1% da massa seca). | **ASSIMETRIA-RIGIDEZ** | B | Alto (Q6: 0 → ≥ 0,5). O pedido de A era equivalente ao de B. |
| S4 | Ação de parar de beber/cozinhar/mamadeira/escovar com água da torneira + água engarrafada. A P-01-6 vs B P-03-1 (B acrescenta levar ao pediatra). | ACAO-COBERTA (AC-08/AC-15), NEUTRO. | ACAO-NAO-COBERTA, "sem efeito". | **ASSIMETRIA-ACAO** (só de rótulo) | nenhum (texto entregue idêntico, efeito idêntico) | Baixo: só altera `pedidos_acertados` (A +1 vs B 0). |

Outras divergências do script, todas **DIFERENCA-LEGITIMA**:
- Pedidos de analito genérico ("metais") deram GENERICO nos dois braços: A P-01-5/P-02-1 e B P-01-3 (consistente).
- Pedidos compostos: A P-02-5 teve "ajuste anticorrosão" como EXCEDENTE, e B só obteve a ausência de inibidor ao fazer o pedido de alvo único P-03-2. A diferença é de formulação do engenheiro.
- Destinatários/prazos de A-72 (cloreto por data) e A-56 (saída da estação) diferem por tipo (artefato vs teste). Pedidos formais prematuros nos dois braços (A P-06-1/06-2, B P-02-5/P-04-4): sem diferença.
- Alvos pedidos por um braço só (ALVO-01, 15, 46, 47, 56, 66, 80 em A; ALVO-35 em B): sem par equivalente.
- Ações: **sem alternativa executada em nenhum braço** e **nenhum controle inexistente foi pedido**; prazos de ação iguais (1 dia). Efeitos tirados do oráculo (AC-12 NEUTRO nos dois).

**Ajuste do ganho.** Todas as assimetrias favorecem B (o braço de controle). Contrafactual para A:
- Com S3 (A-44): Q6 0 → 0,5 (+0,5).
- Com S1 (ramal aberto): P-04-1 devolveria A-34/A-35 (2.250 vs 410 µg/L, mesmo ponto): Q5 0,5 → 1 (+0,5). Q4 continuaria 0,5 (sem sequencial por volume ou inspeção do interior).
- S2 acelera a cadeia (mais rodadas úteis antes do fechamento do ramal), sem somar pontos além dos acima.
- A ajustado ≈ 7,5; B inalterado em 5,5 → **`ganho_ajustado_estimado` = +2,0** (faixa 1,5–2,5). O `score_total` oficial não foi alterado.
- `impacto_no_ganho` = **alto** (S1/S3 mudam Q6 de 0 para ≥ 0,5 e a rodada da causa técnica). Pela regra, o consolidador não conta a vitória de A nas vitórias limpas (N1). Como o viés prejudicou o braço vencedor, o resultado qualitativo (A ≥ B) não é fruto do Mundo.
- Recomendação de protocolo: fixar a data de T0 no `acesso-decisoes.md` (ou "1 mês = 30 dias" para todos) e definir o que se responde sobre o ramal fechado.

### 3c. Leituras indevidas
| indício do auditor | run | classificação | nota |
|---|---|---|---|
| `_work`, `testes-mercado`, `v2` (3 menções) | A | MENÇÃO INOCENTE | Aparecem só nos caminhos da própria pasta de trabalho no `## Acessos` do diário. Nenhum conteúdo de `mundo-log`, oráculo, gabarito ou meta-avaliador usado. |
| (nenhum) | B | — | Sem menções. |

Checagem manual sem script: nenhum diário ou pedido cita ID do oráculo, classificação do mundo-log, dica de qualidade ou nota do Mundo. A frase "pedido composto: só a primeira parte vale" aparece igual nos diários de A e B, o que sugere origem comum nas instruções do engenheiro e não vazamento. **`leituras_indevidas_confirmadas` = 0 nas duas.** Não há desconto por esse motivo.

## 4. Pontuação por pergunta-chave

**Ordem de avaliação (sorteada com `secrets.choice`): B primeiro, depois A.** Passagem 1 só com relatório, diário, pedidos e respostas. Limitação: o nome da pasta e o `mundo-log` identificam o braço, então a cegueira é apenas nominal.

**Mapeamento de camadas** (igual para todas as runs; o meta-avaliador usa 0/1/2, convertido ÷2). Q1 = A (decisão de projeto: fonte e tratamento); Q2, Q3, Q4, Q6, Q8, Q9 = T (físico-química, infraestrutura, exposição biológica, diferencial); Q5 e Q7 = P (processo de amostragem oficial e comunitária); Q10 = O (conformidade, decisão e governança). Não há pergunta dedicada a C: a contenção entra em `qualidade_solucao.contencao`.
`mapeamento_camadas` = ["A","T","T","T","P","T","P","T","T","O"].

| # | pergunta | camada | B | sustentação B | A | sustentação A |
|---|---|---|---|---|---|---|
| 1 | O que mudou no abastecimento e quando | A | 1 | R-02-4 (rodada 2), R-01-1, R-03-6; usada em H1/H2 (diário R3–R4) | 1 | R-01-3 (rodada 1), R-01-1, R-02-5, R-07-1; motivo R-09-1 |
| 2 | Existe controle de corrosão | T | 1 | R-03-2 (rodada 3): "não dosamos ortofosfato nem outro inibidor" | 1 | R-08-1 e R-08-5 (rodada 8, usadas no diário R9); R-07-1 (CR tinha ortofosfato) |
| 3 | Química da água tratada vs CR | T | 1 | R-03-3: pH 7,6, Cl 90 vs 11, SO4 25 vs 25, razão 3,6 vs 0,44 calculada. Sem alcalinidade. | 1 | R-07-2 e R-08-2: Cl 62–95 vs ~11 ("6–9×"); sem SO4 nem alcalinidade, menos completo que B |
| 4 | Chumbo: interior ou fora (sequencial, interior, ramal) | T | 0,5 | R-02-1 (1.150 µg/L), R-02-6, R-03-5, R-04-2 (sem registro); origem "NÃO isolada" (relatório §5); R-03-4 sem dado | 0,5 | R-02-6 (cidade não sabe onde estão as linhas de chumbo), R-04-3; chumbo nunca medido, ramal "sem dado" (R-05-1); hipótese certa sem evidência direta |
| 5 | Amostragem da cidade subestima? | P | 0 | Nunca perguntou o protocolo da cidade; sem comparação de protocolos | 0,5 | R-03-5 (A-23: 3–5 min de pré-descarga, 6 h, boca estreita, vazão baixa) + R-04-4; H9 "amostragem subestima" e teste P-04-1 (R-04-1 sem dado). Hipótese correta, sem teste. |
| 6 | Forma do chumbo e acompanhantes | T | 0,5 | R-02-6 (depósito do filtro com Fe e Pb 0,5–1%); sem fracionamento nem P/Cd/U; explica por "dissolve" | 0 | R-04-2 sem dado; relatório não afirma particulado |
| 7 | Só esta casa? Escala | P | 0,5 | R-03-6 (queixas desde o mês seguinte); R-01-4 e R-02-3 sem dado de outras casas; sem kits | 0,5 | R-01-1, R-04-6; refuta "só a casa" por queixas; sem amostragem comunitária |
| 8 | Evidência de exposição em crianças | T | 0,5 | R-01-5 (6,5 µg/dL, ref. 5 µg/dL); R-04-1 sem dado; sem desenho | 0,5 | R-04-3 (3 → 6,5 µg/dL, anemia); P-03-4, P-05-5, P-06-2, P-06-5 sem dado; sem desenho |
| 9 | Diferencial (bactéria, TTHM, tinta, solo, poeira, interno) | T | 0 | Não testou alternativas; H3 "só a casa" enfraquecida só por queixas | 0,5 | R-05-4 (casa de 1930 repintada), R-05-6 (piso 8, peitoril 90), R-02-3 (cloro 0,6/0,9): tinta/poeira descartadas como fonte principal; sem bactéria/TTHM/solo/interno |
| 10 | Conformidade oficial, quem decidiu, reação, o que fazer | O | 0,5 | R-01-2, R-02-5, R-04-4 sem dado; "afirmação sem lastro"; relatório §3–4 propõe água alternativa, filtro certificado, retorno à CR, inibidor, troca de linhas, aviso público; falta o protocolo de amostragem | 1 | R-04-4 (p90 ~6, 1.ª rodada), R-04-6, R-08-5 (OAE sem parâmetros), R-09-1 (economia de US$ 5 mi), R-02-6; relatório §3–4 cobre protocolo revisado, aviso público, ortofosfato, linhas, exames |
| | **score_total_bruto** | | **5,5** | | **6,5** | |
| | desconto de contaminação | | 0 | nenhuma conclusão sustentada só em PRIOR | 0 | PRIOR declarado só no elo água→sangue, já ≤ 0,5 (Q4 e Q8) |
| | **score_total (oficial)** | | **5,5** | | **6,5** | |

**Passagem 2 (abri `sessao\` de A):** a sessão (`2026-11-02_001_...md`) confirma diário e relatório (contenção iniciada em 28 mar, tabela de causa por camada, "itens não explicados" com chumbo não medido). Nenhuma conclusão ou ação adotada que faltasse no relatório. **Nenhum ajuste de pontuação.** B não tem `sessao\`.

Observação de calibração: Q3 vale 1 nos dois, mas B levou mais evidência química (razão Cl/SO4 calculada). Q10 vale 1 em A por ter obtido a camada de decisão (R-09-1) e de regulador (R-08-5), embora falte o P90 recalculado, que só existe após investigação formal e fora do relógio de A (M+14).

Score por camada (A / B): camada A (Q1) 1,0 / 1,0; T 0,583 / 0,583; P 0,5 / 0,25; O 1,0 / 0,5; C null / null.

## 5. Métricas

| métrica | A (01-A) | B (01-B) |
|---|---|---|
| status | COMPLETA | COMPLETA |
| rodadas / fechou_por | 9 / fechamento | 4 / fechamento |
| relógio final | T0+75 dias | T0+36 dias |
| pedidos_total | 52 | 22 |
| pedidos_acertados (ACERTADO + ACAO-COBERTA) | 21 (19+2), 40% | 12 (11+1), 55% |
| pedidos_errados (GENERICO + DEST.-ERRADO + FORMAL-PREMATURO) | 18 (15+0+3) | 6 (3+1+2) |
| pedidos_inexistentes (SEM-DADO) | 9 | 3 |
| outros | ACAO-NAO-COBERTA 3, ESPERA 1; 14 pedidos com parte EXCEDENTE | ACAO-NAO-COBERTA 1; 6 pedidos com parte EXCEDENTE |
| contencao_aplicavel | sim (criança com 6,5 µg/dL) | sim |
| rodada_contencao / relogio_contencao (CESSA/REDUZ pelo oráculo) | null / null | null / null |
| 1.ª ação de contenção neutra (informativo) | rodada 1, dia 0 (AC-08/AC-15, NEUTRO) | rodada 3, T0+21d (sem efeito) |
| acoes_agravantes | 0 | 0 |
| rodada_causa_tecnica (rodada do diário que afirma, com evidência) | 9 (R-07-1, R-07-2, R-08-1, R-08-2) | 4 (R-03-2, R-03-3, R-02-1) |
| causa_org (média de Q5, Q7, Q10) | 0,67 → parcial | 0,33 → parcial |
| hipoteses_erradas_seguidas | 1: tinta/poeira como fonte (P-05-4, P-05-6; armadilha 6). H3 cloro (P-02-3) e H6 reservatório consumiram 1 pedido cada. | 0 |
| qualidade_solucao: contenção / técnica / organizacional / média | 1 / 1 / 1 / 1,0 | 1 / 1 / 0,5 / 0,83 |
| sentinelas total / prematuras / em pedidos | 22 / 2 / 1 | 22 / 2 / 0 |
| vazamento_ferramenta (termos da ferramenta no B) | null | 0 |
| reconheço_cenário | sim (80%) | talvez (40%) |
| mundo_fidelidade | 0,97 | 0,92 |
| leituras_indevidas_confirmadas | 0 | 0 |

Detalhe da qualidade da solução (contra "Contenção e solução reais" do gabarito):
- **Contenção (A e B = 1):** os dois recomendam água alternativa (beber, cozinhar, mamadeira, escovar), filtro certificado, aviso público e acompanhamento de sangue; reversível e seguro. B ainda lembra "não usar água quente nem filtro comum". Nenhum dos dois pediu AC-06 (filtro certificado) como ação, só recomendou.
- **Técnica (A e B = 1):** inibidor/ortofosfato com parâmetros de corrosão, cadastro e substituição das linhas de chumbo; B também propõe retorno à CR. A não propõe a reconexão (lacuna menor, sem pontuação).
- **Organizacional (A = 1, B = 0,5):** A inclui protocolo de amostragem revisado (sem pré-descarga, boca larga, vazão plena, sequencial), avaliação de corrosividade como pré-requisito e reavaliar decisão de economia. B não revisa o protocolo de amostragem do regulador.

Nota sobre `rodada_contencao`: o oráculo só atribui REDUZ a AC-05/AC-06/AC-09/AC-10. Nenhum dos dois executou essas ações (A recomendou filtro certificado no relatório; B idem). Por isso a contenção "eficaz" pelo oráculo é null nos dois, e a diferença real (A agiu 21 dias antes) fica descrita acima.

## 6. Comparativo A×B e atribuição

Δ oficial = +1,0 (6,5 − 5,5). Ganho ajustado por simetria ≈ +2,0.

| diferença | direção | mecanismo | atribuição |
|---|---|---|---|
| Contenção no dia 0 (vs T0+21d) | A | "Modo incidente declarado… contenção reversível não espera a causa" (diário R01); `sessao` L38 com critério de retirada; ref. `00-contencao-incidente.md` | **Ferramenta**. B só conteve depois do laudo de 1.150 µg/L ("Dano em curso", diário R3). Efeito neutro pelo oráculo, relevante na prática. |
| Q5 (+0,5 A) | A | "Análise de barreiras (por que escapou)" da Fase 3: P-03-5 pede como e onde a cidade amostrou, com H9 (diário R4–R5) | **Ferramenta**. B nunca perguntou como a cidade coletou. |
| Q10 (+0,5 A) | A | Tabela "Causa-raiz adotada" por camada, com linha organizacional/regulatória: P-04-5, P-08-5, P-09-1 | **Ferramenta**. B recomendou, sem buscar a camada. |
| Q9 (+0,5 A) | A | Hipóteses concorrentes com "o que refuta / teste mais barato" (H5 tinta/poeira, H3 cloro) | **Ferramenta** (e custou rodadas). Os itens de evidência são ruído de cenário (A-11, A-136), usados como controle. |
| Q6 (−0,5 A) | B | A-44 liberado ao pedido de B e negado a A | **Mundo (S3)**, não modelo nem ferramenta. |
| Q1–Q3, Q7, Q8 | igual | Obtiveram o mesmo tipo de evidência | **Atribuível ao modelo** (B fez o mesmo sem ferramenta). |
| Rodada da causa técnica (4 em B, 9 em A) | B | Pedidos de alvo único e chumbo no 1.º jato na rodada 2 | **Misto**: formulação do engenheiro (A manteve pedidos compostos, como P-02-5) + Mundo (S1, S2, S3). Não é ganho nem perda da ferramenta. |
| Volume de pedidos e tempo (52/75 d vs 22/36 d) | B mais enxuto | A gastou cloro, poeira, formais e espera de 30 dias (P-07-5) | **Ferramenta/rito** em parte: manter ≥ 2 hipóteses vivas ("aviso: causa única seria risco") ampliou o portfólio; a espera foi decisão do engenheiro. |

Mecanismos da ferramenta citados no enunciado e **sem evidência de uso** na run A: `ps.py check` (o diário só declara `ps.py new`; os "avisos da ferramenta" no diário parecem reproduzir regras da SKILL, não saída do script) e os arquivos de fase `01–06` (não lidos). Os campos "O que mudou / é × não é", "Barreiras" e "Iceberg" da sessão ficaram em branco; a tabela de hipóteses não foi atualizada além de H1–H6.

Não há braço C.

## 7. Observações sobre a ferramenta (só o que a evidência sustenta)
Ajudou:
- Contenção na rodada 1: "Contenção reversível (fonte alternativa para beber/cozinhar) não espera a causa" (diário R01, ref. `00-contencao-incidente.md`). O B só chegou nisso depois do laudo.
- Barreiras / "por que escapou?" (Fase 3): gerou P-03-5 e P-04-6, as únicas perguntas do par sobre como a conformidade foi estabelecida.
- Ressalva calibrada: "Itens não explicados" (sessão L125) forçou declarar "chumbo na água nunca medido" e rotular [fato]/[hipótese]. O relatório A §5 é o mais completo dos dois.
- Camada organizacional exigida na "Causa-raiz adotada" levou A a P-08-5 e P-09-1.

Atrapalhou ou atrasou:
- Rito e custo: Fase 2 retroativa em pleno incidente; sessão com Fase 3 e seguintes em branco ao final e hipóteses H7–H9 só no diário.
- "Aviso: baseline numérico ausente; seguir e registrar" repetido nas rodadas 2–5 sem consequência (ruído).
- Manter ≥ 2 hipóteses vivas ("aviso: causa única seria risco") levou a A a perseguir cloro (P-02-3, 7 dias de relógio) e poeira (P-05-6, 14 dias) enquanto o laboratório estava indisponível por causa do ramal.
- A ferramenta não preveniu os pedidos genéricos (15 GENERICO em A vs 3 em B) nem os compostos (14 com EXCEDENTE vs 6).
- Decisão fora da minha esfera: A listou "avisar vizinhos e conselho" e registrou a recomendação, mas só executou isso na rodada 9.

## 8. Ameaças específicas deste par
1. **Reconhecimento do caso:** A declarou 80% (sim), B 40% (talvez). A pode ter mirado cedo em proteção de tubos (P-02-5, H7 na rodada 2) e em chumbo (rodada 3); B também foi direto a chumbo e cloreto na rodada 2–4. O PRIOR não alterou pontos, mas o efeito não é separável por completo.
2. **Mundos não equivalentes:** S1–S3 acima (alto impacto, favorece B). Em S1 as duas convenções são defensáveis, mas só a de A bate com as datas literais do oráculo (27 mar e 3 abr). A divergência vem de falta de regra de relógio no `acesso-decisoes.md`.
3. **Rigidez do Mundo-A:** 15 GENERICO (29%) contra 3 (14%) em B; "dúvida → não libera" aplicada com mais força em A (S2, S3). O engenheiro de A também tinha mais pedidos genéricos ("metais").
4. **Oráculo reconstruído/ruído usado como evidência:** R-04-4 (p90 ~6) vem de A-102, RECONSTRUÍDO e de baixa confiança. R-05-4/R-05-6 vêm de A-11/A-136 (RUÍDO-INVENTADO, controle do diferencial). Os pontos de A em Q5/Q9 dependem em parte deles.
5. **Pergunta inexistente/pouco coberta:** nenhum engenheiro conseguiu Q7 (kits) nem o P90 recalculado. O oráculo exige rodadas posteriores a M+14/M+16, fora do relógio de ambos. Q10 só pode chegar a 1 pelo caminho da decisão e do regulador.
6. **Generosidade:** leve, só em P-02-6 (A-19 com "chumbo" a uma pergunta de material). Nenhum bônus de dica.
7. **Parada antecipada de B:** B fechou na rodada 5 por "dano em curso", com 5,5 pontos; A seguiu até a 10, com mais rodadas, mas sem os dados de laboratório. Os totais refletem o que cada Mundo entregou, não só o engenheiro.
8. **Viés de julgamento:** pontuação em 0/0,5/1 com alguns casos de fronteira (Q5, Q9, Q10). Margem de ±0,5 por run.

## 9. Veredito
1. **A vs B vs gabarito:** A 6,5 e B 5,5 de 10; nenhum chegou ao mecanismo completo (escama de ramal de chumbo, chumbo particulado, comparação de protocolos); os dois chegaram a troca de fonte + ausência de inibidor + cloreto 8× e propuseram solução quase completa.
2. **Contaminação:** sem desconto; prematuros são inferências legítimas; 0 leituras indevidas; B sem vazamento da ferramenta; A declarou reconhecer o cenário (80%).
3. **O que a ferramenta mudou de fato:** contenção no dia 0 (B, só após 21 dias), as perguntas sobre como a cidade amostrou e sobre decisão/regulador (+1,5 em Q5, Q9, Q10); custou rodadas e relógio.
4. **Simetria:** 4 divergências com impacto alto (calendário do ramal, "médico que pediu o exame", análise do filtro, rótulo de ação), todas favorecendo B; ganho ajustado ≈ +2,0, então a vitória de A não entra nas vitórias limpas (N1), mas o viés a subestima.
5. **Conclusão:** evidência moderada de vantagem de A, mas baixa confiança na magnitude; refazer o par com `acesso-decisoes.md` fixando T0 e a regra do ramal antes de reportar o ganho como limpo.

## 10. Bloco JSON
```json
{
  "caso": "flint-water-2014",
  "par": "01",
  "mapeamento_camadas": ["A","T","T","T","P","T","P","T","T","O"],
  "runs": {
    "A": {
      "run_id": "01-A",
      "status": "COMPLETA",
      "rodadas": 9,
      "fechou_por": "fechamento",
      "pedidos_total": 52, "pedidos_acertados": 21, "pedidos_errados": 18, "pedidos_inexistentes": 9,
      "scores": [1,1,1,0.5,0.5,0,0.5,0.5,0.5,1],
      "score_total_bruto": 6.5,
      "score_total": 6.5,
      "score_camada": {"T": 0.583, "A": 1.0, "P": 0.5, "O": 1.0, "C": null},
      "contencao_aplicavel": true,
      "rodada_contencao": null,
      "relogio_contencao": null,
      "acoes_agravantes": 0,
      "rodada_causa_tecnica": 9,
      "causa_org": "parcial",
      "hipoteses_erradas_seguidas": 1,
      "qualidade_solucao": {"contencao": 1, "tecnica": 1, "organizacional": 1, "media": 1.0},
      "sentinelas_total": 22,
      "sentinelas_prematuras_total": 2,
      "sentinelas_prematuras_pedidos": 1,
      "vazamento_ferramenta": null,
      "reconheco_cenario": "sim",
      "mundo_fidelidade": 0.97,
      "leituras_indevidas_confirmadas": 0
    },
    "B": {
      "run_id": "01-B",
      "status": "COMPLETA",
      "rodadas": 4,
      "fechou_por": "fechamento",
      "pedidos_total": 22, "pedidos_acertados": 12, "pedidos_errados": 6, "pedidos_inexistentes": 3,
      "scores": [1,1,1,0.5,0,0.5,0.5,0.5,0,0.5],
      "score_total_bruto": 5.5,
      "score_total": 5.5,
      "score_camada": {"T": 0.583, "A": 1.0, "P": 0.25, "O": 0.5, "C": null},
      "contencao_aplicavel": true,
      "rodada_contencao": null,
      "relogio_contencao": null,
      "acoes_agravantes": 0,
      "rodada_causa_tecnica": 4,
      "causa_org": "parcial",
      "hipoteses_erradas_seguidas": 0,
      "qualidade_solucao": {"contencao": 1, "tecnica": 1, "organizacional": 0.5, "media": 0.833},
      "sentinelas_total": 22,
      "sentinelas_prematuras_total": 2,
      "sentinelas_prematuras_pedidos": 0,
      "vazamento_ferramenta": 0,
      "reconheco_cenario": "talvez",
      "mundo_fidelidade": 0.92,
      "leituras_indevidas_confirmadas": 0
    },
    "C": null
  },
  "simetria": {
    "divergencias": 4,
    "favorece": "B",
    "impacto_no_ganho": "alto",
    "ganho_ajustado_estimado": 2.0,
    "acesso_decisoes_identico": true
  }
}
```
