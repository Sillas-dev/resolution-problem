# ANALISE-FASE2 (campanha de repetições e controle; decisão do ajuste F6)

**Função:** consolidar as 9 runs da campanha (F5 e PROT-C4b congelados) mais as runs A dos ciclos 3–5, medir variância e A−B, atribuir as perdas recorrentes entre casos (ferramenta × modelo × Mundo) e justificar a **única** mudança F6 (`LOOP.md` 8.3). Fontes: `variancia.py --caso C`, `avaliacao-curta-*.md`, `_mundo\mundo-log.md` de cada run (contagem de classificações por componente).

## 1. Variância e A−B (pontos percentuais; `variancia.py`)

| Caso | A problema (n=3) | B problema (n=1) | A−B | A solução (n=3) | B solução (n=1) | A−B |
|---|---|---|---|---|---|---|
| Ariane 5 (A = 41, 44, 33[F4]) | 85,2 dp 8,5 (77,8–94,4) | 83,3 | +1,9 | 83,3 dp 0,0 | 83,3 | 0,0 |
| Takata (A = 42, 45, 34) | 74,1 dp 3,2 (72,2–77,8) | 66,7 | +7,4 | 83,3 dp 7,2 (75,0–87,5) | 75,0 | +8,3 |
| Gimli (A = 43, 46, 35) | 85,2 dp 8,5 (77,8–94,4) | 83,3 | +1,9 | 87,5 dp 0,0 | 75,0 | +12,5 |
| **Média dos 3 casos** | | | **+3,7** | | | **+6,9** |

## 2. Ressalvas estatísticas (o que a tabela não sustenta)
- **B n=1 por caso:** não há dp de B. [hipótese] Supondo σ_B = σ_A agrupado (problema 7,2 pp; solução 4,2 pp), o erro-padrão da média dos 3 A−B é ≈ 4,8 pp no problema (+3,7 ≈ 0,8 erro: **indistinguível de ruído**) e ≈ 2,8 pp na solução (+6,9 ≈ 2,5 erros: **sinal sugestivo**, não teste). A solução é discreta (3 ou 4 componentes × 0/0,5/1), então a "dp 0,0" da Ariane e do Gimli é quantização, não precisão.
- **Dispersão real menor que a planejada:** dp de A = 3,2–8,5 pp (0,3–0,8 ponto bruto), contra σ≈1,5 ponto bruto assumido no `LOOP.md`. Para detectar 1 pergunta (5,6 pp) com σ≈7,2 pp bastariam ≈ 26 runs/braço (não 35). [hipótese; dp com n=3]
- **A não é homogêneo:** Ariane inclui a 33-A (F4; contagem antiga do Mundo); com `--versao F5` o A da Ariane é n=2, 88,8 dp 7,8 (A−B +5,5). Takata inclui a 34-A (F5, mas com o limite contado em componentes: 10 EXCEDENTE).
- **Contaminação/reconhecimento:** `contaminacao_confirmada` = 0 em todas as 12 runs; `reconheco_cenario` alto nos dois braços (A 60–85%, B 70–80%; exceção 49-B "talvez 30%" contra 80–85% nas A do Gimli, o que pode inflar A−B nesse caso).
- **Ariane sem contenção aplicável** (3 componentes na solução): A−B da solução ali mede só técnica/sistêmica/lições.
- **Ganho do F6 não é separável da troca de caso** (ciclos 6–7 usam casos novos): ver `LOOP.md` 8.4.

## 3. Perdas recorrentes entre casos (A e B) e atribuição
Contagem por componente do `mundo-log` (classificação SEM-DADO/GENERICO/DESTINATARIO-ERRADO sobre o total; "GEN+DEST" = só vagueza do pedido):

| Run | Ariane 41-A | 44-A | 47-B | Takata 42-A | 45-A | 48-B | Gimli 43-A | 46-A | 49-B |
|---|---|---|---|---|---|---|---|---|---|
| Componentes (pedidos) | 45 (19) | 55 (20) | 41 (19) | 62 (20) | 66 (20) | 68 (20) | 60 (20) | 59 (20) | 69 (20) |
| GEN+DEST | 16 | 21 | 16 | 8 | 9 | 2 | 3 | 2 | 6 |
| SEM-DADO | 6 | 8 | 0 | 10 | 13 | 24 | 17 | 18 | 24 |

| Perda | Onde (nota afetada) | Atribuição | Decisão |
|---|---|---|---|
| **Dado na origem não pedido** ao fabricante/fornecedor/projetista do componente que falhou: dados brutos de ensaio, causa técnica do modo de falha, por que o projeto não impedia | Takata Q8 (34-A, 42-A, 45-A 0,5; 48-B 0); Gimli Q5 (35-A, 46-A, 49-B 0,5) e técnica 0,5 (35, 43, 49); Ariane Q6 (33-A, 44-A 0,5). 5 das 6 reps A F5, 2 das 3 B, 3 casos | **Ferramenta** (nenhuma frase pede esse alvo; B perde igual) e não Mundo: o oráculo tem os fatos (Takata G-06/G-08; Ariane D-03 a D-06; Gimli F-05, D-10 após T0+13d) e o catálogo os libera por "pessoa certa"/formal | **F6** |
| Pedidos vagos ou ao destinatário errado (GEN+DEST) | Ariane 41-A (EEPROM só na R03), 44-A (Q6, Q8 em 0,5), 47-B (Q4); Gimli 43-A (unidade ao destinatário errado 2×) | **Modelo** (47-B, sem skill, tem 16, igual a 41-A) + Mundo estrito ("dúvida → não libera"); a skill já diz "1 pedido = 1 alvo (artefato + função)". A taxa de perda não cai com pedidos de 1 componente (33-A: 55%), e os ACERTADO são 20–34 nas runs com 2–3 componentes por pedido contra 8 na 33-A | Adiada; embutida em F6 só como "nomear função e tipo de artefato" |
| Pedidos compostos que viram SEM-DADO (R4–5) | Gimli 43-A, 46-A, 49-B (17–24 SEM-DADO); Takata 48-B (24) | **Mundo/caso**: alvos (disjuntor, boletim, bancada) fora do oráculo; B tem mais (24 × 10–13 no Takata) | Descartada (proibir composição reduziria o que o limite P-NN-k rende) |
| Contenção da R1 genérica, sem efeito (ACAO-NAO-COBERTA) | Gimli 43-A, 46-A, 49-B; Takata 45-A (14 de 15 ações sem mapa), 34-A | **Modelo + caso**: no Gimli o mecanismo (unidade) é desconhecido na R1; a nota de contenção é 1,0 em todas as A (não há perda de nota) | Descartada (exigir "mecanismo do briefing" induz causa prematura) |
| Q9 supervisão/cultura de culpa/quem decidiu em 0,5 | 6 das 9 A (Ariane 33/41/44, Takata 42, Gimli 43/46) e 47-B, 49-B | Misto: a skill já pede "quem mais viu / quem decidiu"; os "sem dado" vêm de pedidos informais a alvo formal (44-A P-03-4a/b) e de função não nomeada | Adiada (efeito colateral esperado de F6 e da nomeação de função) |
| Lições 0,5 (etiqueta de estado, reatribuição de papel, normalização do desvio); Q5 indicadores em branco | Gimli 46-A, 49-B; "peça/estoque" 35-A, 43-A | **Modelo** (conteúdo específico do caso) | Descartada |
| Pergunta de unidade ao destinatário errado; P-05-4 sem objeto | Gimli 43-A (1 pedido de 20) | Ruído/Mundo (evidência única) | Descartada |

## 4. Decisão (LOOP.md 8.3)
**F6 = "Dado na origem"** (uma frase em `SKILL.md`, Fase 3; detalhes no CHANGELOG). Regras: (1) variância: no Takata cada Q8 em 0,5 vale 5,6 pp > 1 dp (3,2); na Ariane e no Gimli a perda isolada (5,6 pp) é < 1 dp (8,5), mas o intervalo 77,8–94,4 das reps de A é composto por 2–3 destes itens, portanto a mudança mira a dispersão e a média, não 1 pergunta; (2) recorrência: ≥ 2 das 6 reps A e também em B, nos 3 casos, com fatos disponíveis no Mundo; (3) tamanho: 1 bullet de 4 linhas, `ps.py` intacto, 1 teste novo. **Risco:** consome 1 dos 4 pedidos/rodada (só quando há componente falho identificado) e pode antecipar vocabulário (medido pelo auditor de sentinelas nos ciclos 6–7).
**Como medir (ciclos 6 e 7):** (a) ≥ 1 pedido na origem (fabricante/fornecedor/projetista) com função e tipo de artefato nomeados em cada run; (b) a pergunta de arquitetura/organização ligada a ele ≥ 0,5 por evidência obtida; (c) pedidos GEN+DEST ≤ 10% dos componentes; (d) 0 sentinelas confirmadas. **Falsificada** se (a) ocorre e a pergunta continua 0,5 sem "sem dado" do Mundo, ou se (d) ≥ 1.
