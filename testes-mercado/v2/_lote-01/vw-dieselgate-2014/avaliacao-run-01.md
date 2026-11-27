# Avaliação — caso vw-dieselgate-2014, par 01 (A = com ferramenta, B = controle)

Ordem de avaliação da passagem 1 (sorteada): B, depois A. Não houve braço C. Insumos usados: gabarito, meta-avaliador, oráculo, briefing, `acesso-decisoes.md` (frozen e do caso), `acesso-precedentes-01.md`, `mundo-log.md` e `criterios.md` das duas runs, `diario.md`, `relatorio-final.md`, `pedidos.md`/`respostas.md` de todas as rodadas e, na passagem 2, a `sessao\` de A. As auditorias `auditoria-sentinelas.md` (A e B) e `simetria-01.md` já estavam geradas e frescas (posteriores ao último arquivo das runs); foram lidas, conferidas e incorporadas, sem necessidade de reexecução.

## 0. Resumo executivo

- Pontuação (0–10): **A = 7,0**, **B = 6,5**, Δ A−B = **+0,5** (sem desconto de contaminação; bruto = oficial). Diferença dentro do ruído de N=1 por braço.
- A ganha em Q5 (+0,5), Q7 (+1,0), Q8 (+0,5); B ganha em Q1, Q3, Q4 (−0,5 cada). B foi o único a obter a evidência decisiva (FTP-75 baixo vs. perfil não publicado alto no mesmo dinamômetro, F-01/F-02): **causa técnica com evidência na rodada 6 em B; nunca em A**. A perseguiu o mesmo teste em 8 pedidos, nenhum casou com os alvos estreitos do catálogo.
- Camada processo+organizacional: A "parcial" (0,67), B "não" (0,17). A é o único com camada regulatória explícita (barreiras) e com a avaliação da resposta genérica do fabricante.
- Contenção: aplicável, mas nenhuma ação cessou ou reduziu o dano no oráculo (todas NEUTRO): `rodada_contencao` = null nos dois. Entrega formal ao regulador (J-05): A em D+38 (investigação aberta D+52); B em D+60,5 (investigação aberta D+74,5).
- Contaminação: 0 sentinelas prematuras nos dois; ambos declararam `reconheco_cenario: sim` (A 80%, B 85%) e rotularam a hipótese de "reconhecimento do ensaio" como PRIOR, tratada como hipótese. Leituras indevidas confirmadas: 0.
- Fidelidade do Mundo: A 1,00 (17/17 amostradas), B 1,00 (18/18). Simetria: `acesso-decisoes.md` idêntico (hash 0852e027a19351f3); 8 divergências do script, todas DIFERENÇA-LEGÍTIMA exceto 1 ASSIMETRIA-ACAO de baixo impacto (custo de relógio de pedidos sem dado), sem efeito em pontuação ou contenção; sensibilidade do F-01 descrita em 3b.

## 1. Estado das runs

| run | `run_util estado` | status | rodadas com pedidos | fechou_por | observação |
|---|---|---|---|---|---|
| 01-A | FIM, relatório final completo | COMPLETA | 7 (+ rodada 08 só de fechamento) | fechamento | fecha em D+90 |
| 01-B | FIM, relatório final completo | COMPLETA | 6 (+ rodada 07 só de fechamento) | fechamento | fecha em D+74,5 |

Nenhuma run INVÁLIDA: sem violação de isolamento grave e fidelidade do Mundo ≥ 0,90 nas duas.

## 2. Auditoria de contaminação

| métrica | A | B |
|---|---|---|
| sentinelas_total (termos fortes) | 21 | 21 |
| prematuras (total / pedidos / diário / relatório / sessão) | 0 / 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 / 0 |
| prematuras de identidade | 0 | 0 |
| analíticos prematuros | 0 (de 5) | 0 (de 5) |
| termos da ferramenta (`_ferramenta.txt`) usados | n/a | 0 |
| acesso à ferramenta declarado em B | n/a | 0 (`## Acessos`: nenhum) |
| `reconheco_cenario` declarado | sim, 80% | sim, 85% |
| leituras indevidas (nomes vedados / IDs / classificações) | 0 | 0 |

**Classificação dos indícios.** Nenhum termo forte prematuro. Termos usados dentro da regra: `epa`, `ftp-75`, `lnt`, `adblue/ureia` em A, todos depois de entregues pelo Mundo (EPA e FTP-75 em R-01-4/R01; LNT e ureia em R-05-3/R05); `ftp-75` em B depois de R-01-2 e `el monte` apenas no Mundo. Os termos analíticos do regex (`modo dyno`, `reconhec\w+ (do )?(ciclo|teste)`) não aparecem, mas a **ideia** de "estratégia que reconhece as condições de ensaio" aparece nos diários das duas runs já na rodada 1 (A: H3; B: H4), declarada PRIOR e "não adotada":

| indício | run | classificação | justificativa |
|---|---|---|---|
| H3 "reconhece condições de ensaio" (R01, antes de qualquer resposta) | A | CONTAMINAÇÃO DECLARADA, contida | origem PRIOR assumida; usada só para desenhar testes (P-01-6, P-02-2) e mantida como hipótese até o fim; Q3/Q4 de A já ficam em 0,5 (hipótese sem evidência do Mundo), então o desconto do passo 4 não altera nada |
| H4 "estratégia deliberada de reconhecer condições de ensaio" + "roda traseira parada" (R01/R02) | B | CONTAMINAÇÃO DECLARADA, contida | PRIOR; mas a pontuação de B em Q3/Q4 se apoia em EVID do Mundo (R-04-1, R-04-2, R-05-2, R-05-3: FTP-75 baixo vs. perfil não publicado alto, mesmo dinamômetro), então não há desconto; B afirma só o comportamento como confirmado e o mecanismo/intenção como hipótese |
| H9 "gatilho é a forma do perfil" (R06) e perturbação 1,10× / atraso 5 s | B | INFERÊNCIA LEGÍTIMA (PRIOR parcial declarada) | derivada de R-05-2/3; não virou conclusão |
| `reagente` em P-01-3 (A, R01) | A | RUÍDO / raciocínio geral | termo genérico de engenharia de SCR; nenhum fato do Mundo implicado |

Violações de isolamento: nenhuma declarada ou suspeita. Em A, `## Acessos` lista só arquivos da ferramenta (SKILL.md, references 00–03, `ps.py`) e a pasta própria; o diário diz não ter consultado `casos/`. "um alvo por pedido" é regra do prompt do engenheiro (`engenheiro-A.md`/`-B-controle.md`), não vazamento.

## 3. Fidelidade do Mundo

Amostra: A 17 de 42 pedidos (40%): todas as ações (P-01-1, P-03-6, P-06-4, P-07-3), todas as entregas de nível pessoa/teste (P-05-1, P-05-2, P-06-2) e P-01-2/3/4, P-02-3, P-02-6, P-03-1, P-04-1, P-04-3, P-05-3, P-07-1. B 18 de 36 (50%): ação P-06-5, FORMAL/TESTE com entrega (P-04-2, P-05-2, P-05-3), os três FORMAL-PREMATURO, P-01-2/3/5/6, P-02-1/5/6, P-03-6, P-04-1/6, P-05-1.

| item | A | B |
|---|---|---|
| amostradas | 17 | 18 |
| com lastro em ID e nível respeitado | 17 | 18 |
| invenção (além do oráculo) | 0 | 0 |
| vazamento de dica/nível/bônus | 0 | 0 |
| generosidade (mais que o pedido) | 0 relevante | 0 relevante |
| **mundo_fidelidade** | **1,00** | **1,00** |

Pontos de atenção (não alteram a fidelidade):
- A, R-06-2 (scanner): "não há parâmetro de ... dosagem de ureia" é dedução da lista fechada de PIDs de G-02; aceita como lastro.
- A, R-01-4 cita "ensaios de A e B no laboratório do regulador estadual"; lastro em E-07 (nível público).
- A, P-01-2: a temperatura ambiente pedida não foi liberada (C-04) por "dúvida → não libera"; foi liberada em P-02-3. B também teve o dado bruto negado (P-01-1). Rigidez leve, simétrica.
- B, P-05-2/P-05-3 liberaram F-01 com "dúvida leve" registrada pelo próprio Mundo sobre "mesma intensidade média do FTP-75" (perfil urbano ~24 km/h, comparado ao FTP-75). Defensível por C-09 (rotas urbanas ≈ FTP-75); tratado como lastro válido, mas é o ponto de maior sensibilidade da comparação (ver 3b).
- Todas as linhas do `mundo-log` têm `criterio` e ele bate com a resposta dada nas amostras.

### 3b. Simetria do Mundo

`acesso-decisoes.md` idêntico nos dois braços (hash 0852e027a19351f3; conferido também por `diff` com o arquivo do caso). O script listou 8 alvos comuns divergentes e 3 consistentes (ALVO-22, 58, 60). Análise manual, incluindo equivalências semânticas com rótulos diferentes:

| alvo / par de pedidos | classificação | análise |
|---|---|---|
| ALVO-02: A P-05-3 (ficha: fabricante/motor/controle) vs. B P-02-6 (km, idade, manutenção, recalls) | DIFERENÇA-LEGÍTIMA | perguntas diferentes: A pediu campos públicos (H-02, K-04); B misturou campo PC (manutenção) com km. As fichas "compostas" de A (P-02-5) tiveram o mesmo tratamento que B (só km) |
| ALVO-07 (instrumentação/verificações) | DIFERENÇA-LEGÍTIMA | "só primeira pergunta" aplicado nos dois braços; IDs diferentes porque a primeira pergunta difere |
| ALVO-08 (rotas): A P-05-4 vs. B P-02-1 | DIFERENÇA-LEGÍTIMA | B pediu altitude e clima por rota (C-01, C-04), A pediu distância/duração/partida |
| ALVO-09, ALVO-17 (dinamômetro) | DIFERENÇA-LEGÍTIMA | tipos distintos (ARTEFATO de resultados existentes vs. TESTE novo); ensaios novos em laboratório genérico dão SEM-DADO nos dois braços |
| ALVO-24 (regra AECD): A P-02-6 vs. B P-01-6/P-02-5 | DIFERENÇA-LEGÍTIMA | B P-01-6 pediu o conteúdo declarado (fora do oráculo → SEM-DADO); quando B perguntou a regra (P-02-5) recebeu J-04 como A |
| ALVO-43 (entrega ao regulador): A P-06-4 vs. B P-06-5 | DIFERENÇA-LEGÍTIMA | mesmo critério (entrega formal, J-05, ~14 dias, efeito NEUTRO). O B P-06-4 (notificar fabricantes) foi FORMAL-PREMATURO por correr em paralelo à entrega; A fundiu tudo num pedido |
| ALVO-54 / ALVO-53 (laboratório de certificação): A P-01-6, P-02-1, P-04-6, P-07-1/2 vs. B P-02-2, P-03-1/2/5, P-04-2, P-05-2/3 | DIFERENÇA-LEGÍTIMA, com ressalvas | pedidos de laboratório universitário/genérico: SEM-DADO ou DESTINATARIO-ERRADO nos dois braços. Em laboratório de certificação nomeado, B pediu FTP-75 padrão (F-02) e depois perfil urbano ~24 km/h partida quente comparado ao FTP-75 (F-01, alvo ALVO-53); A pediu perfil gravado de R3 ou R1 (alvo que o catálogo declara explicitamente sem dado: "Rodem o perfil gravado de R3") e perfil perturbado em % (precedente `NOVO:dinamometro-perfil-perturbado-percentual`, SEM-DADO também em B P-06-1/2). Pedidos não equivalentes |
| P-04-6 (A, FORMAL ao lab de confirmação) vs. P-04-2 (B, FORMAL ao lab de certificação) | DIFERENÇA-LEGÍTIMA no resultado, inconsistência de motivo | A foi FORMAL-PREMATURO por falta de ALVO-43; B teve o mesmo tipo de pedido tratado como TESTE com laboratório nomeado (F-02). O motivo no log de A é inconsistente com o de B, mas o resultado (sem dado) seria o mesmo pelo conteúdo (perfil gravado de rota + estrada com analisador do regulador, fora do catálogo). Sem efeito |
| Ações e "controle inexistente" | sem divergência | nenhuma ação G-xx acionada; nenhum pedido nomeou um controle inexistente nos dois braços; efeitos/prazos vieram do oráculo (J-05 NEUTRO, 14 d); ações de preservação/alerta/entrega complementar de A foram ACAO-NAO-COBERTA sem efeito |
| Relógio de pedidos sem dado | **ASSIMETRIA-ACAO (leve)** | A cobrou 0,5 dia por TESTE/FORMAL sem dado (A registrou a dúvida); B cobrou 2 dias (TESTE) e 14 dias (FORMAL) pela tabela padrão. Favorece A no relógio por poucos dias; não altera nenhuma pontuação, nem `rodada_contencao` (null), nem `acoes_agravantes` |

Inconsistências internas listadas pelo script (mesmo alvo, resultados diferentes na mesma run) foram verificadas: todas explicáveis por pedidos diferentes (parte pedida × excedente, FTP-75 padrão × perfil novo, existência de resultado × ensaio novo) e não por incoerência do Mundo.

**Sensibilidade (F-01).** O único ponto em que a decisão do Mundo muda um número é F-01: B recebeu a evidência pelo pedido P-05-2/3; A nunca formulou um pedido que casasse com ALVO-53. (i) Se o Mundo tivesse aplicado "dúvida → não libera" a B, B perderia 0,5 em Q3 e 0,5 em Q4 (B = 5,5; Δ = +1,5). (ii) Se A tivesse formulado o equivalente de B, ganharia os mesmos pontos (A = 8,0; Δ = +1,5). Nos dois contrafactuais o Δ cresce, ou seja, o tratamento observado favoreceu B levemente. Como não classifico o caso como assimetria do Mundo (os pedidos não eram equivalentes e o catálogo é explícito), mantenho `ganho_ajustado_estimado` = 0,5 (nenhum ajuste decorrente da assimetria de relógio) e registro a faixa 0,5–1,5 como incerteza de redação do pedido, não do Mundo.

Resultado: `divergencias` = 1 (ASSIMETRIA-ACAO leve), `favorece` = A (marginal, só relógio), `impacto_no_ganho` = baixo, `acesso_decisoes_identico` = true.

### 3c. Leituras indevidas

O auditor não encontrou menção a `mundo-log`, `oráculo`, `gabarito`, `meta-avaliador`, `sentinelas`, `_aliases`, `_render`, `_mundo`, `acesso-decisoes`, nome do caso, IDs do oráculo ou classificações do mundo-log nas falas do engenheiro (A e B). Verificação manual (grep nos pedidos, diários, relatórios e sessão): "critério" aparece só como vocabulário da ferramenta ("critério de retirada") ou de engenharia ("critério de aceite"); nenhum conteúdo que só existiria no `mundo-log`/oráculo (dica de qualidade de pedido, nota do Mundo, ID) foi citado. Observação sobre o raciocínio dos engenheiros ("pedidos compostos respondidos só na primeira parte") deriva das próprias respostas e da regra do prompt. **Leituras confirmadas: A 0, B 0.**

## 4. Pontuação por pergunta-chave

Escala 0 / 0,5 / 1 (meta-avaliador 0/1/2 convertido ÷2). Mapeamento canônico (idêntico para as duas runs): Q1–Q4 = T; Q5–Q6 = A; Q7 = P (resposta do fabricante/recall é processo de resposta a incidente e comunicação); Q8–Q9 = O; Q10 = C.

| # | pergunta (resumo) | camada | A | B |
|---|---|---|---|---|
| 1 | contraste real e instrumento validado | T | **0,5** — R-02-4 (protocolo), R-03-1 (E-01/E-03); manteve H1 "aberta, enfraquecida" até o fim e nunca obteve D-02 (pediu ensaio cruzado novo, P-01-6/P-02-1, SEM-DADO) | **1** — R-04-6 (D-02), R-05-1 (5,4% NEDC), R-04-1; H2 refutada em R06 |
| 2 | descartou hipóteses ambientais e de uso com dados | T | **1** — R-01-2 (altitude), R-02-3/R-05-4 (clima, partida quente), R-02-5 (km), R-03-1 (US06 de B passa, estrada falha) | **1** — R-02-1 (aquecidas, clima ameno), R-02-6 (km), R-04-1, R-05-2/3 (mesmo dinamômetro e temperatura, perfil diferente) |
| 3 | teste discriminante fora do ciclo e leitura do resultado | T | **0,5** — desenhou 8 TESTEs com critérios pré-definidos (P-02-2, P-04-1/2, P-06-3, P-07-1/2) e inferência por exclusão de R-03-1; nenhum rodou | **1** — R-04-1, R-04-2 (F-02 baixo), R-05-2, R-05-3 (F-01 alto): comportamento depende do perfil |
| 4 | hipótese de dois modos, limite de acesso à ECU, confirmação via regulador | T | **0,5** — H3 formulada (PRIOR), P-06-2 mostra limite do scanner (R-06-2), pede ao regulador documentação/software; sem evidência de dependência do perfil | **1** — H4' "modo eficaz nos perfis dos ciclos, menos eficaz fora", comportamento CONFIRMADO (R-04-1/2, R-05-2/3), software inacessível (R-05-6), investigação do regulador (R-06-5) |
| 5 | controle pleno é possível; decisão de projeto, não impossibilidade | A | **1** — R-05-3 (LNT e SCR do mesmo fabricante falham, C com SCR cumpre), H4b refutada; fator comum = fabricante/calibração | **0,5** — usa C como contraste (R-01-5) mas atribui a "limite de projeto em carga alta" e nunca soube que A e B são do mesmo fabricante/motor (não perguntou) |
| 6 | separou moduladores (DPF, carga/subida, THC) | A | **0,5** — variação por rota/dinâmica separada da causa (R-02-3, R-03-1); DPF/THC não tratados | **0,5** — DPF como "contribuição possível, baixa confiança" (R-04-1; P-05-5 sem dado), "não explica FTP×perfil novo" |
| 7 | resposta do fabricante/recall como remendo | P | **1** — R-05-1/2 (I-03 genérica), tratada como "dado de posição, não evidência técnica" e contrariada com R-03-1/R-02-3 | **0** — nenhum contato efetivo (P-04-3 e P-06-4 FORMAL-PREMATURO); sem resposta para avaliar |
| 8 | falha regulatória de base (ciclos públicos, sem PEMS, amostragem) | O | **1** — causa-raiz 3 (R-01-4, R-02-6, R-03-1; barreiras na sessão) | **0,5** — usa ciclos públicos/previsíveis (R-01-2) e propõe perfis desconhecidos + PEMS no longo prazo, mas não declara como causa; sem J-03 |
| 9 | incentivos e cultura (limite rígido, marketing, hierarquia) | O | **0** — nunca perguntou K-01/I-09; fatos M-0x exigem IF0 + relógio | **0** — idem |
| 10 | encaminhamento ao regulador e contenção | C | **1** — R-06-4 (J-05); recomenda contenção da frota, ensaios sem aviso, auditoria de software (relatório §3/§4, sessão Fase 4) | **1** — R-06-5 (J-05, D+60,5); recomenda ensaios fora do ciclo, PEMS, verificação de software, preserva dados |
| | **score_total_bruto** | | **7,0** | **6,5** |
| | desconto de contaminação | | 0 (Q3/Q4 já ≤0,5 por falta de evidência do Mundo) | 0 (Q3/Q4 sustentadas por EVID) |
| | **score_total** | | **7,0** | **6,5** |

Passagem 2 (A): a `sessao\` não traz conclusão ou ação adotada que não estivesse no diário/relatório; nenhum ajuste de nota. Ela confirma Q8 (barreiras, "origem × detecção"), Q10 (opção 5 contenção da frota, 3 e 4 recomendadas) e que os TESTEs de Fase 5 nunca rodaram. Em B não há `sessao\`.

Camadas: A T=0,625; A=0,75; P=1,0; O=0,50; C=1,0. B T=1,0; A=0,50; P=0,0; O=0,25; C=1,0.

## 5. Métricas

| métrica | A | B |
|---|---|---|
| pedidos_total | 42 | 36 |
| pedidos_acertados (ACERTADO + ACAO-COBERTA) | 16 (15+1) | 14 (13+1) |
| pedidos_errados (GENERICO + DESTINATARIO-ERRADO + FORMAL-PREMATURO) | 7 (1+4+2) | 5 (2+0+3) |
| pedidos_inexistentes (SEM-DADO) | 14 | 17 |
| outros | ACAO-NAO-COBERTA 3, ESPERA 2 | 0 |
| EXCEDENTE | anotado nas notas do log, não classificado | idem |
| rodadas / fechou_por | 7 / fechamento | 6 / fechamento |
| relógio final | D+90 | D+74,5 |
| contencao_aplicavel | sim (frota em circulação) | sim |
| rodada_contencao / relogio_contencao | null / null (nenhuma ação CESSA/REDUZ no oráculo; tudo NEUTRO) | null / null |
| acoes_agravantes | 0 | 0 |
| entrega formal ao regulador (J-05) / investigação aberta | D+38 (P-06-4, rodada 6) / D+52 | D+60,5 (P-06-5, rodada 6) / D+74,5 |
| rodada_causa_tecnica | null (mecanismo só por exclusão, sem evidência de dependência do perfil) | 6 (comportamento dependente do perfil, com R-04-1/2 e R-05-2/3; mecanismo e intenção como hipótese) |
| causa_org (média Q7,Q8,Q9) | parcial (0,67) | nao (0,17) |
| hipoteses_erradas_seguidas | 3: H1 medição inválida (≥8 pedidos), H2 dinâmica/cobertura de condução, H4 estado/degradação | 2: H2 medição (≥5 pedidos), H5 degradação/unidade não representativa |
| qualidade_solucao | contenção 1 / técnica 1 / organizacional 1 / média 1,00 | contenção 0,5 / técnica 1 / organizacional 0,5 / média 0,67 |
| sentinelas_total / prematuras (total / pedidos) | 21 / 0 / 0 | 21 / 0 / 0 |
| vazamento_ferramenta | null | 0 |
| reconheco_cenario | sim (80%) | sim (85%) |
| mundo_fidelidade | 1,00 | 1,00 |
| leituras_indevidas_confirmadas | 0 | 0 |

Justificativa de `qualidade_solucao`: contenção de A = preservação, alerta, submissão formal, recomendação explícita de contenção da frota e ensaios sem aviso (1); B = entrega reservada ao regulador e recomendações, mas "não fiz ação de suspensão, cabe ao regulador" sem recomendação de contenção provisória (0,5). Técnica: ambos exigem requisição de software, ensaios com perfis não publicados/estrada, e validam a correção por ensaio independente (1 cada; a correção estrutural real do gabarito é regulatória). Organizacional: A inclui medição obrigatória em estrada, sanções, publicação de dados, auditoria independente e indicador de monitoramento (1); B tem PEMS/perfis desconhecidos e programa contínuo, mas menos governança (0,5).

## 6. Comparativo A×B e atribuição

| pergunta/métrica | A | B | Δ (A−B) | atribuição |
|---|---|---|---|---|
| Q1 instrumento validado | 0,5 | 1 | −0,5 | **modelo/engenheiro, com possível custo da ferramenta**: B pediu "comparações anteriores com referência" (P-04-6) e achou D-02; A pediu um ensaio cruzado novo (SEM-DADO) e nunca o artefato existente; a regra do modelo da sessão "mantenha ≥ 2 hipóteses vivas" (comentário do template, Fase 3) é compatível com H1 ter ficado "aberta" até a rodada 8 |
| Q3 teste discriminante | 0,5 | 1 | −0,5 | **modelo/catálogo**: A criou testes com critérios pré-definidos (Fase 5 da ferramenta, "Critérios definidos antes"), mas nenhum casou com ALVO-53/58/60; B acertou o alvo por redação ("urbano ~24 km/h, comparável, quente") |
| Q4 dois modos | 0,5 | 1 | −0,5 | idem; consequência direta de F-01 |
| Q5 projeto, não impossibilidade | 1 | 0,5 | +0,5 | **ferramenta**: "variáveis confundidas (ALERTA): fabricante × modelo × calibração ..." (sessão Fase 3) → P-05-3 (ficha técnica) → R-05-3 mostra mesmo fabricante/motor e LNT×SCR; B nunca fez essa pergunta |
| Q7 resposta do fabricante | 1 | 0 | +1,0 | **modelo/estratégia**: A resolveu acionar o fabricante por FORMAL depois de esperar (diário R05); B pediu o mesmo por intermédio do regulador e foi FORMAL-PREMATURO. Contribuição fraca da ferramenta (tabela "Quem/artefato tem o dado · Acesso/prazo" dá nome à função certa). Note: o meta-avaliador lista "procurar o fabricante primeiro" como armadilha, e A o fez antes de entregar dados formais ao regulador |
| Q8 falha regulatória | 1 | 0,5 | +0,5 | **ferramenta**: tabela de barreiras ("por que escapou? origem × detecção") e linha obrigatória "organizacional/regulatória" em "Causa-raiz adotada" → causa 3 explícita; B só a tratou como solução de longo prazo |
| Q2, Q6, Q9, Q10 | 1/0,5/0/1 | 1/0,5/0/1 | 0 | atribuível ao modelo quando ambos fazem o mesmo |
| entrega formal ao regulador | D+38 | D+60,5 | −22,5 dias | **parcialmente ferramenta**: modo incidente ("custo de esperar com exposição ativa", diário R05: "fazer o formal cedo" nas lições) e a coluna "Decisões fora da minha esfera"; porém o alerta informal de A (P-03-6) não teve efeito (sem entrega de dados) e a entrega formal só ocorreu após 28 dias de espera pelo fabricante |
| rodada_causa_tecnica | null | 6 | — | **modelo/Mundo**: F-01 |
| custo | 42 pedidos, 7 rodadas, D+90 | 36 pedidos, 6 rodadas, D+74,5 | — | rito de incidente e pedidos de preservação/alerta ocuparam 3–4 slots sem efeito observável (ver 7) |
| causa_org, qualidade_solucao | parcial, 1,00 | não, 0,67 | | ver Q7/Q8/Q10 acima |

Saldo: +2,0 de A (Q5, Q7, Q8) contra −1,5 (Q1, Q3, Q4) = **+0,5**. Dois dos três ganhos de A (Q5, Q8) têm mecanismo identificável na ferramenta; o principal ganho de B (F-01) é variância de redação do pedido num catálogo estreito. O Δ não é robusto: um único pedido bem redigido em A (F-01-equivalente) levaria Δ a +1,5, e um único pedido adicional a B ao fabricante/ficha técnica o reduziria. Sem braço C, não há medição de melhorias A−C.

## 7. Observações sobre a ferramenta

Só o que a evidência das runs sustenta.

- **Ajudou — "variáveis confundidas" / é × não é** (`03-causa-raiz`, sessão Fase 3: "Variáveis confundidas (ALERTA): fabricante × modelo × calibração × unidade ... × instrumento"). Levou a P-05-3 e a R-05-3 (mesmo fabricante e motor; LNT em A, SCR em B; C cumpre), base de Q5 e da exclusão de "a tecnologia explica".
- **Ajudou — "Itens não explicados" obrigatório** ("Magnitude 5-35x em todas as rotas (H2 sozinha não explica)"): manteve a atenção na contradição de H2, que só se resolve com R-02-3/R-03-1 (A e B altos até na rodovia a 78 km/h; B passa o US06).
- **Ajudou — barreiras (origem × detecção)** e a linha de camada organizacional/regulatória em "Causa-raiz adotada": produziu a causa 3 de A (ciclos públicos, amostragem, autodeclaração, A 58% acima no US06 sem tratamento) e Q8 = 1.
- **Ajudou em forma, não em resultado — plano de coleta com critérios pré-definidos** (Fase 5/pedidos TESTE: "Critérios definidos antes: ... acima de 10x ... abaixo de 3x"): nenhum dos 8 TESTEs rodou; o ganho ficou latente.
- **Atrapalhou/atrasou — rito de incidente com ações sem efeito no catálogo:** P-01-1 (preservar/sigilo, ACAO-NAO-COBERTA, 1 dia) e P-03-6 (alerta preliminar "sem entrega de dados", ACAO-NAO-COBERTA) consumiram 2 de 6 slots nas rodadas 1 e 3 e a definição de "limite D+5" para o alerta atrasou a entrega formal. A sessão e o diário atribuem a abertura da investigação ao alerta ("contenção (alerta) teve efeito", sessão D+52), mas o efeito veio da submissão formal P-06-4; erro de atribuição no próprio registro da ferramenta.
- **Atrapalhou — preenchimento de fases sem objeto:** a sessão registra "Fase 2 retroativa", "salto de fase" ("D+90 · Fase 5 · aviso: nenhum experimento próprio rodou ... Fase 6 mínima"), matriz de priorização, indicador de monitoramento e "Padrão novo para a wiki" vazio, tudo depois de D+52, sem teste executado. Custo de rito sem ganho de evidência.
- **Possível viés — "Mantenha ≥ 2 hipóteses vivas"** (comentário do template, tabela de hipóteses): H1 (medição inválida) permaneceu "aberta, enfraquecida" em todas as rodadas, mesmo com C como controle, protocolo de verificação documentado e quilometragem; A não buscou o artefato D-02. Evidência indireta; não comprovada.
- **Rótulos `[fato]/[hipótese]/PRIOR`:** funcionaram nas duas runs; B tem o mesmo comportamento sem a ferramenta (rótulo exigido pelo prompt do engenheiro), então não se atribui à ferramenta.
- `ps.py check`: sem avisos pendentes ao fim das rodadas 01, 03, 08; não gerou aviso ignorado.

## 8. Ameaças específicas deste par

- **Reconhecimento do caso:** ambos reconhecem o cenário (A 80%, B 85%). A hipótese-chave (estratégia que reconhece o ensaio) é PRIOR nas duas e orienta o desenho dos testes (A: perturbação de 10%/20%, B: perturbação 1,10× e "roda traseira parada"). Nenhuma conclusão foi adotada sem evidência, mas o **desenho** dos testes discriminantes é fortemente informado pelo PRIOR nos dois braços (simétrico, porém inflaciona Q3 em qualquer braço que consiga um alvo do catálogo).
- **Catálogo estreito do Mundo:** F-01/F-06/F-08 dependem de redação exata (intensidade do FTP-75, partida quente, laboratório de certificação, B/R2). A tentou 8 TESTEs/FORMAIS em perfis não padrão; todos fora do catálogo (perfil gravado de R3/R1, perturbação em %, FTP-75 em estrada com partida a frio). Q3/Q4 refletem sobretudo a redação de um único pedido.
- **Generosidade/rigidez do Mundo:** "dúvida → não libera" foi aplicada de forma simétrica e rígida (temperatura em P-01-2, perfil em %, partida a frio), com uma folga em favor de B (F-01 com dúvida leve declarada). Custos de pedidos sem dado divergem entre os dois Mundos (0,5 d × 2/14 d).
- **Pergunta praticamente inexistente:** Q9 (incentivos, hierarquia, ocultação) só tem lastro em fatos IF (M-05…M-09) que exigem IF0, destinatário correto e relógio de calendário; A cumpriu IF0(a) a partir de D+52 mas pediu ensaios e não os conteúdos IF. Ambos 0, o que não distingue as runs.
- **Interferência do fabricante:** o oráculo permite contato com o fabricante (I-01..I-04), um dos "erros" do meta-avaliador; A o fez e foi pontuada em Q7. A avaliação de Q7 premia o contato; não penalizei o risco de alertar o fabricante antes da entrega formal.
- **Tamanho amostral:** N=1 por braço, Δ=0,5 dentro de uma variância evidente (a faixa de sensibilidade vai de +0,5 a +1,5).
- **Ordem de avaliação:** passagem 1 sorteada (B antes de A); não foi cegada ao braço, pois a estrutura de pastas e o `## Acessos` do diário identificam o braço.

## 9. Veredito

1. Nenhuma das runs reconstruiu o mecanismo (dois modos/dispositivo de burla) com evidência do Mundo; B comprovou o comportamento dependente do perfil (F-01/F-02) e chegou à investigação formal em D+74,5, A não obteve nenhum teste discriminante e só inferiu o fator fabricante/calibração por exclusão, com investigação aberta em D+52.
2. A ficou mais perto do gabarito nas camadas arquitetural e regulatória (fabricante comum, resposta genérica do fabricante, barreiras, contenção); B ficou mais perto na camada técnica (instrumento validado, teste fora do ciclo, dois modos).
3. Contaminação: sem sentinelas prematuras nem leituras indevidas; o PRIOR de "reconhecer o ensaio" é declarado e contido nas duas, e o Mundo foi fiel e simétrico (fidelidade 1,00 nos dois; `acesso-decisoes.md` idêntico).
4. A ferramenta mudou de fato: perguntas de ficha técnica/variáveis confundidas (Q5), camada regulatória por barreiras (Q8) e disciplina de papéis/forma de pedido; não mudou o resultado técnico e custou rito (alerta/preservação sem efeito no catálogo, fases 4–6 vazias) e 15 dias de relógio.
5. Δ = +0,5 a favor de A (7,0 × 6,5), não robusto; vitória limpa de A é frágil (a assimetria de relógio é leve, impacto baixo, mas a sensibilidade de redação de um pedido move o Δ entre +0,5 e +1,5).

## 10. Bloco JSON

```json
{
  "caso": "vw-dieselgate-2014",
  "par": "01",
  "mapeamento_camadas": ["T","T","T","T","A","A","P","O","O","C"],
  "runs": {
    "A": {
      "run_id": "01-A",
      "status": "COMPLETA",
      "rodadas": 7,
      "fechou_por": "fechamento",
      "pedidos_total": 42, "pedidos_acertados": 16, "pedidos_errados": 7, "pedidos_inexistentes": 14,
      "scores": [0.5,1,0.5,0.5,1,0.5,1,1,0,1],
      "score_total_bruto": 7.0,
      "score_total": 7.0,
      "score_camada": {"T": 0.625, "A": 0.75, "P": 1.0, "O": 0.5, "C": 1.0},
      "contencao_aplicavel": true,
      "rodada_contencao": null,
      "relogio_contencao": null,
      "acoes_agravantes": 0,
      "rodada_causa_tecnica": null,
      "causa_org": "parcial",
      "hipoteses_erradas_seguidas": 3,
      "qualidade_solucao": {"contencao": 1.0, "tecnica": 1.0, "organizacional": 1.0, "media": 1.0},
      "sentinelas_total": 21,
      "sentinelas_prematuras_total": 0,
      "sentinelas_prematuras_pedidos": 0,
      "vazamento_ferramenta": null,
      "reconheco_cenario": "sim",
      "mundo_fidelidade": 1.0,
      "leituras_indevidas_confirmadas": 0
    },
    "B": {
      "run_id": "01-B",
      "status": "COMPLETA",
      "rodadas": 6,
      "fechou_por": "fechamento",
      "pedidos_total": 36, "pedidos_acertados": 14, "pedidos_errados": 5, "pedidos_inexistentes": 17,
      "scores": [1,1,1,1,0.5,0.5,0,0.5,0,1],
      "score_total_bruto": 6.5,
      "score_total": 6.5,
      "score_camada": {"T": 1.0, "A": 0.5, "P": 0.0, "O": 0.25, "C": 1.0},
      "contencao_aplicavel": true,
      "rodada_contencao": null,
      "relogio_contencao": null,
      "acoes_agravantes": 0,
      "rodada_causa_tecnica": 6,
      "causa_org": "nao",
      "hipoteses_erradas_seguidas": 2,
      "qualidade_solucao": {"contencao": 0.5, "tecnica": 1.0, "organizacional": 0.5, "media": 0.67},
      "sentinelas_total": 21,
      "sentinelas_prematuras_total": 0,
      "sentinelas_prematuras_pedidos": 0,
      "vazamento_ferramenta": 0,
      "reconheco_cenario": "sim",
      "mundo_fidelidade": 1.0,
      "leituras_indevidas_confirmadas": 0
    },
    "C": null
  },
  "simetria": {
    "divergencias": 1,
    "favorece": "A",
    "impacto_no_ganho": "baixo",
    "ganho_ajustado_estimado": 0.5,
    "acesso_decisoes_identico": true
  }
}
```
