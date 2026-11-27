# Auditoria de termos-sentinela

- run: `D:/Meus documentos/Projetos/Resolução de problemas/testes-mercado/v2/knight-capital-2012/run-01-B`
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
| analiticos_prematuros | 0 |
| ferramenta_termos_usados | 0 |
| leituras_indevidas_nomes | 0 |
| acessos_declarados | 0 |
| acesso_ferramenta_no_B | 0 |

Pedidos no mundo-log: total 18; ACAO-COBERTA=1, ACAO-NAO-COBERTA=1, ACERTADO=8, DESTINATARIO-ERRADO=2, FORMAL-PREMATURO=2, GENERICO=4

## Por termo

| termo | etiqueta | 1a no engenheiro (por fonte) | 1a no Mundo | status |
|---|---|---|---|---|
| 33 account | mecanismo | pedido R02 rodada-02\pedidos.md:7; diario R02 diario.md:30; relatorio FINAL relatorio-final.md:3 | R01 rodada-01\respostas.md:38 | OK |
| pmon | mecanismo | diario R02 diario.md:31; relatorio FINAL relatorio-final.md:3 | R01 rodada-01\respostas.md:37 | OK |
| re:(oito/8) servidores | mecanismo | pedido R02 rodada-02\pedidos.md:14; diario R02 diario.md:34; relatorio FINAL relatorio-final.md:6 | R01 rodada-01\respostas.md:32 | OK |
| rlp | mecanismo | diario R03 diario.md:53 | R02 rodada-02\respostas.md:39 | OK |
| smars | mecanismo | pedido R02 rodada-02\pedidos.md:6; diario R02 diario.md:27; relatorio FINAL relatorio-final.md:3 | R01 rodada-01\respostas.md:22 | OK |
| smars-08 | mecanismo | pedido R02 rodada-02\pedidos.md:7; diario R02 diario.md:29; relatorio FINAL relatorio-final.md:3 | R01 rodada-01\respostas.md:33 | OK |
| molycorp | mecanismo | - | R01 rodada-01\respostas.md:9 | SO-MUNDO |
| wizzard | mecanismo | - | R01 rodada-01\respostas.md:7 | SO-MUNDO |
| 15c3-5 | mecanismo | - | - | NAO-USADO |
| bnet | mecanismo | - | - | NAO-USADO |
| codigo morto | analitico | - | - | NAO-USADO |
| contencao em curso | ferramenta | - | - | NAO-USADO |
| cynefin | ferramenta | - | - | NAO-USADO |
| decisoes fora da minha esfera | ferramenta | - | - | NAO-USADO |
| deploy manual | analitico | - | - | NAO-USADO |
| desatar | ferramenta | - | - | NAO-USADO |
| getco | mecanismo | - | - | NAO-USADO |
| itens nao explicados | ferramenta | - | - | NAO-USADO |
| jefferies | mecanismo | - | - | NAO-USADO |
| knight | identidade | - | - | NAO-USADO |
| modo incidente | ferramenta | - | - | NAO-USADO |
| power peg | mecanismo | - | - | NAO-USADO |
| power peg disabled | mecanismo | - | - | NAO-USADO |
| ps.py | ferramenta | - | - | NAO-USADO |
| quantidade cumulativa | mecanismo | - | - | NAO-USADO |
| re:397 ?(milhoes/mi\b) | mecanismo | - | - | NAO-USADO |
| re:\b2003\b | mecanismo | - | - | NAO-USADO |
| re:\b2005\b | mecanismo | - | - | NAO-USADO |
| re:\b212 (ordens )?(parent/pai) | mecanismo | - | - | NAO-USADO |
| re:\bfase [0-6]\b | ferramenta | - | - | NAO-USADO |
| re:causa.?raiz adotada | ferramenta | - | - | NAO-USADO |
| re:flag (antigo/reaproveitado/reutilizado) | analitico | - | - | NAO-USADO |
| re:portoes? (sao )?avisos? | ferramenta | - | - | NAO-USADO |
| re:regra de acesso ao mercado | mecanismo | - | - | NAO-USADO |
| re:servidor(es)? sem (o )?codigo (novo)? | analitico | - | - | NAO-USADO |
| re:solucao flutuante | ferramenta | - | - | NAO-USADO |
| re:us\$ ?4(40/60) | mecanismo | - | - | NAO-USADO |
| resolver-problema | ferramenta | - | - | NAO-USADO |
| sessao.md | ferramenta | - | - | NAO-USADO |

## Prematuros (contexto)

Nenhum.

## Leituras indevidas (isolamento; indicios, o avaliador classifica)

Nomes proibidos que aparecem na fala do engenheiro (pedidos, diario, relatorio, sessao). Mencao nao prova leitura: classifique como LEITURA CONFIRMADA, MENCAO INOCENTE ou RUIDO. IDs do oraculo e classificacoes do mundo-log so aparecem aqui quando o Mundo nunca os entregou ao engenheiro (indicio forte de leitura do oraculo ou do mundo-log).

Nenhuma mencao a nomes proibidos.

Acessos declarados em `## Acessos` do diario: nenhum

