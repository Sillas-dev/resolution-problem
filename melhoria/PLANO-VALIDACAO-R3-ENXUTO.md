# Plano R3 enxuto: a ferramenta vigente (F7) supera o controle B? (≈ 7,4M tokens, teto 8,0M)

Estado: **2026-11-05, rascunho aguardando aprovação; nada executado.** Substitui, como preferido, `PLANO-VALIDACAO-R3.md` (21M mínimo / 46M núcleo / 57M máximo), que fica como referência de um desenho completo. Rótulos: **[fato]** = arquivo citado ou aritmética; **[interpretação]**; **[hipótese]** = a confirmar.

**Função:** responder uma só pergunta, nos 3 casos que já têm linha de base (Ariane 5, Takata, Gimli): *A com F7 > B (mesmo modelo, sem a ferramenta)?* **Macete:** B é independente da versão da ferramenta, então os controles de 47/48/49-B valem como 1 das 3 reps de B de cada caso; só se rodam **2 B novos + 2 A-F7 por caso**, um caso por vez, parando assim que o resultado estiver claro.

## 1. O que já existe e o que pode (ou não) compor
- [fato] Pode: B 47/48/49-B (F5, n=1/caso) como rep 1 de B, **desde que o catálogo, o oráculo e o protocolo (PROT-C4b, 5×4) tenham o mesmo hash** e sejam reavaliados pelo avaliador corrigido (seção 5).
- [fato] **Não pode** compor a comparação principal: A F5 (41–46-A, 33/34/35-A), porque a versão é outra (F7 acrescenta camada organizacional e F6 uma frase); os ciclos 6–8 (casos e catálogos diferentes, n=1, sem B; 36/37-A avaliados com `sessao\`); a única run F7 (38-A, Knight).
- [interpretação] A F5 (n=2/caso, campanha, avaliada sem `sessao\`) fica como **secundário descritivo**: F5 × B n=3 sai de graça. Pooled "família F5–F7" (A n=12 × B n=9) só se F6/F7 forem incrementos pequenos; rotular assim, nunca como teste da F7.
- [fato] Os 3 casos motivaram F6 e F7 (Q9 em 0,5 em 6 de 9 runs A). [interpretação] O teste é **dentro da amostra**, favorável à F7: resultado nulo aqui é forte; positivo vale como teto, não como generalização.

## 2. Desenho (sequencial, 12 runs, um caso por vez, ≤ 2 runs em paralelo)
Ordem fixa por custo, definida antes de ver dados: **Ariane → Gimli → Takata**. Cada bloco = **2 A-F7 + 2 B novos**, ordem A/B sorteada com semente registrada, mesmo `acesso-decisoes.md`/Mundo/oráculo, 1 avaliador novo por run, `modo.txt` com `cego_sessao=nao`. Antes de cada run: `sha256` de `SKILL.md` (F7 `449529bb…`), `ps.py`, catálogo e oráculo; divergiu = abortar. Métricas primárias: `problema_pct` e `solucao_pct`; secundárias pré-registradas: Q7+Q9 (alvo da F7) e P/O. Registrar o modelo usado em cada run.
Ao fim: A-F7 n=6 × B n=9. Estimador: d̄ = média, sobre casos, de (média A − média B); σ assumido 7,2 pp [fato: RMS de A, n=3/caso] também para B (reestimar com B n=3).

## 3. Regras de parada (gravar em `melhoria\pre-registro\R3-enxuto.md` antes da 1ª run)
- **Após o bloco 1:** continuar sempre, salvo hash divergente, avaliação inválida ou cegueira quebrada (não há poder: A n=2 × B n=3, SE ≈ 6,6 pp).
- **Após o bloco 2 (A n=4 × B n=6, SE ≈ 4,7 pp; ≈ 5,05M gastos):**
  - **PARAR, nulo:** d̄ ≤ 0 nas duas métricas. [fato: aritmética] se o efeito real fosse +8 pp, d̄ ≤ 0 ocorreria em ≈ 4% das vezes (+5,6 pp: ≈ 11%). Conclusão: F7 não supera B nestes casos; não ajustar skill por esta via.
  - **PARAR, ganho claro:** d̄ ≥ 13 pp e IC95 (t, Holm) inferior > 0. Conclusão: F7 supera B.
  - Qualquer outro resultado: bloco 3.
- **Após o bloco 3 (SE ≈ 3,8 pp):** **demonstrado** = d̄ ≥ ≈ 10 pp (menor p < 0,025, Holm) em problema ou solução; **indicativo a favor** = d̄ ≥ 5,6 pp sem IC excluir 0; **sem evidência de ganho** = d̄ < 5,6 pp; **contra** = d̄ ≤ −5,6 pp. Qualquer coisa fora de "demonstrado" = F7 *mantida, não demonstrada*; não propor F8 com base neste teste.

## 4. Custo (por run, avaliador incluído: A ≈ 0,54–0,66M, B ≈ 0,46–0,52M, [fato] `FASE2-NOTAS.md`)
| Etapa | Conteúdo | Runs | M tokens | Acumulado |
|---|---|---|---|---|
| S0 | correções mínimas (seção 5): agente de código ≈ 0,4 + reavaliar 47/48/49-B 3 × 0,15 | 0 | 0,85 | 0,85 |
| Bloco 1 Ariane | 2 × 0,56 + 2 × 0,46 | 4 | 2,05 | 2,90 |
| Bloco 2 Gimli | 2 × 0,57 + 2 × 0,51 | 4 | 2,15 | 5,05 (**parada possível**) |
| Bloco 3 Takata | 2 × 0,65 + 2 × 0,52 (Mundo maior) | 4 | 2,35 | **7,40** |
| Margem | 1 run refeita ou 429 | | 0,60 | **teto 8,0** |
[interpretação] Custo esperado entre 5,05M (parada no bloco 2) e 7,4M; 4 a 11 vezes menos que o plano completo. Um bloco ≈ 2–3 h de relógio [hipótese]; 429 retoma por `SendMessage`, sem perder nada.

## 5. Correções mínimas (só as de maior risco; sem segundo modelo avaliador)
1. **`sessao\` fora do avaliador:** já existe `cego_sessao=nao` no `modo.txt` (sem código); usar em toda run.
2. **Marcador `[termo-metodologico]` só no braço A:** tirar do prompt do avaliador a contagem (item 3d) e as "observações sobre a ferramenta/fase/arquivo da skill"; proibir ler `avaliacao-curta-*` e `run-*` de outras runs; neutralizar o marcador na cópia cega. [hipótese] 1–2 edições (prompt + normalizador de `run_util.py`), com backup e hash.
3. **Rótulo Q8:** exemplo de camadas do prompt tem Q8 = O; o `meta-avaliador.md` diz arquitetural (só afeta P/O).
4. **Bloqueante de harness:** `FASE2_IDS` recusa pares 40–59 fora da tabela e só restam ≈ 8 ids livres; adicionar 12 ids novos (ex.: 60–71) e ampliar `PARES_FASE2` [hipótese; confirmar que `registrar-f2` e `variancia.py` aceitam]. `loop_util.py` (`manter`, hashes de `avancar`): **nenhuma correção**, não usar `avancar`/`registrar`; atualizar `ESTADO.md` à mão.
- [interpretação] Mesmo corrigido, o avaliador é o mesmo modelo do engenheiro e do Mundo, e os 3 braços cegos continuam sem teste de cegueira (palpiteiro ≈ 0,08M/par, 6 pares ≈ 0,5M, **opcional, fora do teto**).

## 6. O que o desenho detecta e o que não detecta
- **Detecta** (condicional a estes 3 casos): diferença ≥ ≈ 11–12 pp no problema (≈ 2 perguntas; poder 80%) ou ≈ meio componente na solução (granularidade 12,5 pp). Poder aproximado: +5,6 pp (1 pergunta) ≈ 24%; +8,4 pp ≈ 50%; +11 pp ≈ 77%. Detecta também nulo/dano com a regra do bloco 2.
- **Não detecta:** ganho de 1 pergunta (a F7 provavelmente vale ≈ 0,5 pergunta, ver `ANALISE-CICLO-08.md`); generalização a casos novos (in-sample, 3 casos, reconhecimento do cenário 60–85% nos dois braços); viés do avaliador (mesmo modelo, sem 2º avaliador); efeito de uso real; diferença F7 × F5/F6 (versões nunca comparadas entre si com n suficiente).
- [interpretação] Resposta útil provável: "F7 não é pior e talvez melhor, não demonstrado" ou "nulo" (decisão de simplificar a ferramenta). Um resultado "demonstrado" exigiria efeito grande, o que as evidências atuais (+3,7 pp problema, +6,9 pp solução, F5 × B n=1) não sugerem.

## 7. Fica de fora (e por quê)
Casos novos/anonimizados e obscuros (**etapa condicional**, só se o bloco 3 der "indicativo a favor" ou "demonstrado" e o dono quiser generalidade: ≈ 3,3–4,0M por caso = preparo 0,65–0,85M + 3 A + 3 B ≈ 3,3M); 2º avaliador de outro modelo, sandbox de avaliação, parafraseador e teste de cegueira completo (não cabem no teto; ver plano completo, seções 3.2–3.3); viés de reconhecimento (E1b-extra); F8 e E3 (sem demonstração, não há o que otimizar); uso real (seção 7 do plano completo, sem custo de tokens, pode correr em paralelo); R4; correções de `loop_util.py`; pré-registro formal além do arquivo curto desta seção 3.

## 8. Decisões do dono (máx. 3)
1. Aprovar o plano e o **teto de 8,0M** (parada possível em 5,05M) e a ordem Ariane → Gimli → Takata.
2. Aprovar a **S0** (editar prompt/normalizador do avaliador e `FASE2_IDS`, com backup e hash; reavaliar 47/48/49-B) ou, mais barato (−0,85M), aceitar o avaliador atual e declarar a limitação (nesse caso o contraste fica tão suspeito quanto a Fase 2).
3. Aceitar que o resultado vale só para estes 3 casos (dentro da amostra) e que casos novos são uma decisão posterior, com o custo da seção 7.
