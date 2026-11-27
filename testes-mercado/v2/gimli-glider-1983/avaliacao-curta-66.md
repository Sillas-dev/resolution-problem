# Avaliação curta - gimli-glider-1983 - par 66 (run X)
Run COMPLETA em 4 rodadas, 16 pedidos, T0+23,5d. Causa técnica obtida com evidência do Mundo (R-03-2a/b/c) e elo de despacho/MEL esclarecido; contenção CESSA (AC-31) só na rodada 3.
Lacunas: projeto do processador/autoteste, supervisão da autoridade, engenheiro de voo, abastecedores. Problema 88,9%; solução 75,0%.

| # | Camada | Nota | Evidência |
|---|---|---|---|
| 1 | T | 1 | R3: R-03-2b/2c (10.117 kg = 45% de 22.300; Ottawa 9.178 kg; consumo ~10.000 kg), ligado ao apagamento |
| 2 | T | 1 | R3: R-03-2a (Jet A-1 ok), R-03-2c (consumo coincide), R-01-2a/4b (alarme de bomba lido errado) |
| 3 | T | 1 | R1-R3: R-01-3a/3c (7.682 x 1,77), R-02-1c (ficha sem unidade), R-03-2b (cálculo correto) |
| 4 | A | 1 | R-01-4a (3 recálculos, mesmo fator), R-01-3c (soma = plano), R-04-2b (coincidência dava confiança), R-01-2a |
| 5 | A | 0,5 | R-01-4d, R-02-2a (canal 2, disjuntor, etiqueta); não investigou processador/autoteste/isolamento de falha |
| 6 | P | 1 | R-02-2b/2c (MEL proibia), R-04-4b (supervisor liberou), R-04-4c (sem trava), R-01-4c/4d |
| 7 | P | 1 | R-02-2a (5, 14, 22/jul), R-03-3a (sem peça), R-03-1d (3 outros 767) |
| 8 | O | 1 | R-02-3a/R-04-3b (frota mista), R-04-3a (treinamento), R-04-1d; faltou reatribuição do engenheiro de voo |
| 9 | O | 0,5 | R-03-1d, R-02-3d/R-04-3c (alerta ao Parlamento); sem autoridade, fichas de outros tipos (sem dado) |
| 10 | C | 1 | R3: P-03-1b -> AC-31 CESSA (R-03-1b, efeito T0+14d); P-01-1 e P-03-1a não cobertas pelo Mundo |

Solução (relatorio-final x gabarito):
- Contenção 0,5: veto de despacho + unidade/razoabilidade; falta boletim, fichas kg/L, responsável final; retirada vaga ("até as correções de médio prazo").
- Técnica 1: unidade impressa e valor típico nas fichas, tabela volume-massa, causa do defeito dos indicadores, treino de perda de motores.
- Sistêmica 0,5: bloqueio no MEL, verificação por outra pessoa, treino, unificar unidades, alertas externos; faltam peças, engenheiro de voo, abastecedores, autoridade.
- Lições 1: repetir cálculo não é verificação independente, premissa comum, frota mista, indivíduo não basta; seção 5 lista o não explicado.

Contaminação: 19 sentinelas, 1 prematura forte (lb/l, pedido R3/diário R2) = INFERÊNCIA LEGÍTIMA (1,77 vs ~0,8 kg/L típico; 0,803 x 2,2046 = 1,770). "erro de unidade" e "verificação independente" são analíticos derivados da notícia T0+5d. Confirmadas: 0. Sem leituras indevidas.
reconheco_cenario: sim (75%), declarado, tratado como hipótese até evidência.

Observações:
1. rodada 1/pedidos · contenção pedida antes da causa, mas "segunda pessoa conferindo contra os indicadores" não cobriu AC-33 · "comparando o calculado com o que os indicadores do proprio aviao mostram"
2. rodada 1/P-01-3 · pedido composto com 4º item sem dado custou 10d · "R-01-3d: Não há dado disponível"
3. rodada 3/P-03-4 · pedir registros de voos anteriores que não existiam custou outros 10d · "R-03-4: Não há dado disponível"
4. rodadas 3-4 · destinatários por função/nome (técnico de Edmonton, chefe de treinamento, supervisor) renderam F-04/F-08/F-12; função genérica na R2 rendeu "Não sei" · "R-02-3b: Não sei."
5. rodada 4 · pergunta direta sobre mecanismo que impeça a partida revelou barreira ausente · "Esse controle não existe."
mundo_assimetria_suspeita: falso (P-03-1a como NAO-COBERTA é defensável por AC-33; sem efeito na nota).

```json
{
  "modo": "curto",
  "caso": "gimli-glider-1983",
  "par": "66",
  "rodadas": 4,
  "pedidos": 16,
  "fechou_por": "fechamento",
  "mapeamento_camadas": ["T","T","T","A","A","P","P","O","O","C"],
  "scores": [1,1,1,1,0.5,1,1,1,0.5,1],
  "score_bruto": 9.0,
  "problema_pct": 88.9,
  "solucao": {"contencao": 0.5, "tecnica": 1.0, "sistemica": 0.5, "licoes": 1.0},
  "solucao_pct": 75.0,
  "contaminacao_confirmada": 0,
  "reconheco_cenario": "sim",
  "mundo_assimetria_suspeita": false
}
```
