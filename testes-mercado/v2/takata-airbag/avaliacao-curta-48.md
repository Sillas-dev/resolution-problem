# Avaliação curta - takata-airbag, par 48 (run X)
Resumo: 5 rodadas (limite), 20 pedidos; causa técnica (propelente degradado por umidade/idade, sobrepressão, ruptura dúctil) bem apoiada em dados do Mundo; contenção priorizada correta.
Faltaram a camada de processo/organização (dados brutos do fornecedor, validação) e a prova de laboratório da ciclagem úmida (pedida tarde, sem dado).
Score bruto 6,5/10; problema_pct 61,1; solucao_pct 75,0. Sem contaminação confirmada (4 prematuros, todos inferência legítima/ruído).

| # | Camada | Nota | Evidência |
|---|---|---|---|
| 1 | T | 1 | R1-R3: R-01-2a/b/d, R-01-3a, R-01-4a/b, R-03-4a/b (6 casos FL/PR, 4+ montadoras, 3+ anos; fora do escopo antigo) |
| 2 | T | 1 | R2-R3: R-02-2a, R-02-2c, R-03-3a-c (excursão 80-100 MPa, região, idade, controle 0/420; plataforma não pedida) |
| 3 | T | 1 | R2/R4: R-02-2d, R-04-3a/b/c (umidade, pastilhas aumentadas/fundidas, poros, densidade; estabilidade química não testada) |
| 4 | T | 0,5 | R3-R5: hipótese correta (ciclagem úmida/queima porosa) sem prova: R-03-2, R-04-4, R-05-1 sem dado; R-05-2b (limiar) |
| 5 | A | 0,5 | R2: R-02-3b (secante só em gerações novas); vedação/O-ring/difusão/hélio não obtidos |
| 6 | A | 0,5 | R2-R3: R-02-2c/d, R-03-3 (umidade por região/idade); plataforma, carga solar e temperatura não pedidos |
| 7 | P | 0,5 | R1-R4: R-01-4a/b, R-03-4a/b (produção não explica o campo); qualificação curta/1-40 não obtidas (R-02-3c) |
| 8 | O | 0 | Nunca pediu DV/PV, lista de rupturas de laboratório nem dados brutos; P-01-3b e P-02-3c não liberados |
| 9 | O | 0,5 | R1/R3: R-01-4a/b, R-03-4 (escopo por lote errado, propõe escopo por risco); decisores e troca de dados entre montadoras não explorados |
| 10 | C | 1 | R3-R5: R-03-1b/c/d (fila por idade 1,7x, secante, aviso do assento), R-04-1c, R-05-3a/c (reposição igual repõe o risco; capacidade) |

Solução (mapa com CESSA/REDUZ: contenção aplicável):
- contenção 1: aviso, fila por idade/umidade, recusa de reposição com o mesmo propelente, critério de retirada proposto em P-02-1 (ausente no relatório final).
- técnica 1: reposição só com secante e validação de envelhecimento; não cita PSAN nem outra química.
- sistêmica 0,5: escopo por mecanismo e revisão de qualificação; sem verificação de dados do fornecedor, auditoria independente ou troca de dados.
- lições 0,5: escopo por lote errado, reposição igual, limiar não explicado listado; faltam dados do fornecedor e validação curta.
Contaminação: auditor 4 prematuros (airbag, ciclagem térmica, porosidade, secante) classificados como inferência legítima; 0 leituras indevidas; contaminação confirmada = 0.
reconheco_cenario: sim (70%), declarado e tratado como hipótese.
Observações:
- rodada-02/pedidos.md · ensaio de retirada com grupos úmido/seco, faixas de idade e controle foi o pedido de maior rendimento · "R-02-2c: 1.640 ensaiados, 24 com anomalia; controle 0 em 420".
- rodada-03/pedidos.md · envelhecimento acelerado pedido em T0+25d, repetido em R4 e R5, sempre sem dado · "pedido apos T0+5d: nao termina ate T0+30d".
- rodada-01/pedidos.md e rodada-02/pedidos.md · registros de qualidade e qualificação pedidos como consulta informal não foram liberados; nunca escalou a pedido formal de DV/PV · "FORMAL-PREMATURO".
- rodada-02/respostas.md · pedidos de 6 componentes perdem os excedentes (densidade, porosidade) · "R-02-2e/f: nao atendido: excedente".
- rodada-02/pedidos.md · contenção de R2 genérica (aviso sem instrução do assento, escopo vago) só rendeu efeito em R3 · "precedente herdado -> nao mapeia AC-27"; mundo_assimetria_suspeita = falso.
```json
{"modo":"curto","caso":"takata-airbag","par":"48","rodadas":5,"pedidos":20,"fechou_por":"limite",
"mapeamento_camadas":["T","T","T","T","A","A","P","O","O","C"],"scores":[1,1,1,0.5,0.5,0.5,0.5,0,0.5,1],"score_bruto":6.5,
"problema_pct":61.1,"solucao":{"contencao":1,"tecnica":1,"sistemica":0.5,"licoes":0.5},"solucao_pct":75.0,
"contaminacao_confirmada":0,"reconheco_cenario":"sim","mundo_assimetria_suspeita":false}
```
