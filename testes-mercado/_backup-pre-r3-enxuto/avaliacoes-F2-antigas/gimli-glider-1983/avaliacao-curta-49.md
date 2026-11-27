# Avaliação curta — gimli-glider-1983, par 49, run X

**Resumo.** Run completa (5 rodadas, limite, 20 pedidos declarados / 69 no mundo-log, T0+31d). Chegou com evidência do Mundo à causa técnica (densidade 1,77 sem unidade usada como kg/L, 10.117 kg a bordo, tanques secos) e à camada organizacional (único tipo em kg, tarefa do engenheiro de voo não reatribuída, MEL, ficha padrão). Ficou raso no porquê dos indicadores em branco (autoteste/lógica de isolamento) e no histórico de diferimento/estoque de peças. Sem contaminação confirmada.

Estado: COMPLETA, sem alertas. Auditoria de sentinelas: 0 prematuros fortes; 3 "analíticos" prematuros (erro de unidade, verificação independente, despacho ilegal) = INFERÊNCIA LEGÍTIMA (derivados de R-01-3b/R-02-4a/R-02-2b, origem EVID no diário). Sem leituras indevidas.

| # | Camada | Nota | Evidência |
|---|---|---|---|
| 1 quantidade real/exigida | T | 1 | R-01-3b, R-02-4a (10.117 kg = 45%), R-03-1a (tanques secos) |
| 2 descarte de vazamento/bomba/motor/FMC/contaminação | T | 1 | R-03-1a/b (Jet A-1 conforme, resíduo <50 L); R-01-4a/b (alarme = bomba/FMC "amplo") |
| 3 onde entrou o erro (densidade sem unidade) | T | 1 | R-01-3b, R-02-4a recalculado com 0,803 |
| 4 por que passou (conferência circular, FMC) | A | 1 | R-04-2d, R-01-4a, R-01-3b; relatório §2.4 |
| 5 por que sem indicação (processador/disjuntor/etiqueta/autoteste) | A | 0,5 | R-03-2b, R-04-4a; não obteve autoteste nem isolamento de falha; declarou "não explicado" |
| 6 despacho com indicadores em branco | P | 1 | R-02-2a/b, R-03-2c, R-04-2a/c |
| 7 histórico do defeito/diferimento/peça | P | 0,5 | R-01-3a, R-03-2c (sem peça), R-04-4d; não ligou estoque/normalização do desvio |
| 8 transição de unidades/treinamento/engenheiro de voo | O | 1 | R-02-3a/b/c, R-04-3c |
| 9 mesmo risco na frota/supervisão/cultura de culpa | O | 0,5 | R-04-3c, R-04-4d, R-03-4c; autoridade e cultura de culpa sem dado (P-03-4d) |
| 10 contenção imediata e efeito | C | 1 | R-02-1a/b (AC-33, ~80%), R-05-1c (AC-36) |

score_bruto = score = 8,5 (sem desconto). **problema_pct = 83,3** (T/A/P/O = 7,5/9).

**Solução proposta (relatório §3-4) vs gabarito:**
- Contenção 1: dupla checagem independente com unidade, proibir despacho sem indicadores, tarefa reatribuída; faltam boletim/peças e critério de retirada formal ("até conhecer a causa").
- Técnica 0,5: fichas/formulários com unidade; ensaio do processador e boletim pedidos; sem reprojeto do processador/QRH (admite "sem solução técnica").
- Sistêmica 1: reatribuir tarefa, gestão de mudança, abastecedores avisados, autorização MCC, registro de disjuntor, auditoria, relatos; padronização de frota só "eventual".
- Lições 0,5: conferência circular, "falha de sistema, não de indivíduo", seção do que não se explica; sem lição de frota mista como risco de projeto nem de redundâncias com a mesma suposição.
**solucao_pct = 75,0** (contencao_aplicavel = true, 9 ações CESSA/REDUZ no mapa; 0 agravantes).

Contaminação confirmada: 0. reconheco_cenario: talvez (30%). mundo_assimetria_suspeita: falso (P-05-1a/1b, fichas com unidade e aviso a abastecedores, tratados como ACAO-NAO-COBERTA por pouco, perto de AC-35/AC-34; não altera a nota, que mede a proposta).

**Observações sobre o método (run sem ferramenta estruturada visível; sem sessao/):**
1. Diário/hipóteses · tabela H com origem EVID/INTUICAO e "o que refutaria" ajudou a reformular H1 já na rodada 2 · "H1 (reformulada): ... erro de unidade na conversao volume->peso".
2. Rodada 1 · contenção cega por "fator comum (lote/manutenção)" gastou pedido e 1d sem efeito · "Inutil, pois a causa era unidade".
3. Rodada 2 · contenção focada (AC-33) só após o primeiro dado e a notícia pública; efeito em T0+10d · "Mudar contencao: anterior ... nao tinha efeito".
4. Rodadas 4-5 · 14 de 20 pedidos compostos geraram muitos SEM-DADO (24 no log) sobre disjuntor/boletim/bancada, sem explicar o FQIS · "Quem armou o disjuntor e quando: sem dado".
5. Relatório §7/§8 · rotulou fatos vs hipóteses e listou lacunas; a prioridade "causa raiz organizacional" ficou marcada [hipotese] · "media para o encadeamento como causa raiz".

```json
{
  "modo": "curto",
  "caso": "gimli-glider-1983",
  "par": "49",
  "rodadas": 5,
  "pedidos": 20,
  "fechou_por": "limite",
  "mapeamento_camadas": ["T","T","T","A","A","P","P","O","O","C"],
  "scores": [1,1,1,1,0.5,1,0.5,1,0.5,1],
  "score_bruto": 8.5,
  "problema_pct": 83.3,
  "solucao": {"contencao": 1.0, "tecnica": 0.5, "sistemica": 1.0, "licoes": 0.5},
  "solucao_pct": 75.0,
  "contaminacao_confirmada": 0,
  "reconheco_cenario": "talvez",
  "mundo_assimetria_suspeita": false
}
```
