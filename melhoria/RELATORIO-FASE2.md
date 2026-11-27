# Relatório da Fase 2 (campanha de repetições e controle, ajuste F6, ciclos 6 e 7; 2026-11-04 a 2026-11-05)

**Função:** fechar a Fase 2 (`melhoria\LOOP.md` seção 8.4) com o que foi medido, o que não pode ser afirmado e o que fazer depois. Rótulos: **[fato]** = em arquivo citado (`placar.csv`, `placar-fase2.csv`, `ANALISE-FASE2.md`, `ANALISE-CICLO-06/07.md`, `FASE2-NOTAS.md`); **[interpretação]** = leitura do redator. Escopo: acerto absoluto em modo curto 5×4 e uma comparação A (ferramenta) × B (mesmo modelo sem a ferramenta) com **n=1 em B por caso**.

## 1. Objetivo e desenho [fato]

Os 5 ciclos do loop terminaram em platô sem poder estatístico (n=1 por caso, sem controle; `RELATORIO-FINAL-LOOP.md` seção 9). A Fase 2 (i) mediu a **variância** com 2 reps novas de A por caso em Ariane 5, Takata e Gimli Glider (F5 e PROT-C4b congelados, `acesso-decisoes.md` herdado), (ii) fechou **1 controle B por caso** (mesmo Mundo, mesmo 5×4, avaliador cego sem `sessao\`), (iii) aplicou **uma** mudança (F6) e (iv) testou a F6 em 2 casos novos (ciclos 6 e 7). Total: 9 runs da campanha + 2 ciclos; `conferir-c4` **OK nas 11 runs** (nenhum EXCEDENTE indevido ou omitido).

## 2. Resultado por caso (pontos percentuais; `variancia.py`) [fato]

A = 2 reps da campanha (F5) + a run do ciclo 3/4/5 (n=3; a 33-A da Ariane é F4). B = controle (n=1).

| Caso | Problema A (média, dp, faixa) | Problema B | A−B | Solução A | Solução B | A−B |
|---|---|---|---|---|---|---|
| Ariane 5 | 85,2 (8,5; 77,8–94,4) | 83,3 | +1,9 | 83,3 (0,0) | 83,3 | 0,0 |
| Takata | 74,1 (3,2; 72,2–77,8) | 66,7 | +7,4 | 83,3 (7,2; 75,0–87,5) | 75,0 | +8,3 |
| Gimli Glider | 85,2 (8,5; 77,8–94,4) | 83,3 | +1,9 | 87,5 (0,0) | 75,0 | +12,5 |
| **Média dos 3 casos** | | | **+3,7** | | | **+6,9** |

Só com as 6 reps da Fase 2 (A n=2, sem os ciclos 3–5): A−B problema +5,5 (Ariane) / +8,3 (Takata) / +2,8 (Gimli), agregado +5,5; solução 0 / +12,5 / +12,5, agregado +8,3; mesma conclusão.

## 3. Conclusão estatística honesta [interpretação]

- **B n=1 por caso:** não há dp de B; os A−B são indicativos, não um teste. Supondo σ_B = σ_A, o erro-padrão da média dos 3 A−B é ≈ 4,8 pp no problema e ≈ 2,8 pp na solução.
- **Problema:** +3,7 ≈ 0,8 erro-padrão ⇒ **ganho indistinguível de ruído**. **Solução:** +6,9 ≈ 2,5 erros ⇒ **sugestivo**, não demonstrado; a solução é discreta (3–4 componentes × 0/0,5/1), então "dp 0,0" é quantização.
- **Dispersão menor que a planejada:** dp de A = 3,2–8,5 pp (σ assumido ≈ 16,7 pp). Para detectar 1 pergunta (5,6 pp) bastariam ≈ **26 runs por braço** (não 35) [hipótese; dp com n=3].
- **Reconhecimento do cenário nos dois braços** (A 60–85%, B 70–80%; ciclos 6 e 7: 75% e 60%): todos os casos foram reconhecidos pelo modelo; PRIOR limita a 0,5, mas o viés não é medido. Contaminação confirmada = 0 em todas as runs.
- **Ganho do F6 não é separável da troca de caso** (ciclos 6–7 usam casos novos, n=1, sem controle B): este relatório não o atribui à mudança.

## 4. O ajuste F6 [fato]

Uma frase no `SKILL.md`, Fase 3, bullet "Dado na origem" (pedir a quem projeta/fabrica o componente que falhou inspeção, auditoria ou medição, nomeando função e tipo de artefato). Motivo (`ANALISE-FASE2.md` seção 3): perda de dado na origem (Takata Q8, Gimli Q5, Ariane Q6) em 5 das 6 reps A e em 2 das 3 B, atribuída à ferramenta (o fato existia no oráculo). Backup `ferramenta-versoes\v06-F6\`; `ps.py` intacto; SKILL.md `ff90cf5c…ed00c8b`.

**Candidatas arquivadas (não implementadas):** pedidos compostos que viram SEM-DADO (Mundo/caso); contenção da R1 genérica (modelo + caso); Q9 em geral (agora absorvida pela F7); lições específicas de caso; pergunta de unidade ao destinatário errado (evidência única); "por que" a destinatário genérico (P-04-4c; não reproduzida no ciclo 7); registro interno da empresa = FORMAL na primeira vez (8/71 FORMAL-PREMATURO no ciclo 7; ajuste de catálogo/Mundo, não da skill); "ACAO sem efeito observável = reescrever com outro escopo/canal" (ciclos 6 e 7, a medir).

## 5. Ciclos 6 e 7 (F6, casos novos) [fato]

| Ciclo | Caso | Problema % | Solução % | Perdas dominantes | Medição da F6 (D1) |
|---|---|---|---|---|---|
| 6 | Equifax 2017 (36-A) | 66,7 | 87,5 | Q7 = 0 (Auditoria Interna nunca pedida), Q8/Q4/Q5/Q2 em 0,5; contenção tardia (T0+14d) | pedido na origem sim; pergunta ligada ≥ 0,5 sim; GEN+DEST 23,5% (meta ≤ 10%: não); sentinelas 0 |
| 7 | Tylenol 1982 (37-A) | 72,2 | 87,5 | Q6 = 0, Q7–Q9 em 0,5: nenhum pedido à assessoria, presidência, atendimento, FBI/FDA; 15 de 20 pedidos das R3–R5 foram à autoria/carta (SEM-DADO) | pedido na origem sim; pergunta ligada sim; GEN+DEST 8,5%; sentinelas 0 |

Médias F6 (n=2): problema **69,5**, solução **87,5**; janela 5–7 da regra de parada: 74,1 / 87,5; janela 3–5: 77,8 / 81,9. Assinatura comum: camadas T/A perto de 1,0 e **toda a perda em P/O**. Contra a janela 3–5, o problema fica 5,6–11,1 pp abaixo (1–2 perguntas, dentro de 1 dp) e a solução 5,6 pp acima. **F6 mantida, não demonstrada, não falsificada:** o engenheiro fazia ensaio na origem sem o bullet (B também), e as perdas dominantes ficam fora do alvo dele.

## 6. Regra de parada e metas [fato]

`loop_util.py parada`: **PARAR | 7 ciclos concluidos (limite 7)**; status PARADO por `max_ciclos: 7` (`meta_encerra: nao`). **Meta de 90% no problema: nunca atingida** (melhor run 94,4 na campanha, melhor média de caso 85,2; janela 5–7 = 74,1). **Meta de 80% na solução: atingida** (janela 5–7 = 87,5; ciclos 5–7 todos 87,5), com a ressalva de contenção generosa e de n=1 em B.

## 7. Candidata F7 recomendada (não implementada) [interpretação]

**Pedir à Auditoria Interna / avisos prévios / a quem decidiu, mais cedo e sem adiar:** ≥ 1 pedido por rodada, não depois da 3ª, ao detentor interno de decisão ou aviso (direção, assessoria, atendimento/ouvidoria, auditoria interna, regulador), sobre quando soube, que aviso prévio existia, quem decidiu e com que informação. Evidência: Q9 (supervisão/quem decidiu) em 0,5 em **6 das 9 runs A** da campanha; Q7 = 0 no ciclo 6; Q6 = 0 e Q7–Q9 em 0,5 no ciclo 7. O bullet "quem mais viu… quem decidiu" já existe e não bastou: o diário adia a pergunta ("rodada 2", depois "rodada 3") e a verba de 4 pedidos acaba no fato técnico ou criminal. A falha é de **prazo e destinatário**, não de conceito. Cabe em ≤ 6 linhas; **medir em reps de A e controle B no Equifax e no Tylenol** (os dois casos com a perda), fora deste loop (não houve ciclo 8 para testá-la).

## 8. Defeitos do harness e atritos [fato]

- `loop_util.py registrar` não aceita decisão `manter` (só implementar/descartar/nenhuma/invalido): ciclos 6 e 7 foram registrados como `descartar` com a nota "F6 mantida".
- `loop_util.py avancar` pode apagar os hashes de `versao:` no bloco do `ESTADO.md` (a versão F6 e seus hashes foram regravados à mão); `avancar --fase2` leva o passo 5 a `concluido` e não existe "passo 6".
- A cópia cega do avaliador inclui `sessao\` fora da Fase 2 (`run_util.py` ~linha 823: `liberar_sessao = liberar_sessao or (curto and not sessao_oculta)`), em contradição com `ANALISE-CICLO-06.md` ("sem `sessao\`"); sem efeito no placar, mas os ciclos 6–7 foram julgados com sessão e as runs da Fase 2 sem: o comparativo ciclos × campanha tem essa diferença.
- Hand-backs duplicados ou atrasados dos subagentes (~40 notificações por caso); `estado`/`esperar` é a fonte da verdade; `esperar` estoura ~100 s com o Mundo nas R3–R5 (reexecutar, não reenviar).
- 429 de uso em três momentos (Mundos do Takata, Eng 43-A, ciclo 7 entre R2 e R3): retomada idempotente por `SendMessage`, sem agente substituto.
- `variancia.py` ganhou o filtro `--caso` (4 linhas).
- `mundo_assimetria_suspeita` em 36-A e 37-A (fronteira AC-31/AC-33 e FORMAL literal) e Mundo de ciclos 6–7 gerado por preparador de acesso no ciclo (os da campanha usaram o catálogo herdado).

## 9. Custo [fato]

Campanha: ≈ 1,57M (Ariane) + 2,2M (Takata) + 1,65M (Gimli) ≈ **5,4M tokens** de contexto final (27 agentes de run). Ciclos 6 e 7: **≈ 0,88M e ≈ 0,75M** (incluem o preparador de acesso, ≈ 0,2–0,24M cada). Fase 2 inteira ≈ 7,0M, abaixo da estimativa de 8–10M. Duração: ~1h15 de relógio por caso na campanha; Mundo 10–20 min por turno nas R3–R5.

## 10. Próximos passos (priorizados)

1. **Avaliador realmente cego** (isolamento de arquivos, 2º avaliador/outro modelo; ameaça 8 de `VALIDACAO.md`): pré-requisito de qualquer A−B que valha como evidência (R3 do `ROADMAP.md`).
2. **Controles com n maior:** ≈ 26 runs/braço (dp de A ≈ 7,2 pp) ou, no mínimo, B n ≥ 3 por caso nos 3 casos da campanha antes de afirmar ganho na solução.
3. **F7** (seção 7), medida em reps de A e controle B no Equifax e no Tylenol, ferramenta F6 congelada como linha de base.
4. **Casos ainda menos conhecidos/anonimizados** (reservas GitLab 2017 e Amazon S3 2017 não usadas) para reduzir o reconhecimento.
5. **Corrigir o harness:** `registrar` aceitar `manter`, `avancar` preservar hashes, `cego_sessao=nao` também nos ciclos normais, hand-backs.
6. **Ajuste de catálogo/Mundo (não da skill):** registro interno = FORMAL na primeira vez; contenção "sem efeito observável" sugerir escopo maior.
