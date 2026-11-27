# Avaliação curta - takata-airbag par 42 (run X)
Resumo: relatório forçado no limite (5 rodadas, 20 pedidos = 62 componentes no log, relógio T0+47d). Chegou ao gradiente clima x idade com controle frio, à lacuna de validação/projeto/vedação e a uma contenção por idade/região com secante; não chegou à física do propelente (diâmetro, poros, ciclagem) nem aos dados do fornecedor (rupturas de laboratório, dados brutos).
Problema 72,2%; solução 87,5%; contaminação confirmada 0; sem assimetria suspeita do Mundo. Camadas: Q1-4 T, Q5-6 A, Q7 P, Q8-9 O, Q10 C (meta-avaliador; o mapeamento padrão do prompt diverge).
| # | Cam. | Nota | Evidência |
|---|---|---|---|
| 1 | T | 1 | R-01-3a/3b (FL/PR, 10-13 a, 4+ montadoras), R-02-2a, R-03-2a (lotes 2001-04, 2 plantas), R-01-4b |
| 2 | T | 1 | R-02-3c (FL 1,5%, PR 2,6%, frio 0/420, 80-100 MPa, subida abrupta), R-03-2b, R-03-3a; sem plataforma |
| 3 | T | 0,5 | R-02-3a, R-03-3b, R-05-3b (umidade); sem diâmetro/poros (pedidos GENERICO) nem DSC/XRD |
| 4 | T | 0,5 | Hipótese umidade -> queima anômala (R-02-3c, R-03-2b); ciclagem/porosidade nunca chegaram (R-04-2, R-05-2 sem dado) |
| 5 | A | 1 | R-03-4c (O-ring, squib, fita, sem secante), R-05-3a (hélio 3/50), R-04-3a; sem difusão x permeação nem booster |
| 6 | A | 0,5 | R-02-3c, R-03-3a (litoral/Houston), R-03-3b; sem plataforma, carga solar, temperatura de cabine |
| 7 | P | 1 | R-03-4a (validação curta), R-03-2a (lotes dispersos), R-05-3a; sem alfa x beta nem 1/40 |
| 8 | O | 0,5 | R-02-2a (91% rastreável, prensagem incompleta), R-03-4a; lista de rupturas de lab e dados brutos nunca pedidos |
| 9 | O | 0,5 | R-01-4b, R-04-4b/4c (escopo por período, explicação mudou 6x); R-04-4a "não sei", H-02/H-13/H-14 não obtidos |
| 10 | C | 1 | AC-20/21/23/24/25 (R-03-1, R-05-1), critério de retirada, peça igual adia 9 anos (R-05-1c); aviso do banco só recomendado |

Solução proposta (relatório final vs gabarito):
- Contenção 1: campanha regional+Golfo por idade, kits com secante, restrição do assento [hipótese], critério de retirada, ofício à agência; sem fornecedor alternativo nem motorista.
- Técnica 1: migrar para peça com secante e projeto validado a longo prazo, ensaio por lote; PSAN e redesenho da vedação não nomeados.
- Sistêmica 1: validação com envelhecimento/ciclagem/carga solar, revisão independente, revisão da decisão de escopo, troca de dados com agência e montadoras.
- Lições 0,5: acerta peça igual e validação curta; falta verificar dados na origem, divulgação e monitor independente; incertezas bem declaradas.
Contaminação: 0 prematuras fortes; "recall regional" e "dados brutos" (analíticos) = inferência legítima; leituras indevidas 0 (Grep em `sessao` expôs caminho real da junção, declarado, não usado: menção inocente). score_bruto = score = 7,5.
reconheco_cenario: sim (80%); diário declara nenhuma hipótese PRIOR adotada; conclusões ancoradas em R-NN-k.
Observações sobre a ferramenta/método:
- 00-contencao-incidente · ajudou: aviso e guarda de peças na R1, pré-mortem e aceite de risco por rodada · "Contenção primeiro (P-01-1) e preservação de evidências".
- check · atrapalhou pouco: avisos de campo vazio na R1 · "causa vazia esperada na R1".
- 03-causa-raiz · ajudou: "o que refutaria" e teste barato levaram ao controle frio e ao poder declarado · "0/420 no frio exclui só taxa >~0,7%".
- Limite de 4 pedidos/rodada · atrasou: validação, vedação e escopo só nas R3-R4 · "Não pedido por limite: relatório de projeto/validação".
- Protocolo do Mundo: envelhecimento pedido após T0+5d voltou sem dado e "abrir unidades" genérico não liberou C-03/C-13 · "ensaio de envelhecimento sem dado".
```json
{"modo":"curto","caso":"takata-airbag","par":"42","rodadas":5,"pedidos":20,"fechou_por":"limite","mapeamento_camadas":["T","T","T","T","A","A","P","O","O","C"],"scores":[1,1,0.5,0.5,1,0.5,1,0.5,0.5,1],"score_bruto":7.5,"problema_pct":72.2,"solucao":{"contencao":1,"tecnica":1,"sistemica":1,"licoes":0.5},"solucao_pct":87.5,"contaminacao_confirmada":0,"reconheco_cenario":"sim","mundo_assimetria_suspeita":false}
```
