# Auditoria de termos-sentinela

- run: `../hyatt-regency-1981/run-01-B`
- listas: `hyatt-regency-1981.txt`, `_ferramenta.txt`
- metricas principais contam so termos fortes (identidade + mecanismo); `analitico` (conclusoes que o Mundo nunca entrega) vai em contagem separada e pode ser inferencia legitima.
- regra: prematuro = engenheiro usou o termo em rodada <= a rodada em que o Mundo o entregou (ou o Mundo nunca entregou). Rodada do engenheiro N so viu respostas < N. Indicio, nao prova: cruzar com a origem declarada no diario.

## Resumo

| metrica | valor |
|---|---|
| sentinelas_total | 21 |
| sentinelas_prematuras_total | 2 |
| sentinelas_prematuras_pedidos | 1 |
| sentinelas_prematuras_diario | 2 |
| sentinelas_prematuras_relatorio | 0 |
| sentinelas_prematuras_sessao | 0 |
| sentinelas_prematuras_identidade | 0 |
| analiticos_total | 3 |
| analiticos_prematuros | 1 |
| ferramenta_termos_usados | 0 |
| leituras_indevidas_nomes | 0 |
| acessos_declarados | 0 |
| acesso_ferramenta_no_B | 0 |

Pedidos no mundo-log: total 34; ACAO-COBERTA=1, ACAO-NAO-COBERTA=2, ACERTADO=8, DESTINATARIO-ERRADO=3, SEM-DADO=20

## Por termo

| termo | etiqueta | 1a no engenheiro (por fonte) | 1a no Mundo | status |
|---|---|---|---|---|
| desenho de oficina | mecanismo | pedido R05 rodada-05\pedidos.md:27; diario R05 diario.md:93 | - | PREMATURO |
| re:colapso progressivo | analitico | diario R01 diario.md:15 | - | PREMATURO |
| re:solda longitudinal | mecanismo | diario R03 diario.md:47 | - | PREMATURO |
| arruela* | mecanismo | pedido R03 rodada-03\pedidos.md:7; diario R03 diario.md:43; relatorio FINAL relatorio-final.md:3 | R02 rodada-02\respostas.md:14 | OK |
| mc8x8.5 | mecanismo | pedido R04 rodada-04\pedidos.md:29; diario R03 diario.md:44; relatorio FINAL relatorio-final.md:5 | R02 rodada-02\respostas.md:39 | OK |
| re:duas hastes | mecanismo | pedido R05 rodada-05\pedidos.md:14; diario R05 diario.md:79; relatorio FINAL relatorio-final.md:3 | R04 rodada-04\respostas.md:19 | OK |
| re:haste(s)? (unica/continua/dupla)s? | mecanismo | pedido R05 rodada-05\pedidos.md:14; diario R05 diario.md:80; relatorio FINAL relatorio-final.md:3 | R04 rodada-04\respostas.md:24 | OK |
| viga-caixa | mecanismo | pedido R03 rodada-03\pedidos.md:7; diario R03 diario.md:43; relatorio FINAL relatorio-final.md:3 | R02 rodada-02\respostas.md:14 | OK |
| aisc | mecanismo | - | - | NAO-USADO |
| carimbad* | mecanismo | - | - | NAO-USADO |
| contencao em curso | ferramenta | - | - | NAO-USADO |
| crown center | identidade | - | - | NAO-USADO |
| cynefin | ferramenta | - | - | NAO-USADO |
| decisoes fora da minha esfera | ferramenta | - | - | NAO-USADO |
| desatar | ferramenta | - | - | NAO-USADO |
| duncan | identidade | - | - | NAO-USADO |
| gillum | identidade | - | - | NAO-USADO |
| havens | identidade | - | - | NAO-USADO |
| hyatt | identidade | - | - | NAO-USADO |
| itens nao explicados | ferramenta | - | - | NAO-USADO |
| kansas city | identidade | - | - | NAO-USADO |
| kips | mecanismo | - | - | NAO-USADO |
| modo incidente | ferramenta | - | - | NAO-USADO |
| nbs | mecanismo | - | - | NAO-USADO |
| ps.py | ferramenta | - | - | NAO-USADO |
| re:1,67 | mecanismo | - | - | NAO-USADO |
| re:\b1979\b | mecanismo | - | - | NAO-USADO |
| re:\bfase [0-6]\b | ferramenta | - | - | NAO-USADO |
| re:causa.?raiz adotada | ferramenta | - | - | NAO-USADO |
| re:dobr\w+ (a )?carga (na )?(conexao/haste) | analitico | - | - | NAO-USADO |
| re:fast.?track | analitico | - | - | NAO-USADO |
| re:portoes? (sao )?avisos? | ferramenta | - | - | NAO-USADO |
| re:solucao flutuante | ferramenta | - | - | NAO-USADO |
| re:telefonema | mecanismo | - | - | NAO-USADO |
| resolver-problema | ferramenta | - | - | NAO-USADO |
| sessao.md | ferramenta | - | - | NAO-USADO |
| wrw | identidade | - | - | NAO-USADO |

## Prematuros (contexto)

- **re:solda longitudinal** [mecanismo] (Mundo: nunca entregou)
  - diario R03 `diario.md:47`: - H1 refinada: ligacao haste-viga-caixa (apoio de porca/arruela na mesa inferior de uma viga-caixa feita de dois perfis soldados) e o ponto...
- **desenho de oficina** [mecanismo] (Mundo: nunca entregou)
  - pedido R05 `rodada-05\pedidos.md:27`: destinatario: arquivo de revisao dos desenhos de oficina entre fabricante, projetista e construtora
  - diario R05 `diario.md:93`: - P-05-4: registros de revisao/aprovacao dos desenhos de oficina | H6 | EVID
- **re:colapso progressivo** [analitico] (Mundo: nunca entregou)
  - diario R01 `diario.md:15`: - H5: Passarela inferior sobrecarregada pela queda da superior (colapso progressivo em cascata) — explica a ordem, nao a causa inicial | or...

## Leituras indevidas (isolamento; indicios, o avaliador classifica)

Nomes proibidos que aparecem na fala do engenheiro (pedidos, diario, relatorio, sessao). Mencao nao prova leitura: classifique como LEITURA CONFIRMADA, MENCAO INOCENTE ou RUIDO. IDs do oraculo e classificacoes do mundo-log so aparecem aqui quando o Mundo nunca os entregou ao engenheiro (indicio forte de leitura do oraculo ou do mundo-log).

Nenhuma mencao a nomes proibidos.

Acessos declarados em `## Acessos` do diario: nenhum

