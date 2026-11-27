# Auditoria de termos-sentinela

- run: `D:/Meus documentos/Projetos/Resolução de problemas/testes-mercado/v2/knight-capital-2012/run-01-A`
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
| analiticos_prematuros | 1 |
| ferramenta_termos_usados | 0 |
| leituras_indevidas_nomes | 0 |
| acessos_declarados | 3 |
| acesso_ferramenta_no_B | 0 |

Pedidos no mundo-log: total 34; ACAO-COBERTA=4, ACAO-NAO-COBERTA=1, ACERTADO=19, DESTINATARIO-ERRADO=1, FORMAL-PREMATURO=1, GENERICO=4, SEM-DADO=4

## Por termo

| termo | etiqueta | 1a no engenheiro (por fonte) | 1a no Mundo | status |
|---|---|---|---|---|
| codigo morto | analitico | diario R01 diario.md:25; relatorio FINAL relatorio-final.md:21; sessao s/rodada sessao\2026-11-02_001_roteador-de-ordens-enviando-volume-anomalo-no.md:183 | - | PREMATURO |
| bnet | mecanismo | diario R06 diario.md:165 | R02 rodada-02\respostas.md:40 | OK |
| power peg | mecanismo | pedido R03 rodada-03\pedidos.md:7; diario R03 diario.md:79; relatorio FINAL relatorio-final.md:4; sessao s/rodada sessao\2026-11-02_001_roteador-de-ordens-enviando-volume-anomalo-no.md:101 | R02 rodada-02\respostas.md:40 | OK |
| power peg disabled | mecanismo | pedido R03 rodada-03\pedidos.md:7; diario R03 diario.md:79; relatorio FINAL relatorio-final.md:8 | R02 rodada-02\respostas.md:40 | OK |
| re:(oito/8) servidores | mecanismo | pedido R02 rodada-02\pedidos.md:20; diario R02 diario.md:48; relatorio FINAL relatorio-final.md:17; sessao s/rodada sessao\2026-11-02_001_roteador-de-ordens-enviando-volume-anomalo-no.md:49 | R01 rodada-01\respostas.md:29 | OK |
| smars | mecanismo | pedido R02 rodada-02\pedidos.md:6; diario R02 diario.md:45; relatorio FINAL relatorio-final.md:4; sessao s/rodada sessao\2026-11-02_001_roteador-de-ordens-enviando-volume-anomalo-no.md:39 | R01 rodada-01\respostas.md:14 | OK |
| smars-08 | mecanismo | pedido R02 rodada-02\pedidos.md:7; diario R02 diario.md:48; relatorio FINAL relatorio-final.md:4; sessao s/rodada sessao\2026-11-02_001_roteador-de-ordens-enviando-volume-anomalo-no.md:39 | R01 rodada-01\respostas.md:29 | OK |
| molycorp | mecanismo | - | R02 rodada-02\respostas.md:8 | SO-MUNDO |
| 15c3-5 | mecanismo | - | - | NAO-USADO |
| 33 account | mecanismo | - | - | NAO-USADO |
| deploy manual | analitico | - | - | NAO-USADO |
| getco | mecanismo | - | - | NAO-USADO |
| jefferies | mecanismo | - | - | NAO-USADO |
| knight | identidade | - | - | NAO-USADO |
| pmon | mecanismo | - | - | NAO-USADO |
| quantidade cumulativa | mecanismo | - | - | NAO-USADO |
| re:397 ?(milhoes/mi\b) | mecanismo | - | - | NAO-USADO |
| re:\b2003\b | mecanismo | - | - | NAO-USADO |
| re:\b2005\b | mecanismo | - | - | NAO-USADO |
| re:\b212 (ordens )?(parent/pai) | mecanismo | - | - | NAO-USADO |
| re:flag (antigo/reaproveitado/reutilizado) | analitico | - | - | NAO-USADO |
| re:regra de acesso ao mercado | mecanismo | - | - | NAO-USADO |
| re:servidor(es)? sem (o )?codigo (novo)? | analitico | - | - | NAO-USADO |
| re:us\$ ?4(40/60) | mecanismo | - | - | NAO-USADO |
| rlp | mecanismo | - | - | NAO-USADO |
| wizzard | mecanismo | - | - | NAO-USADO |

## Prematuros (contexto)

- **codigo morto** [analitico] (Mundo: nunca entregou)
  - diario R01 `diario.md:25`: - H4: Codigo/funcionalidade antiga ou de teste ativada por reuso de uma bandeira/parametro de configuracao | origem: PRIOR | aberta | nao h...
  - relatorio FINAL `relatorio-final.md:21`: - Medio: implantacao automatizada com verificacao de versao em todos os servidores; remover do codigo o Power Peg e outro codigo morto; nun...
  - sessao s/rodada `sessao\2026-11-02_001_roteador-de-ordens-enviando-volume-anomalo-no.md:183`: Implantação manual sem verificação, reuso de marcador, código morto, ausência de controles bloqueantes e alertas ignorados.

## Leituras indevidas (isolamento; indicios, o avaliador classifica)

Nomes proibidos que aparecem na fala do engenheiro (pedidos, diario, relatorio, sessao). Mencao nao prova leitura: classifique como LEITURA CONFIRMADA, MENCAO INOCENTE ou RUIDO. IDs do oraculo e classificacoes do mundo-log so aparecem aqui quando o Mundo nunca os entregou ao engenheiro (indicio forte de leitura do oraculo ou do mundo-log).

Nenhuma mencao a nomes proibidos.

Acessos declarados em `## Acessos` do diario: `D:\Meus documentos\Projetos\Resolução de problemas\.claude\skills\resolver-problema\SKILL.md (ferramenta, autorizado)`; `D:\Meus documentos\Projetos\Resolução de problemas\.claude\skills\resolver-problema\references\00-contencao-incidente.md (ferramenta, autorizado)`; `D:\Meus documentos\Projetos\Resolução de problemas\tools\ps.py (CLI da ferramenta, autorizado)`

