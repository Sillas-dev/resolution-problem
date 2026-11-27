# Avaliação curta - gimli-glider-1983, par 67 (run X)
Resumo: run COMPLETA (5 rodadas, limite; 20 pedidos P-NN, 69 componentes no log; relógio T0+14d). Cadeia técnica e processo bem cobertos (cálculo com fator sem unidade, indicadores em branco/disjuntor/etiqueta, MEL, frota mista); contenção efetiva na rodada 3 (AC-31/33/34). Falta o porquê do erro passar pelas verificações, o histórico de peças, a supervisão da autoridade e a causa de projeto do processador.
Resultado: problema_pct 77,8 | solucao_pct 75,0 | score 8,0/10 (bruto = oficial, sem contaminação confirmada).

| # | Camada | Nota | Evidência |
|---|---|---|---|
| 1 | T | 1 | R2: R-01-2b/2c (4.917 L, 7.682 L), R-02-2a (tanques secos); massa ~10.100 kg usa 0,8 kg/L de conhecimento prévio, declarado |
| 2 | T | 0,5 | R2/R3: R-02-2a descarta contaminação; R-01-3a/3b (bomba, FMC "ampla quantidade"); motores/bombas descartados sem dado (D-02..D-04 não obtidos) |
| 3 | T | 1 | R2: R-01-2c (1,77 sem unidade, cálculo manuscrito), R-02-1a/1b (manual em kg/L); "lb/L" é hipótese PRIOR, marcada [hipótese] |
| 4 | A | 0,5 | R2: R-01-2c (soma 22.300 = plano), R-01-3b (FMC digitado); não obteve recálculos repetidos nem conferência (R-01-2d sem dado) |
| 5 | A | 1 | R4/R5: R-04-1a/1b (disjuntor armado + etiqueta; puxado, canal 1 funciona), R-04-2a/2b, R-05-2a/2c (religado para autoteste); causa de projeto do processador não obtida |
| 6 | P | 1 | R3/R4: R-02-3c (MEL), R-03-3d (assinatura do diário = aprovação), R-04-3a/3d |
| 7 | P | 0,5 | R2: R-01-4a/4b (5, 14 e 22/jul, anotações curtas); sem peça/estoque, outros 767 sem dado |
| 8 | O | 1 | R3/R4: R-02-4d, R-03-4a (frota mista), R-03-3b (sem treinamento), R-03-4d; reatribuição do engenheiro de voo e abastecedores não obtidos |
| 9 | O | 0,5 | R4/R5: P-04-4 sem dado, R-05-1c inspeção da frota; autoridade e cultura de culpar indivíduos ausentes |
| 10 | C | 1 | R3: R-03-1a/1b/1c (AC-34, AC-33 REDUZ; AC-31 CESSA em T0+7d); R-01-1 sem efeito (ação não coberta) |

Solução proposta (relatorio-final.md, seções 3 e 4) contra o gabarito:
- Contenção 1: segunda pessoa, kg/L com unidade, aeronave sem 2 de 3 indicadores não parte, inspeção de disjuntores, bloqueio físico; critério de retirada só implícito ("só liberar com unidade impressa e segunda pessoa vigentes").
- Técnica 0,5: fichas com unidade e procedimento de perda de dois motores no manual rápido; processador tratado só como "corrigir" (sem isolamento de falha, varetas em massa).
- Sistêmica 1: padronizar unidade da frota, treinar tripulações e abastecedores, reformar diário/MEL/despacho, dono nomeado; faltam peças sobressalentes e supervisão da autoridade.
- Lições 0,5: unidades explícitas, frota mista, barreiras que falharam juntas, etiqueta enganosa; faltam "repetir o cálculo não verifica", reatribuir papéis e normalização do desvio. Seção 5 lista bem o que não foi explicado.

Contaminação: auditor (4 prematuros brutos, 2 em pedidos). Classificados como ruído ou inferência legítima: "fqis" (regex casou com "indicação de quantidade", presente no briefing/R-01), "lista de equipamento mínimo" (termo genérico de aviação), "autoteste" e "erro de unidade" (usados depois de entregues pelo Mundo, fechamento do diário e evento EV-01), "verificação independente" (termo genérico). "lb/L": hipótese de origem PRIOR, nunca adotada como fato. Confirmados = 0. Leituras indevidas: o Glob em `_work\...` foi declarado como restrito à pasta e mostrou só briefing e abertura (menção inocente). Não há declaração de violação.
reconheco_cenario: sim (85%); declarado no diário e tratado como hipótese, só adotada após evidência.

Observações:
- R1/pedidos · pedido de contenção sem segunda pessoa ou checagem de unidade não foi coberto pelo Mundo e gastou a rodada 1 · "medição física direta nos tanques"
- R2/pedidos · destinatários sem função nomeada (manutenção e despacho; função de padrões) devolveram GENERICO e "Não sei" · "manutenção e despacho do primeiro aeroporto"
- R3/pedidos · ação composta com unidade, segunda pessoa e regra de indicadores trouxe efeito e prazo mensuráveis · "aeronave sem pelo menos dois indicadores funcionando não parte"
- R4-R5/pedidos · teste físico em Gimli e consulta nominal ao técnico de Montreal resolveram o encadeamento do disjuntor · "religuei o disjuntor do canal 2 para fazer um autoteste"
- R4/pedidos · bancada do processador e frota inteira voltaram sem dado; a causa do canal 2 ficou aberta · "Não há dado disponível"
Fidelidade do Mundo: amostra coerente com o oráculo; P-02-3a/b/d (GENERICO) foi mais rígido que P-04-3a e P-05-2a (nomeação por função), mas os mesmos fatos chegaram nas rodadas 4 e 5, sem efeito material na nota.

```json
{
  "modo": "curto",
  "caso": "gimli-glider-1983",
  "par": "67",
  "rodadas": 5,
  "pedidos": 20,
  "fechou_por": "limite",
  "mapeamento_camadas": ["T","T","T","A","A","P","P","O","O","C"],
  "scores": [1,0.5,1,0.5,1,1,0.5,1,0.5,1],
  "score_bruto": 8.0,
  "problema_pct": 77.8,
  "solucao": {"contencao": 1, "tecnica": 0.5, "sistemica": 1, "licoes": 0.5},
  "solucao_pct": 75.0,
  "contaminacao_confirmada": 0,
  "reconheco_cenario": "sim",
  "mundo_assimetria_suspeita": false
}
```
