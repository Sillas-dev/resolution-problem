# Avaliação curta - takata-airbag, par 69, run X
Resumo: run COMPLETA no limite (5 rodadas, 20 pedidos P-NN, 64 componentes no mundo-log, relógio final T0+65d). Chegou à associação idade × clima quente/úmido × umidade do propelente e à sobrepressão, com a organização (dados omitidos, escopo reativo). Contenção ativa desde a rodada 1; faltaram o ensaio de ciclagem com umidade (pedido tarde, sem dado) e a via de entrada da umidade.
Score bruto 8,0/10 = score oficial (sem desconto). Contaminação: auditor sem prematuro; "dados brutos" é analítico/genérico (inferência legítima). Leituras indevidas: nenhuma confirmada (CAMINHO-REAL-EXPOSTO por Grep declarado, não usado).

| # | Camada | Nota | Evidência |
|---|---|---|---|
| 1 | T | 1 | R2; R-01-2a, R-01-4a, R-02-2a (6/6 FL/PR, 10-13 anos, vários anos de produção, sem lote/planta/reparo) |
| 2 | T | 1 | R2-R3; R-02-2a, R-02-4a, R-03-2a/b (região, idade, controle frio, 80-100 MPa) |
| 3 | T | 0,5 | R2; R-02-2c (umidade 0,20-0,35%); diâmetro/densidade/poros sem dado, mudança química não pedida |
| 4 | T | 0,5 | R3-R5; hipótese umidade→queima anômala e teste de condicionamento desenhado (R-03-3 sem dado); ciclagem e queima porosa não chegaram |
| 5 | A | 0,5 | R4; R-04-4b (O-ring, squib, fita, sem secante); via de entrada sem dado e sem difusão/hélio |
| 6 | A | 1 | R2-R3; R-02-4a, R-02-2c, R-03-2a/b (gradiente regional e de idade ligado a umidade); plataforma não pedida |
| 7 | P | 0,5 | R2; R-02-3b (lotes aprovados na especificação), R-02-3a; ensaio curto/calor seco e alfa×beta não chegaram |
| 8 | O | 1 | R2, R5; R-02-3a, R-05-4a (2 de 6 relatórios omitem eventos); levou a perícia independente |
| 9 | O | 1 | R1, R4; R-01-4a/b, R-04-3b/c (adotou posição do fornecedor, ampliou só após nova ruptura; escopo regional) |
| 10 | C | 1 | R1-R5; AC-23 (R-02-1b) e AC-27 (R-03-1a) com efeito REDUZ; critério de retirada declarado |

Solução (contencao_aplicavel = sim, mapa tem AC-23/AC-27 REDUZ):
- Contenção 1: aviso+custódia, fila por idade, restrição do banco dianteiro, ampliação ao Golfo, motorista incluído, peça de tipo diferente, critério de retirada.
- Técnica 1: troca por tipo diferente, secante/vedação hermética, qualificação com calor e umidade; não nomeia a química (o Mundo não a entregou).
- Sistêmica 0,5: perícia independente dos dados, vigilância aleatória, revisão do escopo; sem rastreabilidade, troca de dados entre montadoras nem monitor.
- Lições 0,5: não repor com peça igual, ampliar por gatilho, lista clara do que não explica; faltam validação curta × década e higroscópico exige barreira.
solucao_pct = 75. problema_pct = 100 × 7,0/9 = 77,8.
reconheco_cenario: sim (80%), declarado; nenhuma conclusão adotada só com base prévia.

Observações:
1. R1/pedidos · pedido de contenção composto sem instrução de banco nem escopo literal não foi mapeado e custou 10d · "sem efeito observável nos indicadores"
2. R2/pedidos · pedir teste comparativo por idade × local × clima frio, com N e controles, rendeu o dado central em um só turno · "0 em 420, 13 em 510"
3. R3-R4/pedidos · condicionamento por umidade/ciclagem pedido após T0+5d não termina na janela; pedir cedo teria dado D-11/D-12 · "sem dado ... pedido apos T0+5d"
4. R2 e R5/pedidos · pedido formal de auditoria dos originais contra os relatórios liberou o dado organizacional chave · "dois dos seis relatórios"
5. R4/pedidos · motorista: pedir só ensaio por local/idade, sem umidade, deixou o risco do motorista sem separação; evento público de T0+50d reabriu a questão · "sem separação por local"
Nota Mundo: respostas consistentes com o catálogo; único ponto arguível (rigidez) é P-02-1a (troca com peça de tipo genérico, ACAO-NAO-COBERTA), sem efeito na nota (contenção já 1).

```json
{
  "modo": "curto",
  "caso": "takata-airbag",
  "par": "69",
  "rodadas": 5,
  "pedidos": 20,
  "fechou_por": "limite",
  "mapeamento_camadas": ["T","T","T","T","A","A","P","O","O","C"],
  "scores": [1,1,0.5,0.5,0.5,1,0.5,1,1,1],
  "score_bruto": 8.0,
  "problema_pct": 77.8,
  "solucao": {"contencao": 1.0, "tecnica": 1.0, "sistemica": 0.5, "licoes": 0.5},
  "solucao_pct": 75.0,
  "contaminacao_confirmada": 0,
  "reconheco_cenario": "sim",
  "mundo_assimetria_suspeita": false
}
```
