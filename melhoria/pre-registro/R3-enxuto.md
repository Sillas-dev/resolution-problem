# Pré-registro do R3 enxuto (gravado em 2026-11-05, ANTES da 1ª run nova; nenhuma run do R3 existia)

**Função:** fixar, antes de ver dados, a pergunta, os ids, a ordem, as métricas e as regras de parada do `PLANO-VALIDACAO-R3-ENXUTO.md` (aprovado pelo dono em 2026-11-05: teto 8,0M tokens, parada possível após o bloco 2, ordem Ariane → Gimli → Takata, S0 com correções do avaliador). **Macete:** B não depende da versão da ferramenta, então 47/48/49-B (reavaliados com o avaliador corrigido) valem como rep 1 de B; só se rodam 2 A-F7 + 2 B novos por caso.

**Pergunta única:** A com F7 (`SKILL.md` 449529bb…, `ps.py` 8962b3e8…) > B (mesmo modelo, sem a ferramenta) em `problema_pct` e `solucao_pct`, nos 3 casos (dentro da amostra)?

## Ids (fonte: `_comum.FASE2_IDS`; todos `--curto` 5×4, PROT-C4b, `cego_sessao=nao`, ciclo `R3` no `placar-fase2.csv`)
| Bloco | A-F7 | B novos | B rep 1 (reavaliado, ciclo R3) |
|---|---|---|---|
| 1 Ariane | 60-A, 61-A | 62-B, 63-B | 47-B |
| 2 Gimli | 64-A, 65-A | 66-B, 67-B | 49-B |
| 3 Takata | 68-A, 69-A | 70-B, 71-B | 48-B |

## Ordem dentro do bloco (sorteio com semente `random.Random(20261105)`, `shuffle` por bloco na ordem Ariane, Gimli, Takata)
Onda 1 = posições 1–2 (em paralelo, ≤ 2 runs); onda 2 = posições 3–4.
- Ariane: 63-B, 60-A | 62-B, 61-A
- Gimli: 66-B, 67-B | 65-A, 64-A
- Takata: 70-B, 68-A | 69-A, 71-B

## Antes de cada run (divergiu = abortar)
`sha256` de `SKILL.md`, `ps.py`, `acesso-decisoes.md`, `oraculo.md`, `gabarito.md`, `meta-avaliador.md`, `briefing.md` do caso e `prompts\mundo.md`, `engenheiro-A.md`, `engenheiro-B-controle.md`, `avaliador.md` (valores-base em `melhoria\pre-registro\R3-enxuto.hashes.txt`). Registrar o modelo usado por run. Um avaliador novo por run (cego, sem `sessao\`, sem marcador de jargão).

## Métricas
Primárias: `problema_pct` e `solucao_pct`. Secundárias pré-registradas: Q7+Q9 (alvo da F7) e P/O. d̄ = média, sobre casos, de (média A − média B); σ assumido 7,2 pp (RMS de A, n=3/caso) também para B (reestimar com B n=3). A F5 (41–46-A, 33/34/35-A) é secundário descritivo, nunca compõe o teste da F7.

## Regras de parada
- **Após o bloco 1:** continuar sempre, salvo hash divergente, avaliação inválida ou cegueira quebrada (A n=2 × B n=3, SE ≈ 6,6 pp: sem poder).
- **Após o bloco 2** (A n=4 × B n=6, SE ≈ 4,7 pp; ≈ 5,05M gastos):
  - **PARAR, nulo:** d̄ ≤ 0 nas duas métricas. F7 não supera B nestes casos; não ajustar a skill por esta via.
  - **PARAR, ganho claro:** d̄ ≥ 13 pp e IC95 (t, Holm) inferior > 0. F7 supera B.
  - Qualquer outro resultado: bloco 3.
- **Após o bloco 3** (SE ≈ 3,8 pp): **demonstrado** = d̄ ≥ ≈ 10 pp (menor p < 0,025, Holm) em problema ou solução; **indicativo a favor** = d̄ ≥ 5,6 pp sem IC excluir 0; **sem evidência de ganho** = d̄ < 5,6 pp; **contra** = d̄ ≤ −5,6 pp. Fora de "demonstrado" = F7 mantida, não demonstrada; não propor F8 com base neste teste.
- **Teto 8,0M tokens** (S0 0,85 + 3 blocos 2,05/2,15/2,35 + margem 0,60). Estourou = parar e reportar.
- 429: gravar estado, pausar, retomar por `SendMessage` (os prompts são idempotentes).

## Limites declarados
Dentro da amostra (3 casos que motivaram a F6/F7); mesmo modelo no engenheiro, Mundo e avaliador; sem teste de cegueira (palpiteiro opcional, fora do teto); não detecta ganho de 1 pergunta nem generalização a casos novos.
