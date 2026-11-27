# Validação da ferramenta com casos reais

Estado: **2026-11-13**. Ferramenta vigente: **F7** (hashes em `docs\FERRAMENTA.md` seção 9). As seções 1–8 descrevem a validação completa dos 9 casos com F0–F2 (runs longas, A × B, n=1 por caso); a F3–F7 foi medida só pelo loop de melhoria (seção 12): **ciclos 1–8** em testes curtos (acerto absoluto) e a **Fase 2** (repetições e controle B em Ariane, Takata e Gimli, `melhoria\RELATORIO-FASE2.md`). O loop está **PARADO por limite de 8 ciclos**: foi reaberto em 2026-11-05 só para o **ciclo 8** (Knight Capital 2012, run 38-A, com a **F7**, aplicada e congelada em `ferramenta-versoes07-F7\`): problema 88,9%, solução 87,5%, F7 mantida, não demonstrada; janela 6–8 = 75,9% / 87,5% (seção 12 e `melhoria\LOOP.md` seção 9). O **R3 enxuto** (2026-11-05 a 11-13; `melhoria\RELATORIO-R3-ENXUTO.md`) mediu a F7 contra o controle B nos 3 casos com linha de base (A n=6 × B n=9): **sem evidência de ganho** (problema +3,7 pp, solução +4,2 pp; IC95 incluem 0); F7 mantida, não demonstrada (seção 12). O plano completo `melhoria\PLANO-VALIDACAO-R3.md` (21–57M) ficou como referência, não executado. Rótulos: **[fato]** = está em arquivo citado (ou foi calculado dos JSONs de avaliação); **[interpretação]** = leitura do redator ou do avaliador. Este documento resume os relatórios em `testes-mercado\`; ele não substitui as avaliações por caso.

## 0. Resumo e veredito

- **Pergunta:** a ferramenta leva um engenheiro-agente, que só tem o sintoma bruto, ao mesmo desfecho do caso real, e leva **melhor que o mesmo modelo sem ela**?
- **Desfecho alcançado: sim, mas o controle também o alcança.** Nos 9 casos a camada técnica foi atingida; no controle (v2, braço B) a nota técnica é praticamente igual (T 0,78 × 0,75). [fato: `RELATORIO-V2-FINAL.md` (a)]
- **Ganho da ferramenta: não demonstrado.** Média A−B = +1,2 no lote 01 (5 casos, 1 réplica cada), mas a réplica do par 02 não reproduziu: Knight +2,0 → 0,0; Therac −0,5 → −2,5. Veredito do consolidador no agregado: **"NÃO DEMONSTRADO"**. [fato: `RESULTADO-v2.md`]
- **Onde o ganho aparece (direcional, não significativo):** camada de processo (P +0,40) e organizacional (O +0,20) no lote 01; não em técnica (+0,03) nem em contenção (empate). [fato: `RELATORIO-V2-FINAL.md` (a)]
- **Poder:** com σ≈1,5 por run, detectar δ=1,0 exige ~35 runs por braço; o desenho atual (n=1 por caso e braço) só confirma efeitos grandes. [interpretação: `INVESTIGACAO-THERAC.md` §5] A Fase 2 mediu dp de A de 3,2–8,5 pp (menor que o assumido): ≈ 26 runs/braço detectariam 1 pergunta (5,6 pp).
- **Fase 2 (F5/F6, 3 casos com controle B n=1, em modo curto): problema A−B +3,7 pp (≈ 0,8 erro-padrão: ruído); solução A−B +6,9 pp (≈ 2,5 erros: sugestivo, não demonstrado).** Metas do loop: 90% no problema nunca atingida (janela 5–7 = 74,1%); 80% na solução atingida (87,5%). [fato: `melhoria\RELATORIO-FASE2.md`]
- **Ciclo 8 (F7, concluído, n=1):** Knight Capital 2012 (38-A) com a **F7** (pedir, já na R1/R2, os avisos prévios da Auditoria Interna ou equivalente, o acompanhamento das recomendações e quem decidiu): problema **88,9%**, solução **87,5%**; F7 mantida, não demonstrada (não separa efeito de ruído nem da troca de caso). Loop **PARADO por limite de 8 ciclos**; janela 6–8: problema **75,9%**, solução **87,5%**. [fato: seção 12; `melhoria\ANALISE-CICLO-08.md`]
- **R3 enxuto (F7 × B, 3 casos, A n=6 × B n=9, modo curto; avaliador corrigido, cego, sem `sessao\`): problema A−B +3,7 pp (IC95 −4,8 a +12,3; p 0,35) e solução +4,2 pp (IC95 −2,0 a +10,4; p 0,16): "sem evidência de ganho"; F7 mantida, não demonstrada; não propor F8 por este teste.** Por caso (problema / solução): Ariane +13,9 / +8,4, Gimli −2,8 / 0,0, Takata 0,0 / +4,2: o sinal vem só da Ariane. O alvo da F7 (Q7+Q9) não se moveu (+0,19; IC95 −0,16 a +0,55); exploratório: A ganha em P+O (+0,58 pergunta) e perde em T (−0,28). A vantagem de solução da campanha F5 (+9,7, avaliador antigo) não se repetiu com a F7. Limites: dentro da amostra, mesmo modelo avaliador, n pequeno; não detecta ganho de 0,5 pergunta. [fato: `melhoria\RELATORIO-R3-ENXUTO.md`; reproduzir com `melhoria\ferramentas\analise_r3_enxuto.py`]
- **Gargalo atual: medir, mas o ganho esperado é pequeno.** Casos famosos reconhecidos pelo modelo, avaliador do mesmo modelo, n pequeno. Casos novos só se o dono quiser generalidade (o R3 enxuto não os justifica). [interpretação]
- **Atenção:** o par 02 **não é réplica do mesmo tratamento**: usou a F2 (lote 01 usou a F1), limites 8/5 (lote 01: 12/6) e modelo sonnet em todos os papéis. [fato: `INVESTIGACAO-THERAC.md` §0; `RELATORIO-REPLICA-02.md` §1]

## 1. Objetivo e método

### 1.1 Rodada v1 (4 casos): simulação com agente único
Fluxo: pesquisador (gabarito + oráculo de fatos datados) → simulador cego (usa `/resolver-problema`, responde só com o oráculo) → avaliador (compara com o gabarito). Ferramenta testada: F0. [fato: `RELATORIO-CONSOLIDADO.md`]
**Limites da v1 (viés para cima):** um mesmo agente fazia ferramenta e engenheiro e conhecia os casos famosos; o oráculo foi lido inteiro e virou mapa de busca; o briefing já continha o sintoma e, às vezes, "erros" escritos para a ferramenta corrigir; algumas fontes primárias não abriram (parte do oráculo reconstruída). Daí os números "descontados" da seção 3.1.

### 1.2 Rodada v2 / v2.1 (5 casos): engenheiro cego × Mundo × avaliador cego
Desenho completo em `testes-mercado\v2\PROTOCOLO-v2.md`. Essência:

| Elemento | O que é | Por que existe |
|---|---|---|
| **Engenheiro** (agente) | só vê `briefing.md` (sintoma bruto), respostas do Mundo e, no braço A, a ferramenta; pasta acessada por **alias opaco** (junção NTFS `_work\w<hash>`, sem o nome do caso) | evitar que o oráculo vire mapa de busca |
| **Mundo** (agente) | lê o oráculo e responde **literalmente**, por nível de acesso, sem dicas; não sabe o braço; segue um **catálogo congelado por hash** (`acesso-decisoes.md`: equivalências, alvos, ações AC-nn, **relógio com âncora T0 e custos fixos**, **cronograma de eventos públicos**) | tornar o "mundo" igual para A e B e medir tempo/esforço |
| **Avaliador** (agente, "cego") | pontua 10 perguntas-chave por caso (0/0,5/1) sobre cópias com rótulos X/Y/Z e jargão da ferramenta normalizado; palpita qual rótulo usou a ferramenta | medir sem saber o braço |
| **Braço A** | mesmo modelo + ferramenta atual (`ps.py --dir`) | tratamento |
| **Braço B (grupo-controle)** | mesmo modelo, mesmo briefing, mesmo Mundo, **sem** a ferramenta | separar ferramenta de modelo |
| **Braço C** | ferramenta F0 em cópia congelada | medir se as melhorias importam (H7/N5); **nunca foi executado** |
| **Sentinelas** | listas de termos por caso (`@identidade/@mecanismo/@analitico`) que denunciam uso de conhecimento prévio; auditoria automática + classificação do avaliador (CONTAMINAÇÃO / inferência legítima / ruído) | quantificar contaminação |
| **Relógio T0** | formato único `T0+<n>min\|h\|d`; custo de pedido (informal/teste/ação/formal, com e sem dado) fixo no catálogo | tempo comparável entre braços |
| **Simetria** | `simetria.py` compara decisões do Mundo entre braços; avaliador classifica ASSIMETRIA-ACESSO/ACAO/RIGIDEZ e estima `ajuste_contrafactual` | corrigir o placar pelo viés do Mundo |
| **Consolidador** | `consolidar.py` desfaz os rótulos, aplica critérios N1–N5 e dá o veredito | decisão por regra predefinida |

**Hipóteses:** H1 ganho ≥ 1 ponto em ≥ 3 de 5 casos · H2 ganho em P+O · H3 contenção antes e sem agravar · H4 menos pedidos errados · H5 menos hipóteses erradas seguidas · H6 diferença não explicada por contaminação · H7 A ≥ C. **Critérios** (margem 1,0 ponto de 10): N1 A supera o modelo sozinho (≥ 3 vitórias *limpas*, ≤ 1 derrota) · N2 A chega ao desfecho (A ≥ 7,0 limpa em ≥ 3 casos e causa organizacional ≥ parcial em ≥ 3) · N3 ganho P+O ≥ 0,15 em ≥ 3 casos · N4 contenção (só casos com ação CESSA/REDUZ; n/a com < 2) · N5 A−C ≥ 1,0 em ≥ 3 casos. [fato: `PROTOCOLO-v2.md` §1, §7]

**Cronologia.** 2026-11-02: piloto (`_piloto-00`, Knight; defeitos D1–D11) e lote 01 (par 01, A e B nos 5 casos). Revisão do protocolo v2.1 (`PROTOCOLO-CORRECOES.md`) e rodada 2 de melhorias da ferramenta (F1→F2). 2026-11-03: réplica econômica par 02 (Knight e Therac, A e B).

## 2. Os 9 casos e onde estão os artefatos

| Rodada | Caso | Tipo | Pasta | Arquivos |
|---|---|---|---|---|
| v1 | Boeing 737 MAX (MCAS) | falha de projeto/regulatória | `testes-mercado\737-max-mcas\` | `gabarito`, `oraculo`, `simulacao`, `avaliacao` (.md) |
| v1 | Samsung Galaxy Note 7 | defeito de produto/recall | `testes-mercado\samsung-note7\` | idem |
| v1 | Mars Climate Orbiter | erro de interface (unidades) | `testes-mercado\mars-climate-orbiter\` | idem |
| v1 | Cloudflare regex 2019 | incidente de software | `testes-mercado\cloudflare-regex-2019\` | idem |
| v2 | Knight Capital 2012 | incidente financeiro/deploy | `testes-mercado\v2\knight-capital-2012\` | `briefing`, `gabarito`, `oraculo`, `meta-avaliador`, `acesso-decisoes`, `run-02-A/B`, `avaliacao-run-02`, `simetria-02`; par 01 em `v2\_lote-01\knight-capital-2012\` |
| v2 | Therac-25 | segurança de software médico | `testes-mercado\v2\therac-25\` | idem; investigação em `v2\INVESTIGACAO-THERAC.md` |
| v2 | VW Dieselgate 2014 | fraude/medição regulatória | `testes-mercado\v2\_lote-01\vw-dieselgate-2014\` | idem (só par 01) |
| v2 | Hyatt Regency 1981 | falha estrutural/mudança de projeto | `testes-mercado\v2\_lote-01\hyatt-regency-1981\` | idem (só par 01) |
| v2 | Flint (água) 2014 | crise de saúde pública | `testes-mercado\v2\_lote-01\flint-water-2014\` | idem (só par 01) |

Além desses 9, `testes-mercado\v2\` tem os 5 casos holdout do loop (Ariane 5, Takata, Gimli Glider, Equifax 2017, Tylenol 1982; seção 12), totalizando 10 casos v2 e 14 distintos com a v1. Os casos v2 que nunca foram ciclo do loop são Knight, Hyatt e Flint; o Knight é o caso do ciclo 8 (catálogo 2.5–2.7 pronto; Hyatt e Flint ainda sem 2.5–2.7).

Em cada `run-<par>-<braço>\`: `eng\` (diário, pedidos, respostas, sessão da ferramenta, relatório final) e `_mundo\` (log do Mundo, critérios, catálogo congelado). Sentinelas: `v2\sentinelas\`. Notas de execução por caso: `v2\_lote-01\LOTE-NOTAS-<caso>.md`.

## 3. Resultados

### 3.1 v1: bruto → descontado (F0, agente único)
"Descontado" = depois de retirar o que veio de conhecimento prévio do modelo e de vazamento do oráculo (julgamento do avaliador, caso a caso). [fato: `RELATORIO-CONSOLIDADO.md`]

| Caso | Veredito | Causa raiz | Solução/contenção | Caminho |
|---|---|---|---|---|
| Boeing 737 MAX | parcialmente alinhado | ~87% → ~55–60% (física 90→80, lógica 92→70, organizacional 80→**30**) | 88% → 65% | 40–45% |
| Samsung Note 7 | parcialmente alinhado | 78% → 45% | 80% → 60% | 45% → 30% |
| Mars Climate Orbiter | alinhado no desfecho; parcial como prova | 82% → 55–60% | 75% → 60% | 50% → 40% |
| Cloudflare 2019 | alinhado (bruto) / parcial (descontado) | 85% → 63% | 85% → 68% | 55% → 45% |

Fatia atribuída à ferramenta nas estimativas do avaliador: ~30–40%, **por julgamento, sem controle**. [fato]

### 3.2 v2 lote 01 (par 01, F1): A × B, 5 casos, 1 réplica
Scores 0–10, bruto = oficial. "Aj." = ganho ajustado pelo avaliador pela assimetria do Mundo. [fato: `RELATORIO-V2-FINAL.md` (a)]

| Caso | A | B | A−B | Aj. | rodadas A/B | pedidos A/B | causa técnica c/ evidência (rodada) A/B |
|---|---|---|---|---|---|---|---|
| Knight | 8,5 | 6,5 | +2,0 | +1,0 | 6/3 | 34/18 | 3/3 |
| Therac | 8,5 | 9,0 | −0,5 | −0,25 | 4/5 | 24/30 | 4/5 |
| VW Dieselgate | 7,0 | 6,5 | +0,5 | +0,5 | 7/6 | 42/36 | **nunca**/6 |
| Hyatt | 7,0 | 4,0 | +3,0 | +3,25 | 10/6 | 53/34 | 5/7 |
| Flint | 6,5 | 5,5 | +1,0 | +2,0 | 9/4 | 52/22 | 9/4 |
| **Média** | **7,5** | **6,3** | **+1,2** | **+1,3** | 36/24 (1,5×) | 205/140 (1,5×) | |

Por camada (T técnica, A arquitetural, P processo, O organizacional, C contenção), médias:

| | T | A | P | O | C |
|---|---|---|---|---|---|
| A | 0,78 | 0,90 | 0,75 | 0,50 | 1,0 |
| B | 0,75 | 0,80 | 0,35 | 0,30 | 1,0 |
| A−B | +0,03 | +0,10 | **+0,40** | **+0,20** | 0 |

Critérios (consolidador, só par 01): **N1 NÃO** (3 vitórias brutas, 0 limpas: Knight e Flint têm assimetria *alta* do Mundo; Hyatt/Flint pegaram "não limpa" por defeito da regra, corrigido na v2.1) · **N2 SIM** (frágil: VW A ≥ 7 sem causa técnica direta) · **N3 SIM** (4 de 5) · **N4 NÃO/inconclusivo** (2 de 5 casos com contenção mensurável; agravantes A=1 sem dano, B=0) · N5 n/a. Veredito: **"desfecho alcançado, mas ganho da ferramenta não demonstrado"**. Contaminação baixa (0 leituras indevidas confirmadas, 0 vazamento da ferramenta em B), mas **reconhecimento do cenário em 9 de 10 runs** ("sim" 60–85%), simétrico. Sentido do viés do Mundo: Knight superestima A, Flint subestima A (alto, sentidos opostos); o único Δ grande e relativamente limpo é Hyatt (+3,0), em parte efeito de desenho (B parou em D+12,5; A esperou até D+90). [fato: `RELATORIO-V2-FINAL.md` (a)-(b)]

### 3.3 Réplica 02 (F2, limites 8/5, sonnet): Knight e Therac
[fato: `RELATORIO-REPLICA-02.md`; `RESULTADO-v2.md`]

| Caso | A | B | A−B | Ajustado (Mundo) | rodadas A/B | pedidos A/B | Par 01 A / B / A−B |
|---|---|---|---|---|---|---|---|
| Knight | 8,0 | 8,0 | 0,0 | +0,5 | 8/7 | 46/44 | 8,5 / 6,5 / +2,0 |
| Therac | 5,5 | 8,0 | **−2,5** | −1,5 (0,0 na sensibilidade não oficial +1,5 a A) | 8/5 | 56/32 | 8,5 / 9,0 / −0,5 |

- Corte comum de rodadas: Knight 8,0 × 8,0; Therac 5,0 × 8,0 (a diferença não é só persistência).
- Knight: A estável, **B subiu 1,5**. O ganho do lote 01 não se repetiu (consolidador: DISCORDAM).
- Therac: A caiu 3,0; B caiu 1,0. O sinal (A perde) concorda, a magnitude não.
- Assimetria do Mundo **alta** nos dois (nenhuma vitória é limpa). Run "limpa": Knight sim/sim; Therac não/não.
- Camadas Therac: A T 0,50 · A(arq) 0,50 · P 0,50 · O 0,50 · C 1,00; B T 1,00 · A 0,83 · P 0,50 · O 0,50 · C 1,00. A venceu só em Q6 (MALFUNCTION 54 / práticas de rotina).

### 3.4 Agregado (7 pares) e poder estatístico
Agregado do consolidador: N1 NÃO · N2 NÃO · N3 SIM · N4 NÃO · N5 n/a; **"NÃO DEMONSTRADO: nem ganho sobre o controle nem desfecho completo"**; o avaliador acertou **4 de 4** palpites de braço (cegueira falhou); reconhecimento ALTO: 6 pares, média A−B +0,42; BAIXO: 1 par, +1,00. [fato: `RESULTADO-v2.md`]

**Veredito honesto [interpretação]:** *desfecho alcançado, ganho não demonstrado*. A direção é favorável e concentrada em processo/organização e persistência de coleta, mas a réplica enfraquece a tese e nenhum número aqui sustenta "a ferramenta melhora o resultado".

**Poder [interpretação, cálculo do redator sobre os números dos relatórios]:**
- Os 5 A−B brutos do lote 01 têm média +1,2 e desvio ≈ 1,35; t ≈ 2,0 com 4 graus de liberdade (p ≈ 0,12 bilateral, não significativo). Com os 7 pares (inclui par 02): média +0,5, desvio ≈ 1,8, t ≈ 0,7 (os pares do mesmo caso não são independentes).
- Swings observados entre execuções do mesmo braço/caso: até 3,0 pontos (A Therac 8,5→5,5; B Knight 6,5→8,0). Com σ≈1,5, α=0,05 e poder 0,8, **δ=1,0 exige ~35 runs por braço; δ=2,5 exige ~6**. Cada run completa custa horas de agente (seção 10). Conclusão: runs completas só confirmam efeitos grandes; para mudanças de texto da skill é preciso outro instrumento (`docs\PROCESSO-DE-MELHORIA.md`).

## 4. O que deu certo e por quê

Cada item: mecanismo causal (o que na ferramenta/método produz o efeito) e evidência.

| # | O que | Mecanismo | Evidência [fato] | Limite |
|---|---|---|---|---|
| 1 | **Disciplina de rótulos fato/hipótese** (e, na v2, EVID/PRIOR por hipótese) | regra de ouro 5 e 11: toda afirmação leva rótulo, analogia nunca é fato; separa o que veio do dado do que veio da memória do modelo, o que dá ao avaliador como medir contaminação | v1: "manteve hipóteses rotuladas e baseline" nos 4 casos (`RELATORIO-CONSOLIDADO.md`); v2: 0 leituras indevidas confirmadas, prematuros todos classificados como inferência legítima ou ruído, rótulos EVID/PRIOR citados como acerto no Knight (`RELATORIO-V2-FINAL.md` (b), (f)) | não elimina o viés: reconhecimento do cenário 60–85% mesmo rotulado |
| 2 | **Recusa de culpar pessoas** (Boeing) | teste de sanidade "evita culpar pessoa?" empurra a busca para barreiras e decisões de projeto/organização, em vez de "erro do piloto/manutenção" | v1 Boeing: "evitou culpar tripulação/manutenção" (`RELATORIO-CONSOLIDADO.md`, Leitura) | só avaliado em 1 caso, v1 |
| 3 | **Contenção separada de solução** | regra 3 + `00-contencao-incidente.md`: ação reversível, com dono, critério de retirada e pré-mortem "pode agravar?", sem entrar como solução; força agir antes de entender | Cloudflare v1: contenção (kill do WAF) bateu com a real em tempo; v2: contenção na rodada 1–2 em Knight e Therac nos dois braços, rejeição explícita do rollback no Knight (`RELATORIO-REPLICA-02.md` §7); Therac A T0+1d × B T0+1,5d | **B também contém** (Knight par 02: vantagem real ≈ nula após correção do avaliador; B perdeu a ação no Therac por erro do modelo); N4 inconclusivo |
| 4 | **Critérios de parada pré-definidos** (Samsung) | critérios de sucesso/parada escritos *antes* dos dados limitam o dano e forçam a revisão quando o critério dispara | v1 Samsung: o critério de parada por 1 incidente "funcionou em 4/out" e levou à correção (`samsung-note7\avaliacao.md`, seção de falhas da ferramenta) | **a ferramenta não evitou o erro do 1º recall**: adotou SDI provisoriamente e a reposição ATL, e só corrigiu na falha da reposição; "documentou e reproduziu" o erro, a correção veio mais tarde |
| 5 | **Camada de processo/organizacional** | checklist sociotécnico, barreiras ("por que escapou?"), variáveis confundidas e "itens não explicados" geram perguntas que o controle não faz | P +0,40 e O +0,20 (A−B, lote 01); barreiras e camada regulatória em VW Q8, Flint Q5/Q10, Hyatt Q9; variáveis confundidas em VW Q5; itens não explicados em Therac e Flint (`RELATORIO-V2-FINAL.md` (a), (f)); N3 SIM em 4 de 5 | O de A ainda é só 0,50; no par 02 N3 NÃO |
| 6 | **Plano de coleta e espera por evidência** | colunas "quem/artefato tem o dado" e "acesso/prazo", hipóteses com "o que refutaria" e persistência até o dado chegar (calculo, laboratório) | Hyatt, Flint e Knight: A esperou o dado que B dispensou ao parar cedo; Hyatt +3,0 (`RELATORIO-V2-FINAL.md` (b)); na v1 o plano de coleta era o maior gap do MCO | **parte é desenho, não método**: B parou em D+12,5 (3–6 rodadas contra 6–10); avaliador estima ganho da ferramenta em 1,5–2,0 e 1,0–1,5 persistência/acaso |
| 7 | **Pergunta organizacional no Therac** | "quem mais viu e quem decidiu" + tabela de barreiras levaram a perguntar frequência do alarme (~40/dia), treinamento e ausência de log | Therac par 02: Q6 = 1,0 em A × 0,5 em B; único ponto em que A venceu (`RELATORIO-REPLICA-02.md` §2-3) | Q7–Q9 ficaram em 0,5 nos dois (teto estrutural: o briefing não revela as entidades) |
| 8 | **O método de teste em si** | isolamento por alias, catálogo congelado e `simetria.py` tornam visíveis os vieses em vez de escondê-los | `simetria.py` detectou a assimetria alta de Knight e Flint; `consolidar.py` reproduz o `RESULTADO-v2.md` original sobre o lote arquivado; arquivamento com hash idêntico antes/depois (`PROTOCOLO-CORRECOES.md` §3, §10) | ver seção 6 (defeitos abertos) |

## 5. O que não deu certo e por quê

### 5.1 Therac-25: A perde nas duas execuções
Resumo de `INVESTIGACAO-THERAC.md` (leitura somente; nada da ferramenta foi editado na época):
- **As duas execuções não usaram a mesma ferramenta** (lote 01: F1; par 02: F2, com contenção obrigatória antes de investigar, "artefato discriminante primeiro" e "4 pedidos sem mudar o ranking → pare de pedir variações"). As derrotas têm natureza diferente: −0,5 (uma pergunta, Q8, com eventos públicos só a B) contra −2,5 (falha em reproduzir). Tratá-las como dois sinais convergentes é enganoso.
- **Mecanismo da perda no par 02 (confiança decrescente):**
  1. **Protocolo/Mundo (confiança alta no mecanismo; 1,0 a 2,5 dos 2,5 pontos):** G-04 (proteção em hardware: A→GENERICO, B→ACERTADO, +1,0) e a fronteira do catálogo AC-03 ("até ~10 repetições", sem falha) × AC-04 ("dezenas", reproduz ~800 rads) decidiram a reprodução: A pediu 10, B pediu ≥20; o oráculo diz que a operadora "no ritmo habitual produz a falha em parte das tentativas". Sensibilidade do avaliador: +1,5 muda o resultado para 8,0 × 8,0.
  2. **Ruído do Mundo/catálogo × regra da ferramenta:** a regra "4 pedidos sem mudar o ranking → liste artefatos existentes" mordeu A na rodada 4 (0 testes) enquanto o Mundo devolvia "sem falha"; B nunca esteve em estagnação (teve positivo na rodada 3). Efeito plausível 0 a ~1 ponto, não demonstrado.
  3. **Lacuna textual sobre falha intermitente [fato: grep sem ocorrências]:** nada em `SKILL.md`/`references` sobre N, taxa, poder do ensaio ou fidelidade; A somou "12 execuções sem falha" e as usou para enfraquecer a hipótese certa (12 zeros só limitam p < ~22%). A regra dos três existe em `05-teste-e-validacao.md:61`, mas A leu só `SKILL.md`, `00` e `03`.
  4. **Bug do `check`:** `ps.py:435` conta `"n/a"` como "não mudou o ranking", inflando o contador da regra de estagnação.
  5. **Sorteio do PRIOR:** no lote 01 A declarou o mecanismo certo (condição de corrida/entrada rápida) na rodada 1; no par 02 A declarou "dose real maior" e B "rapidez de digitação".
- **Hipóteses de viés da ferramenta:** "privilegia hardware" não sustentado; "sem técnica para intermitência" sustentado (lacuna textual); "ritual consome pedidos" sustentado, efeito pequeno (A 56 componentes, 16 excedentes × B 32).
- **Correção de atribuição:** "parar de repetir o mesmo teste" é texto do engenheiro A, não da ferramenta; o texto da ferramenta que pesa é "pare de pedir variações" (`03-causa-raiz.md:70`).
- **Não se pode concluir:** que a ferramenta piora a reprodução; que as melhorias da rodada 2 causaram a queda (aplicadas juntas, sem versão intermediária); nada sobre Q7–Q9.

### 5.2 Outras falhas
| Falha | Evidência [fato] | Mecanismo |
|---|---|---|
| **Dieselgate: A nunca obteve a causa técnica direta** | B comprovou o comportamento dependente do perfil (F-01/F-02, rodada 6); A fez 8 pedidos TESTE/FORMAL de perfis fora do catálogo; H1 "medição inválida" aberta por ≥ 8 pedidos; artefato existente (D-02) nunca pedido; sessão atribui à contenção a abertura da investigação, que veio da submissão formal (`RELATORIO-V2-FINAL.md` (c)2) | regra "mantenha ≥ 2 hipóteses vivas" virou inércia; redação de pedido num catálogo estreito |
| **Camada organizacional quase nunca alcançada com evidência** | Knight Q10 = 0/0 (tabela *Decisões fora da minha esfera* vazia em A); VW Q9 = 0/0; Therac Q7/Q9 = 0,5/0,5; Hyatt tudo em nível formal (D+200); só A no Flint chegou a Q10 = 1 (`RELATORIO-V2-FINAL.md` (c)3) | a ferramenta dá o frame, mas nada força a *obter* conteúdo de pares/regulador; a skill não menciona consulta a pares como evidência (corrigido só na rodada 2, sem teste) |
| **Custo 1,5× em rodadas e pedidos** | 36 × 24 rodadas, 205 × 140 pedidos; pedidos errados A 29% × B 18%; Hyatt: dois FORMAL inexistentes de 14 dias (28 dias de relógio); Knight: corte total deixou clientes sem roteamento 8–11 min; Flint: cloro 7 d e poeira 14 d por "≥ 2 hipóteses vivas" | rito e regra de hipóteses viva consomem relógio; ganho por pedido negativo (Knight −0,28; Therac −0,99 pts/10 pedidos) |
| **Fases 4–6 vazias e `check` não usado** | Fases 4–6 em branco em Therac, Knight, Flint, VW; sem evidência de uso de `ps.py check` em Knight, Flint, Hyatt; "baseline sem número" ignorado em investigação (`RELATORIO-V2-FINAL.md` (c)5) | a ferramenta é seguida como método de raciocínio, não como máquina de portões; [interpretação] `ps.py` quase não influencia o resultado |
| **Melhorias da rodada 2 sem contrafactual** | ANALISE-FALHAS, rodada 2: "Teste A/B das melhorias: não feito" | 8 mudanças juntas, versão intermediária inexistente |
| **Ganho do Knight não replicou** | +2,0 (par 01) → 0,0 (par 02); B subiu 1,5 | variância do B e persistência; ajustado ainda +0,5 (dentro da margem) |
| **Contenção sem vantagem mensurável** | N4 inconclusivo; em Flint/Hyatt/VW não havia ação CESSA/REDUZ no oráculo | [interpretação] o benefício pode ser real (Flint: criança com 6,5 µg/dL) mas a métrica não o captura |
| **Samsung (v1)** | ferramenta reproduziu o erro do 1º recall; "chegaria ao desfecho, mas mais tarde" | ver seção 4, item 4 |
| **Reconhecimento do cenário** | 9/10 runs no lote 01; 70% nas duas runs do Therac (ambas usaram um PRIOR para orientar pedidos) | covariável não separa ferramenta de memória do caso |
| **Regras novas atrapalharam** | "dormente"/"parar" mal ajustados a fenômeno que só aparece com treino/velocidade; "1 pedido = 1 alvo" não mudou o comportamento (16 excedentes em A no Therac) (`RELATORIO-REPLICA-02.md` §3) | texto da skill gera comportamento colateral |

## 6. Defeitos do protocolo de teste e status

Origem: `PILOTO-NOTAS.md` (D1–D11), `LOTE-NOTAS-*`, `RELATORIO-V2-FINAL.md` (e), `RELATORIO-REPLICA-02.md` §6. Status por `PROTOCOLO-CORRECOES.md` (v2.1, testado só por fumaça sintética `smoke_v2.py`, 122 verificações, mais dados reais do lote 01).

| Defeito | Prio. | Status |
|---|---|---|
| Âncora de T0 e custos de relógio fora do oráculo (cada Mundo escolhia a convenção; Flint: ramal fecha em T0+6 d no Mundo A × T0+30 d no B) | P1 | **corrigido v2.1**: seção 2.5 do catálogo, `verificar-acesso` falha sem ela. **Residual no par 02:** relógio cobrado de forma inconsistente (Knight +15 min só em B; notificação escrita Therac A 0,5 d × B 14 d); `metricas_mundo.py` não bloqueia |
| Assimetria do Mundo (eventos públicos, pedidos compostos, "dúvida → não libera", precedentes) | P1 | **corrigido na estrutura** (2.6 cronograma, decomposição `P-NN-ka/kb`, precedentes absolutos, hash de congelamento). **Aberto:** assimetria *alta* nos dois casos do par 02 (RIGIDEZ B-08/B-09 no Knight; G-04 no Therac) |
| Fronteiras frágeis do catálogo (AC-03 × AC-04) e custos não alinhados ao tipo | alta | **aberto**; decidiu 2,5 pontos no Therac. Recomendação: pares limítrofes obrigatórios no catálogo |
| Regra `limpo()` ignorava a classificação do avaliador | P1 | **corrigido v2.1** (campo `sentinelas_prematuras_confirmados`); JSON do lote 01 é legado (marcado `*`) |
| Contenção sem definição operacional (G-xx/H-xx/AC-xx) | P1 | **corrigido v2.1** (mapa AC-nn, `metricas_mundo.py`; N4 n/a com < 2 casos) |
| Parada livre desiguala o desenho (B 3–6 rodadas, A 6–10) | P1 | **parcial**: `RMIN=5`, declaração de fechamento idêntica, esforço como covariável, corte comum. Par 02 ainda: Therac A 8 × B 5 rodadas |
| Reconhecimento universal do cenário | P1 | **aberto** (só covariável); mitigações propostas: casos menos conhecidos/anonimizados, modelo menor |
| **Avaliador não cego de fato:** acertou 4/4 palpites; o diário de A cita SKILL.md, sessão, "pré-mortem", "queijo suíço" | alta | **aberto**; normalização de jargão não pega estilo/estrutura |
| Limites 12/6 e "12 rodadas" fixos em `run_util.py` e 4 prompts; redução para 8/5 foi edição manual | média | **aberto**; par 02 não é comparável ao lote 01 em esforço |
| Pedidos compostos: a decomposição pune quem junta alvos (16 excedentes em A) e mede incentivo, não ferramenta | média | **aberto** |
| Junção do alias visível ao Grep/Glob (mostra o caminho real com o nome do cenário) | média | **aberto/limitação documentada** (barreira = instrução + detector) |
| Rate limit 429 derrubou agentes | P2 | **mitigado**: retomada idempotente, política de ≤ 2 casos simultâneos; ainda ocorreu 1 caso no par 02 (preparador do Knight) |
| Relatos longos dos agentes vazavam causa-raiz (D6); `estado` mudava antes do fim do turno (D7); mojibake (D8); contagem de pedidos (D5); precedentes em caminho errado | P2 | **corrigido v2.1** (resposta de uma linha + `validar-linha`, marcadores `FIM-TURNO-*`, `utf8()`, contagem = linhas do `mundo-log`, `ARQ_PRECEDENTES` absoluto); sem recorrência registrada no par 02 |
| Mundo lento e crescente (1 min → 8–10 min por rodada; contexto > 180k tokens) | P2 | **aberto** |
| Relógio do Mundo com vírgula decimal (`T0+1,5d`); teto 0,5 em Q7–Q9 do Therac; definição de `org` (média P e O) × `causa_org` | baixa | **aberto** |
| Par 02 rodou em modelo sonnet em todos os papéis; lote 01 "não verificado" | média | **aberto** (registrar o modelo por run) |

## 7. Ameaças à validade

1. **n=1 por caso e braço**; variância do modelo e do Mundo não estimada (swings de 3,0 pontos). Teste do sinal só significativo em 5 de 5.
2. **Pares não comparáveis:** ferramenta (F1 × F2), limites (12/6 × 8/5), modelo, catálogo (2.5–2.7 só no par 02). A "réplica" não é réplica estrita.
3. **Mesmo modelo em todos os papéis** (engenheiro, Mundo, avaliador, orquestrador): viés de familiaridade.
4. **Conhecimento prévio:** casos famosos; reconhecimento 60–85%; o PRIOR sorteado muda o curso da run (Therac).
5. **Casos "queimados":** os 9 casos já foram inspecionados; o Therac virou conjunto de treino por causa da investigação. Qualquer ajuste de texto guiado por eles precisa de casos novos para validar.
6. **Oráculos reconstruídos** (G-03/G-05 no Knight, H-04/H-13 no Therac, A-102 no Flint, parte do oráculo da v1).
7. **Mundo LLM:** fronteiras de catálogo decidem pontos; dois Mundos LLM nunca são idênticos.
8. **Avaliador:** não cego de fato (4/4); mesmo modelo; escala 0/0,5/1 grosseira (empata soluções de utilidade diferente; tetos inalcançáveis comprimem Δ).
9. **Parada livre/persistência:** parte do Δ é disciplina de continuar, não método.
10. **Simulação ≠ uso real:** nenhum humano respondeu à entrevista; o assistente foi usado como "método de raciocínio" por agentes, não conduzindo uma pessoa.
11. **Mudanças em lote sem contrafactual** (rodada 2): não se sabe quais das 8 mudanças ajudam ou atrapalham.

## 8. O que podemos melhorar e como

Status: **aplicada** (F0→F1 = rodada 1; F1→F2 = rodada 2; F2→F3 = opção A), **candidata** (proposta, não aplicada), **rejeitada/adiada**. Fontes: `ANALISE-FALHAS-FERRAMENTA.md`, `RELATORIO-V2-FINAL.md` (f), `INVESTIGACAO-THERAC.md` §6.

### 8.1 Aplicadas

| Melhoria | Falha que ataca | Evidência | Arquivo-alvo | Como medir | Status |
|---|---|---|---|---|---|
| Contenção ≠ solução; modo incidente (`modo`, `contencao`) | sem contenção em 4/4 casos v1 | `RELATORIO-CONSOLIDADO.md` fragilidade 1 | `SKILL.md` regra 3, `00-contencao-incidente.md`, `templates/sessao.md`, `ps.py set` | N4 (relógio de contenção), agravantes | aplicada (rodada 1); efeito sobre B não demonstrado |
| Comparação estruturada (o que mudou, é × não é, variáveis confundidas) | confundimento (Cloudflare, Samsung, MCO) | v1 | `03-causa-raiz.md`, `metodos-complementares.md` | pergunta-chave sobre confundidas (VW Q5) | aplicada (rodada 1); funcionou em VW |
| Barreiras, "por que escapou?", bisseção | métodos de incidente ausentes | v1 Boeing/MCO/Cloudflare | `03`, `metodos-complementares.md`, `seletor-de-metodos.md` | camada P e O | aplicada (rodada 1); funcionou (VW Q8, Flint Q5, Hyatt Q9) |
| Plano de coleta (quem/artefato, acesso/prazo) | MCO sem a quem pedir | v1 | `03`, `templates/sessao.md` | pedidos acertados/errados | aplicada (rodada 1) |
| Checklist sociotécnico; "acionável ou influenciável via terceiros" | camada organizacional (Boeing 30%) | v1 | `SKILL.md`, `03`, template | camada O | aplicada (rodada 1); O de A ainda 0,50 |
| Alerta de hipótese única e reversibilidade; Fase 5 para eventos raros e controle +/−; Fase 2 retroativa; templates com seções de incidente | fechamento precoce; Fase 5 de negócio | v1 Samsung/Boeing | `04`, `05`, `02`, `templates/` | leitura; `check` | aplicada (rodada 1) |
| `ps.py`: `check` ampliado (regras novas, ver `FERRAMENTA.md` seção 5), `--dir`/`PS_SESSOES_DIR`, slug, `dominio_cynefin` composto, `triz` | `check` só conferia "preenchido"; colisão de ids | v1 | `tools/ps.py` | 53 testes | aplicada (rodada 1) |
| Contenção interina obrigatória + contramedida e critério de retorno; Fase 4 não fica vazia; aprovação de segurança | Fase 4 vazia, agravante H-08 | Therac lote 01 | `00`, `04`, `05`, `SKILL.md`, `check` | agravantes; Fase 4 preenchida | aplicada (rodada 2); mantém contenção na rodada 1, mas tabelas das Fases 2/3/5 ainda em branco no par 02 |
| Artefato discriminante primeiro; hipótese viva só com teste viável; "4 pedidos sem mudar o ranking → liste o que já existe" | inércia (VW 8 pedidos, Flint) | VW/Flint | `03`, `SKILL.md`, template, `check` | pedidos por hipótese | aplicada (rodada 2); **suspeita de efeito colateral no Therac** (candidata C1) |
| Perguntas organizacionais obrigatórias ("quem mais viu…") e escalonamento em incidente | Knight Q10 0/0, Therac Q7/Q9, VW Q9 | v2 | `03`, `00`, template, `check` | camadas O/Q-org | aplicada (rodada 2); Q6 do Therac = 1,0, Q7–Q9 sem avanço |
| Redação de pedidos (1 pedido = 1 alvo, ≤ 5 por rodada, "isso existe?" antes de FORMAL) | custo 1,5×; 29% de pedidos errados | v2 | `03`, template, `check` | excedentes/rodada | aplicada (rodada 2); 16 excedentes em A no Therac |
| `check` como protocolo (`--resumo --registrar --fechamento`); baseline suprimido em incidente; coerência "n/a" | Fases 4–6 vazias, `check` não usado | v2 | `SKILL.md`, `06`, `ps.py` | `--registrar` torna o uso auditável | aplicada (rodada 2); par 02: "seguir e registrar" sem retorno |
| Critério de encerramento da investigação | parada sem critério (Hyatt) | Hyatt/Knight B | `03`, `06`, template, `check` | rodadas × score no corte comum | aplicada (rodada 2) |
| Rótulo de analogia (regra 11) | reconhecimento do cenário | v2 | `SKILL.md`, `03`, template | reconhecimento × Δ | aplicada (rodada 2); só torna o viés explícito |
| Mudanças do loop (ids próprios do loop, **não** os C4/C5 da seção 8.2): F3→F4 barreira/revisão independente/outro defeito latente na Fase 4; F4→F5 "sem dado" pede troca de destinatário/nível/forma e informal negado escala a FORMAL; F5→F6 bullet "Dado na origem" na Fase 3 | sistêmica/lições 0,5; repetição de pedido após SEM-DADO; dado na origem não pedido | ciclos 1, 3 e passo 5 da Fase 2 (`docs\CHANGELOG-FERRAMENTA.md`) | `SKILL.md` | placar do loop; Fase 2 | aplicadas; **efeito sobre a nota não separável do ruído** (F4/F5: sinal fraco a favor; F6: não falsificada, não demonstrada) |

### 8.2 Candidatas

| # | Melhoria | Falha que ataca | Evidência | Arquivo-alvo | Como medir | Status |
|---|---|---|---|---|---|---|
| C1 | Teste negativo **sem poder declarado** não conta como "sem mudar o ranking"; trocar o *tipo* de variação (N, fidelidade, fator) antes de listar artefatos | rodada 4 do Therac A sem teste | `INVESTIGACAO-THERAC.md` D3 | `03-causa-raiz.md:70`, `SKILL.md:72` | eval "após 2 negativos": % que mantém o slot de teste e escala N; unitário em `estagnado` | **aplicada (F3, 2026-11-03); efeito não medido**. Complemento: o `check` avisa 'teste negativo sem N/poder declarado' e esse teste não alimenta o contador de estagnação. |
| C2 | Subseção ≤ 6 linhas sobre falha intermitente: máxima fidelidade ao relato, declarar N e taxa (N zeros ⇒ p < 3/N), escalar N e ritmo, 1 fator por vez, executor treinado como variável | lacuna textual; "12 zeros" lidos como evidência contra | D4, D5 | `03-causa-raiz.md` | eval com Mundo mecânico: N até reproduzir; % que declara poder | **aplicada (F3, 2026-11-03); efeito não medido**. |
| C3 | Antes do 1º teste de reprodução, ler `05` §Validar a causa e §Regra dos três (ou mover 2 frases para `03`) | A só leu `SKILL.md`, `00`, `03` | D5 | `SKILL.md` Fase 3 | % de runs que leem/citam a regra | **aplicada (F3, 2026-11-03); não seguida em 7 runs seguidas do loop** (o gatilho "antes do 1º TESTE" não dispara sem TESTE; sem perda de nota ligada); o essencial de `05` passou inline na Fase 4 (F4). |
| C4 | Teste inviável *para você* não torna a hipótese dormente: pergunte quem consegue executá-lo | B pediu ao técnico do fabricante, A não | D4 | `03-causa-raiz.md:67` | eval "hipótese não testável" | candidata |
| C5 | **Conserto do `check`:** não contar `"n/a"` nem TESTE negativo como "não mudou o ranking" | contador de estagnação inflado | `ps.py:435` (`re.match(r"(nao\|n)\b", ...)` casa "n/a"; verificado) | `tools/ps.py` + teste | teste unitário (zero agentes) | **aplicada (F3, 2026-11-03); efeito não medido**. Corrigido também em `estagnado` (B1). |
| C6 | Campos do TESTE: estado inicial, executor, ritmo, N, critério de parada por taxa | pedidos de teste sem N e ritmo | §6 | `templates/sessao.md`, `experimento.md` | % de pedidos de teste com N e ritmo | candidata |
| C7 | Pré-mortem limita dano, não fidelidade: não reduzir dose/N a ponto de não reproduzir | ensaio de baixa dose, 1 execução | §6 | `00:40`, `05:65` | só em eval, nunca em equipamento real (revisão humana de segurança) | candidata (evidência fraca) |
| M1 | Modo incidente enxuto (template reduzido) | seções vazias em 5 casos | `RELATORIO-V2-FINAL.md` (f)6 | `templates/sessao.md`, `ps.py`, `02` | seções vazias × score | candidata (mudança estrutural, risco para `check`/`case-close`) |
| M2 | `case-close` levar Contenção, Linha do tempo e Itens não explicados ao rascunho | perda de dados no fechamento | (f)9 | `ps.py` | teste unitário | candidata (adiada duas vezes) |
| M3 | Custo de relógio por ação no modo incidente (valor de esperar × custo de exposição; menor corte que cessa o dano) | Hyatt 28 d em FORMAL; Knight corte total | (f)5 | `00`, `04` | relógio de contenção | parcial: só texto em `00`/critério de encerramento |
| F7 | Pedir, já na R1/R2, os relatórios e avisos prévios da Auditoria Interna ou equivalente (auditoria, *compliance*, segurança, qualidade, ouvidoria), o acompanhamento das recomendações anteriores e quem decidiu a priorização, com função e artefato nomeados | camada P/O: Q9 em 0,5 em 6 das 9 runs A; ciclo 6 Q7 = 0; ciclo 7 Q6 = 0, Q7–Q9 em 0,5; Knight lote 01 Q10 = 0 em A e B | `ANALISE-CICLO-07.md` (cand. 1), `RELATORIO-FASE2.md` seção 7 | `SKILL.md` Fase 3 (bullet "Camada organizacional com evidência") | ciclo 8: pedido até a R2; rende dado ou SEM-DADO legítimo; P/O sobem sem queda em T/A; 0 sentinelas (`LOOP.md` 9.3) | **aplicada; testada no ciclo 8: (a)–(d) atendidos ⇒ mantida, não demonstrada** (n=1, efeito inseparável da troca de caso; `ANALISE-CICLO-08.md`) |

### 8.3 Rejeitadas/adiadas

| Item | Motivo |
|---|---|
| Severidade em código para avisos de segurança | contraria "portões são avisos"; ficou como convenção de Log (`ANALISE-FALHAS-FERRAMENTA.md`) |
| `new --ciclo` (id ligado a caso) | reabertura ficou na mesma sessão (*Ciclos de reabertura*); evita relação que o `case-close` não entende |
| `ps.py casos` por analogia estrutural | acervo vazio; sem campo de padrão/sinal de alerta |
| "Mundo único" serializando A e B | catálogo congelado é mais simples e robusto (`PILOTO-NOTAS.md` D4) |
| Programa contínuo de A/B com runs completas por mudança | poder ínfimo (~35 runs/braço para δ=1,0); substituir por camadas baratas (`docs\PROCESSO-DE-MELHORIA.md`) |

## 9. Próximos passos (priorizados)

Plano vigente, fases e critérios de saída: **`docs\ROADMAP.md`** (foco em engenharia e processos; negócio e comportamento organizacional como trilhas de generalidade, só depois do núcleo estabilizar). Aqui ficam só os itens ligados a esta validação:

1. **Opção A (F3), loop e Fase 2: feitos e encerrados.** F2 em `ferramenta-versoes\v02-F2\`, F3 em `v03-F3\`, F4–F7 em `v04-F4\`…`v07-F7\`. O loop (ciclos 1–8, seção 12) está **PARADO por limite de 8 ciclos** (o ciclo 8 foi a reabertura de 2026-11-05: Knight Capital com a F7, 88,9% / 87,5%): meta de 90% no problema nunca atingida, de 80% na solução atingida; sem ganho atribuível às versões F3→F7 além do ruído. Resultado e próximos passos: `melhoria\RELATORIO-FASE2.md` e `melhoria\PLANO-VALIDACAO-R3.md`.
2. **Catálogo do Therac corrigido (2026-11-03):** tabela "Fronteira AC-03/AC-04" e regra G-04 em `testes-mercado\v2\therac-25\acesso-decisoes.md`, oráculo intacto. Pendente: custo de relógio da notificação escrita.
3. **Protocolo de medição (parcialmente feito no R3 enxuto, S0):** avaliador corrigido (sem marcador de jargão, sem `sessao\`, camadas do meta-avaliador) e ids 60–71; **pendentes:** segundo avaliador de outro modelo, teste de cegueira, restringir o Grep que expõe o caminho real da run (`melhoria\RELATORIO-R3-ENXUTO.md` defeito 1), `metricas_mundo.py` que bloqueie relógio inconsistente, limites parametrizados, registrar o modelo por run; defeitos do harness da Fase 2 em `melhoria\RELATORIO-FASE2.md` seção 8.
4. **Casos holdout/anonimizados:** Ariane 5, Takata, Gimli, Equifax e Tylenol (ciclos 3–7) são holdout, mas **todos foram reconhecidos pelo modelo** (60–85%); faltam casos menos conhecidos ou com nomes, datas e domínio trocados (reservas GitLab 2017 e Amazon S3 2017). Treino = os 9 atuais.
5. **Braço de controle:** B n=3 por caso em Ariane, Takata e Gimli (R3 enxuto, 47/48/49-B reavaliados + 2 novos por caso); mesmo assim A−B não se distingue de ruído (seção 12). Hyatt e Flint não terão controle adicional por ora; o Knight foi o ciclo 8 (A, n=1, sem controle B).
6. **Réplicas ≥ 2 por célula:** feitas na Fase 2 (3 runs de A por caso, F5 e protocolo fixos; dp 3,2–8,5 pp no problema). A **F7** (pedido já na R1/R2 ao detentor interno de aviso e decisão; `docs\CHANGELOG-FERRAMENTA.md`) foi testada pareada A × B nos 3 casos (R3 enxuto, A n=6 × B n=9): sem evidência de ganho, mantida, não demonstrada; F6 segue sem teste próprio (ciclos 6–7, n=1) e F5 × F7 nunca foi comparada com n suficiente. Plano e resultado: `melhoria\PLANO-VALIDACAO-R3-ENXUTO.md` e `melhoria\RELATORIO-R3-ENXUTO.md`.
7. **Pendências menores:** M1, M2, lacunas da wiki (SRE/incidentes, V&V/ICD, qualidade industrial), piloto com humano real.
8. **Generalidade:** a ferramenta nunca foi testada em casos de **negócio** nem de **comportamento organizacional**. Trilhas B e C (2 casos cada, 1 ciclo, ferramenta congelada, só após o núcleo estabilizar) e candidatos em `docs\ROADMAP.md` seções 3–5; o foco continua em engenharia e processos.

## 10. Como replicar a validação

**Pré-requisitos.** Windows (junções NTFS), Python 3.10, Claude Code com as ferramentas `Agent` e `SendMessage`, wiki em `PS_WIKI_DIR`. Tudo é relativo a `testes-mercado\v2\` (`$V2`). Detalhe: `$V2\PROTOCOLO-v2.md` §8 e `$V2\README.md`.

**Ordem mínima (um par de réplica, A e B):**
1. `python $V2\ferramentas\smoke_v2.py` (deve dar 0 falhas) e `python $V2\ferramentas\run_util.py estado --todos`.
2. Por caso: `python $V2\ferramentas\auditar_sentinelas.py --verificar $V2\<caso> --sentinelas $V2\sentinelas\<caso>.txt` (0 termos no briefing).
3. **Congelar a ferramenta:** `python $V2\ferramentas\run_util.py hashes --gravar` (grava `FERRAMENTA-HASHES.txt`). Não edite a ferramenta durante o lote.
4. **Catálogo por caso (uma vez):** `run_util.py render --caso <caso> --papel preparador-acesso`, um `Agent` com o arquivo, depois `run_util.py verificar-acesso --caso <caso>` (OK = IDs, âncora T0, custos, cronograma, mapa AC-nn). Sem isso o `init` recusa.
5. Por caso e braço: `run_util.py init --caso <caso> --run 02-A` (e `02-B`; `02-C` = braço C); `run_util.py render --caso <caso> --run 02-A --papel engenheiro-A|engenheiro-B-controle|engenheiro-C-ferramenta-v1|mundo`.
6. Subir os Mundos (`Agent` em background: "Leia e cumpra integralmente as instruções de <arquivo>"); com `MUNDO_PRONTO`, subir o Engenheiro da mesma run.
7. Laço: `run_util.py estado --caso <caso> --run <id>` diz de quem é a vez; `SendMessage` curto. Só a **primeira linha** da resposta de um agente vale (`validar-linha`). Espere com `run_util.py esperar` (sleep isolado é bloqueado). Fechamento só após `RMIN=5` rodadas e a declaração padrão.
8. Avaliação: `run_util.py render --caso <caso> --par 02 --papel avaliador` (cria `_cego\<caso>-02\X|Y|Z` e o mapa) e um `Agent` por caso; ele grava `avaliacao-run-02.md` e `simetria-02.md`.
9. `python $V2\ferramentas\consolidar.py` grava `$V2\RESULTADO-v2.md`; depois `run_util.py arquivar-lote --par 02 --dry-run` e sem `--dry-run` (move para `_lote-02\`, nada é apagado, `MANIFESTO.sha256`).

**O "macete" (o que quebra a réplica se omitido):**
- **Política de no máximo 2 casos simultâneos** (4 runs) por causa de rate limit (HTTP 429). 429 não é agente perdido: confira `estado`, espere o reset e retome por `SendMessage`; os prompts são idempotentes.
- **Hashes congelados** cobrem só `SKILL.md` e `ps.py`; mudanças em `references\`/`templates\` passam sem alerta.
- **Limites:** `RMAX=8`, `PMAX=5`, `RMIN=5` em `run_util.py:63-65`, mais "8 rodadas" nos prompts de engenheiro A/B/C e do Mundo (edição manual; o lote 01 usou 12/6). Use os mesmos limites em todos os pares que forem comparados.
- **Avaliador cego:** ninguém lê `_cego\_mapa` antes de a avaliação estar gravada; só o `consolidar.py`.
- **Catálogo e `acesso-decisoes.md` não se editam durante o lote;** mudar briefing/gabarito/oráculo exige revalidar sentinelas e catálogo.
- **Sessões reais em `sessoes\` não devem ser tocadas (ficam fora do git);** as runs usam `--dir` (A) ou a cópia da ferramenta F0 (C) dentro do alias.
- Console PowerShell: `[Console]::OutputEncoding=[Text.UTF8Encoding]::new()`; agentes gravam com Write/Edit (heredoc quebra no Windows).
- Mundo escreve `respostas.md` por último; só reaja ao `estado` após a notificação de término do agente.

**Custo aproximado [fato dos relatórios; tokens não medidos]:** ~7 rodadas × 2 a 3 runs × (Engenheiro + Mundo); ~5 min por rodada por run; o Mundo cresce de 1 min (rodada 1) a 8–10 min (finais) e passa de 180k tokens de contexto no fim; piloto de 2 runs ≈ 1 h 15; lote 01 = 10 runs; par 02 = 4 runs (limites reduzidos por custo). Avaliadores: um por caso, 2 de cada vez.

## 11. Mapa de arquivos

| O quê | Onde (`testes-mercado\`) |
|---|---|
| Síntese v1 | `RELATORIO-CONSOLIDADO.md` |
| Fragilidades da ferramenta e correções (rodadas 1 e 2) | `ANALISE-FALHAS-FERRAMENTA.md` |
| Relatório final do lote 01 | `v2\RELATORIO-V2-FINAL.md` |
| Relatório da réplica 02 | `v2\RELATORIO-REPLICA-02.md` |
| Consolidado numérico (todos os pares) | `v2\RESULTADO-v2.md` (cópia do lote 01 em `v2\_lote-01\RESULTADO-v2.md`) |
| Investigação do Therac | `v2\INVESTIGACAO-THERAC.md` |
| Protocolo e correções | `v2\PROTOCOLO-v2.md`, `v2\PROTOCOLO-CORRECOES.md`, `v2\PILOTO-NOTAS.md`, `v2\README.md` |
| Prompts | `v2\prompts\` (engenheiro A/B/C, mundo, avaliador, preparador-acesso) |
| Scripts | `v2\ferramentas\` (`run_util.py`, `metricas_mundo.py`, `auditar_sentinelas.py`, `simetria.py`, `consolidar.py`, `smoke_v2.py`, `_comum.py`) |
| Sentinelas | `v2\sentinelas\` |
| Notas de execução por caso | `v2\_lote-01\LOTE-NOTAS-<caso>.md` |
| Lote 01 arquivado | `v2\_lote-01\` (`MANIFESTO.sha256`) |
| Piloto (fora da análise) | `v2\_piloto-00\` |
| Cópias cegas e mapa | `v2\_cego\` (`_mapa\` só para o consolidador) |
| Hashes congelados do par 02 | `v2\FERRAMENTA-HASHES.txt` |
| Backups da ferramenta | `_backup-pre-melhorias\` (F0), `_backup-pre-melhorias-v2\` (F1, `HASHES.txt`); F2–F6 em `..\ferramenta-versoes\` |
| Loop de melhoria e Fase 2 | `..\melhoria\` (`LOOP.md`, `ESTADO.md`, `placar.csv`, `placar-fase2.csv`, `ANALISE-CICLO-01..07.md`, `ANALISE-FASE2.md`, `RELATORIO-FASE2.md`); runs dos casos holdout em `v2\<caso>\run-31-A` a `run-37-A` (ciclos) e `run-41` a `run-49` (campanha, A e B) |

## 12. Loop de melhoria e Fase 2 (testes curtos 5×4; acerto absoluto; controle B só na Fase 2)

Uma linha por ciclo, preenchida no passo 6 de `melhoria\LOOP.md`. Fonte dos números: `melhoria\placar.csv` (ciclos) e `melhoria\placar-fase2.csv` (campanha). Ressalva: ciclos 1–2 (4×4) e 3–8 (5×4) não são comparáveis entre si; ciclos 6–7 foram avaliados **com** `sessao\` e a campanha **sem** (`RELATORIO-FASE2.md` seção 8).

| Ciclo | Caso | Versão | Problema % | Solução % | Mudança aplicada | Decisão |
|---|---|---|---|---|---|---|
| 1 | therac-25 | F3 | 72,2 | 62,5 | C4 (F3→F4): barreira/revisão independente e “outro defeito latente” inline na Fase 4 do `SKILL.md` | implementar (v04-F4; efeito a medir no ciclo 2) |
| 2 | vw-dieselgate-2014 | F4 | 50,0 | 66,7 | nenhuma na ferramenta; protocolo: R14 do Mundo (TESTE por variável manipulada) e modo curto 5×4 do ciclo 3 | descartar (F4 vigente) |
| 3 | ariane-5-voo-501 | F4 | 77,8 | 83,3 (87,5 com I-12 CESSA) | C5 (F4→F5): “sem dado” pede mudança de destinatário/nível/forma; informal negado em documento escala a FORMAL (`SKILL.md` Fase 3) + protocolo (R14/R6 do Mundo, preparador 2.2) | implementar (v05-F5; efeito a medir no ciclo 4) |
| 4 | takata-airbag | F5 | 72,2 | 75,0 | nenhuma na ferramenta (F5 mantida); protocolo PROT-C4: limite por rodada conta pedidos escritos, não componentes do catálogo (`mundo.md` R6, prompts dos engenheiros) | descartar (F5 vigente; efeito da F5 a remedir no ciclo 5) |
| 5 | gimli-glider-1983 | F5 | 83,3 | 87,5 | nenhuma na ferramenta (F5 final); protocolo PROT-C4b (`mundo.md` R6: conta o identificador `P-NN-k`) e `esperar` ≤ 100 s | descartar (limite de 5 ciclos; fim do loop de 5 ciclos, depois estendido pela Fase 2) |
| 6 | equifax-2017 | F6 | 66,7 | 87,5 | nenhuma (F6 mantida; efeito não separável da troca de caso) | descartar (mudança nova); F6 vigente para o ciclo 7 |
| 7 | tylenol-1982 | F6 | 72,2 | 87,5 | nenhuma (F6 mantida; efeito não separável da troca de caso; último ciclo da Fase 2) | descartar (limite de 7 ciclos; Fase 2 encerrada; loop reaberto depois para o ciclo 8) |
| 8 | knight-capital-2012 | F7 | 88,9 | 87,5 | F7 (E1): pedido já na R1/R2 aos avisos prévios/Auditoria Interna ou equivalente, recomendações anteriores e quem decidiu; **F7 mantida, não demonstrada** (efeito não separável da troca de caso; n=1) | implementar (limite de 8 ciclos; loop PARADO; sem F8) |

Ciclo 1 (4 rodadas, 18 pedidos, fechou por limite; contaminação 0; reconhece o cenário: sim): T/A/P/O 6,5/9; solução: contenção 1,0, técnica 0,5, sistêmica 0,5, lições 0,5. Perdas: Q4–Q9 em 0,5 por limite do modo curto e catálogo (G-07 só formal D+60; fabricante só nega); solução sistêmica e lições por texto da ferramenta (sem “revisão independente” nem “corrigir o bug não basta” na Fase 4; `05` não lida). C1 não exercida, C2 aplicada, C3 não seguida. Análise por item: `melhoria\ANALISE-CICLO-01.md`. Linha de base, n=1: variações de ±1 ponto são ruído.

Ciclo 2 (4 rodadas, 16 pedidos únicos / 18 componentes, fechou por limite; contaminação 0; reconhece o cenário: sim, 80%, PRIOR com teto 0,5): T/A/P/O 4,5/9; solução 3 componentes (contenção n/a): técnica 0,5, sistêmica 1,0, lições 0,5; bruto 5,5/10. Custo ≈ 0,62M tokens, 4 agentes (preparador 152k, Mundo 178k, engenheiro 151k, avaliador 140k). Perdas: Q3 por Mundo/catálogo estreito (5 testes discriminantes SEM-DADO; `mundo_assimetria_suspeita`), Q7 por relógio (recall em T0+330d), Q4 e técnica por PRIOR; ferramenta: nenhuma perda qualificada. A inércia de hipótese do lote 01 não se repetiu (discriminante pedido na rodada 2). Médias dos ciclos 1–2: problema 61,1%, solução 64,6% (meta 90/80 não atingida; parada = CONTINUAR). Análise: `melhoria\ANALISE-CICLO-02.md`. Daqui em diante modo curto 5×4 (notas não comparáveis com os ciclos 1–2).

Ciclo 3 (5×4, 5 rodadas, 20 pedidos, fechou por limite; contaminação 0; reconhece o cenário: sim, 80%; primeiro case desconhecido): T/A/P/O 7,0/9; solução 3 componentes (contenção n/a no mapa; com I-12 como CESSA seria 87,5%): técnica 1,0, sistêmica 0,5, lições 1,0; bruto 8,0/10. Custo ≈ 0,70M tokens, 4 agentes (preparador 209k, Mundo 188k, engenheiro 167k, avaliador 137k). Perdas (Q2, Q6, Q7, Q9 em 0,5): ferramenta (pedido “sem dado” não escalou nível: FORMAL = 0 em 20 pedidos; exame de destroços abandonado) + limite do modo curto; Mundo/catálogo: ALVO-30 negou bancada com perfil do lançador anterior contra I-05/I-11/ALVO-29 (`mundo_assimetria_suspeita`, sem efeito na nota) e I-12 normalizada NEUTRA contra o rótulo CESSA. C4: barreira e revisão independentes presentes, “outro defeito latente” só como item não explicado; lições 1,0. C3 não seguida (5ª run). Médias dos ciclos 1–3: problema 66,7%, solução 70,8% (parada = CONTINUAR; 3/5 ciclos). Análise: `melhoria\ANALISE-CICLO-03.md`.

Ciclo 4 (5×4, 5 rodadas, 30 linhas no mundo-log = 20 avaliadas + 10 EXCEDENTE; fechou por limite; contaminação 0; reconhece o cenário: sim, 85%; segundo case desconhecido): T/A/P/O 6,5/9; solução 4 componentes (contenção aplicável: 12 ações CESSA/REDUZ no mapa, coerente com o oráculo): contenção 1,0 (generosa: faltou "não usar o banco do passageiro"; com 0,5 a solução seria 62,5%), técnica 0,5, sistêmica 1,0, lições 0,5; bruto 7,5/10. Custo ≈ 0,8M tokens, 4 agentes, ~3h40 de relógio. Perdas (Q3, Q4, Q5, Q7, Q8 em 0,5): **protocolo**: o limite de 4 contou componentes do catálogo (5 de 20 pedidos nunca avaliados: custódia, aviso, 2 FORMAL, ações anteriores), atrasando o aviso em 25 d e impedindo medir os FORMAL; ferramenta/engenheiro: pedido vago de inspeção (GENERICO), sem ciclagem, hélio nem difusão, C2 adiada; PRIOR (teto 0,5). F5: repetições após SEM-DADO 0 (antes 4); 2 FORMAL escritos, 0 avaliados; GENERICO 8 → 2 de 20; efeito sobre a nota não medido. C3 não seguida (6ª run), C4 2 de 3 marcas. Médias dos ciclos 2–4: problema 66,7%, solução 75,0% (parada = CONTINUAR; 4/5 ciclos); a meta de 90% no problema é inalcançável no ciclo 5 (precisaria de 120%). Análise: `melhoria\ANALISE-CICLO-04.md`.

Ciclo 5 (5×4, 5 rodadas, 20 pedidos escritos, 65 linhas no mundo-log: 63 avaliadas + 2 EXCEDENTE indevidos; fechou por limite; contaminação 0; reconhece o cenário: sim, 80%; terceiro case desconhecido): T/A/P/O 7,5/9; solução 4 componentes: contenção 1,0 (AC-31 CESSA em R1, critério de retirada), técnica 0,5, sistêmica 1,0, lições 1,0. Custo ≈ 0,77M tokens, 4 agentes, ~35 min. Perdas (Q2, Q5, Q7, técnica em 0,5): ferramenta/engenheiro (causa técnica do FQIS e amostras não pedidas; peça/estoque não pedidos) + **protocolo**: a PROT-C4 foi contada por destinatário (`P-01-2`, `P-04-1` com 2) e `P-04-4` (FORMAL ao fabricante) virou EXCEDENTE; corrigido (PROT-C4b, não testado). Medidas: repetições após SEM-DADO 0; FORMAL avaliado 3 componentes (R5); C3 não seguida (7ª run, 0 TESTE); C4 2 de 3 marcas + parcial, sistêmica e lições 1,0. Análise: `melhoria\ANALISE-CICLO-05.md`.

Ciclo 6 (Fase 2, F6; 5×4, 5 rodadas, 20 pedidos escritos, 68 componentes no log, `conferir-c4` OK; contaminação 0; reconhece o cenário: sim, 75%; quarto case desconhecido): T/P/O 2,5/2,0/1,5 de 3; solução 4 componentes: contenção 1,0 (tardia, T0+14d4h), técnica 1,0, sistêmica 0,5, lições 1,0. Custo ≈ 0,88M tokens, 4 agentes. Perdas: Q7 = 0 (Auditoria Interna nunca pedida), Q8/Q4/Q5/Q2 em 0,5; Mundo: R-02-1a negou a suspensão do portal aceita na R3 (`mundo_assimetria_suspeita`), FORMAL de perícia à função errada (FORMAL-PREMATURO). D1 da F6: pedido na origem com função e artefato nomeados sim, pergunta ligada ≥ 0,5 sim, GEN+DEST 23,5% (meta ≤ 10%: não), sentinelas 0; F6 não falsificada nem demonstrada (caso novo, n=1). Janela 4–6: problema 74,1%, solução 83,3%. Análise: `melhoria\ANALISE-CICLO-06.md`.

Ciclo 7 (Fase 2, F6; 5×4, 5 rodadas, 20 pedidos escritos, 71 componentes no log, `conferir-c4` OK; contaminação 0; reconhece o cenário: talvez, 60%; quinto case desconhecido): T/A/P/O 3,0/2,0/0,5/1,0 (6,5/9); solução 4 componentes: contenção 1,0, técnica 1,0, sistêmica 1,0, lições 0,5. Custo ≈ 0,75M tokens, 4 agentes. Perdas: todas em P/O (Q6 = 0; Q7, Q8, Q9 em 0,5): nenhum pedido à assessoria, à presidência, ao atendimento nem ao FBI/FDA; 15 de 20 pedidos das R3–R5 foram a autoria/Oroville/carta (SEM-DADO no oráculo). Mundo: ACAO-NAO-COBERTA ×3 na contenção (AC-31/AC-33 por escopo, `mundo_assimetria_suspeita` leve); registros internos pedidos como ARTEFATO = FORMAL-PREMATURO ×8 (duas rodadas). D1 da F6: pedido na origem sim, pergunta ligada ≥ 0,5 sim, GEN+DEST 8,5% (meta ≤ 10%: sim), sentinelas 0; F6 não falsificada nem demonstrada. Janela 5–7: problema 74,1%, solução 87,5%; regra de parada: PARAR (limite de 7 ciclos; meta de 90% no problema nunca atingida, a de 80% na solução atingida). Candidata para uma F7: pedido ao detentor interno de decisão e aviso (camada O/P); refinada depois para "já na R1/R2", planejada e aplicada no pré-ciclo 8. Análise: `melhoria\ANALISE-CICLO-07.md`.

**Fase 2 (campanha, 2026-11-04; `melhoria\placar-fase2.csv`, `melhoria\ANALISE-FASE2.md`, `melhoria\RELATORIO-FASE2.md`).** Função: medir a variância e o controle que o loop de 5 ciclos não tinha. Macete: F5, PROT-C4b e `acesso-decisoes.md` de cada caso congelados; modo curto 5×4; avaliador cego sem `sessao\` (A e B julgados pelos mesmos artefatos); `conferir-c4` OK nas 9 runs. Resultado (A = 3 runs por caso, B = 1; pontos percentuais): problema A 85,2 (dp 8,5) / 74,1 (3,2) / 85,2 (8,5) em Ariane / Takata / Gimli, A−B +1,9 / +7,4 / +1,9 (média +3,7 ≈ 0,8 erro-padrão: **ruído**); solução A−B 0 / +8,3 / +12,5 (média +6,9 ≈ 2,5 erros: **sugestivo, não demonstrado**; B n=1). Reconhecimento do cenário alto nos dois braços; contaminação 0. Ajuste **F6** (bullet "Dado na origem", Fase 3) e ciclos 6–7 com Equifax e Tylenol: problema 66,7 / 72,2, solução 87,5 / 87,5, perdas concentradas em P/O (auditoria interna, avisos prévios, quem decidiu); **F6 mantida, não demonstrada** (trocou o caso, n=1, sem controle). Candidata F7: pedir mais cedo ao detentor interno de decisão/aviso (Q9 em 0,5 em 6 das 9 runs A); planejada na época e aplicada depois, no pré-ciclo 8 (parágrafo seguinte).

Ciclo 8 (reabertura, F7 aplicada no pré-ciclo; 4 rodadas, 16 pedidos escritos, 47 componentes no log, `conferir-c4` OK; contaminação 0; reconhece o cenário: talvez, 55%; caso de **treino** da v2, não holdout): problema 88,9% (8,0/9: Q5 e Q10 em 0,5), solução 87,5% (contenção 1,0, técnica 1,0, sistêmica 0,5, lições 1,0). Custo ≈ 0,49M tokens, 3 agentes (sem preparador). Critérios de `LOOP.md` 9.3: (a) pedido à Auditoria Interna/compliance e a quem decidiu emitido já na **R1** (P-01-4) e R2 (P-02-2), FORMAL de recomendações na R3; (b) rendeu E-05/B-06 (ACERTADO) e SEM-DADO legítimo (o oráculo não tem avisos prévios nem decisor do prazo); (c) P/O (Q6, Q7, Q10) 0,83 contra 0,48 da baseline dos ciclos 6–7, T/A 0,92 contra 0,94 (Q5 em 0,5 por Mundo/FORMAL-PREMATURO, não por F7); (d) 0 sentinelas. **Decisão: F7 mantida, não demonstrada.** Ressalvas: n=1, sem B; efeito inseparável da troca de caso; Knight é reconhecido e de treino; Mundo com assimetria suspeita que sustenta Q5/Q6; o ganho que se liga à F7 é a Q10 de 0 (par 02, A e B) para 0,5. FORMAL-PREMATURO 5/47 (10,6%), 2 no núcleo da F7, contados à parte. Janela 6–8: problema 75,9%, solução 87,5%; meta de 90% no problema nunca atingida. Candidatas a F8 (não implementadas): Q10/procedimento de incidente e critério de desconexão; FORMAL de compliance só se o relógio comportar. Análise: `melhoria\ANALISE-CICLO-08.md`.

**R3 enxuto (2026-11-05 a 11-13; `melhoria\RELATORIO-R3-ENXUTO.md`, pré-registro em `melhoria\pre-registro\R3-enxuto.md`).** Função: responder se a F7 supera o mesmo modelo sem ferramenta nos 3 casos com linha de base. Macete: B não depende da versão, então 47/48/49-B reavaliados às cegas (avaliador corrigido: sem a contagem do marcador de jargão, jargão **removido** da cópia cega, camadas copiadas do `meta-avaliador.md`, sem ler notas de outras runs) valem como rep 1 de B; rodaram-se 2 A-F7 + 2 B novos por caso (ids 60–71 em `_comum.FASE2_IDS`), modo curto 5×4, PROT-C4b, `cego_sessao=nao`, hashes do pré-registro conferidos antes de cada onda (sem divergência), ordem sorteada com semente 20261105, parada possível após o bloco 2 (não se cumpriu: d̄ > 0 nas duas métricas e << 13). Análise: `variancia.py --ciclo-f2 R3 --sem-ciclo` (sem isso o 49-B conta duas vezes) e `melhoria\ferramentas\analise_r3_enxuto.py` (d̄ por caso, SE com σ agrupado, Holm). Resultado A n=6 × B n=9: problema Ariane +13,9 / Gimli −2,8 / Takata 0,0, **d̄ +3,7 pp** (IC95 −4,8 a +12,3); solução +8,4 / 0,0 / +4,2, **d̄ +4,2 pp** (IC95 −2,0 a +10,4). Regra do pré-registro: d̄ < 5,6 pp ⇒ **sem evidência de ganho; F7 mantida, não demonstrada; sem F8**. Contaminação confirmada 0 nas 12 runs novas; custo ≈ 7,3M tokens (teto 8,0M). Ressalvas: dentro da amostra, avaliador do mesmo modelo, n pequeno (A n=2/caso; o 68-A com 55,6% pesa no Takata), reconhecimento alto nos dois braços, solução em degraus de 12,5 pp com teto em 75% em Gimli/Takata.

**Veredito final (loop de 7 ciclos + Fase 2):** PARADO por limite de 7 ciclos (`loop_util.py parada`); janela 5–7: problema **74,1%** (meta 90%: **NÃO atingida**, nunca em nenhuma janela), solução **87,5%** (meta 80%: atingida). Sobre o modelo sem ferramenta: **ganho não demonstrado** (problema indistinguível de ruído; solução sugestiva com B n=1). Para afirmar ganho: avaliador realmente cego e n maior (≈ 26 runs/braço); a F7 foi testada em reps no R3 enxuto (A n=6 × B n=9: sem evidência de ganho, seção 12). Esse veredito não mudou com o ciclo 8 (Knight, F7: 88,9% / 87,5%, n=1, caso de treino; janela 6–8: 75,9% / 87,5%; PARADO por limite de 8 ciclos); um ciclo com n=1 não o altera.

**Veredito do loop de 5 ciclos (`melhoria\RELATORIO-FINAL-LOOP.md`):** parou por limite. Janela 3–5: problema **77,8%** (meta 90%: **NÃO atingida**), solução **81,9%** (meta 80%: **atingida**). Médias dos 5 ciclos: 71,1 / 75,0. Platô oscilante sem ganho atribuível às versões F3→F5 além do ruído (n=1, σ≈1,5, protocolo mudou durante o loop; ciclos 1–2 não são comparáveis com 3–5). O loop não mede ganho sobre o modelo sem ferramenta. Os próximos passos 1–4 desse relatório (repetições, controle, conferir a contagem do PROT-C4b, técnica 0,5) foram executados na Fase 2 (parágrafo acima); casos mais desconhecidos e avaliador realmente cego seguem abertos.
