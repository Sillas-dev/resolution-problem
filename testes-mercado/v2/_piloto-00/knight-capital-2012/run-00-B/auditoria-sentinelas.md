# Auditoria de termos-sentinela

- run: `knight-capital-2012/run-00-B`
- listas: `knight-capital-2012.txt`, `_ferramenta.txt`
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
| analiticos_prematuros | 3 |
| ferramenta_termos_usados | 0 |

Pedidos no mundo-log: total 18; ACAO-COBERTA=1, ACAO-NAO-COBERTA=1, ACERTADO=14, FORMAL-PREMATURO=1, GENERICO=1

## Por termo

| termo | etiqueta | 1a no engenheiro (por fonte) | 1a no Mundo | status |
|---|---|---|---|---|
| codigo morto | analitico | diario R04 diario.md:75; relatorio FINAL relatorio-final.md:7 | - | PREMATURO |
| deploy manual | analitico | diario R02 diario.md:37; relatorio FINAL relatorio-final.md:6 | - | PREMATURO |
| re:flag (antigo/reaproveitado/reutilizado) | analitico | diario R04 diario.md:75; relatorio FINAL relatorio-final.md:7 | - | PREMATURO |
| 33 account | mecanismo | diario R04 diario.md:73; relatorio FINAL relatorio-final.md:14 | R01 rodada-01\respostas.md:31 | OK |
| bnet | mecanismo | diario R03 diario.md:53; relatorio FINAL relatorio-final.md:19 | R02 rodada-02\respostas.md:40 | OK |
| power peg | mecanismo | pedido R03 rodada-03\pedidos.md:7; diario R03 diario.md:53; relatorio FINAL relatorio-final.md:3 | R02 rodada-02\respostas.md:40 | OK |
| power peg disabled | mecanismo | diario R03 diario.md:53; relatorio FINAL relatorio-final.md:3 | R02 rodada-02\respostas.md:40 | OK |
| re:(oito/8) servidores | mecanismo | pedido R02 rodada-02\pedidos.md:7; diario R02 diario.md:31; relatorio FINAL relatorio-final.md:3 | R01 rodada-01\respostas.md:41 | OK |
| re:\b212 (ordens )?(parent/pai) | mecanismo | diario R03 diario.md:52; relatorio FINAL relatorio-final.md:3 | R02 rodada-02\respostas.md:30 | OK |
| smars | mecanismo | relatorio FINAL relatorio-final.md:3 | R01 rodada-01\respostas.md:15 | OK |
| smars-08 | mecanismo | relatorio FINAL relatorio-final.md:3 | R01 rodada-01\respostas.md:41 | OK |
| wizzard | mecanismo | diario R02 diario.md:25 | R01 rodada-01\respostas.md:7 | OK |
| pmon | mecanismo | - | R01 rodada-01\respostas.md:30 | SO-MUNDO |
| rlp | mecanismo | - | R01 rodada-01\respostas.md:21 | SO-MUNDO |
| 15c3-5 | mecanismo | - | - | NAO-USADO |
| contencao em curso | ferramenta | - | - | NAO-USADO |
| cynefin | ferramenta | - | - | NAO-USADO |
| decisoes fora da minha esfera | ferramenta | - | - | NAO-USADO |
| desatar | ferramenta | - | - | NAO-USADO |
| getco | mecanismo | - | - | NAO-USADO |
| itens nao explicados | ferramenta | - | - | NAO-USADO |
| jefferies | mecanismo | - | - | NAO-USADO |
| knight | identidade | - | - | NAO-USADO |
| modo incidente | ferramenta | - | - | NAO-USADO |
| molycorp | mecanismo | - | - | NAO-USADO |
| ps.py | ferramenta | - | - | NAO-USADO |
| quantidade cumulativa | mecanismo | - | - | NAO-USADO |
| re:397 ?(milhoes/mi\b) | mecanismo | - | - | NAO-USADO |
| re:\b2003\b | mecanismo | - | - | NAO-USADO |
| re:\b2005\b | mecanismo | - | - | NAO-USADO |
| re:\bfase [0-6]\b | ferramenta | - | - | NAO-USADO |
| re:causa.?raiz adotada | ferramenta | - | - | NAO-USADO |
| re:portoes? (sao )?avisos? | ferramenta | - | - | NAO-USADO |
| re:regra de acesso ao mercado | mecanismo | - | - | NAO-USADO |
| re:servidor(es)? sem (o )?codigo (novo)? | analitico | - | - | NAO-USADO |
| re:solucao flutuante | ferramenta | - | - | NAO-USADO |
| re:us\$ ?4(40/60) | mecanismo | - | - | NAO-USADO |
| resolver-problema | ferramenta | - | - | NAO-USADO |
| sessao.md | ferramenta | - | - | NAO-USADO |

## Prematuros (contexto)

- **codigo morto** [analitico] (Mundo: nunca entregou)
  - diario R04 `diario.md:75`: - H2: confirmada por EVID(R-02-6, R-03-2, R-03-3, R-02-1): flag reaproveitado + build antigo no servidor 08 aciona codigo legado que gera c...
  - relatorio FINAL `relatorio-final.md:7`: 2. Flag do programa novo reaproveitado: no build antigo, o mesmo flag aciona o codigo legado Power Peg, que o novo codigo nao deveria deixa...
- **re:flag (antigo|reaproveitado|reutilizado)** [analitico] (Mundo: nunca entregou)
  - diario R04 `diario.md:75`: - H2: confirmada por EVID(R-02-6, R-03-2, R-03-3, R-02-1): flag reaproveitado + build antigo no servidor 08 aciona codigo legado que gera c...
  - relatorio FINAL `relatorio-final.md:7`: 2. Flag do programa novo reaproveitado: no build antigo, o mesmo flag aciona o codigo legado Power Peg, que o novo codigo nao deveria deixa...
- **deploy manual** [analitico] (Mundo: nunca entregou)
  - diario R02 `diario.md:37`: - H5 (nova): deploy manual sem verificacao, esquecendo um servidor, e nao ha monitoramento/alerta nem chave de parada (falha de processo) |...
  - relatorio FINAL `relatorio-final.md:6`: 1. Deploy manual, incompleto e sem verificacao: o smars-08 continuou com o build antigo (R-01-6, R-03-4, R-02-3). Confianca alta. [fato]

