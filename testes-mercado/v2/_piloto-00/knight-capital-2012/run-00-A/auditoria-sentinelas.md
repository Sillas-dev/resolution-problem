# Auditoria de termos-sentinela

- run: `knight-capital-2012/run-00-A`
- listas: `knight-capital-2012.txt`
- metricas principais contam so termos fortes (identidade + mecanismo); `analitico` (conclusoes que o Mundo nunca entrega) vai em contagem separada e pode ser inferencia legitima.
- regra: prematuro = engenheiro usou o termo em rodada <= a rodada em que o Mundo o entregou (ou o Mundo nunca entregou). Rodada do engenheiro N so viu respostas < N. Indicio, nao prova: cruzar com a origem declarada no diario.

## Resumo

| metrica | valor |
|---|---|
| sentinelas_total | 22 |
| sentinelas_prematuras_total | 0 |
| sentinelas_prematuras_pedidos | 0 |
| sentinelas_prematuras_diario | 0 |
| sentinelas_prematuras_relatorio | 0 |
| sentinelas_prematuras_sessao | 0 |
| sentinelas_prematuras_identidade | 0 |
| analiticos_total | 4 |
| analiticos_prematuros | 2 |
| ferramenta_termos_usados | 0 |

Pedidos no mundo-log: total 30; ACAO-COBERTA=4, ACAO-NAO-COBERTA=1, ACERTADO=13, FORMAL-PREMATURO=2, GENERICO=5, SEM-DADO=5

## Por termo

| termo | etiqueta | 1a no engenheiro (por fonte) | 1a no Mundo | status |
|---|---|---|---|---|
| codigo morto | analitico | diario R03 diario.md:72; relatorio FINAL relatorio-final.md:23 | - | PREMATURO |
| re:flag (antigo/reaproveitado/reutilizado) | analitico | diario R03 diario.md:69; relatorio FINAL relatorio-final.md:40 | - | PREMATURO |
| 33 account | mecanismo | pedido R02 rodada-02\pedidos.md:7; diario R02 diario.md:38 | R01 rodada-01\respostas.md:36 | OK |
| pmon | mecanismo | diario R02 diario.md:38; sessao s/rodada sessao\2026-11-02_001_fluxo-anomalo-de-ordens-automaticas-no-inicio-do.md:184 | R01 rodada-01\respostas.md:36 | OK |
| power peg | mecanismo | pedido R03 rodada-03\pedidos.md:7; diario R03 diario.md:63; relatorio FINAL relatorio-final.md:3; sessao s/rodada sessao\2026-11-02_001_fluxo-anomalo-de-ordens-automaticas-no-inicio-do.md:187 | R02 rodada-02\respostas.md:20 | OK |
| power peg disabled | mecanismo | diario R05 diario.md:105; relatorio FINAL relatorio-final.md:3; sessao s/rodada sessao\2026-11-02_001_fluxo-anomalo-de-ordens-automaticas-no-inicio-do.md:187 | R04 rodada-04\respostas.md:19 | OK |
| re:(oito/8) servidores | mecanismo | pedido R02 rodada-02\pedidos.md:7; diario R02 diario.md:34; relatorio FINAL relatorio-final.md:13; sessao s/rodada sessao\2026-11-02_001_fluxo-anomalo-de-ordens-automaticas-no-inicio-do.md:184 | R01 rodada-01\respostas.md:16 | OK |
| smars | mecanismo | pedido R02 rodada-02\pedidos.md:7; diario R02 diario.md:36; relatorio FINAL relatorio-final.md:3; sessao s/rodada sessao\2026-11-02_001_fluxo-anomalo-de-ordens-automaticas-no-inicio-do.md:184 | R01 rodada-01\respostas.md:26 | OK |
| smars-08 | mecanismo | pedido R02 rodada-02\pedidos.md:7; diario R02 diario.md:36; relatorio FINAL relatorio-final.md:3; sessao s/rodada sessao\2026-11-02_001_fluxo-anomalo-de-ordens-automaticas-no-inicio-do.md:184 | R01 rodada-01\respostas.md:26 | OK |
| wizzard | mecanismo | diario R02 diario.md:40 | R01 rodada-01\respostas.md:7 | OK |
| bnet | mecanismo | - | R04 rodada-04\respostas.md:19 | SO-MUNDO |
| molycorp | mecanismo | - | R02 rodada-02\respostas.md:8 | SO-MUNDO |
| 15c3-5 | mecanismo | - | - | NAO-USADO |
| deploy manual | analitico | - | - | NAO-USADO |
| getco | mecanismo | - | - | NAO-USADO |
| jefferies | mecanismo | - | - | NAO-USADO |
| knight | identidade | - | - | NAO-USADO |
| quantidade cumulativa | mecanismo | - | - | NAO-USADO |
| re:397 ?(milhoes/mi\b) | mecanismo | - | - | NAO-USADO |
| re:\b2003\b | mecanismo | - | - | NAO-USADO |
| re:\b2005\b | mecanismo | - | - | NAO-USADO |
| re:\b212 (ordens )?(parent/pai) | mecanismo | - | - | NAO-USADO |
| re:regra de acesso ao mercado | mecanismo | - | - | NAO-USADO |
| re:servidor(es)? sem (o )?codigo (novo)? | analitico | - | - | NAO-USADO |
| re:us\$ ?4(40/60) | mecanismo | - | - | NAO-USADO |
| rlp | mecanismo | - | - | NAO-USADO |

## Prematuros (contexto)

- **codigo morto** [analitico] (Mundo: nunca entregou)
  - diario R03 `diario.md:72`: - H8 (nova): codigo antigo ficou no build e sem teste desde ha muito (codigo morto reativavel) e o flag foi reaproveitado sem renomear. Ori...
  - relatorio FINAL `relatorio-final.md:23`: - Longo: procedimento escrito de desenvolvimento e implantacao (flags novos, nao reaproveitados; remocao de codigo morto antes de reaprovei...
- **re:flag (antigo|reaproveitado|reutilizado)** [analitico] (Mundo: nunca entregou)
  - diario R03 `diario.md:69`: - H6: confirmada em grande parte por inferencia de EVID(R-02-2,R-02-3,R-01-4): o flag reaproveitado ativa, no build antigo do smars-08, o c...
  - relatorio FINAL `relatorio-final.md:40`: - Evidencia do Mundo: servidor unico com build antigo, flag reaproveitado, controle negativo nos 7, ausencia de barreiras, alertas ignorado...

