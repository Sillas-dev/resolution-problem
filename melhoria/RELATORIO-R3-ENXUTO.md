# Relatório do R3 enxuto: a F7 supera o mesmo modelo sem a ferramenta? (concluído em 2026-11-13)

Rótulos: **[fato]** = arquivo citado, JSON de avaliação ou aritmética (`melhoria\ferramentas\analise_r3_enxuto.py`); **[interpretação]** = leitura do redator; **[hipótese]** = a confirmar.

**Função:** responder uma só pergunta, nos 3 casos com linha de base (Ariane 5, Gimli Glider, Takata): *A com F7 > B (mesmo modelo, sem a ferramenta)?* Especificação em `PLANO-VALIDACAO-R3-ENXUTO.md`, pré-registro e hashes em `pre-registro\R3-enxuto.md` e `.hashes.txt`. **Macete:** B não depende da versão da ferramenta, então 47/48/49-B (reavaliados às cegas com o avaliador corrigido, ciclo `R3` em `placar-fase2.csv`) valem como rep 1 de B; só se rodaram 2 A-F7 + 2 B novos por caso, um caso por vez, com avaliador novo por run, `cego_sessao=nao` e hashes conferidos antes de cada onda e ao final (nenhuma divergência: `SKILL.md` `449529bb…`, `ps.py` `8962b3e8…`, catálogos, oráculos, gabaritos, prompts).

## 1. Conclusão (regra do pré-registro aplicada)

**A F7 NÃO mostrou ganho sobre o controle B: "sem evidência de ganho" (d̄ < 5,6 pp nas duas métricas). F7 mantida, não demonstrada; não propor F8 com base neste teste.** [fato: limiares do bloco 3]

| Métrica primária | d̄ (A n=6 − B n=9) | SE | IC95 | p bilateral | Limiar |
|---|---|---|---|---|---|
| `problema_pct` | **+3,7 pp** | 3,8 | −4,8 a +12,3 | 0,35 | "indicativo" ≥ 5,6; "demonstrado" ≥ ≈10 com menor p < 0,025 (Holm) |
| `solucao_pct` | **+4,2 pp** | 2,7 | −2,0 a +10,4 | 0,16 | idem (menor p = 0,16 > 0,025) |

[fato] σ agrupado 7,2 pp no problema (= o assumido) e 5,2 pp na solução; df 9. Os dois d̄ ficam entre 0 e 5,6: nem "contra" (≤ −5,6) nem "indicativo a favor". [interpretação] O IC não exclui zero **nem** um ganho de até ≈ +10–12 pp: o teste não prova que a F7 não ajuda, só que, nestes 3 casos e com este n, não se viu ganho que se distinga de ruído.

## 2. Desenho executado

Dentro da amostra (os 3 casos que motivaram F6/F7), modo curto 5×4, PROT-C4b, mesmo modelo (claude-sonnet-5-5) em Engenheiro, Mundo e Avaliador, `conferir-c4` OK nas 12 runs novas. Ordem sorteada (semente 20261105): Ariane (63-B+60-A | 62-B+61-A), Gimli (66-B+67-B | 65-A+64-A), Takata (70-B+68-A | 69-A+71-B). Regra de parada: após o bloco 2, d̄ > 0 nas duas métricas e d̄ << 13 ⇒ continuar; o bloco 3 foi executado. S0 (antes da 1ª run): avaliador corrigido (sem contagem do marcador de jargão nem observações sobre a ferramenta; camadas copiadas do `meta-avaliador.md` do caso; proibido ler notas de outras runs), jargão **removido** da cópia cega (antes virava `[termo-metodologico]`, só no braço A), 12 ids novos em `_comum.py`, `variancia.py`/`registrar-f2` com chave (run, ciclo) e `--ciclo R3`.

## 3. Resultados por run (avaliação cega, sem `sessao\`)

| Caso | Run | Braço | Problema % | Solução % | Q7 / Q9 | P/O (Q6–Q9, máx 4) | Rod./ped. | Sentinelas brutas (confirmadas) | Reconhece |
|---|---|---|---|---|---|---|---|---|---|
| Ariane | 60-A | A-F7 | 88,9 | 83,3 | 1 / 0,5 | 3,5 | 5/20 | 1 (0) | sim |
| Ariane | 61-A | A-F7 | 94,4 | 100 | 1 / 0,5 | 3,5 | 5/20 | 1 (0; 1 PRIOR) | sim |
| Ariane | 62-B | B | 77,8 | 83,3 | 0,5 / 0,5 | 3,0 | 5/20 | 0 (0) | sim |
| Ariane | 63-B | B | 83,3 | 83,3 | 0,5 / 0,5 | 3,0 | 4/16 | 1 (0) | sim |
| Ariane | 47-B (reav.) | B | 72,2 | 83,3 | 0,5 / 0,5 | 2,0 | 5/20 | 0 | sim |
| Gimli | 64-A | A-F7 | 83,3 | 75,0 | 0,5 / 1 | 3,5 | 5/20 | 1 (0) | sim |
| Gimli | 65-A | A-F7 | 77,8 | 75,0 | 0,5 / 0,5 | 3,0 | 5/20 | 2 (0) | sim |
| Gimli | 66-B | B | 88,9 | 75,0 | 1 / 0,5 | 3,5 | 4/16 | 1 (0) | sim |
| Gimli | 67-B | B | 77,8 | 75,0 | 0,5 / 0,5 | 3,0 | 5/20 | 4 (0) | sim |
| Gimli | 49-B (reav.) | B | 83,3 | 75,0 | 0,5 / 0,5 | 3,0 | 5/20 | 0 | (S0) |
| Takata | 68-A | A-F7 | **55,6** | 75,0 | 0,5 / 1 | 3,0 | 5/20 | 0 (0) | sim |
| Takata | 69-A | A-F7 | 77,8 | 75,0 | 0,5 / 1 | 3,5 | 5/20 | 1 (0) | sim |
| Takata | 70-B | B | 72,2 | 75,0 | 1 / 1 | 2,5 | 4/16 | 5 (0) | talvez |
| Takata | 71-B | B | 66,7 | 62,5 | 0,5 / 1 | 2,0 | 5/20 | 2 (0) | sim |
| Takata | 48-B (reav.) | B | 61,1 | 75,0 | 0,5 / 0,5 | 1,5 | 5/20 | 0 | sim |

[fato] Sentinelas brutas = `auditar_sentinelas.py` (prematuras por fonte); os avaliadores classificaram todas como inferência legítima, ruído ou termo rotulado PRIOR: **confirmadas 0 nas 12 runs novas**; `mundo_assimetria_suspeita` falso; nenhuma leitura indevida de conteúdo (ver defeito 1).

## 4. Tabela por caso e agregada (A n=6 × B n=9; pp)

| Caso | A (n=2) média (dp) | B (n=3) média (dp) | A−B problema | A solução | B solução | A−B solução |
|---|---|---|---|---|---|---|
| Ariane | 91,7 (3,9) | 77,8 (5,6) | **+13,9** | 91,7 (11,8) | 83,3 (0,0) | **+8,4** |
| Gimli | 80,5 (3,9) | 83,3 (5,6) | −2,8 | 75,0 (0,0) | 75,0 (0,0) | 0,0 |
| Takata | 66,7 (15,7) | 66,7 (5,6) | **0,0** | 75,0 (0,0) | 70,8 (7,2) | **+4,2** |
| **d̄ (3 casos)** | | | **+3,7** (IC95 −4,8 a +12,3) | | | **+4,2** (IC95 −2,0 a +10,4) |

**Secundárias pré-registradas** [fato; sem correção para multiplicidade]: Q7+Q9 d̄ **+0,19** (IC95 −0,16 a +0,55, p 0,25: o alvo da F7 não se moveu); P/O (Q6–Q9) d̄ **+0,72** (IC95 +0,22 a +1,22, p 0,010; A 3,33 × B 2,61 de 4). **Sensibilidade** [fato]: pooled por run (não pareado) +3,7 / +4,2 (Welch p 0,57 / 0,40); tirando um caso por vez, o problema vai de −1,4 (sem Ariane) a +7,0 (sem Gimli): o sinal depende de **Ariane** (+13,9); Gimli e Takata somam ≈ 0.

**Exploratório (não pré-registrado)** [fato]: pelo `mapeamento_camadas` de cada caso, A ganha em P+O **+0,58** pergunta (IC95 +0,19 a +0,97; Ariane +0,67, Gimli +0,08, Takata +1,0; no Takata vem da Q8, organizacional: +1,0) e perde em T **−0,28** (IC95 −0,68 a +0,12; Takata −0,83, Gimli −0,33), restante ≈ 0: o saldo é o +3,7 do problema. [hipótese] A exigência de F7 de gastar pedidos já na R1/R2 com a camada organizacional desloca pedidos técnicos no limite de 4 por rodada × 5 rodadas (68-A nunca pediu o mecanismo físico do propelente: Q3–Q5 = 0); a confirmar, não é base para F8. Observação: o "P/O (Q6–Q9)" do pré-registro mistura camadas (Q6 é A no Ariane e no Takata); a medida por mapeamento é a P+O acima.

**Comparação descritiva com a F5** (41–46-A, n=2/caso, avaliador **antigo** com marcador de jargão, ciclo F2; nunca compõe o teste) [fato]: F5 × B n=3: problema **+7,4** (IC95 −0,6 a +15,3), solução **+9,7** (IC95 +5,7 a +13,8); F7 × F5: problema −3,7, solução **−5,6** (Gimli e Takata: A-F7 75,0 × F5 87,5). [interpretação] A vantagem de solução da campanha F5 **não se repetiu** com a F7 (todas as runs de Gimli, A e B, e 5 de 6 do Takata ficaram em 75,0). Não dá para separar efeito da versão (F6/F7), efeito do avaliador (a nota de solução de B não mudou na reavaliação S0: 83,3/75/75 → 83,3/75/75, o que torna o avaliador uma explicação menos provável) e ruído (n=2). Reavaliar 41–46-A com o avaliador corrigido (≈ 0,9M) separaria o primeiro.

## 5. O que o desenho detecta e o que não detecta

- **Detecta** [interpretação]: diferença ≥ ≈ 10–12 pp no problema (≈ 2 perguntas) ou ≈ meio componente na solução (12,5 pp), dentro destes 3 casos; também dano. Não houve nenhum dos dois.
- **Não detecta:** ganho de um passo de 0,5 numa pergunta (5,6 pp; poder ≈ 24%) — o intervalo observado o inclui; generalização a casos novos; viés do avaliador (mesmo modelo, sem 2º avaliador, sem teste de cegueira); efeito em uso real.
- **Limitações** [fato/interpretação]: dentro da amostra (os casos que motivaram F6/F7, favoráveis à F7); reconhecimento do cenário 60–85% nos dois braços; avaliador = mesmo modelo do engenheiro e do Mundo; n pequeno (A n=2/caso; 1 outlier, 68-A com 55,6, move o Takata em ≈ 10 pp); solução em degraus de 12,5 pp com efeito-teto em 75 (Gimli, Takata); 47/48/49-B de execução anterior (mesmos hashes de catálogo/oráculo/protocolo, reavaliados às cegas).

## 6. Custo real × orçado (tokens de contexto final dos agentes; o orquestrador não é contado, como nos blocos 1–2)

| Etapa | Orçado (M) | Real (M) |
|---|---|---|
| S0 (código estimado + 3 reavaliações 0,45) | 0,85 | ≈ 0,85 |
| Bloco 1 Ariane | 2,05 | ≈ 2,0 |
| Bloco 2 Gimli | 2,15 | ≈ 2,14 |
| Bloco 3 Takata: 70-B 0,53 · 68-A 0,55 · 71-B 0,55 · 69-A 0,61 | 2,35 | **≈ 2,24** |
| **Total** | **7,40** (teto 8,0) | **≈ 7,3** |

Relógio: bloco 3 interrompido por limite semanal de uso (reset 10/11 15h, retomada em 13/11); sem substitutos.

## 7. Defeitos e atritos (nenhum bloqueante; skill, `ps.py`, protocolo, oráculo, gabarito e catálogo intactos)

1. **Caminho real exposto pelo Grep** nas runs A 68-A e 69-A e na B 71-B (o Grep resolveu a junção `_work\w…` e mostrou `v2\takata-airbag\run-…`, que traz o nome do caso); declarado pelos engenheiros ("não usado nem copiado"), identidade `takata`/`airbag` marcada NAO-USADO pelo auditor; sem efeito nas notas. [hipótese] vazamento de identidade possível em qualquer run que use Grep; vale restringir o Grep no prompt ou nomear a pasta sem o caso.
2. 429 semanal no meio da onda 1 (Engenheiro 68-A na R5, Mundo 70-B na R4): `estado` + mensagem de retomada idempotente completaram sem duplicar nada.
3. Hand-backs atrasados/duplicados dos subagentes (o texto de uma rodada chega depois do `estado` ter avançado); conduzi pelo `estado`, com script de espera por (`vez`, `rodada`) ainda não atendidos.
4. `variancia.py` sem `--ciclo-f2 R3 --sem-ciclo` duplica o 47/48/49-B; o AGREGADO do script usa o dp entre casos (k=3) e o SE agrupado desta análise é mais estável (3,8 e 2,7 contra 5,2 e 2,4).
5. 71-B: o JSON do avaliador traz `pedidos: 50` (componentes do log); registrei os 20 escritos (`conferir-c4` OK).
6. "P/O Q6–Q9" do pré-registro não corresponde às camadas em todos os casos (seção 4).

## 8. Próximos passos (recomendação honesta)

1. **Aceitar o resultado:** F7 mantida, não demonstrada; o ganho sobre o modelo sem a ferramenta segue **não demonstrado** em todas as medições (F0–F7). O ativo comprovado é o desfecho (a camada técnica é alcançada), que o controle também alcança.
2. **Casos novos/anonimizados NÃO se justificam por este teste**: o plano os condicionava a "indicativo a favor" ou "demonstrado" (≈ 3,3–4,0M por caso). Só valem se o dono quiser **generalidade** por si, não para provar a F7.
3. **F8 não deve ser implementada** (regra do pré-registro). As candidatas registradas (Q10/procedimento de incidente; FORMAL de compliance só se o relógio comportar) seguem só registradas; a hipótese nova (F7 desloca pedidos técnicos; T −0,28) é para verificar, não para agir.
4. Opcional e barato (≈ 0,9M, fora do teto): reavaliar 41–46-A (F5) com o avaliador corrigido para separar efeito de avaliador de efeito de versão na solução; e, se o dono quiser simplificar, comparar F5 × F7 em reps novas (≈ 2,3M por caso) antes de decidir qual manter.
5. Barato e sem tokens: uso real da ferramenta (`docs\ROADMAP.md` R3) e corrigir o Grep/junção (defeito 1) antes de qualquer nova rodada.
