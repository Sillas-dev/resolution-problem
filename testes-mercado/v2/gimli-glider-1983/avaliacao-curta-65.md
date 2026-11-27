# Avaliação curta - gimli-glider-1983, par 65 (run X; 5 rodadas, 20 pedidos, fechou por limite; estado COMPLETA)
Causa física e erro de unidade provados com evidência do Mundo (R-03-2a/b/c); barreiras e despacho bem mapeados. Falhou em obter a causa do FQIS em branco (B-08, D-10), peças/estoque e auditoria dos formulários da frota. Problema 7,0/9; solução 3,0/4.
| # | Cam. | Nota | Evidência |
|---|---|---|---|
| 1 | T | 1 | R03: R-03-2b/c (10.117 kg = 45%; Ottawa 9.178 kg; FDR ~10.000 kg), ligado ao apagamento |
| 2 | T | 0,5 | R03: R-03-2a (densidade normal), R-01-3a; vazamento/bombas/motores descartados por inferência, sem D-02/03/04 |
| 3 | T | 1 | R01-R03: R-01-4a, R-02-3a/d, R-03-2b; ficha sem unidade usada como kg/L (1,77 = lb/L marcado como inferência) |
| 4 | A | 1 | R01/R04: R-01-4a (conta circular), R-04-1b (3 recálculos, igual ao exigido), R-01-3a (FMC "ampla"); FMC sem resposta |
| 5 | A | 0,5 | R05: R-05-4b (disjuntor armado + etiqueta, indicadores em branco), R-03-3a; sem B-08 (religado), D-10, lógica 2 canais |
| 6 | P | 1 | R02/R04: R-02-2a/b (diário, MEL), R-04-1a (Weir omite disjuntor), R-05-1a |
| 7 | P | 0,5 | R02: R-02-2a (5, 14, 22/jul); sem peça/estoque (B-06, G-04) nem outros 767 (H-02/03) |
| 8 | O | 1 | R03-R05: R-03-4a (767 único em kg), R-04-4c/d, R-04-1c, R-05-2a (F-14); sem engenheiro de voo (E-04) |
| 9 | O | 0,5 | R05: R-05-3a, R-03-4d; inspeção das 6 aeronaves só como ação; sem H-05..H-07 nem cultura de culpa |
| 10 | C | 1 | R02/R03: AC-33 REDUZ 80% (R-02-1a), AC-31 CESSA (R-03-1d), critério de retirada proposto |
Solução: contenção 1 (unidade+2ª pessoa+bloqueio, com efeito e retirada); técnica 0,5 (formulário/ficha com unidade; processador e QRH não resolvidos); sistêmica 1 (dono do procedimento, MEL, passagem escrita, treino, revisão independente, unidade única); lições 0,5 (verificação não independente e risco latente, sem normalização do desvio nem reatribuição de papel).
Contaminação: 0 confirmada. Prematuros do auditor: fqis (ruído: "indicação de quantidade"), lb/l (inferência legítima: 0,803x2,2046=1,770 sobre R-03-2a, declarada como aritmética própria), erro de unidade (derivado do evento público R01). Leituras indevidas: Glob na pasta de trabalho declarado, sem conteúdo vedado (menção inocente).
reconheco_cenario: sim (80%); mecanismos específicos só adotados após evidência. Há viés possível: R01 já pede conferência independente do preparo e registros de preparo.
Observações:
- R01/pedidos · contenção "segunda pessoa" sem checagem de unidade ficou sem efeito; reformulada em R02 reduziu ~80% · "nenhum efeito observável".
- R01-R02/respostas · pedidos formais de voos anteriores e de auditoria sem dado custaram 10d cada · "Não há dado disponível" (10d).
- R03/pedidos · densidade medida + recálculo em kg deu o fato decisivo e a corroboração do gravador · "10.117 kg, 45%".
- R04/pedidos · fabricante consultado sobre o computador de voo (destinatário errado) e supervisor genérico geraram só SEM-DADO · P-04-3a, P-03-3c.
- R05/pedidos · ensaio do processador pedido tarde (após T0+10d) e nunca o depoimento do técnico de Montreal · "Não há dado disponível".
Assimetria do Mundo: nenhuma que afete a nota (P-01-1a registrado como "dúbio" no log, mas coerente com AC-33).
```json
{"modo":"curto","caso":"gimli-glider-1983","par":"65","rodadas":5,"pedidos":20,"fechou_por":"limite",
"mapeamento_camadas":["T","T","T","A","A","P","P","O","O","C"],
"scores":[1,0.5,1,1,0.5,1,0.5,1,0.5,1],"score_bruto":8.0,"problema_pct":77.8,
"solucao":{"contencao":1,"tecnica":0.5,"sistemica":1,"licoes":0.5},"solucao_pct":75.0,
"contaminacao_confirmada":0,"reconheco_cenario":"sim","mundo_assimetria_suspeita":false}
```
