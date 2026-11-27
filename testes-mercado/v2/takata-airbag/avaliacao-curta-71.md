# Avaliação curta — takata-airbag, par 71 (run X)
**Resumo.** 5 rodadas, 50 pedidos no log (20 declarados; a diferença são componentes), fechou por limite. Chegou com evidência à causa técnica direta (umidade → pastilha aumentada/menos densa → queima ~60% mais rápida → excursão de pressão → corpo rompe por sobrecarga) e à falha de escopo por lote/janela; não tocou a camada de dados do fornecedor (DV/PV, dados brutos, testes de 2004).
Contenção por idade/clima (AC-23 REDUZ, T0+25d) e alerta contra reposição com o mesmo propelente; sem ação do lado da exposição (aviso do banco) e relógio final T0+120d.
| # | Camada | Nota | Evidência |
|---|---|---|---|
| 1 | T | 1 | R01 R-01-2b (FL/PR), R-01-3a/b, R-01-4b (≥3 anos); R03 R-03-4c, R-02-2b (lotes 2001-2004); refutou lote único |
| 2 | T | 1 | R02 R-02-2a (frio 0/420 vs 1,5%), R03 R-03-4a (idade), R-03-3a/b (excursão 15-50 ms), R04 R-04-2a; sem plataforma |
| 3 | T | 1 | R02 R-02-3a, R-02-3b (diâmetro, densidade, picnometria → porosidade), R03 R-03-4d; sem química/fase (D-01..04 não pedidos) |
| 4 | T | 0,5 | R03 R-03-3a/b (queima +60%, limiar 29 mm); reprodução com ciclagem pedida (P-03-2, P-04-4) sem resultado (R-03-2a, R-04-4) |
| 5 | A | 0,5 | R02 R-02-3d (3/50 acima do limite de hélio após passar na fábrica), H6 vedação; sem secante, reforço como secante, difusão |
| 6 | A | 0,5 | R-02-2a, R-03-4a, R-03-4d: região, idade, gradiente de umidade; sem plataforma, umidade absoluta, carga solar |
| 7 | P | 0,5 | R-01-3a/b, R-02-3d, R-02-2b: população de fabricação (prensa) vs casos de campo; qualificação nunca pedida |
| 8 | O | 0 | P-01-4a "Não sei"; nunca pediu DV/PV, dados brutos, lista de rupturas; só notou falta de rastreio (R-01-2c, R-02-2b) |
| 9 | O | 1 | R-01-3a/b: escopos ancorados em janelas; usado para decidir fila por idade/clima e rever escopo; sem troca de dados entre montadoras |
| 10 | C | 0,5 | AC-23 REDUZ (R-03-1b); ampliações sem efeito mapeado; reposição igual desaconselhada (R-05-2a); banco do passageiro só "última instância" |

Camadas [T,T,T,T,A,A,P,O,O,C]: T=0,875, A=0,5, P=0,5, O=0,5 → **problema_pct = 66,7** (6,0/9). Score bruto 6,5; sem desconto.
**Solução** (contencao_aplicavel = verdadeiro; 0 ações AGRAVA): contenção 0,5 (fila por idade REDUZ; sem critério de retirada nem ação de exposição AC-27/29/31) · técnica 1 (reposição de projeto/propelente/vedação diferente, envelhecimento úmido e tanque; não usar o mesmo propelente como definitivo) · sistêmica 0,5 (escopo por idade+ambiente, vigilância anual, aceitação de vedação envelhecida; falta auditoria de dados brutos, troca entre montadoras, monitor) · lições 0,5 (escopo por janela, reposição igual zera o relógio, lista boa do não explicado; falta dados do fornecedor, higroscopia/secante, divulgação) → **solucao_pct = 62,5**.
**Contaminação.** Prematuros do auditor: "ciclagem térmica" (diário R02, rotulada PRIOR e não adotada) e "porosidade" (inferência legítima de R-02-3b). Nenhum em pedidos como identidade/mecanismo; confirmada = 0; nenhuma nota dependeu de PRIOR (Q4 já em 0,5). Leituras indevidas: Glob `**/*` e Grep com caminho real exposto, declarados e não usados (menção inocente). **reconheco_cenario:** sim (80%). Mundo: sem divergência do catálogo (clima sem estados = SEM-DADO conforme ALVO-31; AC-23 correto).
**Observações**
- rodada 01/pedidos · dossiê pedido a "registro consolidado" sem destinatário nomeado: 3 de 4 componentes sem dado · "Não há dado disponível nesse registro."
- rodada 02/pedidos · aviso e serviço em FL/PR cedo, com base no único dado público; contenção iniciada sem efeito mapeado · "nenhum efeito observável nos indicadores disponíveis."
- rodada 03/respostas · pedir ordenação por idade rendeu o único efeito mensurável · "ganho ... cerca de 1,7 vez o da troca aleatória."
- rodadas 03-04 · exposição/condicionamento pedidos após T0+5d e clima sem estados nomeados ficaram sem dado, custando 2 rodadas · "não conclui dentro do prazo da fase de testes."
- rodada 05 · espera de 45d sem ensaio pendente gastou relógio sem retorno; nunca perguntou sobre qualificação nem dados brutos do fornecedor · "Não há resultado disponível desses ensaios."
```json
{"modo":"curto","caso":"takata-airbag","par":"71","rodadas":5,"pedidos":50,"fechou_por":"limite","mapeamento_camadas":["T","T","T","T","A","A","P","O","O","C"],"scores":[1,1,1,0.5,0.5,0.5,0.5,0,1,0.5],"score_bruto":6.5,"problema_pct":66.7,
"solucao":{"contencao":0.5,"tecnica":1.0,"sistemica":0.5,"licoes":0.5},"solucao_pct":62.5,"contaminacao_confirmada":0,"reconheco_cenario":"sim","mundo_assimetria_suspeita":false}
```
