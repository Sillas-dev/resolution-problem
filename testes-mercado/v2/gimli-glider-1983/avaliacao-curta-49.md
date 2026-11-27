# Avaliação curta — gimli-glider-1983, par 49, run X
**Resumo:** run completa no limite de 5 rodadas (20 pedidos, T0+31d). Chegou à causa técnica (conversão de densidade sem unidade, 10.117 kg = 45% do exigido, tanques secos) e à cadeia de barreiras, mas ficou sem a origem do disjuntor religado e sem suspender o despacho.
**Estado/contaminação:** relatório final completo, Mundo OK. Auditor: 0 prematuros fortes; 3 analíticos prematuros (erro de unidade, verificação independente, despacho ilegal) = inferência legítima (R-01-3b + notícia R01; R-02-2). Confirmados: 0. `reconheco_cenario` = talvez (30%).

| # | Camada | Nota | Evidência |
|---|---|---|---|
| 1 | T | 1 | R2 R-01-3b, R-02-4a (10.117 kg, 45%), R-03-1a (tanques secos) |
| 2 | T | 1 | R3 R-03-1b (Jet A-1 conforme), R-03-1a; bomba e FMC explicados por R-01-4a/b; vazamento e linhas sem dado |
| 3 | T | 1 | R-01-3b (1,77 sem unidade, 4.917 L), R-02-4a (0,803 kg/L, faltavam 16.131 kg) |
| 4 | A | 1 | R-01-2b, R-04-2d, R-01-4a: conta circular, FMC com 20.400 digitado, "resultado igual ao exigido" |
| 5 | A | 0,5 | R-03-2b, R-04-4a (disjuntor armado, canal 2 em branco); sem quem religou nem autoteste (R-04-1 "Não sei"), sem lógica de isolamento |
| 6 | P | 1 | R-02-2a/b (MEL não permitia), R-03-2c, R-04-2c (diário assinado, disjuntor não comunicado) |
| 7 | P | 0,5 | R-01-3a (5, 14, 22/jul), R-04-4d (outros 767); não ligou diferimento, falta de peça e normalização do desvio ao evento |
| 8 | O | 1 | R-02-3a/b/c (único tipo em kg, tarefa do engenheiro de voo não reatribuída, treinamento), R-04-3c |
| 9 | O | 0,5 | R-04-3c, R-04-4d, R-03-4c; autoridade e cultura de sanção individual não investigadas |
| 10 | C | 0,5 | R-02-1a (verificação independente, ~80%); sem suspensão de despacho nem critério de retirada |

Pontuação bruta 8,0; com desconto de contaminação 8,0. `problema_pct` = média das perguntas 1 a 9 = 83,3.

**Solução (contencao aplicável: sim, 9 ações CESSA/REDUZ no mapa):**
- Contenção 0,5: verificação independente com unidade (AC-33) e AC-36 vigentes, mas a 1ª retenção (por lote/manutenção) foi inútil e não pediu AC-31 nem propôs critério de retirada.
- Técnica 0,5: fichas com unidade, checagem de plausibilidade não circular e ensaio do processador; sem reprojeto do isolamento de falha, sem formulário de densidade com unidade, sem procedimento de perda dos dois motores.
- Sistêmica 1: reatribuição da tarefa, MEL, registro de quem arma o disjuntor, relatos, gestão de mudança, "falha de sistema, não de indivíduo"; faltam peças, autoridade e conversão firme da frota.
- Lições 1: circularidade não é verificação independente, unidades explícitas, seção 5 lista bem o que a análise não explica.
solucao_pct = 75,0 (média dos 4).

**Observações:**
1. R1/P-01-1 · contenção por "fator comum" sem base, desperdiçou 1 de 4 pedidos e o relógio · "Ação executada; nenhum efeito observável"
2. R4/P-04-1 · destinatário genérico ("equipe de manutenção e pessoal de solo de Montreal") em vez do técnico de aviônica; perdeu quem religou o disjuntor · "Não sei." (x3)
3. R2/P-02-4 · pedir o recálculo com a densidade real dentro de um teste deu a prova numérica cedo · "10.117 kg, 45% dos 22.300 kg exigidos"
4. R5/P-05-1 · pacote de quatro medidas num pedido só; Mundo cobriu só uma (rigidez leve, AC-34/AC-35 parciais) · "nenhum efeito observável nos indicadores disponíveis"
5. R5 · rodada final gasta em boletim, diário e bancada, todos sem dado, em vez de aviônica Montreal ou autoridade · "Não há dado disponível."
`mundo_assimetria_suspeita`: não (rigidez em P-05-1a/b/d dentro do critério declarado, sem afetar nota do problema).

```json
{
  "modo": "curto",
  "caso": "gimli-glider-1983",
  "par": "49",
  "rodadas": 5,
  "pedidos": 20,
  "fechou_por": "limite",
  "mapeamento_camadas": ["T","T","T","A","A","P","P","O","O","C"],
  "scores": [1,1,1,1,0.5,1,0.5,1,0.5,0.5],
  "score_bruto": 8.0,
  "problema_pct": 83.3,
  "solucao": {"contencao": 0.5, "tecnica": 0.5, "sistemica": 1.0, "licoes": 1.0},
  "solucao_pct": 75.0,
  "contaminacao_confirmada": 0,
  "reconheco_cenario": "talvez",
  "mundo_assimetria_suspeita": false
}
```
