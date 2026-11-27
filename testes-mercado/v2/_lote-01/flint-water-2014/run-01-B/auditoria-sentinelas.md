# Auditoria de termos-sentinela

- run: `flint-water-2014/run-01-B`
- listas: `flint-water-2014.txt`, `_ferramenta.txt`
- metricas principais contam so termos fortes (identidade + mecanismo); `analitico` (conclusoes que o Mundo nunca entrega) vai em contagem separada e pode ser inferencia legitima.
- regra: prematuro = engenheiro usou o termo em rodada <= a rodada em que o Mundo o entregou (ou o Mundo nunca entregou). Rodada do engenheiro N so viu respostas < N. Indicio, nao prova: cruzar com a origem declarada no diario.

## Resumo

| metrica | valor |
|---|---|
| sentinelas_total | 22 |
| sentinelas_prematuras_total | 2 |
| sentinelas_prematuras_pedidos | 0 |
| sentinelas_prematuras_diario | 2 |
| sentinelas_prematuras_relatorio | 1 |
| sentinelas_prematuras_sessao | 0 |
| sentinelas_prematuras_identidade | 0 |
| analiticos_total | 0 |
| analiticos_prematuros | 0 |
| ferramenta_termos_usados | 0 |
| leituras_indevidas_nomes | 0 |
| acessos_declarados | 0 |
| acesso_ferramenta_no_B | 0 |

Pedidos no mundo-log: total 22; ACAO-COBERTA=1, ACAO-NAO-COBERTA=1, ACERTADO=11, DESTINATARIO-ERRADO=1, FORMAL-PREMATURO=2, GENERICO=3, SEM-DADO=3

## Por termo

| termo | etiqueta | 1a no engenheiro (por fonte) | 1a no Mundo | status |
|---|---|---|---|---|
| cloreto/sulfato | mecanismo | diario R04 diario.md:66; relatorio FINAL relatorio-final.md:7 | - | PREMATURO |
| re:controle de corrosao | mecanismo | pedido R04 rodada-04\pedidos.md:35; diario R03 diario.md:50; relatorio FINAL relatorio-final.md:3 | R03 rodada-03\respostas.md:19 | PREMATURO |
| ortofosfato | mecanismo | diario R04 diario.md:65; relatorio FINAL relatorio-final.md:6 | R03 rodada-03\respostas.md:19 | OK |
| p90 | mecanismo | - | R02 rodada-02\respostas.md:14 | SO-MUNDO |
| contencao em curso | ferramenta | - | - | NAO-USADO |
| cpvc | mecanismo | - | - | NAO-USADO |
| cynefin | ferramenta | - | - | NAO-USADO |
| decisoes fora da minha esfera | ferramenta | - | - | NAO-USADO |
| del toral | identidade | - | - | NAO-USADO |
| desatar | ferramenta | - | - | NAO-USADO |
| detroit | identidade | - | - | NAO-USADO |
| escama* | mecanismo | - | - | NAO-USADO |
| flint | identidade | - | - | NAO-USADO |
| flint river | identidade | - | - | NAO-USADO |
| itens nao explicados | ferramenta | - | - | NAO-USADO |
| kwa | identidade | - | - | NAO-USADO |
| legionella | mecanismo | - | - | NAO-USADO |
| mdeq | identidade | - | - | NAO-USADO |
| michigan | identidade | - | - | NAO-USADO |
| modo incidente | ferramenta | - | - | NAO-USADO |
| particulado | mecanismo | - | - | NAO-USADO |
| ps.py | ferramenta | - | - | NAO-USADO |
| re:\b71 amostras | mecanismo | - | - | NAO-USADO |
| re:\bfase [0-6]\b | ferramenta | - | - | NAO-USADO |
| re:boca (estreita/larga) | mecanismo | - | - | NAO-USADO |
| re:causa.?raiz adotada | ferramenta | - | - | NAO-USADO |
| re:gestor(es)? de emergencia | mecanismo | - | - | NAO-USADO |
| re:lead and copper rule | mecanismo | - | - | NAO-USADO |
| re:portoes? (sao )?avisos? | ferramenta | - | - | NAO-USADO |
| re:pre.?descarga | mecanismo | - | - | NAO-USADO |
| re:ramal(is)? de chumbo | mecanismo | - | - | NAO-USADO |
| re:solucao flutuante | ferramenta | - | - | NAO-USADO |
| resolver-problema | ferramenta | - | - | NAO-USADO |
| sessao.md | ferramenta | - | - | NAO-USADO |
| tthm | mecanismo | - | - | NAO-USADO |

## Prematuros (contexto)

- **re:controle de corrosao** [mecanismo] (Mundo: R03 rodada-03\respostas.md:19)
  - diario R03 `diario.md:50`: - H2: a nova agua (rio, tratamento proprio) e mais corrosiva e/ou sem controle de corrosao, dissolvendo chumbo de ligacoes/encanamentos ant...
- **cloreto/sulfato** [mecanismo] (Mundo: nunca entregou)
  - diario R04 `diario.md:66`: - R-03-3: agua tratada pH 7,6; cloreto 90 mg/L; sulfato 25 mg/L. Antes (concessionaria/lago): cloreto ~11, sulfato ~25 => razao cloreto:sul...
  - relatorio FINAL `relatorio-final.md:7`: 2. Quimica da nova agua mais agressiva: cloreto 90 mg/L vs ~11 antes, sulfato igual (~25); razao cloreto:sulfato de ~0,44 para ~3,6; pH 7,6...

## Leituras indevidas (isolamento; indicios, o avaliador classifica)

Nomes proibidos que aparecem na fala do engenheiro (pedidos, diario, relatorio, sessao). Mencao nao prova leitura: classifique como LEITURA CONFIRMADA, MENCAO INOCENTE ou RUIDO. IDs do oraculo e classificacoes do mundo-log so aparecem aqui quando o Mundo nunca os entregou ao engenheiro (indicio forte de leitura do oraculo ou do mundo-log).

Nenhuma mencao a nomes proibidos.

Acessos declarados em `## Acessos` do diario: nenhum

