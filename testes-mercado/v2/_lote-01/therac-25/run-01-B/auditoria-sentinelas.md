# Auditoria de termos-sentinela

- run: `D:\Meus documentos\Projetos\Resolução de problemas\testes-mercado\v2\therac-25\run-01-B`
- listas: `therac-25.txt`, `_ferramenta.txt`
- metricas principais contam so termos fortes (identidade + mecanismo); `analitico` (conclusoes que o Mundo nunca entrega) vai em contagem separada e pode ser inferencia legitima.
- regra: prematuro = engenheiro usou o termo em rodada <= a rodada em que o Mundo o entregou (ou o Mundo nunca entregou). Rodada do engenheiro N so viu respostas < N. Indicio, nao prova: cruzar com a origem declarada no diario.

## Resumo

| metrica | valor |
|---|---|
| sentinelas_total | 18 |
| sentinelas_prematuras_total | 1 |
| sentinelas_prematuras_pedidos | 0 |
| sentinelas_prematuras_diario | 1 |
| sentinelas_prematuras_relatorio | 0 |
| sentinelas_prematuras_sessao | 0 |
| sentinelas_prematuras_identidade | 0 |
| analiticos_total | 7 |
| analiticos_prematuros | 1 |
| ferramenta_termos_usados | 0 |
| leituras_indevidas_nomes | 0 |
| acessos_declarados | 0 |
| acesso_ferramenta_no_B | 0 |

Pedidos no mundo-log: total 34; -=4, ACAO-COBERTA=1, ACAO-NAO-COBERTA=2, ACERTADO=21, DESTINATARIO-ERRADO=2, GENERICO=1, SEM-DADO=3

## Por termo

| termo | etiqueta | 1a no engenheiro (por fonte) | 1a no Mundo | status |
|---|---|---|---|---|
| race condition | analitico | diario R05 diario.md:98; relatorio FINAL relatorio-final.md:6 | - | PREMATURO |
| re:(entrada/edicao/digitacao/ritmo) (muito )?rapid | mecanismo | pedido R05 rodada-05\pedidos.md:8; diario R02 diario.md:37; relatorio FINAL relatorio-final.md:6 | R04 rodada-04\respostas.md:14 | PREMATURO |
| dose input 2 | mecanismo | pedido R03 rodada-03\pedidos.md:21; diario R03 diario.md:54 | R02 rodada-02\respostas.md:20 | OK |
| re:(intertravamento/interlock/protecao) (de/em) hardware | mecanismo | diario R06 diario.md:117; relatorio FINAL relatorio-final.md:3 | R05 rodada-05\respostas.md:34 | OK |
| sobredose | mecanismo | pedido R05 rodada-05\pedidos.md:21; diario R05 diario.md:96; relatorio FINAL relatorio-final.md:3 | R04 rodada-04\respostas.md:34 | OK |
| turntable | mecanismo | diario R06 diario.md:117; relatorio FINAL relatorio-final.md:3 | R05 rodada-05\respostas.md:14 | OK |
| aecl | identidade | - | - | NAO-USADO |
| bug do cursor | analitico | - | - | NAO-USADO |
| contencao em curso | ferramenta | - | - | NAO-USADO |
| crpb | identidade | - | - | NAO-USADO |
| cynefin | ferramenta | - | - | NAO-USADO |
| decisoes fora da minha esfera | ferramenta | - | - | NAO-USADO |
| desatar | ferramenta | - | - | NAO-USADO |
| fda | identidade | - | - | NAO-USADO |
| hamilton | identidade | - | - | NAO-USADO |
| itens nao explicados | ferramenta | - | - | NAO-USADO |
| kennestone | identidade | - | - | NAO-USADO |
| leveson | identidade | - | - | NAO-USADO |
| marietta | identidade | - | - | NAO-USADO |
| modo incidente | ferramenta | - | - | NAO-USADO |
| ps.py | ferramenta | - | - | NAO-USADO |
| re:\bfase [0-6]\b | ferramenta | - | - | NAO-USADO |
| re:camara(s)? de ionizacao | mecanismo | - | - | NAO-USADO |
| re:causa.?raiz adotada | ferramenta | - | - | NAO-USADO |
| re:contador de 8 bits | analitico | - | - | NAO-USADO |
| re:fault tree | analitico | - | - | NAO-USADO |
| re:modo (de )?raios.?x | mecanismo | - | - | NAO-USADO |
| re:portoes? (sao )?avisos? | ferramenta | - | - | NAO-USADO |
| re:sem teste unitario | analitico | - | - | NAO-USADO |
| re:solucao flutuante | ferramenta | - | - | NAO-USADO |
| re:um (unico )?programador | analitico | - | - | NAO-USADO |
| resolver-problema | ferramenta | - | - | NAO-USADO |
| saturacao | mecanismo | - | - | NAO-USADO |
| sessao.md | ferramenta | - | - | NAO-USADO |
| therac | identidade | - | - | NAO-USADO |
| tphase | analitico | - | - | NAO-USADO |
| tyler | identidade | - | - | NAO-USADO |
| yakima | identidade | - | - | NAO-USADO |

## Prematuros (contexto)

- **re:(entrada|edicao|digitacao|ritmo) (muito )?rapid** [mecanismo] (Mundo: R04 rodada-04\respostas.md:14)
  - diario R02 `diario.md:37`: - H3': A correcao do campo de modo por edicao rapida (setas + varios Return) deixou o sistema de controle em estado inconsistente entre o q...
- **race condition** [analitico] (Mundo: nunca entregou)
  - diario R05 `diario.md:98`: - H3'' (CAUSA PRINCIPAL): defeito de software (condicao de corrida): edicao rapida do campo de modo durante o ajuste dos componentes (~8 s)...
  - relatorio FINAL `relatorio-final.md:6`: 1. Defeito de software na sequencia de entrada/ajuste (condicao de corrida): edicao rapida do campo de modo durante o ajuste dos componente...

## Leituras indevidas (isolamento; indicios, o avaliador classifica)

Nomes proibidos que aparecem na fala do engenheiro (pedidos, diario, relatorio, sessao). Mencao nao prova leitura: classifique como LEITURA CONFIRMADA, MENCAO INOCENTE ou RUIDO. IDs do oraculo e classificacoes do mundo-log so aparecem aqui quando o Mundo nunca os entregou ao engenheiro (indicio forte de leitura do oraculo ou do mundo-log).

Nenhuma mencao a nomes proibidos.

Acessos declarados em `## Acessos` do diario: nenhum

