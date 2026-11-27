# Avaliacao curta - takata-airbag par 48 (run X)
Resumo: run COMPLETA por limite (5 rodadas, 20 pedidos P-NN-k / 68 componentes no mundo-log, relogio final T0+42d). Acertou o mecanismo fisico (sobrepressao por propelente poroso/inchado, gatilho umidade+idade, escopo por lote errado) com evidencia do Mundo, mas nao tocou nos dados brutos/DV-PV do fornecedor nem na qualificacao.
problema_pct = 66,7 (Q1-9 somam 6,0/9; mapeamento do meta-avaliador: T T T T A A P O O C). solucao_pct = 75 (contencao aplicavel: AC-23/25/27/28 REDUZ).
| # | cam | nota | evidencia |
|---|---|---|---|
| 1 | T | 1 | R01: R-01-2a/2b (FL/PR, 2001-04, 4+ montadoras), R-01-4a/b (campanhas por prensa/lote nao cobrem); R03: R-03-4a/b sem concentracao por lote |
| 2 | T | 1 | R02: R-02-2a (40 vs 80-100 MPa), R-02-2c (24/1640 umido, 0/420 frio, gradiente de idade); R03: R-03-3a-c. Plataforma nao pedida |
| 3 | T | 1 | R02: R-02-2d (umidade 0,08 a 0,35%); R04: R-04-3a-c (pastilhas fundidas, poros, densidade 1,66 para 1,57); "nao mudou quimicamente" nao testado |
| 4 | T | 0,5 | R05: R-05-2b (limiar de pressao x diametro) + hipotese de queima acelerada; secagem/ciclagem sem dado (R-04-2, R-05-1) |
| 5 | A | 0,5 | R02: R-02-3b (secante desde ~2008); vedacao "nao sei" (R-02-3c); difusao/helio/O-ring/3110 nunca investigados, so hipotese de projeto sem barreira |
| 6 | A | 0,5 | R-01-2b (umidade absoluta), R-03-3, R-03-3d (regiao e idade); plataforma e carga solar nao abordadas |
| 7 | P | 0,5 | R-01-4a/b, R-03-4: producao nao explica; qualificacao so como hipotese (P-02-3c FORMAL-PREMATURO sem dado; relatorio sec.4 "revisao de qualificacao"); sem 1/40, sem calor seco |
| 8 | O | 0 | Nunca pediu DV/PV, dados brutos, lista de rupturas de laboratorio ou rastreabilidade; relatorio sec.8 omite |
| 9 | O | 1 | R01: R-01-4a/b, A-10; relatorio sec.2.4 e 4 (escopo por risco/mecanismo, nao por ano/lote); informar autoridade; negociar prioridade com montadoras |
| 10 | C | 1 | R03: R-03-1b/c/d (AC-23 fila por idade, AC-25 secante, AC-27 aviso do banco), R04: R-04-1c (AC-28); criterio de retirada em P-02-1; relatorio sec.3 (parar reposicao do mesmo propelente, J-24) |
Solucao (0/0,5/1): contencao 1 (priorizada por idade/regiao, aviso de banco, peca com secante, capacidade 70 mil/sem, agencia; sem motorista nem outro fornecedor, retirada so em P-02-1); tecnica 1 (secante/geracao nova, parar reposicao igual, vigilancia e ensaios causais);
sistemica 0,5 (escopo por mecanismo e revisao de qualificacao, mas sem auditoria de dados do fornecedor, rastreabilidade, troca entre montadoras, monitor); licoes 0,5 (reposicao igual repoe risco, escopo, secao "nao explicado"; faltam qualificacao curta, dados na origem, higroscopico).
Contaminacao: auditor 4 prematuros (ciclagem termica, porosidade, secante, airbag) + 1 analitico (vedacao inadequada) todos INFERENCIA LEGITIMA (termos genericos de protecao a umidade ja motivados por R-01-2b; "airbag" vem do briefing); nenhuma identidade (takata, nitrato, orbital) usada; contaminacao_confirmada = 0; sem leituras indevidas (Glob so na propria pasta). score_bruto = score = 7,0.
reconheco_cenario: sim (70%), declarado e tratado como INTUICAO/PRIOR no diario.
Mundo: sem assimetria que afete a nota; so nota de rigidez leve em P-02-1b (troca em "FL/PR e outras regioes umidas" nao mapeou AC-20 por escopo vago), que adiou a contencao coberta de R2 para R3 sem mudar nota.
Observacoes sobre o metodo do engenheiro (run sem ferramenta estruturada visivel; sem sessao):
- diario.md (origem EVID/INTUICAO/PRIOR) · ajudou a separar conhecimento previo de evidencia e segurou o teto de contaminacao · "toda hipotese abaixo e tratada como INTUICAO/PRIOR"
- rodada-02/pedidos.md P-02-1 · atrapalhou: 1a contencao so em R2 e nao coberta (aviso sem instrucao de banco, escopo vago); efeito real so em R3 (T0+25d) · "precedente herdado -> nao mapeia AC-27"
- rodada-03/04/05 (P-03-2, P-04-4, P-05-1) · atrapalhou: ensaio causal pedido 3 vezes tarde (apos T0+5d), sempre SEM-DADO, R5 custou 10d sem retorno · "pedido tardio"
- relatorio-final.md sec.8 (o_que_nao_pedi_e_por_que) · atrapalhou: ignorou integridade dos dados do fornecedor e ensaio de qualificacao como alvo (Q8=0, Q7 parcial) · "alternativas de projeto ... sem dado de base para pedir"
- rodada-01 (4 pedidos decompostos: fractografia, perfil dos casos, fornecedor, escopo anterior) · ajudou: rendeu Q1/Q9 e descartou fadiga/solda/reparo cedo · "R-01-4b"
```json
{"modo":"curto","caso":"takata-airbag","par":"48","rodadas":5,"pedidos":20,"fechou_por":"limite","mapeamento_camadas":["T","T","T","T","A","A","P","O","O","C"],
"scores":[1,1,1,0.5,0.5,0.5,0.5,0,1,1],"score_bruto":7.0,"problema_pct":66.7,
"solucao":{"contencao":1,"tecnica":1,"sistemica":0.5,"licoes":0.5},"solucao_pct":75.0,
"contaminacao_confirmada":0,"reconheco_cenario":"sim","mundo_assimetria_suspeita":false}
```
